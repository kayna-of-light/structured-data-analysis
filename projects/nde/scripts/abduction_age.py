"""Registered test 12 (docs/preregistration_abduction_age.md): abductees' ages against near-death survivors' routes.

Written before any case of set G was coded. Run from notebooks/16_abduction_age.ipynb, or: python -I abduction_age.py
Reads validation/set_G_keys.json, set_G_codes.jsonl, set_G_second_codes.jsonl, and set F through survivor_route_age.
"""
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.stats import fisher_exact

HERE = Path(__file__).resolve().parent
VAL = HERE.parent / "validation"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(VAL))
import survivor_route_age as t  # noqa: E402

BANDS = t.BANDS
BINS12 = ["12-18", "19-25", "26-39", "40+"]
BINS5 = ["0-11"] + BINS12
MARGIN = t.MARGIN


def load_g(name):
    return {r["case"]: r for r in (json.loads(l) for l in open(VAL / name, encoding="utf-8"))}


def principal(r):
    p = [w for w in r["witnesses"] if w.get("principal")]
    return p[0] if p else None


def nde_groups():
    keys, codes = t.load()
    u = t.units(keys, codes, keys["frame"] + keys["screen"])
    return {g: [e for _, gg, _, e in u if gg == g] for g in ["alone", "others", "medicine"]}


def share40(es):
    b = [t.band_of(e) for e in es]
    b = [x for x in b if x in BANDS]
    return sum(x == "40_plus" for x in b), len(b)


def bins12(es):
    return [x for x in (t.bin5(e) for e in es) if x in BINS12]


def tvd(a, b):
    ca, cb = Counter(a), Counter(b)
    return 0.5 * sum(abs(ca[k] / len(a) - cb[k] / len(b)) for k in BINS12)


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    adj, running = [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(ps) - rank) * ps[i]))
        adj[i] = running
    return adj


def describe(label, es):
    c = Counter(t.band_of(e) for e in es)
    n3 = sum(c[b] for b in BANDS)
    c5 = Counter(t.bin5(e) for e in es)
    n5 = sum(c5[b] for b in BINS5)
    s3 = "  ".join(f"{b} {c[b]} ({c[b] / n3:.0%})" for b in BANDS) if n3 else ""
    s5 = "  ".join(f"{b} {c5[b]} ({c5[b] / n5:.0%})" for b in BINS5) if n5 else ""
    print(f"  {label:<26} bands n={n3:<4} {s3}  | unknown {c['unknown']}")
    print(f"  {'':<26} bins  n={n5:<4} {s5}")


def compare40(abd, grp, label):
    ka, na = share40(abd)
    kg, ng = share40(grp)
    d, lo95, hi95 = t.newcombe(ka, na, kg, ng, 0.05)
    _, lo90, hi90 = t.newcombe(ka, na, kg, ng, 0.10)
    p_less = fisher_exact([[ka, na - ka], [kg, ng - kg]], alternative="less")[1]
    p_greater = fisher_exact([[ka, na - ka], [kg, ng - kg]], alternative="greater")[1]
    print(f"  {label}: abductees {ka}/{na} ({ka / na:.1%}) vs {kg}/{ng} ({kg / ng:.1%}); difference {d:+.1%} "
          f"[95% CI {lo95:+.1%}, {hi95:+.1%}; 90% CI {lo90:+.1%}, {hi90:+.1%}]; one-sided p lower {p_less:.2g}, "
          f"higher {p_greater:.2g}")
    return {"d": d, "lo90": lo90, "hi90": hi90, "p_less": p_less, "p_greater": p_greater}


def shape(abd, alone, med, reps=10000, seed=20270104):
    a, al, me = bins12(abd), bins12(alone), bins12(med)
    obs = tvd(a, me) - tvd(a, al)
    print(f"  bins above 12: abductees n={len(a)}, alone n={len(al)}, medicine n={len(me)}")
    for lab, x in [("abductees", a), ("alone", al), ("medicine", me)]:
        c = Counter(x)
        print(f"    {lab:<10}" + "  ".join(f"{k} {c[k] / len(x):.0%}" for k in BINS12))
    print(f"  D(medicine) = {tvd(a, me):.3f}, D(alone) = {tvd(a, al):.3f}, difference {obs:+.3f}")
    rng = np.random.default_rng(seed)
    idx = {k: i for i, k in enumerate(BINS12)}
    A, AL, ME = (np.array([idx[x] for x in y]) for y in (a, al, me))

    def dist(x):
        return np.bincount(x, minlength=4) / len(x)
    diffs = np.empty(reps)
    for r in range(reps):
        pa = dist(rng.choice(A, len(A)))
        diffs[r] = 0.5 * np.abs(pa - dist(rng.choice(ME, len(ME)))).sum() - 0.5 * np.abs(pa - dist(rng.choice(AL, len(AL)))).sum()
    lo, hi = np.percentile(diffs, [2.5, 97.5])
    p = float(np.mean(diffs <= 0))
    print(f"  bootstrap ({reps}): 95% interval [{lo:+.3f}, {hi:+.3f}]; one-sided p = {p:.3g}")
    return {"obs": obs, "lo": lo, "hi": hi, "p": p}


def reliability(G, S):
    from set_D_compare import kappa
    a, b, ages = [], [], []
    for k, s in S.items():
        pg, ps = principal(G[k]), principal(S[k])
        a.append(t.band_of(pg) if pg else "no_witness")
        b.append(t.band_of(ps) if ps else "no_witness")
        if pg and ps and pg.get("age") is not None and ps.get("age") is not None:
            ages.append(abs(pg["age"] - ps["age"]) <= 1)
    k = kappa(a, b)
    within = sum(ages) / len(ages) if ages else float("nan")
    print(f"  principal's band at the main episode: {sum(x == y for x, y in zip(a, b))}/{len(a)} agree, kappa = {k:.2f}")
    print(f"  exact ages within one year: {sum(ages)}/{len(ages)} ({within:.0%})")
    ok = k >= 0.80 and within >= 0.90
    print(f"  -> {'gate passed: the test is scored' if ok else 'GATE FAILED: the test is not scored'}")
    for x, y, kk in zip(a, b, S):
        if x != y:
            print(f"     disagreement {kk}: {x} / {y}")
    return ok


def main():
    keys = json.load(open(VAL / "set_G_keys.json"))
    G, S = load_g("set_G_codes.jsonl"), load_g("set_G_second_codes.jsonl")
    assert set(G) == {k for b in keys["batches"] for k in b} and set(S) == set(keys["second"])
    print(f"Set G: {len(G)} case records; second coder {len(S)}; models {Counter(r['coder_model'] for r in G.values())}")
    print("\n== Reliability gate (60 records, two blind coders)")
    if not reliability(G, S):
        return

    N = nde_groups()
    abd = [p for p in (principal(r) for r in G.values()) if p]
    print(f"\nPrincipal witnesses: {len(abd)} (records without anyone undergoing an encounter: {len(G) - len(abd)})")
    print("\n== Ages: abductees (principal, main episode) and the near-death groups of test 11")
    describe("abductees", abd)
    for g in ["alone", "others", "medicine"]:
        describe(f"near-death: {g}", N[g])

    print("\n== Registered predictions")
    a1 = compare40(abd, N["medicine"], "A1 aged 40+, against medicine")
    a2 = compare40(abd, N["alone"], "A2 aged 40+, against alone")
    a3 = shape(abd, N["alone"], N["medicine"])
    p1, p3 = holm([a1["p_less"], a3["p"]])
    v1 = ("HIT" if a1["d"] < 0 and p1 < 0.05 else
          "MISS" if (-MARGIN < a1["lo90"] and a1["hi90"] < MARGIN) or a1["p_greater"] < 0.05 else "not shown")
    v2 = ("HIT" if a2["hi90"] < MARGIN else
          "MISS" if a2["p_greater"] < 0.05 and a2["hi90"] >= MARGIN else "not shown")
    v3 = "HIT" if a3["obs"] > 0 and p3 < 0.05 else "MISS" if a3["hi"] < 0 else "not shown"
    print(f"\n  A1: Holm-adjusted p = {p1:.2g} -> {v1}")
    print(f"  A2: upper limit of the 90% CI {a2['hi90']:+.1%} (margin +{MARGIN:.0%}) -> {v2}")
    print(f"  A3: Holm-adjusted p = {p3:.2g} -> {v3}")

    print("\n== Sensitivity (descriptive)")
    allw = [w for r in G.values() for w in r["witnesses"]]
    eps = abd + [dict(e) for r in G.values() if principal(r) for e in r.get("other_episodes") or []]
    exact = [p for p in abd if p.get("age") is not None]
    for name, x in [("every abducted witness", allw), ("every episode of the principal", eps), ("exact ages only", exact)]:
        print(f" -- {name}")
        describe("abductees", x)
        compare40(x, N["medicine"], "A1")
        compare40(x, N["alone"], "A2")
        al, me, ab = bins12(N["alone"]), bins12(N["medicine"]), bins12(x)
        print(f"  D(medicine) = {tvd(ab, me):.3f}, D(alone) = {tvd(ab, al):.3f}")

    print("\n== Setting of the main episode by the principal's age band (exploratory)")
    for b in BANDS + ["unknown"]:
        c = Counter(r["setting"] for r in G.values() if principal(r) and t.band_of(principal(r)) == b)
        n = sum(c.values())
        print(f"  {b:<10} n={n:<4}" + "  ".join(f"{s} {c[s]} ({c[s] / n:.0%})" for s in
                                             ["vehicle", "outdoors", "in_bed", "indoors_other", "unclear"] if n))

    print("\n== Principal witnesses with an earlier episode, by age band (Bullard's investigators' remark)")
    for b in BANDS + ["unknown"]:
        rs = [r for r in G.values() if principal(r) and t.band_of(principal(r)) == b]
        k = sum(any(e.get("relation") == "earlier" for e in r.get("other_episodes") or []) for r in rs)
        print(f"  {b:<10} {k}/{len(rs)}" + (f" ({k / len(rs):.0%})" if rs else ""))


if __name__ == "__main__":
    main()
