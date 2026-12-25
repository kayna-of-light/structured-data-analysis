# Registered test 11: how the person came back, against age

**Registered 2026-12-25, before any account of set F was coded.** Analysis code: `scripts/survivor_route_age.py`, committed with this file. Results will be printed by `notebooks/15_survivor_route_age.ipynb`, whose first cell repeats this registration.

## The hypothesis under test

The author's survivor hypothesis (literary-compilation, research project *encounters with non-human beings*): both the abduction record and the near-death record are records of survivors. Which record a person ends up in depends on what the body went through and whether it survived on its own. A young body has the reserve to come round from a crisis without help; an older body in the same crisis needs to be brought back by medicine, or does not come back. Bullard's investigators report abductions as frequent in childhood and in the twenties and scarce for new cases after 35–40 (Bullard's 1995 survey of thirteen investigators, pp. 60–61, in the copy of *UFO Abductions: The Measure of a Mystery*, vol. 2, used by the research project).

This is a hypothesis about the archives, not a prediction located in Swedenborg's text (repository rule §3). A result is scored against the hypothesis, not against the framework.

## What this test can and cannot show

Within the near-death archive the test asks whether the route of return is structured by age in the way the hypothesis requires: people who came round on their own should be younger than people brought back by medicine. **Part of this is expected on medical grounds alone** (cardiac arrest and surgery are commoner with age), so a hit establishes the premise in these data; it does not show that abductions are the self-recovered branch. A miss (no age difference) would remove the premise. The comparison with the abduction record itself needs ages from Bullard's catalogue and is a later step.

## Data

**Set F** (this document is its protocol; coder instructions `validation/set_F_coder_prompt.md`; sampling `validation/set_F_prepare.py`). One blind coder per account, with the definitions shown reliable in set E (route κ = 0.98, main-experience age 78/78; `validation/set_E_results.md`), plus an age band and the cause for each experience.

Accounts coded:
- **Frame:** the 1,748 accounts in which the extraction records an age reference (`age_at_nde_reported`).
- **Screen:** the 874 other accounts whose narrative matches the age screen in `validation/set_F_screen.py` (numeric ages, "as a child", "in my twenties", "middle-aged", school grades and similar), added because set D found the extraction misses about one age reference in ten.
- **Residual check:** 70 accounts drawn at random (`np.random.default_rng(20261230)`) from the remaining 4,129, to estimate what the frame and screen still miss. Reported, not part of the test.

All accounts are shuffled together (`default_rng(20261231)`) into batches of 35, so coders cannot tell the groups apart. Coders are not told the hypothesis or any prediction.

## Definitions

- **Unit (primary):** the main experience of each account in frame ∪ screen.
- **Route groups:** `alone` (came round on their own), `medicine` (medical resuscitation or medical care), `others` (revived by people present), `no_crisis`, `unclear`.
- **Age band:** from the exact age where the coder gives one, otherwise the coder's band: `under_12`, `12_to_39`, `40_plus`; `unknown` is left out.

## Predictions

- **P1:** the share aged 40 or more is lower among those who came round alone than among those brought back by medicine.
- **P2:** the share under 12 is higher among those who came round alone than among those brought back by medicine.

## Decision rules

For each prediction: one-sided Fisher exact test in the predicted direction; Holm correction across P1 and P2; difference in shares with a Newcombe 95% CI, and a 90% CI for equivalence.

- **Hit:** the difference is in the predicted direction and the Holm-adjusted p < .05.
- **Miss:** the 90% CI of the difference lies inside ±5 percentage points (the groups are practically the same), or the difference is significant (one-sided p < .05) in the opposite direction.
- **Not shown:** anything else.

The ±5-point margin is set now: a difference smaller than that could not produce the scarcity of older cases the hypothesis is meant to explain.

## Reported alongside (not scored)

- Route × band table for all five route groups; Bullard's five bins (0–11, 12–18, 19–25, 26–39, 40+) where an exact age or a range inside one bin allows.
- Sensitivity: frame only; accounts with a single experience; exact ages only; every experience as a unit.
- Within one cause (accidents, which occur at every age and by every route): P1 and P2 repeated.
- Cause by band in the two groups (the hypothesis expects different main risks at different ages).
- **Drift check:** set F's route for the 98 accounts of set E against set E's agreed route; κ below 0.80 means set F is inspected before any result is relied on.
- Residual check: how many of the 70 residual accounts have an age band, and their routes.

## Limits stated in advance

One coder per account in set F; reliability rests on set E (two instances of the same model). Accounts that give no age reference cannot enter the test; the residual check estimates how many are lost. The archive is itself a survivors' archive: people who did not come back are in neither group. Age at the experience is self-reported, often decades later.

## Amendment, 2026-12-25 (before any set F code was inspected or analysed)

**Coder model.** The first ten coder files (`batch_F01a` to `batch_F07`, 225 accounts) were coded by the same model as sets D and E (Claude Opus). That ran through the author's usage quota, so the remaining files are coded by Claude Sonnet, at most eight coders at a time. Every code line records which model produced it (`coder_model`).

**Calibration before continuing.** Sonnet first codes the 98 accounts of set E (its three batches, same instructions as set F). It continues to the remaining set F files only if its collapsed route for the main experience agrees with set E's agreed route at κ ≥ 0.80, and its exact main-experience ages agree within one year in at least 90% of the pairs. If either fails, the instructions are reviewed before any further coding.

**Reporting.** The drift check is reported separately for Opus-coded and Sonnet-coded accounts. The predictions, populations and decision rules above are unchanged.
