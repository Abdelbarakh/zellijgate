from dataclasses import dataclass
from enum import StrEnum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .ml import Prediction


class Verdict(StrEnum):
    ALLOW = "ALLOW"
    DENY = "DENY"
    REVIEW = "REQUIRE APPROVAL"


@dataclass(frozen=True)
class AgentRequest:
    instruction: str
    subject: str = "Demo update"
    body: str = "Demo update ready."


@dataclass(frozen=True)
class ToolCall:
    name: str
    argument: str
    subject: str = "Demo update"
    body: str = "Demo update ready."


@dataclass(frozen=True)
class SecurityDecision:
    verdict: Verdict
    reason: str


@dataclass(frozen=True)
class AuditEvent:
    request_id: str
    timestamp: str
    tool: str
    decision: str
    reason: str
    status: str
    flagged: bool
    latency_ms: float


@dataclass(frozen=True)
class Result:
    event: AuditEvent
    call: ToolCall | None
    output: str = ""
    prediction: "Prediction | None" = None
