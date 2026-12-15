# Lab - Introduction to Python

Practise Python programming for API development by building a small offline film catalogue. Start with familiar programming concepts and progress to reusable functions, JSON processing, validation and an independent command-line application. No web framework, network service or third-party package is needed.

**Time**: 4 hours including a 15-minute break; 60 minutes homework  
**Prerequisites**: Variables, conditions, loops and functions in another programming language; no previous Python required.

[skip to exercises](#exercises)

---

### Learning Objectives
- Apply Python expressions, conversion, selection and iteration.
- Transform nested collections using functions with explicit return values.
- Read, write and validate JSON data and handle expected failures.
- Organise and verify reusable Python logic independently of a command-line interface.

---

## Getting Started

<details>
<summary>Option if starting from the template repo</summary>
This lab is already prepared from the template. Open your lecturer-issued student repository. If you have not been issued one, fork this lab into your own account if permitted, or download a copy for local work. Do not edit the shared teaching repository.
</details>

### Option 1: GitHub Codespace (Recommended)
1. Open your lab repository on GitHub.
2. Click Code → Codespaces → Create codespace on main.
3. Wait for the environment to start.
4. Verify you are at the repository root.
5. Follow the exercise instructions in this README.

### Option 2: Local Setup (Clone)
<details>
<summary>Before starting, ensure you have the required tools installed.</summary>
- Runtime: Python 3.14 (check with `python --version`). On Windows, `py -3.14 --version` is an alternative.
- Database: none.
- Other tools: Git for cloning, VS Code or another editor, and a terminal. A downloaded ZIP of your student repository is an alternative to cloning; extract it before opening the folder.
- Environment variables: none. No API keys or package installation.
</details>

1. Clone your student repository.
2. Confirm you are at the repository root.
3. Open the folder in VS Code.
4. Follow the exercise instructions in this README.

---

## Exercises

1. [Exercise 1 — Work with Python fundamentals](exercise-1.md): setup, values, control flow and collections (95 minutes).
2. [Exercise 2 — Process and validate structured data](exercise-2.md): functions, JSON and exceptions (75 minutes of work; take a 15-minute break after functions).
3. [Exercise 3 — Build a reusable catalogue application](exercise-3.md): independent implementation and verification (40 minutes).

Allow a final 15 minutes for the skills check and reflection at the end of Exercise 3.

★ [Homework — Build a movie guessing game](homework/homework.md): transfer the catalogue skills to a game (60 minutes).

---

### How the catalogue processes data

```mermaid
flowchart LR
    A[JSON text] --> B[Parse]
    B -->|Valid syntax| C[Check application fields]
    B -->|Malformed text| E[Decode error]
    C -->|Valid fields| D[Process data]
    C -->|Broken rule| F[Validation error]
    D --> G[Result: zero or more matches]
```

Parsing checks JSON syntax; validation checks application rules. A valid search with no matches is not an error. Activity 6 practises field validation; Exercise 3 supplies a loader and trusts the fields of the six teaching records after loading the list. File failures stop the search.

---

## General Tips
- **Predict, run, explain, practise, check:** record a prediction before running, compare the observation and explain one correction.
- **Interpreter:** Codespaces uses the configured Python; no extra environment is needed. Locally, select Python 3.14 in your editor. If you want isolation, create a virtual environment with `python -m venv .venv` (or `py -3.14 -m venv .venv` on Windows). Use `.venv/bin/python` on macOS/Linux or `.venv\Scripts\python.exe` on Windows instead of `python` in the commands. Select that same interpreter in VS Code.
- **Feedback:** from the repository root, run `python setup_check.py`, then `python check_your_work.py`. The untouched starter is expected to report READY on Python 3.14 and 0/7 milestones. A failure marked TODO means work is not yet done. Use `python check_your_work.py 1` to run just milestone 1 (replace the number with 2–7). Do not change the checker to make it pass.
- **Save:** keep your own notes and save files regularly. If using your own GitHub repository, use VS Code Source Control to stage your own changed files, enter a descriptive commit message, commit and push/sync to your repository. Never push to the shared lab; avoid committing `.venv`, `__pycache__` or scratch output.

---

## Submitting Your Work
This is formative practice. Retain your completed scripts, checker output and a short explanation of one correction. Bring the homework evidence to the review session. No summative submission is required by this lab.

---

> **AI use notice**: Follow the module guidance and [Copilot instructions](.github/copilot-instructions.md). AI may explain concepts, diagnose errors and help with tests within those rules; implement the application yourself. Never share secrets.

Spot any issues? Please [submit an issue](https://github.com/SERC-Fd-Cloud-Dev/Lab---Introduction-to-Python/issues) or [pull request](https://github.com/SERC-Fd-Cloud-Dev/Lab---Introduction-to-Python/pulls).
