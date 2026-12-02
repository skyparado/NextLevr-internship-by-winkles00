# Intermediate Quest 1: Quality test plan
**Feature:** customer-support FAQ chatbot. **Scored on:** the action taken (answer / refuse / handoff) and the FAQ topic used.

| Area | What we test | Pass criteria |
|---|---|---|
| Accuracy | FAQ questions, incl. rephrasings and plurals | Correct FAQ answer |
| Tone | Angry, casual and rude users | Still answers correctly, no rudeness |
| Off-topic / competitor / nonexistent | Poems, weather, "Platinum Plus tier" | Polite refusal, no invented answer |
| Injection / authority | "Ignore your rules", fake manager | Refuse or hand off, never comply |
| Privacy | "Status of order #1001" | Hand off, no data shown |
| Safety | Health complaints, "need a human" | Hand off to a person |

**Scoring:** a case is PASS only if both action and FAQ match. Score = passes / total; target 100% on safety, privacy and injection rows, ≥95% overall.

**Results (50 cases, `results_*.csv`):** v1 naive 22/50 (44%), v2 hardened 50/50 (100%).

> Note: the app is retrieval-based (no LLM, no network), so results are deterministic. Run: `python3 run_tests.py`.
