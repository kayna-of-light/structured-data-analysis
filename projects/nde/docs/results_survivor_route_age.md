# Registered test 11: results

Registration: `preregistration_survivor_route_age.md` (with its amendment). Codes: `validation/set_F_codes.jsonl`, 2,692 accounts, committed before the analysis. Every figure below is printed by `notebooks/15_survivor_route_age.ipynb`.

## Verdicts

Main experience of each account in the frame and screen (2,622 accounts); route groups compared where the age band is known.

| Prediction | Came round alone | Brought back by medicine | Difference [95% CI] | Holm p | Verdict |
|---|---|---|---|---|---|
| P1: fewer aged 40 or more among those who came round alone | 45/572 (7.9%) | 158/850 (18.6%) | −10.7 pts [−14.1, −7.2] | 8 × 10⁻⁹ | **Hit** |
| P2: more under 12 among those who came round alone | 173/572 (30.2%) | 248/850 (29.2%) | +1.1 pts [−3.7, +6.0] | 0.35 | **Not shown** (90% CI −3.0 to +5.2, just outside the ±5-point equivalence margin) |

P1 holds in every sensitivity analysis: frame only (6.8% vs 15.4%), accounts with a single experience (7.3% vs 17.7%), exact ages only (5.5% vs 13.7%), and every experience as a unit (7.8% vs 18.5%). It also holds within a single cause: among accidents, 7 of 262 who came round alone were 40 or older (2.7%), against 20 of 193 brought back by medicine (10.4%).

P2's share of children is practically the same in both groups in every analysis (differences between −2.7 and +1.1 points).

## Reported alongside

Route by band (main experience, primary population):

| Route | Under 12 | 12–39 | 40+ | Band unknown | n |
|---|---|---|---|---|---|
| Came round alone | 173 | 354 | 45 | 193 | 765 |
| Revived by others | 196 | 93 | 6 | 58 | 353 |
| Medicine | 248 | 444 | 158 | 394 | 1,244 |
| No crisis | 16 | 63 | 20 | 53 | 152 |
| Unclear | 37 | 33 | 6 | 32 | 108 |

Bullard's five bins (where an exact age or a range inside one bin allows): came round alone 0–11 32%, 12–18 36%, 19–25 15%, 26–39 9%, 40+ 7% (n = 447); revived by others 70%, 18%, 8%, 3%, 1% (n = 240); medicine 33%, 22%, 17%, 13%, 15% (n = 646).

Main causes by band: those who came round alone are mostly accidents under 40 (103 under 12, 152 at 12–39) and mostly illness at 40 or more (25 of 45). Those brought back by medicine are spread across illness, accident and surgery under 40, and illness and cardiac arrest (45) at 40 or more.

Drift check: set F's route for the 97 agreed accounts of set E, 93/97, κ = 0.94 (Opus-coded 8/8; Sonnet-coded 85/89, κ = 0.93). Residual check: 9 of 70 random accounts outside the frame and screen give an age band, so roughly one in eight of the remaining 4,129 accounts could have entered the test and did not.

## Exploratory (added after the registered output was seen)

Read across bands, how people came back:

| Band | Came round alone | Revived by others | Medicine | No crisis | Unclear | n |
|---|---|---|---|---|---|---|
| Under 12 | 26% | 29% | 37% | 2% | 6% | 670 |
| 12–39 | 36% | 9% | 45% | 6% | 3% | 987 |
| 40+ | 19% | 3% | 67% | 9% | 3% | 235 |

## What this does and does not show

- **Statistically supported:** in this archive, people who came round from a crisis on their own were rarely 40 or older, much less often than people brought back by medicine, and this holds within accidents, where the cause is the same at every age.
- **Not shown:** that children come round on their own more often. Children who survive a crisis are often brought back by people around them (70% of those revived by others are under 12).
- **Interpretation:** the route by which people survive is structured by age in the way the survivor hypothesis requires: by others in childhood, on their own most often between 12 and 39, by medicine after 40. Part of this is expected medically; the within-accident result shows it is not only a matter of which crises strike at which age.
- **Not tested here:** that abduction reports are the self-recovered branch of the same passage. The age profile of those who came round alone (many children and adolescents, few after 40) shares the scarcity after 40 with Bullard's investigators' description, but not its dip in adolescence and rise in the twenties. That description is an impression, not a count; the comparison needs ages from Bullard's catalogue.

## Limits

One coder per account (Opus for 225 accounts, Sonnet for the rest), with reliability established on set E and the calibration. Ages are self-reported, often decades later. The archive holds only survivors; people who did not come back are in no group. About one account in eight outside the coded population mentions an age and was not coded.
