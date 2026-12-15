# Homework — Build a movie guessing game

Reuse the film society's local catalogue to make a terminal game. A host searches for a film without showing its title to the player. The player sees clues and has three guesses. This consolidates data processing, input validation, functions and loops without a web framework.

**Time:** 60 minutes (5 predict, 30 implement, 15 test and repair, 10 record evidence).  
**Work:** Individual, formative.  
**Starting point:** the completed lab, supplied loader and `homework/homework_starter.py`.  
**Output:** a playable one-round game and evidence from tests.

[Back to lab overview](../README.md)

## Before you start

From the root, run `python setup_check.py` and `python check_homework.py`. The untouched homework is expected to report 0/3. The loader supplied in Exercise 3 reads the same six records; your homework need not depend on completed search helpers. No packages or external services are needed.

## 1. Predict and plan

The host chooses a title substring and a maximum number of candidates. A blank search matches all. From the resulting list choose the **first** record as the secret film; this deterministic rule makes testing repeatable. The player is shown the release year and director, not the title. Take turns as host and player; the player should not look at the host's input.

Predict the first candidate for `"moon"` with limit `"1"`, and for a blank query with limit `"2"`. Why must filtering happen before limiting? A slice such as `items[:2]` returns at most the first two items. For three attempts, `range(1, 4)` visits 1, 2 and 3; `break` leaves a loop early. You can use an early return from `main` instead.

## 2. Implement the game helpers

In `homework_starter.py` implement:

- `search_titles(movies, query, limit_text)`: strip the query, match a title substring ignoring case, blank matches all. Convert limit text with `int()`; conversion errors raise `ValueError` with a message containing "whole number"; values outside 1–20 inclusive raise `ValueError` with a message containing "1 to 20". Filter before slicing. Preserve order and source records. Return exactly `{"query": trimmed_original_text, "count": number_returned, "results": full_records}`.
- `check_guess(movie, guess)`: return a Boolean. Compare the complete title ignoring case and outer whitespace; partial guesses do not win. A blank guess is incorrect.

Run `python check_homework.py` for feedback. Keep helpers free of input and printing.

## 3. Connect the interface

Complete `main()` using the provided loader. Run it with `python -m homework.homework_starter` from the repository root.

1. Load `data/movies.json`. If loading fails, print a useful message and return 1.
2. Ask the host for a title substring and limit (text), in that order. If the search raises a validation error, print its message and return 1 without starting a round. If no candidates match, print `No matching movies` and return 0.
3. Choose the first returned record. Display its year and director as clues, without revealing its title.
4. Ask for up to three guesses. Each input, including a blank guess, uses one attempt. On a correct guess, print `Correct!` and return 0 immediately. After each incorrect guess print `Incorrect`. If all three fail, print `The movie was: <title>` and return 0. Keep the prompt and display in the CLI.

Example: a host searches for `moon` with limit 1. The player sees 2009 and Duncan Jones. A guess of ` MOON ` wins; `moo` does not. Choose how you structure the loop; do not hardcode the secret title. The host search may be visible in terminal history; this is a local learning exercise, not a secure multiplayer game.

## 4. Verify and reflect

| Case | Expected behaviour |
| --- | --- |
| moon / 1 | Moon is the only candidate |
| blank / 2 | Arrival and Spirited Away |
| ARR with surrounding spaces / 5 | Arrival; query is ARR |
| zzz / 5 | count 0, results [] |
| five, 0 or 21 as limit | controlled conversion or range error |
| correct first guess | wins immediately |
| three incorrect guesses | title revealed only at the end |

Run `python check_homework.py` (three groups: matching/guess rules, limiting, rejection and CLI). Write at least three of your own checks in a scratch file or Python prompt, covering a limit boundary, a difficult match and a rejected input. `assert actual == expected` fails with AssertionError when the condition is false. Predict each expected result before running. Do not edit the supplied checker to hide failures.

**Bring to the review:** one successful game transcript, one useful error, your three checks, one justified implementation choice and one remaining question. Save your own files as described in the lab README. If short on time, finish the helper contracts and one complete round, then use the first failing check to recover.

## If you get stuck

- Recall the difference between a full-string equality comparison and substring membership (`in`).
- Inspect the number of records before and after slicing. A limit should restrict the matches, not the original catalogue.
- Test the guess helper with one record before wiring the loop. Read the last traceback line if a helper fails. The starter's TODO exception means that operation is not implemented.
- If Codespaces is unavailable, use the local setup in the README. Preserve your edits before restoring any starter file.

**Optional extension:** after the core tests pass, try random selection from the matching candidates using `random.choice` from the standard library. It selects one item from a nonempty sequence. Use a separate scratch copy and keep the deterministic core for the checker. Do not add networking or an API.

> **AI use:** Follow the module guidance and [Copilot instructions](../.github/copilot-instructions.md). Write your own application implementation. Do not share credentials or personal data.
