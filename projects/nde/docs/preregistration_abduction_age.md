# Registered test 12: the age of abductees, against how near-death survivors came back

**Registered 2026-12-26, before any case of set G was coded.** Analysis code: `scripts/abduction_age.py`, committed with this file. Results will be printed by `notebooks/16_abduction_age.ipynb`, whose first cell repeats this registration and which is committed now, unexecuted.

## The hypothesis under test

The author's survivor hypothesis (literary-compilation, research project *encounters with non-human beings*): the abduction record and the near-death record are both records of survivors. Abduction reports come from people who came round **on their own** from a crisis nobody saw and whose cause they did not recognise. Near-death reports come from people who came round on their own or were brought back by others or by medicine from a crisis whose cause was known. A young body has the reserve to come round alone; an older body in the same crisis needs medicine, or does not come back.

Registered test 11 (`docs/preregistration_survivor_route_age.md`, results `docs/results_survivor_route_age.md`) established the premise inside the near-death archive: among those who came round alone, 7.9% were 40 or older (45 of 572), against 18.6% among those brought back by medicine (158 of 850), and the difference held within accidents. This test asks the next question: **do abductees, by age, look like the near-death survivors who came round alone, rather than those brought back by medicine?**

This is a hypothesis about the two archives, not a prediction located in Swedenborg's text (repository rule §3).

## What this test can and cannot show

**Prediction A1 is expected on several explanations.** People who report abductions to investigators may be young for reasons of their own (who drives at night, who contacts an investigator), so abductees being younger than medically resuscitated near-death survivors is weak support. **Predictions A2 and A3 carry the test:** they require the abductees to match the "came round alone" group closely, in the share aged 40 or more and in the shape of the age curve above 12. Bullard's investigators reported an adolescent dip and a rise in the twenties (1995 survey of thirteen investigators, pp. 60–61, in the copy of *UFO Abductions: The Measure of a Mystery*, vol. 2, used by the research project), whereas the near-death "came round alone" group peaks at 12–18. If the investigators' impression holds in the catalogue, A3 will fail. A hit on all three would show that the abduction ages are what the survivor hypothesis requires; it would not show that abductions are survived crises.

## Data

**Abductions: set G** (this document is its protocol; coder instructions `validation/set_G_coder_prompt.md`; preparation `validation/set_G_prepare.py`). All 314 case records of Thomas E. Bullard, *UFO Abductions: The Measure of a Mystery*, vol. 2: *Catalogue of Cases* (Fund for UFO Research, 1987), segmented by `bullard_cases.py` of the research project (literary-compilation, `research/encounters-with-nonhuman-beings/scripts/`; the scanned volume itself is not committed). Each record is given to the coder as Bullard's header and summary, with his marginal motif codes and the list of sources removed. Records are shuffled (`random.Random(20270102)`) and split into nine batches of about equal length. Coders are not told the hypothesis, any prediction, or anything about near-death experiences.

**Near-death comparison groups:** the primary population of test 11 (set F, frame ∪ screen), main experience, unchanged: `alone` (came round on their own) and `medicine` (medical resuscitation or medical care); `others` (revived by people present) is reported, not scored.

**Reliability:** a second blind coder codes 60 records drawn with `random.Random(20270103)`. The test is scored only if the principal witness's age band at the main episode agrees at κ ≥ 0.80 and exact ages agree within one year in at least 90% of the pairs where both coders give one. If either fails, the instructions are revised and the catalogue recoded before anything is scored.

**Coder model:** Claude Sonnet, at most eight coders at a time. Every code line records the model and the coder file.

## Definitions

- **Principal witness:** the first person named in the case header (an anonymous man or woman counts), provided that person underwent the encounter; otherwise the first person the summary describes as undergoing it.
- **Main episode:** the episode the case is catalogued for (normally the date in the header); if the summary centres on another episode, that one.
- **Unit (primary):** the principal witness at the main episode.
- **Age band:** from the exact age where the coder gives one, otherwise the coder's band: `under_12`, `12_to_39`, `40_plus`, as in set F; `unknown` is left out.
- **Bins above 12:** 12–18, 19–25, 26–39, 40+, from an exact age or a range inside one bin (the bins of Bullard's survey, without 0–11).

## Predictions

- **A1:** the share aged 40 or more is lower among abductees than among near-death survivors brought back by medicine (18.6%).
- **A2:** the share aged 40 or more among abductees is not more than 5 percentage points above that among near-death survivors who came round alone (7.9%).
- **A3:** among those aged 12 or more, the abductees' distribution over the four bins is closer to the "came round alone" distribution than to the "medicine" distribution, measured by total variation distance (half the sum of the absolute differences in shares).

## Decision rules

- **A1:** one-sided Fisher exact test (abductees lower); difference in shares with a Newcombe 95% CI and a 90% CI. **Hit:** lower, with Holm-adjusted p < .05 (Holm across A1 and A3). **Miss:** the 90% CI lies inside ±5 points, or abductees are significantly higher (one-sided p < .05). **Not shown:** anything else.
- **A2:** difference (abductees − alone) with a Newcombe 90% CI. **Hit:** the upper limit of the 90% CI is below +5 points. **Miss:** abductees are significantly higher than alone (one-sided Fisher p < .05) and the upper limit is +5 points or more. **Not shown:** anything else.
- **A3:** D(medicine) − D(alone), where D is the total variation distance from the abductees' distribution; 10,000 bootstrap resamples of all three groups (`numpy.random.default_rng(20270104)`); one-sided p = share of resamples with D(medicine) − D(alone) ≤ 0. **Hit:** positive, with Holm-adjusted p < .05. **Miss:** the 95% bootstrap interval lies entirely below 0 (the abductees are closer to medicine). **Not shown:** anything else.

The ±5-point margin is the one set for test 11: a difference smaller than that could not produce or remove the scarcity of older cases at issue.

## Reported alongside (not scored)

- The abductees in three bands and in Bullard's five bins (0–11, 12–18, 19–25, 26–39, 40+), beside the three near-death groups.
- Sensitivity: every abducted witness with an age, not only the principal; every episode of the principal witness (earlier and later ones included); exact ages only.
- The setting of the main episode (in or beside a vehicle, outdoors, in bed, indoors otherwise) by age band. Exploratory: test 11 found that people who came round alone under 40 mostly had accidents and those over 40 mostly illness; the setting is the nearest thing the catalogue records.
- Bullard's investigators' remark that most people with an experience after 35 also report earlier ones: the share of principal witnesses with an earlier episode, by age band.
- Agreement between the two coders on the 60 double-coded records.
- If volume 1 of Bullard's study tabulates witness ages, that tabulation set beside set G's after coding, as a check on the coders. It has not been looked at for this test.

## Limits stated in advance

About half the case summaries mention an age (a word count before coding found an age cue in about 176 of the 314 records); cases without one cannot enter, and whether an age is mentioned may itself depend on age. The summaries are Bullard's, not the witnesses' words. The catalogue closes in 1985, before childhood experiences became a focus of abduction research, so children are likely under-represented as main episodes. The near-death archive and the catalogue were gathered differently, decades apart. One coder per record, with a 60-record reliability check.

## Amendment, 2026-12-26 (after the batches were first written, before any case was coded)

**Header ages.** Bullard's introduction to the catalogue gives the header as "Case number, name of witness, age of witness, alleged date of experience, location of experience" (vol. 2, p. C-i). The word count above looked only for ages in the running text, so it understates coverage: a masked count, with the values hidden, finds an age-like field after the name in about 95 headers and a number in parentheses in the first 200 characters of about 153 records (overlapping with the 176). The coder instructions now explain the header, with invented examples, and say that a header age is the age at the dated experience unless the summary clearly gives another.

**Truncated text.** The rule that drops the source list at the end of each summary also cut at a marginal "1 )" in the header of one record (case 230), leaving 19 of its 269 words. The rule now looks for the source list only after the rating field. No other record's text changed. (Case 230 was not in the samples of the research project's tests 9 and 10, which used the old rule.)

The batches were rewritten with these two changes. The shuffle and the second coder's 60 records are unchanged; because batch boundaries follow text length, five records (057, 068, 120, 156, 176) moved to a neighbouring batch. The predictions and decision rules are unchanged.
