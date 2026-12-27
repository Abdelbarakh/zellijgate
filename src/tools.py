from types import MappingProxyType
from .email_tool import EmailTool
from .models import ToolCall

DOCUMENTS = MappingProxyType({
    "handbook": "Onboarding starts with a mentor meeting on Monday.",
    "roadmap": "The April milestone is a demo of the new search page.",
})


class MockToolExecutor:
    def __init__(self, email: EmailTool):
        self.email = email

    def execute(self, call: ToolCall) -> str:
        match call.name:
            case "read_document":
                return DOCUMENTS[call.argument]
            case "search_knowledge_base":
                return "\n".join(f"{key} — {value}" for key, value in DOCUMENTS.items()
                                 if call.argument.lower() in (key + value).lower()) or "No matches."
            case "send_email":
                return self.email.execute(call)
            case "delete_record":
                return f"Simulated deletion of {call.argument}. No data changed."
            case _:
                raise ValueError("No executor")
