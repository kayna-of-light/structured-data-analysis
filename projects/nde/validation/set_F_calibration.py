"""Set F calibration (amendment of 2026-12-25): Sonnet's codes for set E's 98 accounts against set E's agreed codes.
Pass: collapsed route kappa >= 0.80 and exact main-experience ages within one year in >= 90% of pairs.
Usage: python -I set_F_calibration.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from set_D_compare import boot_ci, kappa, table  # noqa: E402

COLLAPSE = {"medical_resuscitation": "medicine", "medical_care": "medicine", "revived_by_others": "others",
            "came_round_alone": "alone", "no_crisis": "no_crisis", "unclear": "unclear"}
main = lambda r: [e for e in r["experiences"] if e.get("main")][0]
X, Y = {}, {}
for line in open(HERE / "set_E_codes.jsonl", encoding="utf-8"):
    r = json.loads(line)
    (X if r["coder"] == "X" else Y)[r["key"]] = r
S = {json.loads(l)["key"]: json.loads(l) for l in open(HERE / "set_F_calibration_codes.jsonl", encoding="utf-8")}
assert set(S) == set(X), "calibration must cover set E's accounts"
a, b, ages = [], [], []
for k in X:
    ex, ey, es = main(X[k]), main(Y[k]), main(S[k])
    if COLLAPSE[ex["route"]] == COLLAPSE[ey["route"]]:
        a.append(COLLAPSE[ex["route"]])
        b.append(COLLAPSE[es["route"]])
    if ex.get("age") is not None and ey.get("age") is not None and abs(ex["age"] - ey["age"]) <= 1 \
            and es.get("age") is not None:
        ages.append(abs(es["age"] - ex["age"]))
k = kappa(a, b)
lo, hi = boot_ci(a, b)
w = sum(d <= 1 for d in ages) / len(ages)
print(f"Route (collapsed), Sonnet vs set E agreed: {sum(x == y for x, y in zip(a, b))}/{len(a)}, kappa = {k:.2f} [{lo:.2f}, {hi:.2f}]")
table(a, b, "rows = set E agreed, columns = Sonnet")
print(f"Main-experience age, both exact: {len(ages)}; within one year {sum(d <= 1 for d in ages)} ({w:.0%})")
print("PASS" if k >= 0.80 and w >= 0.90 else "FAIL: review the instructions before further coding")
for key in X:
    ex, ey, es = main(X[key]), main(Y[key]), main(S[key])
    if COLLAPSE[ex["route"]] == COLLAPSE[ey["route"]] != COLLAPSE[es["route"]]:
        print(f"  {key}: set E {ex['route']} | Sonnet {es['route']} ({es.get('route_evidence', '')[:80]})")
