# Exercise 1 — Work with Python fundamentals

A film society keeps records for its screenings. Begin with the Python spelling of familiar programming ideas, then use collections to inspect its catalogue. These skills let later applications process structured data.

**Estimated time:** 95 minutes (15 setup, 25 values, 25 control flow, 30 collections)  
**Work:** Individual  
**Prerequisites:** General programming concepts in another language.  
**Starting point:** Your own lab repository, main branch after lecturer release, `setup_check.py`, `data/movies.json`, `exercise_01_basics.py`, `exercise_02_control_flow.py` and `exercise_03_collections.py`.  
**What you will produce:** Three completed scripts, boundary predictions and three passing milestones.

[Back to the lab overview](README.md)

## Learning outcomes

By the end of this exercise, you should be able to:

1. Convert and format values without losing their original meaning.
2. Trace and apply selection and iteration.
3. Retrieve nested fields and produce summaries and genre counts.

## Before you start

### Key idea

Python's interpreter executes code. Names refer to typed values; quotes make text, `True` and `False` are Booleans, and `None` means no value. Use `=` to assign and `==` to compare. Indentation (four spaces per level) groups statements after a colon. A list holds ordered items; a dictionary holds named fields. The six local film records are supplied in JSON; for now the demo code reads them for you. A function is a named operation: `def double(number: int) -> int:` followed by an indented `return number * 2` defines a helper. Calling `double(3)` produces 6. The signatures in the starter tell you what to pass and return. Replace only the `raise NotImplementedError(...)` line with your own code inside each function. `return` hands a value to a caller; `print` displays it. Do not change the checker.

### Check your starting environment

Run from the repository root. Follow Getting Started in the [lab overview](README.md). Use your own repository or local copy; Python 3.14 is the teaching version. No databases, packages or services are needed.

1. Check `python --version` and run `python setup_check.py`. The latter checks the selected interpreter and local data.
2. Open the three starter scripts and the JSON file in your editor.
3. Run `python check_your_work.py`.

**Initial checkpoint:** expect READY and 0/7 on the untouched starter (if using Python 3.14). This confirms the data and checker are accessible; TODO failures mean work is not yet done. If Python cannot locate a file, open the folder containing README.md.

> **Environment help:** See [Using your Cloud Development Codespace](README-codespace.md).

## Part 1 — Guided walkthrough

**Goal:** distinguish expression values, types and display.

1. In the terminal type `python`. Predict `2 + 3`, enter it and observe `5`. Enter `exit()` to return to the shell. A script needs an explicit `print()`.
2. Create `practice.py` in your working folder (not a required submission file). Type the following and run `python practice.py`.

```python
year = "2016"
print(type(year).__name__)
print(int(year) + 1)
print(year == 2016)
```

3. Predict before running. `int()` produces an integer without reassigning `year`. `type(...).__name__` names the type. Compare with `year = 2016`.

### Checkpoint 1

- **Check:** Run the scratch script.
- **Expected:** `str`, `2017`, `False` on separate lines.
- **Explain:** Why does the comparison remain false?
- **If stuck:** Check whether quotes surround the original value.

A second model: `price = float("6.5")`; `print(f"Ticket £{price:.2f}")` displays `Ticket £6.50`. `float()` converts text; `:.2f` controls display only. `"  Screen B  ".strip()` removes outside spaces. `.title()` applies title case; use it only when the input rule calls for it.

## Part 2 — Guided application

**Goal:** apply these operations to a movie label.

### Activity 1 — Values and formatting

Open `exercise_01_basics.py`. In `describe_movie`, assign a cleaned title (strip then title-case), convert year text with `int`, and create a Boolean for rating at least 7.5. Create a label using an f-string with one decimal place. Return a dictionary with keys `title`, `year`, `highly_rated`, `summary`. A dictionary literal uses braces and named keys: `{"room": "A", "open": True}`. Do not round the stored rating. Run the starter script to display the result after implementation.

### Checkpoint 2

- **Check:** `python exercise_01_basics.py` and `python check_your_work.py 1`
- **Expected:** Summary `Arrival (2016) - 7.9/10`, integer 2016, highly rated True; milestone 1 passes.
- **Explain:** Which operation creates text rather than a number?
- **If stuck:** Inspect intermediate values with `print(type(value).__name__)`. Remove diagnostic prints when finished.

## Part 3 — Supported practice

**Goal:** classify ratings and accumulate selected titles in source order.

### Activity 2 — Control flow

Model a branch:

```python
seats = 0
if seats == 0:
    state = "full"
elif seats <= 4:
    state = "last few"
else:
    state = "available"
print(state)
```

Only the first true branch runs. Predict the output at 0, 4 and 5. Model a loop:

```python
open_rooms = []
for room in [{"name": "A", "seats": 2}, {"name": "B", "seats": 0}]:
    if room["seats"] > 0:
        open_rooms.append(room["name"])
print(open_rooms)
```

The result is `['A']`. Each iteration selects one dictionary and reads a named field. Placing list initialisation inside the loop loses earlier matches.

**Requirements:** edit `exercise_02_control_flow.py`. `rating_band` returns `excellent` from 8.0, `good` from 6.0 to below 8.0, otherwise `mixed`. `available_titles` takes a list of film dictionaries and returns a new list of titles with `available` true, in order. Use a loop and condition, not fixed titles. The demo supplies the first four records using `movies[:4]` (a slice selecting positions 0–3). Do not mutate the source.

**Suggested milestones:** check the cut-offs first, then trace the accumulator after each of four records.

### Checkpoint 3

- **Check:** `python exercise_02_control_flow.py` and `python check_your_work.py 2`
- **Expected:** 5.9/6.0/7.9/8.0 → mixed/good/good/excellent; Arrival, Spirited Away, The Martian.
- **Explain:** Why must the higher threshold be tested first?
- **If stuck:** Check indentation and that your list is created before the loop.

## Part 4 — Partially independent task (required)

**Challenge:** inspect structured records and summarise a catalogue without modifying it.

### Activity 3 — Nested collections

A nested lookup follows each container in turn. For `show = {"film": {"title": "Moon"}, "rooms": ["Studio", "Main"]}`, `show["film"]["title"]` is `Moon` and `show["rooms"][1]` is `Main`. A required key uses brackets; `show.get("time", "unknown")` supplies a fallback only when the key is missing. When counting, use the same key repeatedly:

```python
counts = {}
for colour in ["red", "blue", "red"]:
    counts[colour] = counts.get(colour, 0) + 1
print(counts)
```

The result is `{'red': 2, 'blue': 1}`. The default 0 is used only for a new key. An ID is a field, not a list position.

**Your task:** in `exercise_03_collections.py`, return the nested director from `director_name`, the optional runtime from `runtime_or_unknown`, one `title (year)` string per film from `summaries`, and a dictionary counting all genres from `genre_counts`. Each film may contribute to multiple genres; choose nested loops or a readable equivalent. Use a fresh result collection. A present `None` runtime stays `None`.

**Acceptance criteria**

- [ ] Arrival's director is Denis Villeneuve; its absent runtime gives `unknown`.
- [ ] Summaries of the first three records preserve order; Drama occurs twice.
- [ ] An empty list produces empty summaries and counts; source data is unchanged.
- [ ] Explain how your accumulator handles a genre seen for the first time.

**Verify your solution:** `python exercise_03_collections.py` and `python check_your_work.py 3`. Milestone 3 should pass; after all three scripts, 3/7 should pass. Use the hints before asking for implementation help.

## Finish and reflect

### Core completion checklist

- [ ] I completed the guided walkthrough and explained its result.
- [ ] I completed and checked the guided application.
- [ ] I completed the supported practice and its checkpoint.
- [ ] I completed the partially independent task against its acceptance criteria.
- [ ] I can explain why the final result works.

**Keep as evidence:** your three scripts, four boundary predictions, the output of milestones 1–3 and one nested lookup explanation.

**Reflection (2–3 sentences):** Explain one difference from a language you know and why building a new result list is useful.

**Save your work:** Save your scripts and notes. Follow the safe saving instructions in the [lab overview](README.md).

## If you get stuck

### Progressive hints

<details>
<summary>Hint 1 — Recall the concept</summary>

A conversion or string method returns a new value. Assign it before using it.

</details>

<details>
<summary>Hint 2 — Narrow the investigation</summary>

Print one film dictionary, then its `credits` value. Inspect which container holds `director`.

</details>

<details>
<summary>Hint 3 — More specific guidance</summary>

Count each genre in each film; when the count key is missing, start at zero before adding one.

</details>

### Troubleshooting and recovery

| Problem or symptom | What to check | Safe next step |
| --- | --- | --- |
| `IndentationError` | Colon and four spaces | Correct only the affected block and rerun. |
| `KeyError` | Field name and nesting | Inspect one dictionary's keys; use get only for optional fields. |
| TODO failure | Function still raises NotImplementedError | Replace that placeholder with your own implementation. |

**Restart or retry:** Save a copy of the affected script before restoring a fresh copy from your original lab checkout. Do not reset unrelated work.

**Minimum catch-up route:** Complete the conversion, one boundary trace and the nested director lookup, then finish milestones 1–3 before continuing.

**Accessibility or environment alternative:** Use the local setup option in the README if Codespaces is unavailable. All tasks use text files and terminal output, with no external services after setup.

## Optional extension

Optional: add a scratch check for a present runtime of `None`; explain why `get` does not replace it.

## What comes next?

Continue to [Exercise 2](exercise-2.md) for functions, JSON and validation.

---

> **AI use:** Follow the module's current GenAI guidance and the lab's
> [Copilot instructions](.github/copilot-instructions.md). This lab
> does not grant permission to have AI complete student implementation work.
> Do not share credentials, tokens or personal data with AI tools.
