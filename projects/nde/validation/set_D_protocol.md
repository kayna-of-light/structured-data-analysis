# Set D: blind second coding of age, cause and clinical status

**Written 2026-12-25, before the sample was drawn and before any account was read.**

## Why

A planned test (the survivor question: do people who came round on their own have a different age profile from people brought back from clinical death?) rests on three extracted fields that have never been second-coded: `age_at_nde`, `nde_cause` and `clinical_status`. Repository rule 13 requires their reliability before a finding rests on them. This check measures it. It is not itself a test of the framework.

## Sample

Drawn by `set_D_prepare.py` from `nde_dataset.load_frame()` (6,751 records), with fixed seeds:

| Part | Accounts | How drawn |
|---|---|---|
| D1 | 100 | `np.random.default_rng(20261225).choice(df["file"], 100, replace=False)` over all records |
| D2 | 75 | `np.random.default_rng(20261226)` over records with a non-null `age_at_nde` not already in D1 |

D1 is representative of the archive. D2 adds accounts from the population the planned test would use (accounts with an exact age), so that agreement can be measured there. The 175 accounts are shuffled together (`default_rng(20261227)`) and split into five batches of 35. Coders are not told that the sample has two parts.

## Procedure

As for sets A–C (`README.md`): each coder sees only what GPT-5.2 received (dataset, title, reported date, narrative), never an extracted value. The codebook is the schema text for the three fields (`models/questionnaire.py`) plus the conventions below, written now because the schema is silent on them. Each account is coded by one coder. Codes are written to `context_codes_D.jsonl` and committed before the comparison script is run. No code is revised after the comparison.

## Codebook

**Age** (`age_at_nde_reported`, `age_at_nde`). Age at the time of the experience the account is mainly about; if several experiences are described equally, the first. `age_reported` is true for any age reference, exact or vague ("as a child", "in my early twenties"). `age` is an integer only when stated as a number or derivable without guessing ("on my 16th birthday"; birth year and year of the experience both stated). Otherwise null.

**Cause** (`nde_cause`): `cardiac_arrest`, `accident`, `surgery`, `illness`, `childbirth`, `suicide_attempt`, `combat_or_violence`, `other`, `not_specified`.
- Drowning, traffic accidents, falls, electrocution, lightning → `accident`.
- A heart attack or cardiac arrest named as the event, not during surgery or childbirth → `cardiac_arrest`.
- Complications during or right after an operation → `surgery`; during or right after giving birth, or a miscarriage → `childbirth`.
- An intentional overdose or self-harm → `suicide_attempt`; an accidental overdose or poisoning → `other`.
- Assault, abuse, war → `combat_or_violence`.
- An illness, infection, allergic reaction or other medical condition not covered above → `illness`.
- No physical crisis (sleep, meditation, prayer, fainting without injury, emotional crisis) → `other`.
- No cause given → `not_specified`.

**Clinical status** (`clinical_status`): `verified`, `implied`, `no`, `unknown`.
- `verified`: the account reports medical confirmation (pronounced dead, flatline, no pulse or heartbeat according to staff, CPR or defibrillation for cardiac arrest, doctors said the person was clinically dead).
- `implied`: the account indicates death or cessation of heartbeat or breathing without medical confirmation ("I died", "my heart stopped", revived by bystanders after drowning).
- `no`: the account says the person was not clinically dead, or the circumstances exclude it (sleep, meditation, a crisis in which the person stayed conscious and breathing).
- `unknown`: cannot be told from the account.
- An explicit answer to the NDERF questionnaire item on a life-threatening event or clinical death counts as evidence.

## Measures and thresholds (fixed now)

The planned test compares three groups: clinically dead (`verified` ∪ `implied`), not clinically dead (`no`), and `unknown` (left out). So the decisive measure is agreement on that three-way grouping.

1. **Clinical status, three groups**, among sampled accounts with an extracted exact age (the test's population: the age-bearing part of D1 plus all of D2). Cohen's κ with a bootstrap 95% CI.
   - κ ≥ 0.70: usable as extracted.
   - κ < 0.70: convention-dependent. The test would then need its groups recoded blind for all accounts with an age before it can run.
   - The same κ on D1 alone is reported as the archive-wide figure.
2. **Age**, among accounts where both coders give an exact age: share within ±1 year, and share identical.
   - ≥ 90% within ±1 year: usable as extracted. Below that, age is convention-dependent.
   - Ages the extractor missed (coder gives one, extractor none) and ages the coder could not find (extractor gives one, coder none) are reported from D1. If the extractor misses more than 20% of the exact ages the coder finds, the comparison script also reports whether the misses differ by clinical group, since that would bias the test.
3. **`age_reported`** (any age reference): κ on D1.
4. **Cause, nine categories**: κ on D1, and on the age-bearing accounts. Threshold 0.70 as for the other fields; cause is not part of the planned test's grouping, so a low value is reported, not acted on.

The two coders are compared with a confusion table for each field. Disagreements are listed with both coders' evidence.

## Limits stated in advance

The second coder is a language model from a different family, as in sets A–C, and knows the research question; it is told nothing about the planned test's prediction. There is no third coder, so agreement measures reproducibility, not which coder is right. D2 is selected on the extractor having found an age, so the age-bearing part of the sample over-represents accounts where an age is easy to find.
