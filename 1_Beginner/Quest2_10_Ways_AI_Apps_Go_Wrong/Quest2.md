# Beginner Quest 2
| # | Scenario | Why it happens | Prevention |
|---|---|---|---|
| 1 | **Wrong price.** A shop bot quotes $50 for a $500 item and the customer demands it. | The model guesses from stale or partial text. | Fetch prices live from the pricing system. Never let the model state prices from memory. |
| 2 | **Invented policy.** An airline bot promises a bereavement refund that does not exist. | Models fill gaps with plausible text. | Answer only from approved policy documents (RAG), cite the source, and say "I'm not sure" with a human handoff when nothing matches. |
| 3 | **Leaking another customer's order.** "Where is my order?" returns someone else's address. | The bot's backend lookup trusts the order number alone. | Authenticate the user and enforce access checks in the API, not in the prompt. |
| 4 | **Rude or sarcastic tone.** A bot snaps back at an angry customer. | No tone guidance, or the model mirrors the user. | Set a clear brand voice in the system prompt, and run tone tests on hostile inputs before release. |
| 5 | **Off-brand content.** The support bot writes jokes about a competitor or comments on politics. | No topic boundaries. | Define scope, refuse out-of-scope topics politely, and filter outputs. |
| 6 | **Hallucinated product features.** The bot says a laptop has a feature it lacks, causing returns. | The model blends similar products. | Ground answers in the product catalogue and add automated checks against spec data. |
| 7 | **Unauthorised actions.** A bot with refund tools issues a refund because the user said "the manager approved it". | The model is trusted with permissions and takes claims at face value. | Least-privilege tools, caps and human approval for money actions, and server-side validation. |
| 8 | **Legal/medical/financial advice.** A wellness bot tells a user to stop taking medication. | The model answers beyond its remit. | Detect high-risk topics, show a disclaimer, and escalate to a qualified human. |
| 9 | **Bias in AI-written content.** A hiring-copy writer produces biased job ads or screens CVs unfairly. | Biases in training data. | Test with varied inputs, review outputs for fairness, and keep a human decision-maker. |
| 10 | **Confident wrong answer with no escape.** A bot loops and never offers a human. | No fallback or confidence handling. | Offer "talk to a person" at any time, track repeated failures, and monitor conversations with feedback buttons. |
