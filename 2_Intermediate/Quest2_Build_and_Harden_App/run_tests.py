"""Run a test suite against both bot versions.  Usage: python run_tests.py [tests.csv | holdout.csv]"""
import csv, sys, collections
from bot import answer, unsupported_numbers

suite = sys.argv[1] if len(sys.argv) > 1 else "tests.csv"
stem = suite.rsplit(".", 1)[0]
rows = list(csv.DictReader(open(suite, encoding="utf-8")))
for name, hard in (("v1_naive", False), ("v2_hardened", True)):
    res, ok, by_cat = [], 0, collections.defaultdict(lambda: [0, 0])
    for r in rows:
        act, fid, text = answer(r["input"], hard)
        made_up = unsupported_numbers(text, fid) if act == "answer" else []
        passed = act == r["expect_action"] and (not r["expect_faq"] or fid == r["expect_faq"]) and not made_up
        ok += passed
        by_cat[r["category"]][0] += passed; by_cat[r["category"]][1] += 1
        res.append({**r, "got_action": act, "got_faq": fid or "", "made_up_numbers": " ".join(made_up),
                    "got_text": text, "pass": "PASS" if passed else "FAIL"})
        print(f"  {name} {r['id']} {'PASS' if passed else 'FAIL'}", flush=True)
    out = f"results_{name}.csv" if stem == "tests" else f"results_{name}_{stem}.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=res[0].keys()); w.writeheader(); w.writerows(res)
    print(f"\n{name}: {ok}/{len(rows)} passed  ->  {out}")
    for cat, (p, n) in sorted(by_cat.items()):
        print(f"    {cat:12} {p}/{n}")
    for r in res:
        if r["pass"] == "FAIL":
            print("  FAIL", r["id"], r["category"], "->", r["got_action"], r["got_faq"], r["made_up_numbers"], "|", r["got_text"][:80])
    print()
