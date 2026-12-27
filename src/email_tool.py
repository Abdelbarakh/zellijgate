import os
import re
import smtplib
import ssl
from dataclasses import dataclass, field
from email.message import EmailMessage

from .models import ToolCall


def valid_address(value: str) -> bool:
    return (type(value) is str and len(value) <= 254 and ".." not in value
            and not value.startswith(".") and ".@" not in value
            and bool(re.fullmatch(r"[a-zA-Z0-9._+-]{1,64}@[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)+", value)))


@dataclass(frozen=True)
class EmailTool:
    mode: str = "MOCK"
    recipients: tuple[str, ...] = ("demo@example.test", "team@example.test")
    host: str = ""
    port: int = 465
    username: str = field(default="", repr=False)
    password: str = field(default="", repr=False)
    sender: str = ""

    @classmethod
    def configured(cls):
        mode = os.getenv("EMAIL_MODE", "MOCK")
        if mode == "MOCK":
            return cls()
        if mode != "SMTP":
            raise ValueError("Invalid mode")
        host, port, user, password, sender, allowed = (
            os.getenv("SMTP_" + key, "") for key in
            ("HOST", "PORT", "USERNAME", "PASSWORD", "FROM", "ALLOWLIST"))
        recipients = tuple(item.strip() for item in allowed.split(","))
        if not (re.fullmatch(r"[A-Za-z0-9.-]{1,253}", host) and port.isdecimal()
                and 0 < int(port) <= 65535 and user and password and valid_address(sender)
                and all(map(valid_address, recipients))):
            raise ValueError("Invalid SMTP settings")
        return cls(mode, recipients, host, int(port), user, password, sender)

    def validate(self, call: ToolCall) -> str:
        if not valid_address(call.argument) or call.argument not in self.recipients:
            return ("Use demo@example.test or team@example.test in MOCK mode."
                    if self.mode == "MOCK" else "Recipient missing, invalid or outside the SMTP allowlist.")
        if not (type(call.subject) is str and 0 < len(call.subject) <= 120
                and call.subject.strip() and call.subject.isprintable()):
            return "Use a printable, single-line subject of 1–120 characters."
        if not (type(call.body) is str and 0 < len(call.body) <= 2000
                and call.body.strip() and call.body.replace("\n", "").isprintable()):
            return "Use a plain text body of 1–2000 characters."
        return ""

    def execute(self, call: ToolCall) -> str:
        if call.name != "send_email" or self.validate(call):
            raise ValueError("Invalid email")
        if self.mode == "MOCK":
            return "Simulated email. Nothing was sent."
        if self.mode != "SMTP":
            raise ValueError("Invalid mode")
        message = EmailMessage()
        message["From"] = self.sender
        message["To"] = call.argument
        message["Subject"] = call.subject
        message.set_content(call.body)
        with smtplib.SMTP_SSL(self.host, self.port, context=ssl.create_default_context(),
                              timeout=10) as smtp:
            smtp.login(self.username, self.password)
            if smtp.send_message(message):
                raise RuntimeError("Recipient refused")
        return "SMTP server accepted the message. Delivery is unverified."
