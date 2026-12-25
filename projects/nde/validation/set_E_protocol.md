# Set E: how the person came back, and the context of every age (two blind coders)

**Written 2026-12-25, after set D's results and before any account was read for this set.**

## Why

Set D (`set_D_results.md`) found that the extracted fields pass their thresholds, but that `clinical_status` does not record what the survivor question needs: whether a person came round on their own or had to be brought back. It also found that about one extracted age in twenty belongs to another event (an earlier trauma, a relative's death, the time of writing, another experience in the same account). No extracted field records how the person came back, and the extraction gives no context for its ages.

This set measures whether both can be coded reliably from the text, before any test is designed on them. It is not a test of the framework.

## Sample

The 98 accounts of set D that carry an extracted exact age (`set_D_keys.json`: the age-bearing part of D1 plus all of D2). They are a random sample of the accounts the survivor test would use. `set_E_prepare.py` shuffles them (`np.random.default_rng(20261229)`) and splits them into three batches (33, 33, 32). Each batch is read by two coders who work independently (six coders in all). No coder sees an extracted value, a set D code, or the other coder's work.

## Codebook (summary; full text in `set_E_coder_prompt.md`)

Each coder lists **every distinct experience** the account describes, marks the **main** one (the one the account is mainly about; if several are equal, the first), and for each gives:

- **age** at that experience: an integer if stated or derivable without guessing; with `age_basis` = `stated`, `derived`, `range` (with `age_range` [low, high]), `vague` or `none`.
- **route**: how the person came back from that experience:
  - `medical_resuscitation`: heart or breathing restarted by medical staff (CPR, defibrillation, a "code", resuscitated by paramedics or in hospital).
  - `medical_care`: survived under medical treatment without a described resuscitation (surgery, anaesthesia, intensive care, coma, life support, emergency treatment).
  - `revived_by_others`: brought round by people present who were not medical staff (pulled from water and revived, CPR by friends or bystanders, shaken or slapped awake).
  - `came_round_alone`: recovered from a physical crisis without anyone bringing them back (started breathing again, regained consciousness, surfaced, the seizure passed), even if they were treated afterwards.
  - `no_crisis`: no physical crisis around the experience (sleep, meditation, prayer, quiet waking, emotional distress without physical danger).
  - `unclear`.
  - Where several things happened, the first intervention that brought the person back decides.

Each coder also lists **other ages**: every age or year in the account that is not the age at an experience, with what it refers to (age when writing, when a relative died, an earlier event). This is the context set D lacked.

## Measures and thresholds (fixed now)

Unit: the main experience of each account, comparing coder X with coder Y.

1. **Route, collapsed to the groups a survivor test would use** (decisive): `medicine` (`medical_resuscitation` ∪ `medical_care`), `others` (`revived_by_others`), `alone` (`came_round_alone`), `no_crisis`, `unclear`. Cohen's κ with a bootstrap 95% CI. κ ≥ 0.70: codeable as defined. Below 0.70: the categories need revising before any full coding, and the confusion table says where.
2. **Route, all six categories**: κ, reported. Whether `medical_resuscitation` and `medical_care` can be told apart is reported, not acted on.
3. **Single or several experiences**: κ, reported.
4. **Age of the main experience**, where both coders give an exact age: share within ±1 year. ≥ 90%: reliable.
5. **The extracted age against the coders** (descriptive): for each account, whether the extracted `age_at_nde` matches (±1 year) the main experience's age of both coders, of one, or of neither; and, where it matches neither, whether both coders place that number as another experience's age or as an "other age". This measures how often the extracted age belongs to something else, which set D could only estimate by reading.

Disagreements on the main route are listed with both coders' evidence. No code is revised after the comparison.

## What happens next depends on this

If measure 1 passes, the full coding of the accounts with an age can proceed with these definitions, and the survivor test can be registered on them. If it fails, the definitions are revised first.

## Limits stated in advance

All coders are language models from a different family than the extractor; they know the research area but are not told the survivor question or any prediction. There is no adjudicator; agreement measures reproducibility. The sample is set D's age-bearing accounts, so the accounts without an extracted age (about 10% of exact ages are missed) are not represented.
