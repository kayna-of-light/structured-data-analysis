# Set E: results

Protocol: `set_E_protocol.md` and `set_E_coder_prompt.md` (committed before coding). Codes: `set_E_codes.jsonl` (two coders per account, committed before comparison). Registered figures are printed by `set_E_compare.py` (`set_E_compare_output.txt`). The exploratory table is printed by `set_E_route_vs_clinical.py` (`set_E_route_vs_clinical_output.txt`), run after the comparison. (The confusion tables in `set_E_compare_output.txt` carry a leftover caption, "rows = extraction, columns = second coder", from the shared table function; in set E rows are coder X and columns coder Y.)

## Registered verdicts

| Measure | Result | Verdict |
|---|---|---|
| 1. Route of the main experience, collapsed (medicine / others / alone / no crisis / unclear) | 97/98, κ = 0.98 [0.95, 1.00] | **Codeable as defined** (threshold 0.70) |
| 2. Route, six categories | 97/98, κ = 0.99 [0.96, 1.00] | `medical_resuscitation` and `medical_care` are separable |
| 3. Single or several experiences | 97/98, κ = 0.97 [0.91, 1.00] | Agreed |
| 4. Age of the main experience, both exact | 78 of 78 within one year | **Reliable** |
| 5. Extracted age against both coders' main experience | matches both 88, one 0, neither 10 | 10 of 98 extracted ages are not the age of the main experience |

The one route disagreement (Melody M, an experience while giving birth) is `came_round_alone` against `no_crisis`.

Routes of the main experience where both coders agree (97 accounts): medical resuscitation 17, medical care 31, revived by others 19, came round alone 23, no crisis 4, unclear 3.

**The ten extracted ages that are not the main experience's age.** In five, both coders give the number as the age at another experience in the same account (iands 2002-02-26 #013, iands 2003-02-09 #015, Susan F, Guan W, the Covid account). In two, one coder lists it as something else: the age when writing (Meg A; both coders put the experience at 20) and the age at a later, separate event (Rick R). In three, neither coder lists the number; set D's reading found it to be an earlier trauma (Carolyn B), a great-grandmother's death (Karen H) and the age when the person could first describe the experience (Rhea D). So the extracted age belongs to something other than the main experience in about one account in ten. In eight of the ten, the coders find no exact age for the main experience at all.

## Caveat on the agreement

Coders X and Y are instances of the same model with the same codebook. κ = 0.98 shows that the definitions are applied consistently; it does not show that independent readers of another kind would agree as closely. Set D compared this coder with GPT-5.2, a different model; set E has no such comparison for route, because no extracted field records it. The exploratory table below is the nearest cross-model check: where both should agree, they do (no account the coders place under medical resuscitation is "not dead" in the extraction; no account without a crisis is "dead" in it).

## Exploratory: how clinical status spreads over the routes

Route (both coders agreeing) against the GPT-5.2 `clinical_status`:

| Route | verified | implied | no | unknown |
|---|---|---|---|---|
| Medical resuscitation | 7 | 10 | 0 | 0 |
| Medical care | 2 | 4 | 5 | 20 |
| Revived by others | 4 | 7 | 2 | 6 |
| Came round alone | 0 | 7 | 2 | 14 |
| No crisis | 0 | 0 | 3 | 1 |
| Unclear | 0 | 0 | 0 | 3 |

The grouping by clinical status would have compared the wrong people. Of the 23 who came round alone, 7 are "clinically dead" in the extraction and 14 "unknown" (left out); only 2 are "not dead". The extraction's "not dead" group is made up mostly of people under medical care (5 of 12), with 3 who had no crisis and only 2 who came round alone.

## What this means

How the person came back can be coded from the text with these definitions, and the coders can attach the right age to each experience. A survivor test should be run on these codes, per experience, not on the extracted `clinical_status` and `age_at_nde`.
