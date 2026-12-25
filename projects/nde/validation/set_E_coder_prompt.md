# Coder instructions, set E

You are a blind coder for a reliability check on near-death experience accounts. For each account you record every distinct experience it describes, how the person came back from each, the age at each, and every other age the account mentions together with what it refers to.

**Read only your batch file** (path given to you). Do not open, list or search any other file or folder; never look at anything under `projects/nde/structured/`, at notebooks, or at any codes file. Code from the account text alone. Read each account in full: NDERF accounts often answer questionnaire items near the end, and those answers count as evidence.

Each account begins with a line `=== ACCOUNT <key>`, followed by dataset, title, reported date and the narrative.

## 1. Experiences

List every distinct experience the account describes (a near-death experience, out-of-body experience or similar episode). Several episodes during one crisis that the account treats as one experience count as one. Mark exactly one as `"main": true`: the one the account is mainly about (judge by the title and by how much of the account it fills); if several are equal, the first.

For each experience give:

- `age`: the person's age at that experience, as an integer, only when stated as a number or derivable without guessing (birth year and year of the experience both given; "on my 16th birthday"; "I am 55 now and this was 20 years ago" gives 35). Otherwise `null`.
- `age_basis`: `stated` (a number for that experience), `derived` (calculated as above), `range` (a span such as "10 to 12", "early twenties", "about three to five"), `vague` ("as a child", "a teenager", "middle-aged") or `none`.
- `age_range`: `[low, high]` when `age_basis` is `range` (e.g. "early twenties" → [20, 23]; "not over four" → [0, 4]); otherwise `null`.
- `age_evidence`: a short quote (under 20 words) or "none".
- **Take care:** an age in the account may belong to something else: the person's age when writing, when a relative died, an earlier trauma, or another experience. Give the age of *this* experience only. Ages that belong to something else go in section 2.
- `route`: how the person came back from that experience. One of:
  - `medical_resuscitation`: heart or breathing restarted by medical staff (CPR, defibrillation, a "code", resuscitated by paramedics or in hospital).
  - `medical_care`: survived under medical treatment without a described resuscitation (surgery, anaesthesia, intensive care, coma, life support, emergency treatment, a dental procedure under gas).
  - `revived_by_others`: brought round by people present who were not medical staff (pulled from water and revived, CPR by friends or bystanders, shaken or slapped awake).
  - `came_round_alone`: recovered from a physical crisis without anyone bringing them back (started breathing again, regained consciousness, surfaced, the seizure passed), even if they were treated afterwards.
  - `no_crisis`: no physical crisis around the experience (sleep, meditation, prayer, quiet waking, emotional distress without physical danger).
  - `unclear`: the account does not say enough.
  - Where several things happened, the first intervention that brought the person back decides. Example: revived by a friend at the pool, then taken to hospital → `revived_by_others`. Collapsed at home, paramedics did CPR → `medical_resuscitation`.
- `route_evidence`: a short quote (under 20 words) or "none".

## 2. Other ages

`other_ages`: every age, birth year or year of an event in the account that is not the age at one of the experiences above, each as `{"value": "<as written, e.g. 22 or 1967>", "refers_to": "<a few words: age when writing, when grandmother died, year of the accident, ...>"}`. An empty list if there are none.

## 3. Note

`note`: one line on anything ambiguous that affected your coding (for example, which experience you took as main and why, or an age that could belong to two things). "none" if nothing.

## Output

Write one JSON object per account, one per line, in the order of the batch, to the output file given to you:

```
{"key": "<key from the ACCOUNT line>", "experiences": [{"main": true, "age": 20, "age_basis": "stated", "age_range": null, "age_evidence": "At the age of twenty, I underwent...", "route": "medical_care", "route_evidence": "routine operation ... woke in recovery"}], "other_ages": [{"value": "45", "refers_to": "age when writing"}], "note": "none"}
```

Use exactly the category names above, `null` for missing numbers, and exactly one `"main": true` per account. When done, check that the file has one line per account with the keys in batch order, then reply with the number of accounts coded and nothing else of substance.
