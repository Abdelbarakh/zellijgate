# Architecture

The Streamlit tab owns an AgentService and its pending calls. AgentRequest carries up to 500 characters. The cached TF-IDF logistic regression predicts one of six intents. A linear SVM reports a signed injection margin. MLAgentAdapter extracts an untrusted ToolCall with an argument and optional email subject and body. Unknown, mismatched, suspicious and low-confidence proposals are blocked. No model grants access. Retrieved content is displayed as text only.

PolicyEngine maps exact tool names and full argument matches to a SecurityDecision. The service consumes a pending request under a lock, compares the reviewed values to a separate immutable snapshot and reevaluates policy. Only an unchanged review requirement plus explicit confirmation within 300 seconds permits that sensitive call. The immutable per-session email configuration fixes mode, sender and allowlist. Live sends require a second explicit confirmation.

AuditRepository commits parameterized AuditEvent records before dispatch and records the outcome separately. A failed initial write stops execution. A crash or failed final write may leave only Authorized after dispatch, including possible SMTP acceptance. No automatic replay occurs. The mock executor has no external effects.

A future model adapter should retrieve only relevant context, bound conversation history, require structured output, cap output tokens and agent iterations, enforce timeouts with bounded retries and track provider-reported token usage and cost. Keep authorization outside the adapter.

## Data flow

```mermaid
flowchart LR
  A[Untrusted request] --> B[ML intent and injection signals]
  B --> C[Deterministic policy]
  C -->|Sensitive| D[Human approval]
  D --> E[Recheck policy]
  C -->|Allowed| F[Tool adapter]
  E --> F
  F --> G[Local audit]
```
