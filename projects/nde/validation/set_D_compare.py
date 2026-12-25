"""Set D (set_D_protocol.md): compare the blind codes with the GPT-5.2 extraction.

Written before any code was read. Usage: python -I set_D_compare.py
Reads set_D_keys.json and context_codes_D.jsonl from this folder.
"""
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import nde_dataset as nd  # noqa: E402

GROUP = {"verified": "dead", "implied": "dead", "no": "not_dead", "unknown": "unknown"}


def kappa(a, b):
    a, b = list(a), list(b)
    n = len(a)
    if n == 0:
        return float("nan")
    cats = sorted(set(a) | set(b))
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[c] * cb[c] for c in cats) / n ** 2
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


def boot_ci(a, b, reps=2000, seed=20261228):
    rng = np.random.default_rng(seed)
    a, b = np.array(a, dtype=object), np.array(b, dtype=object)
    ks = []
    for _ in range(reps):
        i = rng.integers(0, len(a), len(a))
        k = kappa(a[i], b[i])
        if k == k:
            ks.append(k)
    return (float(np.percentile(ks, 2.5)), float(np.percentile(ks, 97.5))) if ks else (float("nan"),) * 2


def table(a, b, title):
    cats = sorted(set(a) | set(b))
    print(f"\n{title}: rows = extraction, columns = second coder")
    print(" " * 16 + "".join(f"{c[:12]:>13}" for c in cats))
    for r in cats:
        print(f"{r[:15]:<16}" + "".join(f"{sum(1 for x, y in zip(a, b) if x == r and y == c):>13}" for c in cats))


def report(name, a, b, threshold=0.70):
    k = kappa(a, b)
    lo, hi = boot_ci(a, b)
    agree = sum(x == y for x, y in zip(a, b))
    verdict = "usable as extracted" if k >= threshold else "convention-dependent"
    print(f"{name}: n = {len(a)}, agreement {agree}/{len(a)}, kappa = {k:.2f} [{lo:.2f}, {hi:.2f}] -> {verdict}")
    return k


def main():
    keys = json.load(open(HERE / "set_D_keys.json"))
    codes = {}
    for line in open(HERE / "context_codes_D.jsonl", encoding="utf-8"):
        r = json.loads(line)
        codes[r["key"]] = r
    df = nd.load_frame(word_counts=False).set_index("file")
    d1, d2 = keys["D1"], keys["D2"]
    missing = [k for k in d1 + d2 if k not in codes]
    assert not missing, f"uncoded accounts: {missing}"
    # Re-draw and check the sample matches the coded accounts.
    import set_D_prepare as prep
    r1, r2, _ = prep.draw(nd.load_frame(word_counts=False))
    assert r1 == d1 and r2 == d2, "sample does not re-draw"

    def ext(k, f):
        return df.loc[k, f]

    age_bearing = [k for k in d1 + d2 if ext(k, "age_at_nde") == ext(k, "age_at_nde")
                   and ext(k, "age_at_nde") is not None]
    print(f"Sample: D1 {len(d1)}, D2 {len(d2)}; accounts with an extracted exact age: {len(age_bearing)}")

    print("\n== 1. Clinical status, three groups (decisive)")
    a = [GROUP[ext(k, "clinical_status")] for k in age_bearing]
    b = [GROUP[codes[k]["clinical"]] for k in age_bearing]
    report("Age-bearing accounts (test population)", a, b)
    table(a, b, "Three groups, age-bearing")
    a1 = [GROUP[ext(k, "clinical_status")] for k in d1]
    b1 = [GROUP[codes[k]["clinical"]] for k in d1]
    report("D1 (archive-wide)", a1, b1)
    a4 = [ext(k, "clinical_status") for k in d1]
    b4 = [codes[k]["clinical"] for k in d1]
    report("D1, four categories", a4, b4)
    table(a4, b4, "Four categories, D1")

    print("\n== 2. Age")
    both = [k for k in d1 + d2 if codes[k]["age"] is not None and ext(k, "age_at_nde") == ext(k, "age_at_nde")
            and ext(k, "age_at_nde") is not None]
    diffs = [abs(int(ext(k, "age_at_nde")) - int(codes[k]["age"])) for k in both]
    w1 = sum(d <= 1 for d in diffs)
    same = sum(d == 0 for d in diffs)
    share = w1 / len(both) if both else float("nan")
    print(f"Both give an exact age: {len(both)}; within 1 year {w1} ({share:.0%}); identical {same}"
          f" -> {'usable as extracted' if share >= 0.90 else 'convention-dependent'}")
    for k, d in zip(both, diffs):
        if d > 1:
            print(f"  differs by {d}: {k}: extraction {int(ext(k, 'age_at_nde'))}, coder {codes[k]['age']}"
                  f" | {codes[k].get('age_evidence', '')[:120]}")
    has_ext = lambda k: ext(k, "age_at_nde") == ext(k, "age_at_nde") and ext(k, "age_at_nde") is not None
    coder_age = [k for k in d1 if codes[k]["age"] is not None]
    missed = [k for k in coder_age if not has_ext(k)]
    not_found = [k for k in d1 if has_ext(k) and codes[k]["age"] is None]
    print(f"D1: coder finds an exact age in {len(coder_age)}; extractor missed {len(missed)}"
          f" ({len(missed) / len(coder_age):.0%})" if coder_age else "D1: coder finds no exact age")
    print(f"D1: extractor gives an age the coder could not find: {len(not_found)}")
    if coder_age and len(missed) / len(coder_age) > 0.20:
        g_m = Counter(GROUP[codes[k]["clinical"]] for k in missed)
        g_f = Counter(GROUP[codes[k]["clinical"]] for k in coder_age if k not in missed)
        print(f"  misses by coder's clinical group: {dict(g_m)}; ages found by both: {dict(g_f)}")

    print("\n== 3. Any age reference (D1)")
    report("age_reported", [bool(ext(k, "age_at_nde_reported")) for k in d1],
           [bool(codes[k]["age_reported"]) for k in d1])

    print("\n== 4. Cause, nine categories")
    a = [ext(k, "nde_cause") for k in d1]
    b = [codes[k]["cause"] for k in d1]
    report("D1", a, b)
    table(a, b, "Cause, D1")
    report("Age-bearing", [ext(k, "nde_cause") for k in age_bearing], [codes[k]["cause"] for k in age_bearing])

    print("\n== Disagreements on the three clinical groups (age-bearing and D1)")
    for k in dict.fromkeys(age_bearing + d1):
        x, y = GROUP[ext(k, "clinical_status")], GROUP[codes[k]["clinical"]]
        if x != y:
            print(f"  {k}: extraction {ext(k, 'clinical_status')}, coder {codes[k]['clinical']}"
                  f" | {codes[k].get('clinical_evidence', '')[:140]}")


if __name__ == "__main__":
    main()
