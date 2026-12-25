"""Set F: combine the coder files into set_F_codes.jsonl, checking every line before anything is analysed.

Usage: python -I set_F_combine.py <coder_dir>
Coder files are codes_<name>.jsonl for each entry of set_F_progress/coder_files.json. Files batch_F01a to
batch_F07 were coded by Claude Opus, all others by Claude Sonnet (registration amendment of 2026-12-25).
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OPUS = {"batch_F01a", "batch_F01b", "batch_F02", "batch_F03a", "batch_F03b", "batch_F04", "batch_F05a",
        "batch_F05b", "batch_F06", "batch_F07"}
ROUTES = {"medical_resuscitation", "medical_care", "revived_by_others", "came_round_alone", "no_crisis", "unclear"}
BANDS = {"under_12", "12_to_39", "40_plus", "unknown"}
CAUSES = {"cardiac_arrest", "accident", "surgery", "illness", "childbirth", "suicide_attempt", "combat_or_violence",
          "other", "not_specified"}


def main(coder_dir):
    d = Path(coder_dir)
    plan = json.load(open(HERE / "set_F_progress" / "coder_files.json"))
    keys = json.load(open(HERE / "set_F_keys.json"))
    expected = [k for b in keys["batches"] for k in b]
    out, problems, seen = [], [], set()
    for name, n, _ in plan:
        lines = [json.loads(l) for l in (d / f"codes_{name}.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        if len(lines) != n:
            problems.append((name, "count", len(lines), n))
        for r in lines:
            exps = r.get("experiences") or []
            if sum(1 for e in exps if e.get("main")) != 1:
                problems.append((name, r.get("key"), "main"))
            for e in exps:
                if e.get("route") not in ROUTES or e.get("age_band") not in BANDS or e.get("cause") not in CAUSES:
                    problems.append((name, r.get("key"), "category", e.get("route"), e.get("age_band"), e.get("cause")))
                if e.get("age") is not None and not isinstance(e["age"], int):
                    problems.append((name, r.get("key"), "age type"))
            if r.get("key") in seen:
                problems.append((name, r.get("key"), "duplicate"))
            seen.add(r.get("key"))
            r["coder_model"] = "opus" if name in OPUS else "sonnet"
            r["coder_file"] = name
            out.append(r)
    missing = set(expected) - seen
    extra = seen - set(expected)
    print(f"lines {len(out)}; expected {len(expected)}; missing {len(missing)}; extra {len(extra)}; problems {len(problems)}")
    for p in problems[:40]:
        print("  ", p)
    if missing or extra:
        print("  missing:", sorted(missing)[:10], " extra:", sorted(extra)[:10])
    with open(HERE / "set_F_codes.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main(sys.argv[1])
