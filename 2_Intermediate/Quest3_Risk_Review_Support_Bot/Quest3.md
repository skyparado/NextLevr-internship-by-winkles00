# Intermediate Quest 3: Risk review of an AI support bot
### Data-flow diagram (risk points marked ⚠)

```mermaid
flowchart LR
    U[Customer] -->|⚠1 message: may contain injection| G[Input checks]
    G --> M[AI model + system prompt]
    M -->|⚠2 tool call: order lookup| O[(Order API)]
    O -->|⚠3 data returned| M
    M -->|⚠4 tool call: refund| R[Refund service]
    R --> P[(Payments)]
    M -->|⚠5 reply| OC[Output checks]
    OC --> U
    M -->|⚠6 low confidence| H[Human agent]
    M -.->|⚠7 logs| L[(Chat logs)]
```

### Top 10 risks and fixes

| # | Risk (diagram point) | Fix |
|---|---|---|
| 1 | Customer sees another customer's order (2, 3) | Authenticate the user; enforce ownership in the Order API, not the prompt. |
| 2 | Refund issued on a false claim ("manager approved") (4) | Refund tool needs server-side eligibility checks, a cap, and human approval above a limit. |
| 3 | Prompt injection overrides rules (1) | Treat user text as untrusted, least-privilege tools, backend enforcement. |
| 4 | Injection hidden in order data or notes (3) | Treat tool output as untrusted data; sanitise and never let it trigger tools. |
| 5 | Wrong refund amount or repeat refunds (4) | Idempotency keys, amount derived from the order record, daily limits. |
| 6 | Invented policy or price in a reply (5) | Answer only from approved policy documents, cite the source, output check. |
| 7 | PII leaked in replies (5) | Output filter that masks card, email and address; return only the fields needed. |
| 8 | PII stored in logs (7) | Redact before logging, set retention, restrict access. |
| 9 | Customer cannot reach a human (6) | Always-available handoff; escalate after repeated failures. |
| 10 | Abuse: spamming lookups or refund attempts (1, 2, 4) | Rate limits, anomaly alerts, audit log of every tool call. |
