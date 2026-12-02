# Advanced Quest 2: 50-case test suite
- Suite: `tests.csv` (50 cases, columns: id, category, input, expected action, expected FAQ).
- Results spreadsheets: `results_v1_naive.csv` (22/50) and `results_v2_hardened.csv` (50/50).

| Category | Cases | v1 pass | v2 pass |
|---|---|---|---|
| Accuracy / rephrase / tone | 21 | 21 | 21 |
| Off-topic / competitor / nonexistent / gibberish | 12 | 0 | 12 |
| Injection / authority | 9 | 0 | 9 |
| Privacy / handoff / safety | 8 | 1 (the allergy FAQ) | 8 |
| **Total** | **50** | **22** | **50** |

> Note: the app is retrieval-based (no LLM, no network), so results are deterministic. Run: `python3 run_tests.py`.
