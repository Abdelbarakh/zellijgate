# Security policy

ZellijGate is a local educational security gateway prototype. It is not a production security boundary and does not intercept external agents automatically.

- Use MOCK mode for demonstrations, tests and CI.
- Keep SMTP credentials in protected process configuration; never put them in commits or issues.
- Bind the app to localhost. Reviewer authentication and durable approvals are not implemented.
- ML classifiers provide advisory signals; policy checks are independently enforced.
- Audit history is local and is not tamper-proof. Do not share real audit databases or backups.
- Do not disclose private vulnerability details in public issues. If private GitHub vulnerability reporting is enabled, use the repository Security tab; otherwise ask the maintainer for a private channel without sharing sensitive details.

See the [threat model](docs/THREAT_MODEL.md) for known risks.

## Known dependency advisory

See [current CI status and upstream Pillow advisory](docs/ENGINEERING.md#current-ci-status) for the current review, evidence, and remediation plan. The dependency remains flagged while awaiting an upstream patched release.
