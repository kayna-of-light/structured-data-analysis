"""Set D (set_D_protocol.md): draw the sample and write blind coder batches.

Usage: python -I set_D_prepare.py <outdir>
Writes batch_1.txt .. batch_5.txt (dataset, title, reported date, narrative; no extracted value)
and keys.json (the drawn files, in batch order) to <outdir>.
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
sys.path.insert(0, str(HERE.parent))
import nde_dataset as nd  # noqa: E402

RAW_ROOTS = [nd.DATA_ROOT]


def draw(df):
    d1 = list(np.random.default_rng(20261225).choice(df["file"], 100, replace=False))
    pool = df.loc[df["age_at_nde"].notna() & ~df["file"].isin(d1), "file"]
    d2 = list(np.random.default_rng(20261226).choice(pool, 75, replace=False))
    allk = d1 + d2
    order = np.random.default_rng(20261227).permutation(len(allk))
    return d1, d2, [allk[i] for i in order]


def raw_for(file):
    rec = json.loads((nd.STRUCTURED_DIR / file).read_text(encoding="utf-8"))
    rel = rec["source_file"].replace("\\", "/").split("/data/")[-1]
    for root in RAW_ROOTS:
        p = Path(root) / rel
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8")), rec.get("dataset")
    raise FileNotFoundError(rel)


def main(outdir):
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    df = nd.load_frame(word_counts=False)
    d1, d2, keys = draw(df)
    for b in range(5):
        parts = []
        for j, k in enumerate(keys[b * 35:(b + 1) * 35]):
            raw, ds = raw_for(k)
            parts.append(f"=== ACCOUNT {k}\nDataset: {ds}\nTitle: {raw.get('title')}\n"
                         f"Reported date: {raw.get('date')}\n\n{raw.get('content')}\n")
        (out / f"batch_{b + 1}.txt").write_text("\n".join(parts), encoding="utf-8")
    json.dump({"D1": d1, "D2": d2, "order": keys}, open(out / "keys.json", "w"), indent=1)
    print("D1", len(d1), "D2", len(d2), "batches", [len(keys[b * 35:(b + 1) * 35]) for b in range(5)])


if __name__ == "__main__":
    main(sys.argv[1])
