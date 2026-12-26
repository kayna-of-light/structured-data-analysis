"""Set G (registered test 12, docs/preregistration_abduction_age.md): Bullard's 1987 catalogue for the coders.

Usage: python set_G_prepare.py <bullard_scripts_dir> <out_dir>
  <bullard_scripts_dir>: literary-compilation/research/encounters-with-nonhuman-beings/scripts (bullard_cases.py,
  which reads the scanned volume 2 from ../assets/; the scan is not committed anywhere).
Writes batch_G01..G09.txt and batch_G_second.txt to <out_dir> (case text stays out of the repository) and the case ids
to set_G_keys.json here. Needs PyMuPDF.
"""
import json
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, sys.argv[1])
import bullard_cases as b  # noqa: E402

OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
N_BATCHES, N_SECOND = 9, 60
# Bullard's marginal motif codes (as in order_timing_prepare.py of the research project)
MARG = re.compile(r"(?<![\w\-])(?:[EABUXMWSTC85]|[EABUXMWTC][lIt])\s?[\dlIO]{2,3}(?:\s?\.\s?\d)?"
                  r"(?:\s?[\(<][\d\?]+[\)>])?(?![\w])\s?[,\.]?")

seg = b.segments(b.text())
SOURCES = re.compile(r"\n\s*1\s?[\)>]\s")                  # the numbered source list follows the summary
RATING = re.compile(r"R\s*a\s*t\s*i\s*n\s*g\s*:")


def case(k):
    s = seg[k]
    r = RATING.search(s)                                    # a marginal "1 )" in the header is not the source list
    m = SOURCES.search(s, r.end() + 12 if r else len(" ".join(s.split()[:60])))
    s = s[:m.start()] if m else s
    s = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", MARG.sub(" ", s))
    return f"### CASE {k}\n{re.sub(r'\s+', ' ', s).strip()}\n"


ids = list(seg)
assert len(ids) == 314, len(ids)
order = ids[:]
random.Random(20270102).shuffle(order)
total = sum(len(case(k)) for k in order)
batches, acc = [[] for _ in range(N_BATCHES)], 0
for k in order:
    batches[min(N_BATCHES - 1, int(acc // (total / N_BATCHES)))].append(k)
    acc += len(case(k))
second = sorted(random.Random(20270103).sample(ids, N_SECOND), key=order.index)

for i, bt in enumerate(batches, 1):
    (OUT / f"batch_G{i:02d}.txt").write_text("\n".join(map(case, bt)), encoding="utf-8")
(OUT / "batch_G_second.txt").write_text("\n".join(map(case, second)), encoding="utf-8")
json.dump({"batches": batches, "second": second}, open(HERE / "set_G_keys.json", "w"), indent=1)
print("cases", len(ids), "batches", [len(x) for x in batches], "words",
      [sum(len(case(k).split()) for k in x) for x in batches], "second", len(second))
