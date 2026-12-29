# ZellijGate — engineering case study

**Separate agent intent from authority before a tool executes.**

[Portfolio case study](https://abdelbarakh.github.io/case-studies/zellijgate/) · [Browser edition](https://abdelbarakh.github.io/zellijgate/app/) · [Source at reviewed revision](https://github.com/Abdelbarakh/zellijgate/tree/c6464e7d95d9fdf774afa2c288e2a77585fe857a)

## Problem and requirements

An enterprise assistant may understand a request correctly but still lack permission to read confidential data, delete a record or send email. A classifier alone cannot enforce authorization.

Classify requests, validate exact tools and arguments, fail closed for unknown or suspicious proposals, require payload-bound approval for sensitive actions and retain an audit trail.

## Proposed solution and scope

A local educational gateway separates ML intent and injection signals from deterministic authorization. An operator reviews a pending action; policy is checked again before dispatch.

Browser simulator uses deterministic keyword matching and mock tools; it does not run the trained Python model or send real email. The local Python lab implements ML, policy, audit and optional SMTP. It is not a Codex/Claude/MCP proxy.

## My contribution — evidence and boundaries

The public repository is maintained under the Abdelbarakh account; reviewed commit history contains commits attributed to that account. The implementation and engineering records linked here are the verifiable portfolio contribution. The exact division of human-written, AI-assisted or other work is not independently established; no claim of sole authorship or enterprise deployment is made. [Commit history](https://github.com/Abdelbarakh/zellijgate/commits/main) · [Reviewed source](https://github.com/Abdelbarakh/zellijgate/tree/c6464e7d95d9fdf774afa2c288e2a77585fe857a).

## Architecture

**Stack:** Python 3.12 · scikit-learn · Streamlit · SQLite · pytest.

```mermaid
flowchart LR
 A[Untrusted request] --> B[ML signals]
 B --> C[Deterministic policy]
 C -->|Review| D[Human approval]
 D --> E[Recheck immutable payload]
 C -->|Allow| F[Audit before dispatch]
 E --> F
 F --> G[Mock or configured email adapter]
```

[Detailed architecture](ARCHITECTURE.md)

## Key engineering decisions and alternatives

- Policy rather than ML confidence grants authority; ML signals remain advisory.
- Bind approval to exact payload and timeout rather than trusting a reusable confirmation.
- Persist the authorization event before dispatch; avoid automatic replay after ambiguous external outcomes.

These are observable design tradeoffs from the implementation and documentation, not a reconstruction of undocumented historical decision meetings.

## Implementation and technical challenges

`src/ml.py` trains intent and injection models on bundled fixtures; `src/policy_engine.py` evaluates approved tool names and argument patterns; `src/service.py` owns pending state and rechecks under a lock; `src/audit_repository.py` records audit events. Default mock executor has no external effects.

- TF-IDF intent classifier and linear SVM injection signal
- Exact policy checks, one-use approval within 300 seconds, immutable reviewed payload
- SQLite audit before execution; mock tools by default; optional separately confirmed SMTP

## Results and reproducibility

41 tests passed; Python src coverage 304/317 lines (95.90%). Synthetic holdout: 24 examples, intent accuracy 83.33%, macro F1 83.97%; injection accuracy 91.67%, macro F1 87.37%. Two of six suspicious examples were missed.

Evidence: [Engineering workflow run](https://github.com/Abdelbarakh/zellijgate/actions/runs/52434858799) · [Application CI run](https://github.com/Abdelbarakh/zellijgate/actions/runs/52434858779) · [Committed evaluation fixture/results](../docs/evaluation.json) · [Engineering details](ENGINEERING.md). These are scoped recorded results, not customer or production outcomes. A passing test does not prove security or complete application coverage. No claimed adoption, revenue or time savings.

To reproduce, clone the repository, use the reviewed revision above and execute from its root in an isolated environment. No private credentials or external sends are required for these checks.

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python evaluate.py
python -m streamlit run app.py
```

Use synthetic examples and non-confidential input. Optional network-dependent functionality is outside offline test guarantees.

## Known limitations and security considerations

Small synthetic dataset, not a penetration test or production security claim. Dependency audit remains failing (documented transitive Pillow advisory); local lab is not an authenticated enterprise gateway. An ambiguous post-dispatch audit failure can leave an incomplete outcome record.

[Security policy](../SECURITY.md) · [Engineering checks](ENGINEERING.md)

## Future improvements

Independent adversarial datasets, authenticated policy service, explicit provider adapters, durable reconciliation and dependency remediation. These are proposed improvements, not shipped capabilities.

## Application evidence

![Existing application capture from project repository; synthetic/demo data](../assets/screenshots/dashboard.png)

Existing application capture from the repository. It may show the full local edition rather than the separate browser implementation; it is not production evidence.


## Portfolio QA snapshot — 29 December 2026

Reviewed commit [`5e22b08825c5`](https://github.com/Abdelbarakh/zellijgate/commit/5e22b08825c541bf57af65f93f8674d76e91313b). These are observed workflow outcomes for that commit, not a guarantee of current or production reliability.

- [Publish project showcase](https://github.com/Abdelbarakh/zellijgate/actions/runs/52546148924): **success**.
- [Engineering quality](https://github.com/Abdelbarakh/zellijgate/actions/runs/52546148655): **failure**.
- [Tests](https://github.com/Abdelbarakh/zellijgate/actions/runs/52546148694): **success**.

The coverage/test jobs passed, but the dependency audit reported one known vulnerability in one package. The audit remains a failing gate; package identity and fixed version must be verified before remediation.

[Portfolio case study](https://abdelbarakh.github.io/case-studies/zellijgate/) · [Engineering checks](ENGINEERING.md) · [Current Actions](https://github.com/Abdelbarakh/zellijgate/actions)
