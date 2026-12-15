# Exercise 3 — Build a reusable catalogue application

The film society wants a terminal catalogue search whose results can also be used by other Python code. Build the search and interface independently, without writing a web API.

**Estimated time:** 40 minutes (5 inspect/predict, 25 implement, 10 verify/explain), plus 15 minutes final review.  
**Work:** Individual  
**Prerequisites:** Exercises 1 and 2, or equivalent practice.  
**Starting point:** Your own lab; `capstone/movie_tools.py` and `capstone/app.py`, supplied loader and six-film dataset.  
**What you will produce:** A reusable genre search and CLI distinguishing a match, a valid empty result and a controlled file failure.

[Back to the lab overview](README.md)

## Learning outcomes

By the end of this exercise, you should be able to:

1. Separate data processing from terminal interaction.
2. Implement filtering, maximum selection and a stable response contract.
3. Verify normal, empty and invalid cases and explain a reusable helper.

## Before you start

### Key idea

A module can expose functions without starting its terminal interface. A main guard controls direct execution: `if __name__ == "__main__": main()` runs `main` when executed, not imported. Keep prompts and prints in the CLI; helpers accept arguments and return data. The supplied loader handles missing files, malformed JSON and a non-list outer value. The six teaching records are trusted after loading; Activity 6 dealt with individual field validation. Data flow: file → decoder/loader → search → structured result → CLI. A loading error stops the search; a valid search with no matches is normal.

### Check your starting environment

Run from the repository root. Follow Getting Started in the [lab overview](README.md). Use your own repository or local copy; Python 3.14 is the teaching version. No databases, packages or services are needed.

Read `capstone/movie_tools.py` and `capstone/app.py`. From the root run `python -c "from capstone.movie_tools import load_movies; print(len(load_movies('data/movies.json')))"`.

**Initial checkpoint:** 6, with no input prompt. `python -m capstone.app` runs the module as a script from the root; before implementation it reports a TODO. If an import fails, check the working directory and file name.

> **Environment help:** See [Using your Cloud Development Codespace](README-codespace.md).

## Part 1 — Guided walkthrough

**Goal:** inspect the loader and identify the module boundary (5 minutes including Part 2).

1. Read the supplied loader; `Path(path).open` reads UTF-8, `json.load` parses, and the specific exceptions become a useful `ValueError`. The `from ... import ...` statement imports a name.
2. Predict what happens when the file is missing and when the list has no matching record. Try `python -c "from capstone.movie_tools import load_movies; print(load_movies('data/movies.json')[0]['title'])"`.
3. Observe the first title. The loader does not prompt or search.

### Checkpoint 1

- **Check:** Run the command.
- **Expected:** Arrival.
- **Explain:** Which stage would fail for invalid JSON?
- **If stuck:** Check the file path; do not change the supplied loader.

## Part 2 — Guided application

**Goal:** plan the helper contracts and normalisation.

In a scratch Python prompt, try `" Drama ".strip().casefold()` and `"Drama".casefold()`. Both give `drama`. Compare `"sci" == "Science Fiction".casefold()`; it is false. `casefold` gives a case-insensitive comparison key; preserve the trimmed original spelling for the returned query. Inspect `movies[0]["genres"]` using the supplied loader. Predict the results for Science Fiction, blank and western before implementing.

### Checkpoint 2

- **Check:** Inspect the six records in data/movies.json.
- **Expected:** Science Fiction: Arrival, The Martian, Moon; blank: six; western: zero.
- **Explain:** Why is substring matching inappropriate for a whole genre?
- **If stuck:** Compare each entire genre string, not the string representation of the list.

## Part 3 — Supported practice

**Goal:** implement two reusable helpers (part of the 25-minute build).

**Requirements:** In `capstone/movie_tools.py`, replace only TODO bodies. `filter_by_genre(movies, genre)` trims and matches an entire genre ignoring case; blank selects all. Return a new list of full records in source order, without mutating the input. `highest_rated(movies)` returns a record with the greatest rating, or `None` when empty; if tied, keep the first in source order. Choose a loop or a suitable built-in approach. Do not print or prompt inside either helper.

For maximum selection, recall an accumulator: when visiting numbers 4, 2, 7, the best-so-far value changes from 4 to 7. Think about how to handle an empty list before choosing a starting best value.

**Suggested milestones:** check a nonempty search, a partial genre (`sci`) and an empty list. In a scratch prompt import and call your helpers with the loaded dataset.

### Checkpoint 3

- **Check:** Call the functions directly, then run `python check_your_work.py 7` as you build.
- **Expected:** Science Fiction highest: The Martian, 8.0. Blank highest: Spirited Away, 8.6. Partial genre: []. The full milestone passes only once Part 4 is complete.
- **Explain:** Why return a record rather than its display string?
- **If stuck:** Trace one record and its list of genres. For maximum selection, track the best record seen so far.

## Part 4 — Partially independent task (required)

**Challenge:** finish the response and the CLI; decide how the caller uses the returned data.

**Your task:** Implement `catalogue_response(movies, genre)` in `movie_tools.py` using your filter. It returns exactly `query` (a dictionary with `genre`: trimmed original text, or `None` if blank), `count` and `results` (full records). Example empty response: `{"query": {"genre": "western"}, "count": 0, "results": []}`. In `capstone/app.py`, complete `main()` using the supplied imports, command-line path and entry-point guard. The supplied `sys.argv` handling lets an optional filename be passed after the module name. The guard uses `SystemExit` with the returned integer status; leave it unchanged.

`input("Enter a value: ")` displays a prompt and returns the typed text. `json.dumps(data, indent=2)` returns readable JSON text, which you can print. Use a narrow `try`/`except ValueError as error` around loading, as in Activity 6. On load failure, print `Catalogue error: ` followed by the message and return 1 without asking for a genre. On success, ask for a genre (blank allowed), print the JSON response, and print `Highest rated: <title> (<rating to one decimal>)` or `No matching movies`. Return 0 on success. Keep terminal interaction out of helpers.

**Acceptance criteria**

- [ ] ` science FICtion ` returns Arrival, The Martian, Moon in order; highest The Martian (8.0).
- [ ] Blank returns six with query.genre null; highest Spirited Away (8.6). `Drama` returns two; `sci` and `western` give count 0 and the normal empty message.
- [ ] Missing file, malformed JSON and non-list JSON are controlled file failures (no traceback, no prompt); input records remain unchanged.
- [ ] Importing the helpers and CLI never prompts; explain a design choice.

**Verify your solution:** run `python -m capstone.app`, enter the genres above one per run. Use `python -m capstone.app missing.json` for a missing file. Create a new scratch file `broken.json` containing only `[` and run `python -m capstone.app broken.json`; repeat with a scratch file containing `{}`. Do not alter `data/movies.json`. Run `python check_your_work.py 7` and then `python check_your_work.py`. Expect 7/7 after all exercises. Use the 10-minute verification budget to record outputs, including one error.

## Finish and reflect

### Core completion checklist

- [ ] I completed the guided walkthrough and explained its result.
- [ ] I completed and checked the guided application.
- [ ] I completed the supported practice and its checkpoint.
- [ ] I completed the partially independent task against its acceptance criteria.
- [ ] I can explain why the final result works.

**Keep as evidence:** both capstone files, one matched response, one empty response, one controlled error and the checker result.

**Reflection (2–3 sentences):** Which function could a future API call without a terminal, and why is a failed load different from an empty search?

**Final 15-minute review:** rerun the skills checker, explain one language difference, one JSON payload that parses but fails validation and one example of import-safe reuse. Revisit the first failing milestone before moving on.

**Save your work:** Save your scripts and notes. Follow the safe saving instructions in the [lab overview](README.md).

## If you get stuck

### Progressive hints

<details>
<summary>Hint 1 — Recall the concept</summary>

A genre matches if any whole string in the list matches the comparison key.

</details>

<details>
<summary>Hint 2 — Narrow the investigation</summary>

Test filtering before response construction; compare `count` with the length of the returned list.

</details>

<details>
<summary>Hint 3 — More specific guidance</summary>

Call the search helper once, then use the result for both JSON output and maximum selection. Catch only the loader error at the CLI boundary.

</details>

### Troubleshooting and recovery

| Problem or symptom | What to check | Safe next step |
| --- | --- | --- |
| Empty result for a known genre | Whitespace and case of both sides | Inspect one comparison, then rerun with Drama. |
| Import prompts for input | Top-level statements | Move interaction into main and preserve the guard. |
| File failure looks like zero results | Where loading failed | Keep the ValueError separate from a successful result. |

**Restart or retry:** Save a copy of the capstone files before restoring a fresh copy; never reset the whole project to fix one helper.

**Minimum catch-up route:** Call the loader, trace one nested genre, finish the filter/response and demonstrate a match, empty result and file error; then complete highest-rated and import checks.

**Accessibility or environment alternative:** Use the local setup option in the README if Codespaces is unavailable. All tasks use text files and terminal output, with no external services after setup.

## Optional extension

Optional: create a scratch dataset with a tied highest rating and a different source order. Explain why the first tied record is chosen. Do not change the canonical dataset.

## What comes next?

Continue to [the movie guessing game homework](homework/homework.md).

---

> **AI use:** Follow the module's current GenAI guidance and the lab's
> [Copilot instructions](.github/copilot-instructions.md). This lab
> does not grant permission to have AI complete student implementation work.
> Do not share credentials, tokens or personal data with AI tools.
