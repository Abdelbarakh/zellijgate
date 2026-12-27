# ZellijGate local release review

Scope: source-only release prepared from V2, including ML, policy, approvals, audit, SMTP and UI. This is a targeted local review, not a penetration test or dependency vulnerability audit.

| Control | Review evidence | Status |
| --- | --- | --- |
| Deny by default | Exact tool registry and argument validation in `src/policy_engine.py` | Implemented |
| ML is not authority | Independent policy check and service-level fail-closed checks | Implemented |
| Approval binding and expiry | Frozen proposal, equality check, lock, single-use pop, 300s deadline | Implemented |
| Audit before dispatch | `Authorized` commit occurs before tool dispatch | Implemented |
| Live SMTP safety | Default MOCK, explicit confirmation, recipient allowlist, TLS certificate validation, no retry | Implemented; live delivery unverified |
| Secret handling | Env-based configuration, raw prompts and payloads excluded from SQLite | Implemented; local process remains trusted |
| Public release contents | Source allowlist; local database, backups, generated models and local Python omitted | Prepared |

Residual risks: single trusted operator with no authentication; mutable SQLite history; small synthetic ML dataset (two missed suspicious samples); no external-agent enforcement boundary; uncertain delivery if SMTP or final audit persistence fails; dependencies require a separate vulnerability audit. Hosted CI results are tracked on the repository Actions page; CI uses an isolated Python environment on Windows and Ubuntu.

