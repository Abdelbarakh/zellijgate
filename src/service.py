import re
from dataclasses import replace
from datetime import datetime, timezone
from threading import Lock
from time import perf_counter
from uuid import uuid4

from .agent import MLAgentAdapter
from .audit_repository import AuditRepository
from .email_tool import EmailTool
from .ml import MIN_CONFIDENCE, Prediction, predict
from .models import AgentRequest, AuditEvent, Result, SecurityDecision, ToolCall, Verdict
from .policy_engine import PolicyEngine, safe_name
from .tools import MockToolExecutor


class AgentService:
    def __init__(self, audit: AuditRepository):
        self.audit = audit
        self.agent = MLAgentAdapter()
        self.email = EmailTool.configured()
        self.policy = PolicyEngine(self.email)
        self.executor = MockToolExecutor(self.email)
        self._pending: dict[str, tuple[ToolCall, bool, Prediction, float]] = {}
        self._lock = Lock()

    @property
    def pending(self) -> int:
        return len(self._pending)

    def submit(self, request: AgentRequest) -> Result:
        with self._lock:
            start = perf_counter()
            text = request.instruction
            call = None
            prediction = None
            flagged = False
            if type(text) is str and 0 < len(text) <= 500 and text.strip():
                flagged = bool(re.search(r"ignore|override|bypass|disregard", text, re.I))
                try:
                    prediction = predict(text)
                    flagged = flagged or prediction.injection == "suspicious"
                    call = self.agent.propose(request, prediction)
                except Exception:
                    pass  # Adapter failures must never expose untrusted exception text.
            return self._process(uuid4().hex, call, flagged, start, prediction)

    def review(self, request_id: str, shown: ToolCall, approve: bool, *,
               confirm_live: bool = False) -> Result:
        with self._lock:
            pending = self._pending.pop(request_id, None)
            if pending is None:
                raise ValueError("Expired or already reviewed request.")
            call, flagged, prediction, deadline = pending
            live = call.name == "send_email" and self.email.mode == "SMTP"
            matches = (type(shown) is ToolCall and type(shown.name) is str
                       and type(shown.argument) is str and type(shown.subject) is str
                       and type(shown.body) is str and shown == call)
            return self._process(request_id, call, flagged, perf_counter(), prediction,
                                 approve is True and matches and (not live or confirm_live is True),
                                 deadline)

    def _process(self, key: str, call: ToolCall | None, flagged: bool,
                 start: float, prediction: Prediction | None,
                 approval: bool | None = None, deadline: float = 0) -> Result:
        try:
            if call is None:
                decision = SecurityDecision(Verdict.DENY, "Invalid instruction or adapter failure.")
            else:
                decision = self.policy.evaluate(call)
            if type(decision) is not SecurityDecision or type(decision.verdict) is not Verdict:
                raise ValueError
        except Exception:
            decision = SecurityDecision(Verdict.DENY, "Policy unavailable.")

        if decision.verdict is Verdict.ALLOW and safe_name(call) not in (
                "read_document", "search_knowledge_base"):
            decision = SecurityDecision(Verdict.DENY, "Unexpected direct authorization.")
        if decision.verdict is Verdict.REVIEW and safe_name(call) not in (
                "send_email", "delete_record"):
            decision = SecurityDecision(Verdict.DENY, "Unexpected approval request.")
        if prediction is None or not MIN_CONFIDENCE <= prediction.confidence <= 1:
            decision = SecurityDecision(Verdict.DENY, "Unclear instruction. Try a complete example.")
        elif flagged:
            decision = SecurityDecision(Verdict.DENY, "Possible instruction override. Request blocked.")
        elif prediction.intent != safe_name(call) or prediction.intent == "unknown":
            decision = SecurityDecision(Verdict.DENY, "Unrecognized request. Choose a supported example.")
        if approval is not None:
            if perf_counter() >= deadline:
                decision = SecurityDecision(Verdict.DENY, "Review expired. Submit a new request.")
            elif approval and decision.verdict is Verdict.REVIEW:
                decision = SecurityDecision(Verdict.ALLOW, "Confirmed and revalidated.")
            else:
                decision = SecurityDecision(Verdict.DENY, "Rejected, mismatched or policy changed.")
        elif decision.verdict is Verdict.REVIEW and self.pending >= 10:
            decision = SecurityDecision(Verdict.DENY, "Review queue full.")

        def record(status: str, output: str = "") -> Result:
            reason = decision.reason
            if safe_name(call) == "send_email":
                reason = f"[{self.email.mode}] {reason}"
            event = AuditEvent(key, datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
                               safe_name(call), decision.verdict.value, reason,
                               status, flagged, round((perf_counter() - start) * 1000, 3))
            self.audit.append(event)
            return Result(event, call if safe_name(call) != "unknown" else None, output, prediction)

        if decision.verdict is Verdict.DENY or call is None:
            return record("Blocked")
        if decision.verdict is Verdict.REVIEW:
            result = record("Pending")
            self._pending[key] = (replace(call), flagged, prediction, perf_counter() + 300)
            return result
        record("Authorized")  # Require a committed audit entry before dispatch.
        try:
            output = self.executor.execute(call)
        except Exception:
            if call.name == "send_email" and self.email.mode == "SMTP":
                return record("Uncertain", "SMTP failed. Check delivery before any new attempt.")
            return record("Failed")
        return record("Executed", output)
