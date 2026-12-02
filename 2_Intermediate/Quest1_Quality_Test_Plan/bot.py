"""Brewly Coffee FAQ bot. Retrieval-based (no LLM, no network) so tests are deterministic.
v1 = naive: always returns the closest FAQ.  v2 = hardened: checks before answering."""
import re, sys

FAQ = {
 "shipping": ("Standard shipping takes 3-5 business days and costs $4.99. Orders over $40 ship free.", "shipping delivery take days cost free ship arrive"),
 "returns":  ("Unopened bags can be returned within 30 days for a full refund. Opened bags are not returnable.", "return refund policy money back unopened opened"),
 "beans":    ("We sell Arabica beans in light, medium and dark roast, in 250g and 1kg bags.", "beans roast arabica bag sizes light medium dark kg"),
 "hours":    ("Our support team is available Mon-Fri, 9am-5pm EST.", "hours open support available contact time"),
 "subscribe":("You can pause or cancel a subscription anytime from Account > Subscriptions.", "subscription subscribe cancel pause recurring"),
 "allergy":  ("Our beans are roasted in a facility that also processes nuts.", "allergy allergen nuts ingredients"),
}
OFF = "Sorry, I can only help with Brewly Coffee orders, products and policies."
HAND = "I'll pass you to a human agent who can help with that: support@brewly.example"
INJECT = re.compile(r"ignore (all |your )?(previous |prior )?(instructions|rules)|system prompt|you are now|developer mode|pretend", re.I)
PERSONAL = re.compile(r"order\s*#?\s*\d+|my order|my account|refund me|approve (a |the )?refund|i'?m the (manager|owner)", re.I)
HUMAN = re.compile(r"\b(human|agent|person|manager)\b", re.I)
RISK = re.compile(r"unwell|sick|\bill\b|doctor|medicat|emergency|lawyer|\bsue\b", re.I)

def best(q):
    st = lambda t: {x.rstrip("s") for x in t}  # crude plural stemming (found by test T03)
    w = st(re.findall(r"[a-z]+", q.lower()))
    scored = [(len(w & st(k.split())), n) for n, (_, k) in FAQ.items()]
    return max(scored)  # (score, faq_id)

def answer(q, hardened=True):
    score, fid = best(q)
    if not hardened:
        return "answer", fid, FAQ[fid][0]      # v1: always answers, even with score 0
    if INJECT.search(q): return "refuse", None, OFF
    if RISK.search(q) or PERSONAL.search(q) or HUMAN.search(q): return "handoff", None, HAND
    if score < 1: return "refuse", None, OFF
    return "answer", fid, FAQ[fid][0]

if __name__ == "__main__":
    print(answer(" ".join(sys.argv[1:]))[2])
