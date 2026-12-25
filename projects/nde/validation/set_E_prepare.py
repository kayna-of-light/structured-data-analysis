"""Set E (set_E_protocol.md): the 98 age-bearing accounts of set D, shuffled into three batches.

Usage: python -I set_E_prepare.py <outdir>
Writes batch_E1.txt .. batch_E3.txt (dataset, title, reported date, narrative; no extracted value) and
keys_E.json to <outdir>. Reads structured files directly (no full load), only to find which accounts have
an extracted age; nothing extracted is written to the batches.
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
NDE = HERE.parent
DATA = NDE.parent.parent / "data"


def find(d, name):
    if isinstance(d, dict):
        for a, b in d.items():
            if a == name:
                return b
            r = find(b, name)
            if r is not None:
                return r


def sample():
    keys = json.load(open(HERE / "set_D_keys.json"))
    out = []
    for k in keys["D1"] + keys["D2"]:
        rec = json.loads((NDE / "structured" / k).read_text(encoding="utf-8"))
        if find(rec["extraction"], "age_at_nde") is not None:
            out.append(k)
    order = np.random.default_rng(20261229).permutation(len(out))
    return [out[i] for i in order]


def main(outdir):
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    keys = sample()
    sizes = [33, 33, len(keys) - 66]
    batches, start = [], 0
    for b, n in enumerate(sizes):
        part = keys[start:start + n]
        start += n
        batches.append(part)
        texts = []
        for k in part:
            rec = json.loads((NDE / "structured" / k).read_text(encoding="utf-8"))
            rel = rec["source_file"].replace("\\", "/").split("/data/")[-1]
            raw = json.loads((DATA / rel).read_text(encoding="utf-8"))
            texts.append(f"=== ACCOUNT {k}\nDataset: {rec.get('dataset')}\nTitle: {raw.get('title')}\n"
                         f"Reported date: {raw.get('date')}\n\n{raw.get('content')}\n")
        (out / f"batch_E{b + 1}.txt").write_text("\n".join(texts), encoding="utf-8")
    json.dump({"batches": batches}, open(out / "keys_E.json", "w"), indent=1)
    print(len(keys), "accounts; batches", [len(p) for p in batches])


if __name__ == "__main__":
    main(sys.argv[1])
