"""Set E (set_E_protocol.md): agreement between the two coders, and the extracted age against them.

Written before any account was coded. Usage: python -I set_E_compare.py
Reads set_E_keys.json and set_E_codes.jsonl (one line per account per coder, with "coder": "X" or "Y").

Measure 5 match rule: the extracted age matches a coder's main experience if it is within one year of the
coder's exact age, or, when the coder gives a range, inside [low - 1, high + 1].
"""
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from set_D_compare import boot_ci, kappa, table  # noqa: E402
from set_E_prepare import find, sample  # noqa: E402

NDE = HERE.parent
COLLAPSE = {"medical_resuscitation": "medicine", "medical_care": "medicine", "revived_by_others": "others",
            "came_round_alone": "alone", "no_crisis": "no_crisis", "unclear": "unclear"}


def report(name, a, b, threshold=None):
    k = kappa(a, b)
    lo, hi = boot_ci(a, b)
    agree = sum(x == y for x, y in zip(a, b))
    v = "" if threshold is None else (" -> codeable as defined" if k >= threshold else " -> needs revision")
    print(f"{name}: n = {len(a)}, agreement {agree}/{len(a)}, kappa = {k:.2f} [{lo:.2f}, {hi:.2f}]{v}")


def main_exp(r):
    m = [e for e in r["experiences"] if e.get("main")]
    assert len(m) == 1, f"{r['key']}: {len(m)} main experiences"
    return m[0]


def matches(ext, e):
    if e.get("age") is not None:
        return abs(int(e["age"]) - ext) <= 1
    if e.get("age_basis") == "range" and e.get("age_range"):
        lo, hi = e["age_range"]
        return lo - 1 <= ext <= hi + 1
    return False


def placed_elsewhere(ext, r):
    others = [e for e in r["experiences"] if not e.get("main")]
    if any(e.get("age") is not None and int(e["age"]) == ext for e in others):
        return "another experience"
    for o in r.get("other_ages", []):
        if str(o.get("value", "")).strip() == str(ext):
            return "other: " + str(o.get("refers_to", ""))[:60]
    return None


def main():
    keys = json.load(open(HERE / "set_E_keys.json"))
    allk = [k for b in keys["batches"] for k in b]
    assert allk == sample(), "sample does not re-draw"
    X, Y = {}, {}
    for line in open(HERE / "set_E_codes.jsonl", encoding="utf-8"):
        r = json.loads(line)
        (X if r["coder"] == "X" else Y)[r["key"]] = r
    assert set(X) == set(Y) == set(allk), "each account needs both coders"
    mx = {k: main_exp(X[k]) for k in allk}
    my = {k: main_exp(Y[k]) for k in allk}

    print(f"Accounts: {len(allk)}")
    print("\n== 1. Route of the main experience, collapsed (decisive)")
    a = [COLLAPSE[mx[k]["route"]] for k in allk]
    b = [COLLAPSE[my[k]["route"]] for k in allk]
    report("Collapsed", a, b, threshold=0.70)
    table(a, b, "Collapsed route: rows = coder X, columns = coder Y")
    print("\n== 2. Route, six categories")
    a6 = [mx[k]["route"] for k in allk]
    b6 = [my[k]["route"] for k in allk]
    report("Six categories", a6, b6)
    table(a6, b6, "Six categories: rows = coder X, columns = coder Y")

    print("\n== 3. Single or several experiences")
    report("Several experiences", [len(X[k]["experiences"]) > 1 for k in allk],
           [len(Y[k]["experiences"]) > 1 for k in allk])

    print("\n== 4. Age of the main experience")
    both = [k for k in allk if mx[k].get("age") is not None and my[k].get("age") is not None]
    d = [abs(int(mx[k]["age"]) - int(my[k]["age"])) for k in both]
    w1 = sum(x <= 1 for x in d)
    print(f"Both exact: {len(both)}; within 1 year {w1} ({w1 / len(both):.0%})"
          f" -> {'reliable' if both and w1 / len(both) >= 0.90 else 'not reliable'}")
    print("age_basis pairs:", dict(Counter((mx[k]["age_basis"], my[k]["age_basis"]) for k in allk).most_common(8)))
    for k, x in zip(both, d):
        if x > 1:
            print(f"  {k}: X {mx[k]['age']} ({mx[k]['age_evidence'][:60]}) | Y {my[k]['age']} ({my[k]['age_evidence'][:60]})")

    print("\n== 5. Extracted age against the coders' main experience")
    tally, elsewhere = Counter(), []
    for k in allk:
        rec = json.loads((NDE / "structured" / k).read_text(encoding="utf-8"))
        ext = int(find(rec["extraction"], "age_at_nde"))
        n = matches(ext, mx[k]) + matches(ext, my[k])
        tally[n] += 1
        if n == 0:
            px, py = placed_elsewhere(ext, X[k]), placed_elsewhere(ext, Y[k])
            elsewhere.append((k, ext, mx[k].get("age"), my[k].get("age"), px, py))
    print(f"Matches both coders: {tally[2]}, one: {tally[1]}, neither: {tally[0]} (of {len(allk)})")
    both_place = sum(1 for e in elsewhere if e[4] and e[5])
    print(f"Of the {len(elsewhere)} matching neither, both coders place the number elsewhere: {both_place}")
    for k, ext, ax, ay, px, py in elsewhere:
        print(f"  {k}: extracted {ext}; main age X {ax}, Y {ay}; X places it: {px}; Y: {py}")

    print("\n== Disagreements on the collapsed route")
    for k in allk:
        if COLLAPSE[mx[k]["route"]] != COLLAPSE[my[k]["route"]]:
            print(f"  {k}: X {mx[k]['route']} ({mx[k]['route_evidence'][:70]}) | Y {my[k]['route']}"
                  f" ({my[k]['route_evidence'][:70]})")


if __name__ == "__main__":
    main()
