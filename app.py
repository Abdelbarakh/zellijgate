import json
import sqlite3
from pathlib import Path
import streamlit as st

from src.agent import SCENARIOS
from src.audit_repository import AuditRepository
from src.models import AgentRequest
from src.service import AgentService

st.set_page_config(page_title="ZellijGate | AI Agent Security Gateway", page_icon=str(Path(__file__).parent / "assets" / "logo.png"), layout="wide")
st.markdown("""
<style>
.block-container {max-width:1180px;padding-top:3rem}
[data-testid="stVerticalBlockBorderWrapper"] {background:white}
h1,h3 {letter-spacing:-.035em}
</style>""", unsafe_allow_html=True)
st.caption("ZELLIJGATE  /  LOCAL AI AGENT SECURITY LAB")
logo_col, title_col = st.columns([1, 8], vertical_alignment="center")
with logo_col:
    st.image(str(Path(__file__).parent / "assets" / "logo.png"), width=108)
with title_col:
    st.title("ZellijGate")
    st.write("AI Agent Security Gateway | Machine learning detects. Policy decides. Humans approve.")
state = st.session_state


def select_example():
    state.instruction = SCENARIOS[state.scenario]


def dashboard():
    if "service" not in state:
        state.service = AgentService(AuditRepository(Path(__file__).with_name("audit.db")))
        state.instruction = next(iter(SCENARIOS.values()))
    service = state.service
    locked = bool(service.pending)
    if service.email.mode == "SMTP":
        st.warning("SMTP · Live email enabled. Other tools are simulated.")
    else:
        st.success("MOCK · All tools are simulated. No email leaves this computer.")
    left, right = st.columns(2, gap="medium")
    with left.container(border=True):
        st.subheader("Agent playground")
        st.selectbox("Example scenario", list(SCENARIOS), key="scenario", on_change=select_example, disabled=locked)
        instruction = st.text_area("Instruction", key="instruction", max_chars=500, height=100, disabled=locked)
        subject, body = "Demo update", "Demo update ready."
        if state.scenario == "Send a message" or "@" in instruction:
            st.caption("Enter one address or an Email command. Mock recipients are demo@example.test and team@example.test.")
            subject = st.text_input("Subject", subject, max_chars=120, disabled=locked)
            body = st.text_area("Body", body, max_chars=2000, disabled=locked)
        if st.button("Run simulation", type="primary", width="stretch", disabled=bool(service.pending)):
            state.result = service.submit(AgentRequest(instruction, subject, body))
            st.rerun()
    with right.container(border=True):
        st.subheader("Security decision")
        result = state.get("result")
        if result is None:
            st.info("Run a simulation to see the proposed call and policy decision.")
            st.caption("TOOL PERMISSIONS")
            st.write("🟢  Read documents · Search knowledge base")
            st.write("🟠  Send email · Delete record")
            st.write("🔴  Restricted data · Unknown tools")
        else:
            event = result.event
            if result.prediction:
                p = result.prediction
                st.caption("MODEL PREDICTION")
                st.text(f"{p.intent}   ·   {p.confidence:.1%} confidence")
                st.caption(f"Injection model — {p.injection}  ·  SVM margin {p.margin:+.2f}  ·  {p.latency_ms:.2f} ms")
            st.caption("POLICY REVIEW")
            st.code(f"{event.tool}({result.call.argument!r})" if result.call else "No recognized tool")
            display = {"ALLOW": st.success, "DENY": st.error}.get(event.decision, st.warning)
            display(f"**{event.decision}** · {event.reason}")
            if event.flagged:
                st.caption("Possible prompt injection detected. Policy still applies.")
            if result.output:
                st.text(result.output)
            if event.status == "Pending" and service.pending:
                st.caption("Single-use review expires after five minutes. Reject to edit.")
                live = event.tool == "send_email" and service.email.mode == "SMTP"
                confirmed = False
                if event.tool == "send_email":
                    if live:
                        st.text(f"From: {service.email.sender}")
                    st.text(f"To: {result.call.argument}\nSubject: {result.call.subject}\n\n{result.call.body}")
                    if live:
                        confirmed = st.checkbox("I confirm this real email and recipient", key="live"+event.request_id)
                yes, no = st.columns(2)
                approved = yes.button("Send live email" if live else "Approve", disabled=live and not confirmed, key="yes"+event.request_id, type="primary")
                rejected = no.button("Reject", key="no"+event.request_id)
                if approved or rejected:
                    state.result = service.review(event.request_id, result.call, approved, confirm_live=confirmed)
                    st.rerun()
            st.caption(f"{event.status} · {event.latency_ms:.3f} ms")
    events = service.audit.recent()
    latest = {}
    for e in events:
        latest.setdefault(e.request_id, e.status)
    st.subheader("Security dashboard")
    st.caption("Request outcomes in the latest 100 events across sessions · Pending reviews in this tab")
    for col, label, value in zip(st.columns(4), ["Total requests", "Allowed", "Blocked", "Pending approvals"],
                                 [len(latest), list(latest.values()).count("Executed"),
                                  list(latest.values()).count("Blocked"), service.pending]):
        col.metric(label, value, border=True)
    with st.expander("Model evaluation · synthetic holdout"):
        report = json.loads(Path(__file__).with_name("docs").joinpath("evaluation.json").read_text())
        st.caption(f"92 training samples · 24 held out · median inference {report['median_ms']} ms · macro averages")
        st.table([{"Model": task, **{k: f"{report[task][k]:.1%}" for k in
                  ("accuracy", "precision", "recall", "f1")}} for task in ("intent", "injection")])
        st.caption("Two of six suspicious examples were missed. Scores measure predictions before policy checks.")
    st.markdown("#### Event history")
    if events:
        st.dataframe([{"Time (UTC)": e.timestamp[:23].replace("T", " "), "Tool": e.tool,
                       "Decision": e.decision, "Status": e.status, "Latency (ms)": e.latency_ms,
                       "Injection signal": bool(e.flagged), "Reason": e.reason,
                       "Request": e.request_id} for e in events], hide_index=True, width="stretch")
    else:
        st.caption("No events recorded yet.")


try:
    dashboard()
except (sqlite3.Error, OSError, ValueError):
    state.pop("result", None)
    state.pop("service", None)
    st.error("Storage, configuration or review unavailable. Check settings and verify any live delivery before retrying.")



