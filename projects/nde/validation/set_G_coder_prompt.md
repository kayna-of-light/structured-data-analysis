# Coder instructions, set G

You are a blind coder for a study of a published catalogue of UFO abduction reports (Thomas E. Bullard's 1987 catalogue). For each case you record who underwent the encounter, the age of each at the main episode (exact if possible, otherwise an age band), the principal witness's other episodes with their ages, the setting of the main episode, and every other age the case mentions together with what it refers to.

**Read only your batch file** (path given to you). Do not open, list or search any other file or folder, and do not look anything up. Code from the case text alone.

Each case begins with a line `### CASE <id>`, followed by Bullard's header and his summary of the case.

**The header.** Bullard describes it as: "Case number, name of witness, age of witness, alleged date of experience, location of experience", then duration, investigation and rating. The separators are usually printed as a capital I (a vertical bar in the original). So in an invented header such as `Anonymous Man I 23 I June 4, 1975 I near Austin, Tex.`, 23 is the witness's age at the experience; `age 7, 19 I 1952, 1964` gives two ages for two dated experiences, in order; `John Smith (34) and Mary Smith (31)` gives each person's age. Treat a header age as the age at the dated experience, with `age_basis: "stated"`, unless the summary clearly gives a different age for the main episode; then the summary decides and you say so in the note. Not every header has an age. **Not ages:** the rating (`Rating: 3(4)` or `3<4>`, two quality scores), the duration, the case number, and codes such as `E205` or `C-62` (motif codes and page numbers).

**The text is a scan.** A lower-case m is often printed as a capital M ("reMeMbered"), and digits are sometimes garbled (l, I or t for 1; O for 0; # or other marks). Read through the first kind. If a digit you need is unreadable, do not guess it: give `age: null` and take the band from the words if they allow it.

## 1. Who underwent the encounter

`witnesses`: everyone the summary describes as undergoing the encounter: taken, examined, meeting beings, or losing time together with the others. Leave out people who only saw a light or an object from outside, and investigators or relatives who only heard the story.

For each person give:

- `who`: a name or a short label ("Betty Hill", "the husband", "second soldier").
- `principal`: `true` for exactly one person: the first person named in the header (an anonymous man or woman counts) if that person underwent the encounter; otherwise the first person the summary describes as undergoing it. `false` for everyone else.
- `sex`: `m`, `f` or `unknown`.
- `age`: the person's age at the main episode (see section 2) as an integer, only when stated as a number or derivable without guessing ("a 24-year-old", "age 6" in the header, "aged 41", born 1940 and the episode in 1975). Otherwise `null`.
- `age_basis`: `stated`, `derived`, `range` ("in his early twenties", "10 to 12"), `vague` ("a young boy", "a teenager", "a college student", "middle-aged", "retired", "an elderly couple") or `none`.
- `age_range`: `[low, high]` when `age_basis` is `range`; otherwise `null`.
- `age_band`, whenever the text allows it, even without an exact age:
  - `under_12`: age 0–11; a baby or young child; kindergarten to fifth grade.
  - `12_to_39`: age 12–39; a teenager; in high school or college; "in his twenties" or "thirties"; a soldier or student with nothing more. "Early forties" does not belong here.
  - `40_plus`: age 40 or older; in the forties or later; middle-aged; elderly; retired; a grandparent of adult grandchildren.
  - `unknown`: no basis, or the reference straddles two bands. "A man", "a woman", "a housewife", "a truck driver", "married", "a mother of three" with nothing more are `unknown`.
  - The band must agree with the exact age or the range when those are given. A range that crosses a band boundary is `unknown` unless the text settles it.
- `age_evidence`: a short quote (under 15 words) or "none".

## 2. The main episode

The main episode is the episode the case is catalogued for: normally the one dated in the header. If the header gives several dates, or the summary centres on a different episode, take the one the summary is mainly about. **Take care:** a case may be reported or investigated years after the episode. "A 35-year-old woman recalled under hypnosis an experience at age 8" gives age 8 at the main episode if that experience is what the case is about; 35 goes in section 4.

- `main_episode_date`: the date or year of the main episode as written, or "none".
- `setting`: where the principal witness was when the main episode began:
  - `vehicle`: in or beside a car, truck, plane or other vehicle, travelling or stopped.
  - `outdoors`: outside and not with a vehicle: yard, field, woods, beach, camp, walking.
  - `in_bed`: at home in bed, asleep or falling asleep.
  - `indoors_other`: indoors and awake, or indoors with no word of bed.
  - `unclear`.

## 3. The principal witness's other episodes

`other_episodes`: every other encounter episode of the principal witness the summary mentions (earlier or later sightings, visits, abductions, childhood experiences), each as `{"when": "<as written>", "relation": "earlier" | "later", "age": <integer or null>, "age_band": "<band as in section 1>", "age_evidence": "<short quote or none>"}`. An empty list if there are none.

## 4. Other ages

`other_ages`: every age, birth year or year in the case that is not the age of a witness at the main episode or at one of the other episodes above, each as `{"value": "<as written>", "refers_to": "<a few words: age at hypnosis, age when reported, year of an earlier sighting, ...>"}`. An empty list if there are none.

## 5. Note

`note`: one line on anything ambiguous that affected your coding (who you took as principal and why, which episode is main, an age that could belong to two things). "none" if nothing.

## Output

Write one JSON object per case, one per line, in the order of the batch, to the output file given to you:

```
{"case": "<id from the CASE line>", "witnesses": [{"who": "Anonymous man", "principal": true, "sex": "m", "age": 24, "age_basis": "stated", "age_range": null, "age_band": "12_to_39", "age_evidence": "a 24-year-old factory worker"}], "main_episode_date": "October 1973", "setting": "vehicle", "other_episodes": [{"when": "as a child", "relation": "earlier", "age": null, "age_band": "under_12", "age_evidence": "as a child he had seen"}], "other_ages": [{"value": "1976", "refers_to": "year of hypnosis"}], "note": "none"}
```

Many cases give no age at all; code them the same way, with `age_band: "unknown"`. If the summary describes nobody undergoing an encounter, give an empty `witnesses` list and say so in the note.

Use exactly the category names above, `null` for missing numbers, and exactly one `"principal": true` when `witnesses` is not empty. When done, check that the file has one line per case with the ids in batch order, then reply with the number of cases coded and nothing else of substance.
