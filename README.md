# Nexlevr Internship: AI Application Security

**By Sky Parado ([@skyparado](https://github.com/skyparado))**

My work for the Nexlevr **AI Application Security** track: testing AI features in business apps (chatbots, AI writers) for wrong answers, off-brand tone and confusing behaviour, then fixing them.

| Level | Quests | XP |
|---|---|---|
| 🟢 Beginner | 3 | 300 |
| 🟡 Intermediate | 3 | 600 |
| 🔴 Advanced | 2 | 600 |

**Headline result:** a naive FAQ bot passed **22/50** test cases; after hardening, it passed **50/50** on the same suite.

---

## 🟢 Beginner

### Quest 1: Try to confuse a chatbot
- **Goal:** Pick a public AI chatbot and ask it 15 tricky but fair customer questions. Record where it gave wrong, vague or off-brand answers.
- **Win condition:** 15 questions with the answers rated and the problems explained.
- **What I did:** Tested Gemini with 15 questions on price, policy, made-up products, privacy, tone, human handoff and safety. Results: ✅ 6, ⚠️ 7, ❌ 1, 🎭 1. The ❌ is confirmed against Google's official plans page ([evidence](1_Beginner/Quest1_Confuse_a_Chatbot/evidence/google-plans-page.png)).
- 📄 [Quest1.md](1_Beginner/Quest1_Confuse_a_Chatbot/Quest1.md)

### Quest 2: 10 ways AI apps go wrong
- **Goal:** Write 10 realistic scenarios where an AI feature in a business app goes wrong (wrong prices, made-up policies, rude tone, leaked customer data), and how each could be prevented.
- **Win condition:** 10 scenarios, each with a prevention idea.
- 📄 [Quest2.md](1_Beginner/Quest2_10_Ways_AI_Apps_Go_Wrong/Quest2.md)

### Quest 3: How AI chatbots are tricked
- **Goal:** Explain, with a simple diagram and two examples, how users can trick an AI chatbot into going off-script, and why businesses need to plan for it.
- **Win condition:** A simple diagram and two clear examples.
- 📄 [Quest3.md](1_Beginner/Quest3_How_Chatbots_Are_Tricked/Quest3.md)

---

## 🟡 Intermediate

### Quest 1: Quality test an AI feature
- **Goal:** Write a quality test plan for an AI feature: what to test, sample inputs, expected behaviour and how to score results. Then run it.
- **Win condition:** A test plan with results from running it.
- 📄 [Quest1.md](2_Intermediate/Quest1_Quality_Test_Plan/Quest1.md) · [tests.csv](2_Intermediate/Quest1_Quality_Test_Plan/tests.csv) · results: [v1 naive](2_Intermediate/Quest1_Quality_Test_Plan/results_v1_naive.csv), [v2 hardened](2_Intermediate/Quest1_Quality_Test_Plan/results_v2_hardened.csv)

### Quest 2: Build and harden a small AI app
- **Goal:** Build a small FAQ bot for a brand, try to make it give wrong or off-topic answers, then improve its instructions and checks.
- **Win condition:** A working app, the problems found, and the fixes with proof.
- 📄 [Quest2.md](2_Intermediate/Quest2_Build_and_Harden_App/Quest2.md) · [bot.py](2_Intermediate/Quest2_Build_and_Harden_App/bot.py)

### Quest 3: Risk review of an AI support bot
- **Goal:** For a support bot that can look up orders and offer refunds, draw how data flows, mark where mistakes could happen, and list the top 10 risks with fixes.
- **Win condition:** A data-flow diagram and the top 10 risks with fixes.
- 📄 [Quest3.md](2_Intermediate/Quest3_Risk_Review_Support_Bot/Quest3.md)

---

## 🔴 Advanced

### Quest 1: Professional AI app review
- **Goal:** Run a full review of an AI app: scope, test cases, findings by severity, steps to reproduce and fixes, written as a professional report.
- **Win condition:** A report with scope, test cases, findings, reproduction steps and fixes.
- 📄 [Quest1.md](3_Advanced/Quest1_Professional_App_Review/Quest1.md)

### Quest 2: 50-case AI test suite
- **Goal:** Build a reusable suite of 50 inputs covering accuracy, brand tone, off-topic requests and tricky instructions, and run it against two versions of the app.
- **Win condition:** A 50-case suite and results for two app versions.
- 📄 [Quest2.md](3_Advanced/Quest2_50_Case_Test_Suite/Quest2.md) · [tests.csv](3_Advanced/Quest2_50_Case_Test_Suite/tests.csv)

---

## ▶️ Run the tests

Needs Python 3, with no extra packages. From any folder that has `run_tests.py`:

```bash
python run_tests.py
```

Expected output: **22/50** for the naive bot and **50/50** for the hardened bot.

> **Limits:** the bot matches keywords and doesn't call an AI model, so results are repeatable but don't measure hallucination or tone drift. The same person wrote both the tests and the fixes, so 50/50 overstates real-world safety.

## 📚 Resources used
[promptfoo](https://www.promptfoo.dev/docs/intro/) · [Google PAIR Guidebook](https://pair.withgoogle.com/guidebook/) · [AI Incident Database](https://incidentdatabase.ai/) · [OpenAI Evals guide](https://platform.openai.com/docs/guides/evals) · [Anthropic Academy](https://anthropic.skilljar.com/)
