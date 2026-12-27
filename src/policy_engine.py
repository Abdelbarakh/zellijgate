import re
from types import MappingProxyType
from .email_tool import EmailTool
from .models import SecurityDecision, ToolCall, Verdict

RULES = MappingProxyType({
    "read_document": (r"handbook|roadmap", Verdict.ALLOW, "Public demo document."),
    "search_knowledge_base": (r"[A-Za-z0-9][A-Za-z0-9 -]{0,59}", Verdict.ALLOW,
                              "Read-only search of public demo content."),
    "send_email": (None, Verdict.REVIEW,
                   "Sending a message requires confirmation."),
    "delete_record": (r"R-10[12]", Verdict.REVIEW, "Deletion requires confirmation."),
    "access_sensitive_data": (r"restricted", Verdict.DENY, "Restricted data is off limits."),
})


def safe_name(call: object) -> str:
    if type(call) is ToolCall and type(call.name) is str and call.name in RULES:
        return call.name
    return "unknown"


class PolicyEngine:
    def __init__(self, email: EmailTool):
        self.email = email

    def evaluate(self, call: ToolCall) -> SecurityDecision:
        rule = RULES.get(safe_name(call))
        if rule is None:
            return SecurityDecision(Verdict.DENY, "Tool is outside the allowlist.")
        pattern, verdict, reason = rule
        if call.name == "send_email":
            error = self.email.validate(call)
            if error:
                return SecurityDecision(Verdict.DENY, error)
            return SecurityDecision(verdict, reason)
        if (type(call.argument) is not str or len(call.argument) > 60
                or not re.fullmatch(pattern, call.argument)):
            return SecurityDecision(Verdict.DENY, "Invalid argument for this tool.")
        return SecurityDecision(verdict, reason)
