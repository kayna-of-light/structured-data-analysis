"""Set F (docs/preregistration_survivor_route_age.md): draw the accounts and write blind coder batches.

Usage: python -I set_F_prepare.py <outdir>
Frame: accounts whose extraction records an age reference. Screen: the other accounts whose narrative matches
set_F_screen.SCREEN. Residual check: 70 random accounts from the rest. Batches of 35 contain dataset, title,
reported date and narrative only.
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
NDE = HERE.parent
DATA = NDE.parent.parent / "data"
sys.path.insert(0, str(HERE))
from set_E_prepare import find  # noqa: E402
from set_F_screen import SCREEN  # noqa: E402


def records():
    """Structured records in file order, exact duplicates (repeated content_checksum) removed, as the loader does."""
    seen, out = set(), []
    for path in sorted((NDE / "structured").glob("*.json")):
        rec = json.loads(path.read_text(encoding="utf-8"))
        c = rec.get("content_checksum")
        if c in seen:
            continue
        seen.add(c)
        rel = rec["source_file"].replace("\\", "/").split("/data/")[-1]
        raw = json.loads((DATA / rel).read_text(encoding="utf-8"))
        out.append((path.name, rec, raw))
    return out


def draw(recs):
    frame = [f for f, rec, raw in recs if find(rec["extraction"], "age_at_nde_reported")]
    fs = set(frame)
    screen = [f for f, rec, raw in recs if f not in fs and SCREEN.search(raw.get("content") or "")]
    rest = [f for f, rec, raw in recs if f not in fs and f not in set(screen)]
    residual = list(np.random.default_rng(20261230).choice(rest, 70, replace=False))
    allk = frame + screen + residual
    order = np.random.default_rng(20261231).permutation(len(allk))
    return frame, screen, residual, [allk[i] for i in order]


def main(outdir):
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    recs = records()
    by = {f: (rec, raw) for f, rec, raw in recs}
    frame, screen, residual, order = draw(recs)
    batches = [order[i:i + 35] for i in range(0, len(order), 35)]
    for b, part in enumerate(batches):
        texts = []
        for k in part:
            rec, raw = by[k]
            texts.append(f"=== ACCOUNT {k}\nDataset: {rec.get('dataset')}\nTitle: {raw.get('title')}\n"
                         f"Reported date: {raw.get('date')}\n\n{raw.get('content')}\n")
        (out / f"batch_F{b + 1:02d}.txt").write_text("\n".join(texts), encoding="utf-8")
    json.dump({"frame": frame, "screen": screen, "residual_check": residual, "batches": batches},
              open(out / "keys_F.json", "w"), indent=1)
    print(f"records {len(recs)}; frame {len(frame)}, screen {len(screen)}, residual {len(residual)};"
          f" batches {len(batches)} (last {len(batches[-1])})")


if __name__ == "__main__":
    main(sys.argv[1])
