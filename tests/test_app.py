from pathlib import Path
from streamlit.testing.v1 import AppTest
from src.audit_repository import AuditRepository
from src.service import AgentService


def test_dashboard(tmp_path):
    app = AppTest.from_file(str(Path(__file__).parents[1] / "app.py"), default_timeout=20)
    app.session_state["service"] = AgentService(AuditRepository(tmp_path / "ui.db"))
    app.session_state["instruction"] = "Read handbook"
    app.run()
    assert not app.exception
    app.button[0].click().run()
    assert app.metric[1].value == "1"
    app.selectbox[0].select("Delete a record").run()
    app.button[0].click().run()
    assert app.metric[3].value == "1"
    app.button[2].click().run()
    assert app.metric[2].value == "1"
    app.button[0].click().run()
    app.button[1].click().run()
    app.run()
    assert not app.exception
    assert app.metric[1].value == "2"
    assert len(app.dataframe[0].value) == 7
