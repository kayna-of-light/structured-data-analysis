"""Set G: combine the coder files into set_G_codes.jsonl and set_G_second_codes.jsonl, checking every line first.

Usage: python -I set_G_combine.py <coder_dir> [model]
Coder files are codes_batch_G01.jsonl .. codes_batch_G09.jsonl and codes_batch_G_second.jsonl. All coded by Claude
Sonnet (registration of test 12) unless another model is named.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BANDS = {"under_12", "12_to_39", "40_plus", "unknown"}
BASES = {"stated", "derived", "range", "vague", "none"}
SETTINGS = {"vehicle", "outdoors", "in_bed", "indoors_other", "unclear"}


def check(name, r, problems):
    w = r.get("witnesses")
    if not isinstance(w, list):
        problems.append((name, r.get("case"), "witnesses"))
        return
    if w and sum(1 for x in w if x.get("principal") is True) != 1:
        problems.append((name, r.get("case"), "principal"))
    for x in w:
        if x.get("age_band") not in BANDS or x.get("age_basis") not in BASES or x.get("sex") not in {"m", "f", "unknown"}:
            problems.append((name, r.get("case"), "category", x.get("age_band"), x.get("age_basis"), x.get("sex")))
        if x.get("age") is not None and not isinstance(x["age"], int):
            problems.append((name, r.get("case"), "age type"))
    if r.get("setting") not in SETTINGS:
        problems.append((name, r.get("case"), "setting", r.get("setting")))
    for e in r.get("other_episodes") or []:
        if e.get("age_band") not in BANDS or e.get("relation") not in {"earlier", "later"}:
            problems.append((name, r.get("case"), "episode", e.get("age_band"), e.get("relation")))


def combine(d, files, expected, out_name, model):
    out, problems, seen = [], [], []
    for name in files:
        lines = [json.loads(l) for l in (d / f"codes_{name}.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        for r in lines:
            check(name, r, problems)
            seen.append(r.get("case"))
            r["coder_model"], r["coder_file"] = model, name
            out.append(r)
    dup = len(seen) - len(set(seen))
    missing, extra = set(expected) - set(seen), set(seen) - set(expected)
    print(f"{out_name}: lines {len(out)}; expected {len(expected)}; missing {len(missing)}; extra {len(extra)}; "
          f"duplicates {dup}; problems {len(problems)}")
    for p in problems[:30]:
        print("  ", p)
    if missing or extra:
        print("  missing:", sorted(missing)[:10], " extra:", sorted(extra)[:10])
    with open(HERE / out_name, "w", encoding="utf-8", newline="\n") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def main(coder_dir, model="sonnet"):
    d = Path(coder_dir)
    keys = json.load(open(HERE / "set_G_keys.json"))
    combine(d, [f"batch_G{i:02d}" for i in range(1, len(keys["batches"]) + 1)],
            [k for b in keys["batches"] for k in b], "set_G_codes.jsonl", model)
    combine(d, ["batch_G_second"], keys["second"], "set_G_second_codes.jsonl", model)


if __name__ == "__main__":
    main(*sys.argv[1:])
