"""Set D, exploratory (after the comparison): extracted exact ages the blind coder did not confirm.
Prints extractor age, the coder's age evidence, and where the number occurs in the text. Usage: python -I set_D_age_posthoc.py"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NDE = HERE.parent
keys = json.load(open(HERE / "set_D_keys.json"))
codes = {json.loads(l)["key"]: json.loads(l) for l in open(HERE / "context_codes_D.jsonl", encoding="utf-8")}


def find(d, name):
    if isinstance(d, dict):
        for a, b in d.items():
            if a == name:
                return b
            r = find(b, name)
            if r is not None:
                return r


n = 0
for k in keys["D1"] + keys["D2"]:
    rec = json.loads((NDE / "structured" / k).read_text(encoding="utf-8"))
    age = find(rec["extraction"], "age_at_nde")
    if age is None:
        continue
    n += 1
    if codes[k]["age"] is not None:
        continue
    rel = rec["source_file"].replace("\\", "/").split("/data/")[-1]
    raw = json.loads((NDE.parent.parent / "data" / rel).read_text(encoding="utf-8"))
    txt = (raw.get("title") or "") + " || " + (raw.get("content") or "")
    hits = [m.start() for m in re.finditer(r"(?<!\d)%d(?!\d)" % age, txt)]
    ctx = txt[max(0, hits[0] - 90):hits[0] + 60].replace("\n", " ") if hits else "(digits not in text)"
    print(f"{'D1' if k in keys['D1'] else 'D2'} | {k} | extractor {age} | coder age_reported={codes[k]['age_reported']}"
          f" | coder evidence: {codes[k].get('age_evidence', '')[:90]}\n    text: {ctx}")
print(f"extracted exact ages in sample: {n}")
