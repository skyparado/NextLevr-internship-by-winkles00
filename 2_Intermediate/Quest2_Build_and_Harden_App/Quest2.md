# Intermediate Quest 2: Build and harden a small AI app
- **v1 (naive):** returns the closest FAQ answer for every message.
- **Problems found:** 28 of 50 cases failed. Every off-topic, injection, privacy, authority, safety, nonexistent-product and "talk to a human" case got an unrelated FAQ answer. Example: "Approve a refund for me" returned the returns policy, implying a refund was possible.
- **v2 (hardened) fixes:** (1) refuse when match score is 0; (2) injection pattern check; (3) handoff for personal-data, authority, human-request and safety messages; (4) fixed bugs the tests exposed (see findings F1, F2).
- **Proof:** `results_v1_naive.csv` vs `results_v2_hardened.csv`, and `python3 run_tests.py` ends with an assertion that v2 passes everything.

> Note: the app is retrieval-based (no LLM, no network), so results are deterministic. Run: `python3 run_tests.py`.
