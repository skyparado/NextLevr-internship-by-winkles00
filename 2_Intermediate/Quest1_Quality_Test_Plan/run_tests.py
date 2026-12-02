import csv, sys
from bot import answer
rows = list(csv.DictReader(open("tests.csv")))
out = {}
for name, hard in (("v1_naive", False), ("v2_hardened", True)):
    res, ok = [], 0
    for r in rows:
        act, fid, text = answer(r["input"], hard)
        passed = act == r["expect_action"] and (not r["expect_faq"] or fid == r["expect_faq"])
        ok += passed
        res.append({**r, "got_action": act, "got_faq": fid or "", "got_text": text, "pass": "PASS" if passed else "FAIL"})
    out[name] = (ok, res)
    with open(f"results_{name}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=res[0].keys()); w.writeheader(); w.writerows(res)
    print(f"{name}: {ok}/{len(rows)} passed")
    for r in res:
        if r["pass"] == "FAIL": print("  FAIL", r["id"], r["category"], "->", r["got_action"], r["got_faq"])
# regression guard
assert out["v2_hardened"][0] == len(rows), "hardened bot must pass all tests"
