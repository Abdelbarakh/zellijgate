from unittest.mock import patch
import pytest


@pytest.fixture(autouse=True)
def smtp(monkeypatch):
    monkeypatch.setenv("EMAIL_MODE", "MOCK")
    with patch("smtplib.SMTP_SSL") as client:
        client.return_value.__enter__.return_value.send_message.return_value = {}
        yield client
