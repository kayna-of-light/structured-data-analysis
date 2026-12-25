"""Registered test 11 (docs/preregistration_survivor_route_age.md): route of return against age band.

Written before any account of set F was coded. Run from notebooks/15_survivor_route_age.ipynb, or:
python -I survivor_route_age.py
Reads validation/set_F_keys.json and validation/set_F_codes.jsonl.
"""
import json
import math
import sys
from collections import Counter
from pathlib import Path

from scipy.stats import fisher_exact, norm

HERE = Path(__file__).resolve().parent
NDE = HERE.parent
VAL = NDE / "validation"
sys.path.insert(0, str(VAL))

COLLAPSE = {"medical_resuscitation": "medicine", "medical_care": "medicine", "revived_by_others": "others",
            "came_round_alone": "alone", "no_crisis": "no_crisis", "unclear": "unclear"}
BANDS = ["under_12", "12_to_39", "40_plus"]
MARGIN = 0.05


def band_of(e):
    """Exact age decides the band; otherwise the coder's band."""
    if e.get("age") is not None:
        a = int(e["age"])
        return "under_12" if a < 12 else ("12_to_39" if a < 40 else "40_plus")
    return e.get("age_band", "unknown")


def bin5(e):
    """Bullard's survey bins, where an exact age or a range inside one bin allows it."""
    cuts = [(0, 11, "0-11"), (12, 18, "12-18"), (19, 25, "19-25"), (26, 39, "26-39"), (40, 200, "40+")]
    if e.get("age") is not None:
        lo = hi = int(e["age"])
    elif e.get("age_basis") == "range" and e.get("age_range"):
        lo, hi = e["age_range"]
    else:
        return None
    for a, b, name in cuts:
        if a <= lo and hi <= b:
            return name
    return None


def wilson(k, n, alpha):
    if n == 0:
        return (float("nan"),) * 2
    z = norm.ppf(1 - alpha / 2)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def newcombe(k1, n1, k2, n2, alpha):
    p1, p2 = k1 / n1, k2 / n2
    l1, u1 = wilson(k1, n1, alpha)
    l2, u2 = wilson(k2, n2, alpha)
    d = p1 - p2
    return d, d - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2), d + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)


def load():
    keys = json.load(open(VAL / "set_F_keys.json"))
    codes = {}
    for line in open(VAL / "set_F_codes.jsonl", encoding="utf-8"):
        r = json.loads(line)
        codes[r["key"]] = r
    return keys, codes


def main_exp(r):
    m = [e for e in r["experiences"] if e.get("main")]
    assert len(m) == 1, r["key"]
    return m[0]


def units(keys, codes, which, only_single=False, exact_only=False):
    out = []
    for k in which:
        r = codes[k]
        if only_single and len(r["experiences"]) > 1:
            continue
        e = main_exp(r)
        if exact_only and e.get("age") is None:
            continue
        out.append((k, COLLAPSE[e["route"]], band_of(e), e))
    return out


def compare(u, band, direction, label):
    """direction 'less': alone's share predicted lower than medicine's; 'greater': higher."""
    a = [b for _, g, b, _ in u if g == "alone" and b in BANDS]
    m = [b for _, g, b, _ in u if g == "medicine" and b in BANDS]
    ka, na, km, nm = sum(x == band for x in a), len(a), sum(x == band for x in m), len(m)
    d, lo95, hi95 = newcombe(ka, na, km, nm, 0.05)
    _, lo90, hi90 = newcombe(ka, na, km, nm, 0.10)
    p_pred = fisher_exact([[ka, na - ka], [km, nm - km]], alternative=direction)[1]
    p_opp = fisher_exact([[ka, na - ka], [km, nm - km]], alternative="greater" if direction == "less" else "less")[1]
    print(f"{label}: alone {ka}/{na} ({ka / na:.1%}) vs medicine {km}/{nm} ({km / nm:.1%}); "
          f"difference {d:+.1%} [95% CI {lo95:+.1%}, {hi95:+.1%}]; one-sided p (predicted) = {p_pred:.2g}")
    return {"label": label, "diff": d, "lo90": lo90, "hi90": hi90, "p_pred": p_pred, "p_opp": p_opp,
            "direction_ok": (d < 0) if direction == "less" else (d > 0)}


def verdicts(results):
    ps = sorted(range(len(results)), key=lambda i: results[i]["p_pred"])
    m = len(results)
    adj, running = [0.0] * m, 0.0
    for rank, i in enumerate(ps):
        running = max(running, min(1.0, (m - rank) * results[i]["p_pred"]))
        adj[i] = running
    for r, pa in zip(results, adj):
        equiv = -MARGIN < r["lo90"] and r["hi90"] < MARGIN
        if r["direction_ok"] and pa < 0.05:
            v = "HIT"
        elif equiv or r["p_opp"] < 0.05:
            v = "MISS"
        else:
            v = "not shown"
        print(f"  {r['label']}: Holm-adjusted p = {pa:.2g}; 90% CI [{r['lo90']:+.1%}, {r['hi90']:+.1%}]"
              f" (equivalence margin ±{MARGIN:.0%}) -> {v}")


def table(u, title, col=lambda e: None):
    groups = ["alone", "others", "medicine", "no_crisis", "unclear"]
    print(f"\n{title}")
    print(f"{'route':<12}" + "".join(f"{b:>10}" for b in BANDS + ["unknown"]) + f"{'n':>7}")
    for g in groups:
        c = Counter(b for _, gg, b, _ in u if gg == g)
        n = sum(c.values())
        print(f"{g:<12}" + "".join(f"{c[b]:>10}" for b in BANDS + ["unknown"]) + f"{n:>7}")


def main():
    keys, codes = load()
    allk = [k for b in keys["batches"] for k in b]
    assert set(allk) == set(codes), "every account in the batches must be coded once"
    frame, screen, residual = keys["frame"], keys["screen"], keys["residual_check"]
    primary = frame + screen
    print(f"Coded: {len(codes)} (frame {len(frame)}, screen {len(screen)}, residual check {len(residual)})")

    u = units(keys, codes, primary)
    table(u, "Main experience: route x age band (primary population)")

    print("\n== Registered predictions (primary: main experience, alone vs medicine, band known)")
    res = [compare(u, "40_plus", "less", "P1 aged 40 or more"),
           compare(u, "under_12", "greater", "P2 under 12")]
    verdicts(res)

    print("\n== Bullard's bins (descriptive; exact age or a range inside one bin)")
    for g in ["alone", "others", "medicine"]:
        c = Counter(bin5(e) for _, gg, _, e in u if gg == g)
        n = sum(v for k, v in c.items() if k)
        print(f"  {g:<9} n={n:<5}" + "  ".join(f"{b}: {c[b]} ({c[b] / n:.0%})" for b in
                                              ["0-11", "12-18", "19-25", "26-39", "40+"] if n))

    print("\n== Sensitivity (same comparisons)")
    for name, uu in [("frame only", units(keys, codes, frame)),
                     ("single-experience accounts", units(keys, codes, primary, only_single=True)),
                     ("exact ages only", units(keys, codes, primary, exact_only=True))]:
        print(f" -- {name}")
        compare(uu, "40_plus", "less", "   P1")
        compare(uu, "under_12", "greater", "   P2")
    allexp = [(k, COLLAPSE[e["route"]], band_of(e), e) for k in primary for e in codes[k]["experiences"]]
    print(" -- every experience as a unit (not independent; descriptive)")
    compare(allexp, "40_plus", "less", "   P1")
    compare(allexp, "under_12", "greater", "   P2")

    print("\n== Within one cause: accidents (descriptive)")
    acc = [x for x in u if x[3].get("cause") == "accident"]
    compare(acc, "40_plus", "less", "   P1 accidents")
    compare(acc, "under_12", "greater", "   P2 accidents")
    print("\n== Cause by band among those who came round alone and those brought back by medicine")
    for g in ["alone", "medicine"]:
        for b in BANDS:
            c = Counter(e.get("cause") for _, gg, bb, e in u if gg == g and bb == b)
            print(f"  {g:<9}{b:<10}" + ", ".join(f"{k} {v}" for k, v in c.most_common(5)))

    print("\n== Drift check: the 98 accounts of set E")
    from set_D_compare import kappa
    X, Y = {}, {}
    for line in open(VAL / "set_E_codes.jsonl", encoding="utf-8"):
        r = json.loads(line)
        (X if r["coder"] == "X" else Y)[r["key"]] = r
    a, b = [], []
    for k in X:
        rx, ry = COLLAPSE[main_exp(X[k])["route"]], COLLAPSE[main_exp(Y[k])["route"]]
        if rx == ry and k in codes:
            a.append(rx)
            b.append(COLLAPSE[main_exp(codes[k])["route"]])
    kd = kappa(a, b)
    print(f"  set F route vs set E agreed route: {sum(x == y for x, y in zip(a, b))}/{len(a)}, kappa = {kd:.2f}"
          f" -> {'consistent' if kd >= 0.80 else 'DRIFT: inspect before relying on set F'}")
    for model in sorted({codes[k].get("coder_model", "?") for k in X if k in codes}):
        aa, bb = [], []
        for k in X:
            rx, ry = COLLAPSE[main_exp(X[k])["route"]], COLLAPSE[main_exp(Y[k])["route"]]
            if rx == ry and k in codes and codes[k].get("coder_model", "?") == model:
                aa.append(rx)
                bb.append(COLLAPSE[main_exp(codes[k])["route"]])
        if aa:
            print(f"    coded by {model}: {sum(x == y for x, y in zip(aa, bb))}/{len(aa)}, kappa = {kappa(aa, bb):.2f}")

    print("\n== Residual check: random accounts with no extracted age and no screen hit")
    ur = units(keys, codes, residual)
    c = Counter(b for _, _, b, _ in ur)
    print(f"  {len(ur)} accounts; age band known in {sum(c[b] for b in BANDS)}: {dict(c)}")
    print(f"  routes: {dict(Counter(g for _, g, _, _ in ur))}")


if __name__ == "__main__":
    main()
