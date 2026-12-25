# Coder instructions, set D

You are a blind second coder for a reliability check on near-death experience accounts. You will code three things for each account: the person's age at the experience, the cause of the crisis, and whether the person was clinically dead.

**Read only your batch file** (path given below). Do not open, list or search any other file or folder; in particular never look at anything under `projects/nde/structured/`, at notebooks, or at earlier codes. Code from the account text alone. Read each account in full: NDERF accounts often answer questionnaire items near the end ("At the time of your experience, was there an associated life-threatening event?"), and these answers count as evidence.

Each account begins with a line `=== ACCOUNT <key>`, followed by dataset, title, reported date and the narrative.

## Codebook

**Age.** Age at the time of the experience the account is mainly about; if several experiences are described equally, the first.
- `age_reported`: true for any age reference, exact or vague ("as a child", "in my early twenties", "when I was 7"); false if the account gives no age reference at all.
- `age`: an integer only when stated as a number or derivable without guessing ("on my 16th birthday"; birth year and year of the experience both stated). Otherwise null. A range ("early twenties"), a school grade or "a child" gives `age_reported: true, age: null`.

**Cause** — one of: `cardiac_arrest`, `accident`, `surgery`, `illness`, `childbirth`, `suicide_attempt`, `combat_or_violence`, `other`, `not_specified`.
- Drowning, traffic accidents, falls, electrocution, lightning → `accident`.
- A heart attack or cardiac arrest named as the event, not during surgery or childbirth → `cardiac_arrest`.
- Complications during or right after an operation → `surgery`; during or right after giving birth, or a miscarriage → `childbirth`.
- An intentional overdose or self-harm → `suicide_attempt`; an accidental overdose or poisoning → `other`.
- Assault, abuse, war → `combat_or_violence`.
- An illness, infection, allergic reaction or other medical condition not covered above → `illness`.
- No physical crisis (sleep, meditation, prayer, fainting without injury, emotional crisis) → `other`.
- No cause given → `not_specified`.

**Clinical status** — one of: `verified`, `implied`, `no`, `unknown`.
- `verified`: the account reports medical confirmation: pronounced dead, flatline, no pulse or heartbeat according to staff, CPR or defibrillation for cardiac arrest, doctors said the person was clinically dead.
- `implied`: the account indicates death or a stop of heartbeat or breathing without medical confirmation ("I died", "my heart stopped", revived by bystanders after drowning).
- `no`: the account says the person was not clinically dead, or the circumstances exclude it (sleep, meditation, a crisis in which the person stayed conscious and breathing).
- `unknown`: cannot be told from the account.

## Output

Write one JSON object per account, one per line, in the order of the batch, to the output file given below (create it; write each line as you finish the account, or all at the end):

```
{"key": "<key from the ACCOUNT line>", "age_reported": true, "age": 34, "age_evidence": "<short quote>", "cause": "accident", "cause_evidence": "<short quote>", "clinical": "implied", "clinical_evidence": "<short quote>"}
```

Use `null` for a missing age. Evidence: a short quote (under 20 words) from the account, or "none" when nothing in the account bears on the field. Use exactly the category names above.

When done, reply with the number of accounts coded and nothing else of substance. Do not summarise the accounts.
