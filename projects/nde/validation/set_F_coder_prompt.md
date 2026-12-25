# Coder instructions, set F

You are a blind coder for a study of near-death experience accounts. For each account you record every distinct experience it describes, how the person came back from each, the cause of the crisis, the age at each experience (exact if possible, otherwise an age band), and every other age the account mentions together with what it refers to.

**Read only your batch file** (path given to you). Do not open, list or search any other file or folder; never look at anything under `projects/nde/structured/`, at notebooks, or at any codes file. Code from the account text alone. Read each account in full: NDERF accounts often answer questionnaire items near the end, and those answers count as evidence.

Each account begins with a line `=== ACCOUNT <key>`, followed by dataset, title, reported date and the narrative.

## 1. Experiences

List every distinct experience the account describes (a near-death experience, out-of-body experience or similar episode). Several episodes during one crisis that the account treats as one experience count as one. Mark exactly one as `"main": true`: the one the account is mainly about (judge by the title and by how much of the account it fills); if several are equal, the first.

For each experience give:

- `age`: the person's age at that experience, as an integer, only when stated as a number or derivable without guessing (birth year and year of the experience both given; "on my 16th birthday"; "I am 55 now and this was 20 years ago" gives 35). Otherwise `null`.
- `age_basis`: `stated`, `derived`, `range` (a span such as "10 to 12", "early twenties"), `vague` ("as a child", "a teenager", "middle-aged") or `none`.
- `age_range`: `[low, high]` when `age_basis` is `range`; otherwise `null`.
- `age_band`: the band the experience falls in, whenever the account allows it, even without an exact age:
  - `under_12`: age 0–11; a baby, toddler or young child; "as a little girl"; kindergarten to fifth grade.
  - `12_to_39`: age 12–39; a teenager; in high school or college; "in my twenties" or "thirties"; "early forties" does not belong here.
  - `40_plus`: age 40 or older; "in my forties", "fifties" and later; middle-aged; elderly; retired.
  - `unknown`: no basis, or the reference straddles two bands ("late thirties or early forties"; "a kid" with nothing more when it could be 12 or older).
  - The band must agree with the exact age or the range when those are given. A range that crosses a band boundary is `unknown` unless the account settles it.
- `age_evidence`: a short quote (under 20 words) or "none".
- **Take care:** an age in the account may belong to something else: the person's age when writing, when a relative died, an earlier trauma, or another experience. Give the age of *this* experience only. Ages that belong to something else go in section 2.
- `route`: how the person came back from that experience. One of:
  - `medical_resuscitation`: heart or breathing restarted by medical staff (CPR, defibrillation, a "code", resuscitated by paramedics or in hospital).
  - `medical_care`: survived under medical treatment without a described resuscitation (surgery, anaesthesia, intensive care, coma, life support, emergency treatment, a dental procedure under gas).
  - `revived_by_others`: brought round by people present who were not medical staff (pulled from water and revived, CPR by friends, bystanders or a lifeguard, shaken or slapped awake).
  - `came_round_alone`: recovered from a physical crisis without anyone bringing them back (started breathing again, regained consciousness, surfaced, the seizure passed), even if they were treated afterwards.
  - `no_crisis`: no physical crisis around the experience (sleep, meditation, prayer, quiet waking, emotional distress without physical danger).
  - `unclear`: the account does not say enough.
  - Where several things happened, the first intervention that brought the person back decides. Example: revived by a friend at the pool, then taken to hospital → `revived_by_others`. Collapsed at home, paramedics did CPR → `medical_resuscitation`. A bystander started CPR but paramedics restored the pulse → `medical_resuscitation`.
- `route_evidence`: a short quote (under 20 words) or "none".
- `cause`: the cause of the crisis around that experience. One of `cardiac_arrest`, `accident`, `surgery`, `illness`, `childbirth`, `suicide_attempt`, `combat_or_violence`, `other`, `not_specified`.
  - Drowning, traffic accidents, falls, electrocution, lightning → `accident`.
  - A heart attack or cardiac arrest named as the event, not during surgery or childbirth → `cardiac_arrest`.
  - Complications during or right after an operation → `surgery`; during or right after giving birth, or a miscarriage → `childbirth`.
  - An intentional overdose or self-harm → `suicide_attempt`; an accidental overdose or poisoning → `other`.
  - Assault, abuse, war → `combat_or_violence`.
  - An illness, infection, allergic reaction or other medical condition not covered above → `illness`.
  - No physical crisis (sleep, meditation, prayer, fainting without injury, emotional crisis) → `other`.
  - No cause given → `not_specified`.

## 2. Other ages

`other_ages`: every age, birth year or year of an event in the account that is not the age at one of the experiences above, each as `{"value": "<as written>", "refers_to": "<a few words: age when writing, when grandmother died, year of the accident, ...>"}`. An empty list if there are none.

## 3. Note

`note`: one line on anything ambiguous that affected your coding (which experience you took as main and why, an age that could belong to two things). "none" if nothing.

## Output

Write one JSON object per account, one per line, in the order of the batch, to the output file given to you:

```
{"key": "<key from the ACCOUNT line>", "experiences": [{"main": true, "age": null, "age_basis": "vague", "age_range": null, "age_band": "under_12", "age_evidence": "when I was a little girl", "route": "revived_by_others", "route_evidence": "my uncle pulled me out and pushed on my chest", "cause": "accident"}], "other_ages": [{"value": "45", "refers_to": "age when writing"}], "note": "none"}
```

Some accounts give no age at all; code them the same way, with `age_band: "unknown"`.

Use exactly the category names above, `null` for missing numbers, and exactly one `"main": true` per account. When done, check that the file has one line per account with the keys in batch order, then reply with the number of accounts coded and nothing else of substance.
