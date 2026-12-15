# Exercise 2 — Process and validate structured data

The film society needs code whose results can be used by another program. Return structured values, read and write JSON, and distinguish file syntax from application rules.

**Estimated time:** 75 minutes of work (25 functions, 25 JSON, 25 validation); take a 15-minute break after functions.  
**Work:** Individual  
**Prerequisites:** Exercise 1 or equivalent practice with expressions, loops and nested dictionaries.  
**Starting point:** Your own lab; `exercise_04_functions.py`, `exercise_05_json.py`, `exercise_06_validation.py`, `data/movies.json`.  
**What you will produce:** Reusable functions, round-tripped JSON and a cleaned validated record.

[Back to the lab overview](README.md)

## Learning outcomes

By the end of this exercise, you should be able to:

1. Write functions with explicit return contracts and type hints.
2. Read and write JSON using the standard library.
3. Validate boundary data and raise useful expected errors.

## Before you start

### Key idea

Parameters are names for inputs; arguments are the values passed at a call. An annotation such as `minimum: float` or `-> list[dict]` documents intent but is not a runtime rule. `dict | None` describes a dictionary or a missing single result. A filter that promises a list returns `[]` for no matches. A decoder turns JSON text into Python data; a validator checks whether those values meet an application's rules. Python's `json` and `pathlib` are standard-library modules. A module groups reusable code; `import` makes its names available.

### Check your starting environment

Run from the repository root. Follow Getting Started in the [lab overview](README.md). Use your own repository or local copy; Python 3.14 is the teaching version. No databases, packages or services are needed.

Inspect the three scripts and the six-film file. Run `python setup_check.py` and `python check_your_work.py 3`. **Initial checkpoint:** expect READY and milestone 3 passes after Exercise 1. If the milestone fails, revisit the nested lookup; the new scripts read the supplied data independently.

> **Environment help:** See [Using your Cloud Development Codespace](README-codespace.md).

## Part 1 — Guided walkthrough

**Goal:** predict the contract of a reusable helper.

Create or reuse `practice.py`, then run it with `python practice.py`.

```python
def has_room(seats: int, minimum: int) -> bool:
    return seats >= minimum

print(has_room(4, 4))
print(has_room(3, 4))
```

Predict both outputs. `def` defines the helper; the colon introduces its body. `return` ends a call and supplies a Boolean. The caller decides how to display it. A hint does not prevent a caller from passing the wrong type.

### Checkpoint 1

- **Check:** Run your scratch file.
- **Expected:** True, False.
- **Explain:** Why is equality included?
- **If stuck:** Check the `>=` operator and indentation.

## Part 2 — Guided application

**Goal:** return data that a caller can reuse.

### Activity 4 — Functions and type hints

In `exercise_04_functions.py`, implement `summarise_movie(movie)` returning `title (year)`, `filter_by_rating(movies, minimum)` returning full records with rating at least the minimum, and `find_movie(movies, movie_id)` returning one matching record or `None`. Build a new list for filtering; keep original order. For the single-record lookup, a return inside a matching branch can end the search, with `None` returned after the loop if no record matches. The supplied demo calls these helpers without input.

### Checkpoint 2

- **Check:** `python exercise_04_functions.py` and `python check_your_work.py 4`
- **Expected:** At minimum 8.0: Spirited Away and The Martian; minimum 9.0: []; ID 4: The Martian; ID 99: None.
- **Explain:** Why should the empty cases have different types?
- **If stuck:** Check whether an early return prevents visiting later records.

Take your 15-minute break before continuing.

## Part 3 — Supported practice

**Goal:** convert between Python values and JSON and verify a round trip.

### Activity 5 — JSON strings and files

```python
import json
from pathlib import Path

record = json.loads('{"room": "A", "open": true, "note": null}')
print(record["open"], record["note"])
path = Path("practice-output.json")
with path.open("w", encoding="utf-8") as stream:
    json.dump(record, stream, indent=2)
with path.open("r", encoding="utf-8") as stream:
    restored = json.load(stream)
print(restored == record)
```

Predict True None and True. `loads` parses text; `dumps` creates text; `load` and `dump` read/write an open file. `Path` names a file; `with` closes it even if an operation fails. `w` replaces a file, so use a new scratch filename, never the supplied dataset. UTF-8 supports text characters. JSON booleans and null become `True`, `False`, `None`.

**Requirements:** implement `decode_movie(text)`, `read_movies(path)`, `write_response(path, response)` and `build_response(movies)` in `exercise_05_json.py`. The response is a dictionary with `count` and `results` (full records). Return decoded Python values; writing returns `None`. Convert the supplied path with `Path(path)` before opening it. The provided demo writes a temporary file and reads it back; `TemporaryDirectory` creates a disposable folder and cleans it up automatically. You do not need to edit that part.

**Suggested milestones:** decode text, read the dataset, build and round-trip the response.

### Checkpoint 3

- **Check:** `python exercise_05_json.py` and `python check_your_work.py 5`
- **Expected:** Six records; count equals len(results); round-trip equality True.
- **Explain:** Does round-trip equality alone prove the count is correct?
- **If stuck:** Check whether you used the text or file form of the JSON function.

## Part 4 — Partially independent task (required)

**Challenge:** validate a record rather than assuming decoded data is correct.

### Activity 6 — Validation and exceptions

The text `{"quantity": -1}` is valid JSON, but a non-negative quantity rule rejects it. A narrow exception handler can turn that failure into a useful message:

```python
def validate_quantity(quantity: int) -> int:
    if type(quantity) is not int or quantity < 0:
        raise ValueError("quantity must be a non-negative integer")
    return quantity

try:
    print(validate_quantity(-1))
except ValueError as error:
    print(error)
```

`raise` stops the operation. `except ValueError as error` catches that expected exception and gives the caller its message. Malformed JSON instead raises `json.JSONDecodeError` (a subclass of `ValueError`; catch it first if handling both). `type(value) is int` excludes Booleans, whereas `isinstance(True, int)` is true. For a numeric rating, `type(value) in (int, float)` excludes Booleans. The chain `0 <= value <= 10` tests both bounds and rejects NaN/infinity; validate the type before comparing. Check missing keys with `in`. A shallow `dict.copy()` copies the outer mapping; no nested changes are needed here.

**Your task:** implement `validate_movie(payload)` in `exercise_06_validation.py`. Return a new dictionary preserving any extra fields, with a trimmed, nonempty string `title`, exact integer `year` 1888–2100 inclusive, numeric `rating` 0–10 inclusive, and exact Boolean `available`. Reject a non-dictionary payload, missing required fields and invalid fields with `ValueError` naming the field (`payload` for invalid outer type). Do not coerce invalid types or change the source. Decide how to order the rules and report failures.

**Acceptance criteria**

- [ ] Both year and rating endpoints pass; `available=False` passes.
- [ ] Blank titles, string years, out-of-range ratings, missing fields and Boolean numbers fail with useful field-specific messages.
- [ ] Malformed JSON and a valid JSON value with an invalid field are distinguishable.
- [ ] The source remains unchanged and you can explain why.

**Verify your solution:** `python exercise_06_validation.py` and `python check_your_work.py 6`. The demo handles one invalid record. After Exercises 1 and 2, expect 6/7. Try one valid endpoint and one invalid neighbour yourself.

## Finish and reflect

### Core completion checklist

- [ ] I completed the guided walkthrough and explained its result.
- [ ] I completed and checked the guided application.
- [ ] I completed the supported practice and its checkpoint.
- [ ] I completed the partially independent task against its acceptance criteria.
- [ ] I can explain why the final result works.

**Keep as evidence:** three scripts, a round-trip observation, one valid payload and one field-specific error.

**Reflection (2–3 sentences):** Why is a JSON decoder not an application validator? Explain how a return contract helps another caller.

**Save your work:** Save your scripts and notes. Follow the safe saving instructions in the [lab overview](README.md).

## If you get stuck

### Progressive hints

<details>
<summary>Hint 1 — Recall the concept</summary>

Separate parsing, validation and processing. Use the required return type even when no items match.

</details>

<details>
<summary>Hint 2 — Narrow the investigation</summary>

Check `type` on the incoming year, rating and availability before comparing values.

</details>

<details>
<summary>Hint 3 — More specific guidance</summary>

Validate the original fields, then create a new dictionary for the cleaned title. Check one rule at a time.

</details>

### Troubleshooting and recovery

| Problem or symptom | What to check | Safe next step |
| --- | --- | --- |
| `JSONDecodeError` | JSON text syntax | Inspect the line/column; do not try to fix it by changing a field rule. |
| Incorrect count | Relationship to results | Compare `count` with `len(results)`. |
| `True` accepted as year | Exact runtime type | Check the type before the range. |

**Restart or retry:** Keep a backup of the affected file and retry one function; use a fresh copy if needed. Do not overwrite the source dataset.

**Minimum catch-up route:** Complete the return-contract checks, one JSON round trip and the year/Boolean boundary checks; finish milestones 4–6.

**Accessibility or environment alternative:** Use the local setup option in the README if Codespaces is unavailable. All tasks use text files and terminal output, with no external services after setup.

## Optional extension

Optional: try a present extra field such as `runtime` and verify that validation preserves it.

## What comes next?

Continue to [Exercise 3](exercise-3.md) to integrate these ideas.

---

> **AI use:** Follow the module's current GenAI guidance and the lab's
> [Copilot instructions](.github/copilot-instructions.md). This lab
> does not grant permission to have AI complete student implementation work.
> Do not share credentials, tokens or personal data with AI tools.
