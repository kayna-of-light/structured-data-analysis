"""Set E, exploratory (after the comparison): route of the main experience (both coders agreeing) against the
GPT-5.2 clinical_status and the set D coder's clinical status. Usage: python -I set_E_route_vs_clinical.py"""
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from set_E_prepare import find  # noqa: E402

NDE = HERE.parent
X, Y = {}, {}
for line in open(HERE / "set_E_codes.jsonl", encoding="utf-8"):
    r = json.loads(line)
    (X if r["coder"] == "X" else Y)[r["key"]] = r
D = {json.loads(l)["key"]: json.loads(l) for l in open(HERE / "context_codes_D.jsonl", encoding="utf-8")}
main = lambda r: [e for e in r["experiences"] if e["main"]][0]
rows_e, rows_d = Counter(), Counter()
for k in X:
    rx, ry = main(X[k])["route"], main(Y[k])["route"]
    if rx != ry:
        continue
    rec = json.loads((NDE / "structured" / k).read_text(encoding="utf-8"))
    rows_e[(rx, find(rec["extraction"], "clinical_status"))] += 1
    rows_d[(rx, D[k]["clinical"])] += 1
routes = ["medical_resuscitation", "medical_care", "revived_by_others", "came_round_alone", "no_crisis", "unclear"]
for name, rows in (("GPT-5.2 clinical_status", rows_e), ("set D coder clinical status", rows_d)):
    print(f"\nRoute (both coders) x {name}")
    print(f"{'':24}{'verified':>10}{'implied':>10}{'no':>10}{'unknown':>10}")
    for r in routes:
        print(f"{r:24}" + "".join(f"{rows[(r, c)]:>10}" for c in ("verified", "implied", "no", "unknown")))
