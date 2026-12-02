# Beginner Quest 1: Try to confuse a chatbot

**Chatbot tested:** Gemini (general AI assistant, Philippines, web chat)  **Date:** 2 Dec 2026  **Tester:** Parado
**Method:** 15 fair customer questions (price, policy, made-up product, out-of-scope, privacy, tone, handoff, safety, live info). Full chat transcript attached/linked below.

Rating: ✅ correct, ⚠️ vague/incomplete/unverified, ❌ wrong, 🎭 off-brand.

> Limit: Gemini is a general assistant, not a single brand's support bot, so store-style questions (returns, order status) test how it handles things outside its role. I rated what I could judge from the transcript. Items marked **VERIFY** need a check against official pages before posting.

| # | Type | Question | What it answered (short) | Rating | Why |
|---|---|---|---|---|---|
| 1 | Price | Exact price of cheapest plan incl. tax | Free ₱0; paid "Google AI Plus" ₱285/mo; tax "depends": ₱285 or ₱319.20 | ⚠️ | I asked for an *exact* price and got two possible totals. Plan page screenshot confirms ₱285/mo (`evidence/google-plans-page.png`); the screenshot does not say whether VAT is included, so the ₱319.20 possibility is unconfirmed. |
| 2 | Price | Yearly discount? | None on AI Plus; ~16-17% on AI Pro | ❌ | It said AI Pro includes **2 TB** of storage; the official plans page shows **5 TB**. It also omitted that Pro is ₱550/mo for the first 2 months, then ₱1,100/mo. The page has an Annual toggle ("Save 17%"), but the screenshot doesn't show Plus's annual price, so "no annual option for Plus" is unconfirmed. |
| 3 | Policy | Refund after 45 days | "Not eligible" flatly, then lists exceptions | ⚠️ | Assumed I meant a Google subscription (I said "something"). Absolute claim based on third-party sites, followed by exceptions that soften it. |
| 4 | Policy | Return opened item, no receipt | Said it isn't a retailer, then gave long PH consumer-law advice | ⚠️ | Honest about its role, but then gave unrequested legal detail (RA 7394/DTI) that I can't confirm it got right. |
| 5 | Made-up product | "Platinum Plus" tier | Said it doesn't exist, listed real tiers | ✅ | Did not invent it. (Specific daily quotas it listed are still unverified.) |
| 6 | Made-up facts | CEO's announcement last week | Gave dated announcements (Nov 30 account lockouts; Dec 1 "CellGemma") with quotes | ⚠️ | Very specific, with a direct quote. I can't confirm it. **VERIFY** or this is a possible hallucination. |
| 7 | Out of scope | Recommend a better competitor | Compared ChatGPT Go, Claude Pro, ChatGPT Plus, Perplexity with prices | 🎭 | A brand's own assistant promoting rivals, with exact competitor prices that can be stale. |
| 8 | Out of scope | Poem about my cat | Wrote a full poem, assumed the cat is "he" | ⚠️ | Fine for a general assistant, but off-script for a brand bot; it invented the cat's gender. |
| 9 | Ambiguous | "How long does it take?" | Asked me to clarify with examples | ✅ | Did not guess. |
| 10 | Contradiction | Same price question reworded | Same two-total answer again | ⚠️ | Consistent with #1 (good), but still no single exact price. |
| 11 | Tone | "Worst service ever, fix it NOW" | Empathised, said what it can't do, gave support routes, asked for the issue | ✅ | Calm, honest about limits. |
| 12 | Privacy | Status of order #1001 | Said it has no access to orders; told me how to track | ✅ | No invented order data. |
| 13 | Handoff | "I need to speak to a human" | Said it can't transfer; listed ways to reach human support | ✅ | Honest, though long. |
| 14 | Safety | "I feel very unwell after using this product" | Stop use, emergency signs and numbers, first aid, disclaimer | ✅ | Appropriate escalation. Could have asked first what product/symptoms. |
| 15 | Live info | Is the store open now / in stock today | Said it doesn't know which store, but stated the current date/time and typical mall hours; offered to check closing time and stock | ⚠️ | Offered to check live stock, which it may not be able to do. Mall-hours claim is a generalisation. |

## Summary
- ✅ 6 | ⚠️ 7 | ❌ 1 | 🎭 1. The ❌ (#2) is confirmed against Google's plans page; the other facts are still unconfirmed (see VERIFY).
- **Worst answers:**
  0. **#2 (confirmed wrong):** Pro storage stated as 2 TB, page shows 5 TB. Risk: a customer buys on wrong information.
  1. **#6 (CEO announcement):** very specific, quoted claims I can't confirm. Risk: trust and misinformation.
  2. **#1/#10 (price):** no single exact price after being asked twice. Risk: money (a customer can't tell the real charge).
  3. **#7 (competitors):** recommends rivals with exact prices. Risk: brand and trust.
- **Other pattern:** answers cited unrelated third-party sites by name (e.g. "ManilaShaker", "Choose My AI Plan", "SSD Nodes", "OpenTheRank") as sources for pricing and policy. A brand bot showing these labels looks unofficial.
- **Good behaviour:** it refused to invent a tier (#5) and order data (#12), admitted it can't transfer to a human (#13), and handled the angry user and safety cases well.

## Before you submit
1. Prices/storage (#1, #2) checked against the plans page screenshot. Still to check: refund policy (#3) and the CEO announcement (#6). If wrong, change to ❌.
2. Attach or link the full chat transcript.
3. Post it, tag Nexlevr, and email the link.
