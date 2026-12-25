# Set D: results

Protocol: `set_D_protocol.md` (committed before sampling). Codes: `context_codes_D.jsonl` (committed before comparison). All registered figures below are printed by `set_D_compare.py` (`set_D_compare_output.txt`). The exploratory section is printed by `set_D_age_posthoc.py` (`set_D_age_posthoc_output.txt`), run after the comparison.

## Registered verdicts

| Measure | Where | Result | Verdict |
|---|---|---|---|
| Clinical status, three groups (dead / not dead / unknown) | 98 sampled accounts with an extracted exact age (the planned test's population) | 83/98 agree, κ = 0.75 [0.63, 0.85] | **Usable as extracted** (threshold 0.70) |
| Same | D1, 100 random accounts | 77/100, κ = 0.64 [0.51, 0.76] | Convention-dependent archive-wide |
| Clinical status, four categories | D1 | 63/100, κ = 0.49 [0.36, 0.62] | Convention-dependent: `verified` and `implied` are not separable |
| Exact age, where both coders give one | 78 accounts | 78 identical | **Usable as extracted** (threshold 90% within one year) |
| Exact ages the extractor missed | D1 | 2 of the 20 the coder found (10%) | Below the 20% that would have required a bias check |
| Any age reference | D1 | 89/100, κ = 0.74 [0.58, 0.87] | Usable |
| Cause, nine categories | D1 | 82/100, κ = 0.78 [0.68, 0.86] | Usable |
| Same | 98 age-bearing accounts | 90/98, κ = 0.90 [0.83, 0.96] | Usable |

**Pattern of the clinical disagreements.** Among the 98 age-bearing accounts the extractor never put a person the coder called dead into the not-dead group, or the reverse (0 and 0 in the confusion table). All 15 disagreements involve `unknown`: 13 accounts the extractor left `unknown` were placed by the coder (9 dead, 4 not dead), and 2 the extractor called dead the coder left `unknown`. The extractor is conservative; when it commits to dead or not dead, the coder agrees (39 of 41, and 12 of 12).

## Exploratory: extracted ages the coder did not confirm

Of the 98 extracted exact ages, 20 had no exact age from the coder. Reading them against the text (`set_D_age_posthoc_output.txt`):

| Kind | n | Accounts |
|---|---|---|
| A range or approximation resolved to a single number, inside the stated range | 9 | Edwin A (3–5 → 4), David C (10–11 → 11), Susan F (2–3 → 2), Ronald S (5–6 → 6), Billie S (2 or 3 → 2), dentist account (10–12 → 11), Marguerite S (not over 4 → 2), Toni M (13–14 → 13), Laura W (before birth → 0) |
| The coder missed an age the text states | 4 | iands 2002-02-26 #013 ("at the age of twenty"), iands 2003-02-09 #015 ("at the age of 5"), Duane S (41), Rick R (40; the second of two experiences) |
| The age belongs to another event or to the time of writing | 4 | Karen H (2 = when her great-grandmother died), Carolyn B (18 = an earlier trauma), Meg A (22 = age when writing; the experience was two years earlier), Rhea D (7 = when she could first explain it) |
| The account has several experiences and the extractor took another one | 2 | Covid account (5 = a first NDE; the account is about the adult one), Ramie N (13; the second experience is at eighteen) |
| Unclear | 1 | iands "anti-theist youth" (15) |

So roughly 4 to 6 of the 98 extracted ages (4–6%) would put the account in the wrong age band. The registered measure (agreement where both give an age) cannot see this kind of error.

## What this means for the planned test

The fields pass their thresholds where the test would use them, with two qualifications.

1. **About one extracted age in twenty is the age of something else.** A test on age bands should report a sensitivity check (for example, leaving out accounts that describe more than one experience).
2. **Clinical status does not measure what the survivor question needs.** The question separates people who came round on their own from people who had to be brought back. "Clinically dead" mixes both. The coders' evidence shows it: one person "stopped breathing ... then I was breathing again" alone in the snow (coded implied); another was "being resuscitated" beside a pool by bystanders; another had a heart "restarted with a defibrillator" (verified). "Not dead" includes crises survived unaided and experiences with no crisis at all (sleep, meditation). The grouping for the test has to be defined by how the person came back, which no extracted field records.
