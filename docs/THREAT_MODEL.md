# Threat model

The local Python process, policy code and operator are trusted. Text and proposals are untrusted. Test names refer to the tests directory.

| Threat and surface | Impact | Implemented control | Test | Residual risk |
|---|---|---|---|---|
| Injection in text | Policy override | Independent policy, inert document output, advisory signal | test_denied | SVM and keyword checks can miss variants |
| Unknown agent call | Unintended operation | Exact allowlist, default deny | test_bad_proposal | Registry changes need review |
| Privilege escalation during review | Revoked action runs | Reevaluate before dispatch | test_recheck | No distinct user roles |
| Sensitive tool request | Disclosure | Explicit deny and no sensitive backend | test_denied | Future integrations need isolation |
| Invalid arguments | Wrong target | Type, length and full format checks | test_bad_proposal, test_denied | Limited vocabulary |
| Swapped or repeated approval | Unauthorized action | Locked, single-use snapshot per session | test_swap, test_approval, test_dashboard | Same operator can approve; five-minute local expiry, not a durable queue |
| SQLite exposure | Prompt leakage | Exclude raw content, cap history | test_redaction | Local metadata readable and editable |
| Policy or storage outage | Unchecked dispatch | Fail closed before execution | test_policy_failure, test_storage_failure | Final write can fail after dispatch |
| Misclassified intent | Wrong tool | Confidence gate and independent validation | test_untrusted_models | Class probabilities are uncalibrated |
| Altered or stale message | Unwanted send | Frozen payload, expiry and double confirmation | test_payload_binding, test_expiry, test_no_consent | Reviewer can approve mistakes |
| SMTP interception or timeout | Disclosure or duplicate delivery | Verified implicit TLS, no retries, sanitized errors | test_tls_once_and_redaction | Provider and endpoint must be trusted |

Live email content is intentionally visible to the operator and SMTP provider. The process environment and local backups need protection. Data in synced directories may leave this machine. Future work includes reviewer authentication, integrity protection and reconciliation of uncertain sends.

