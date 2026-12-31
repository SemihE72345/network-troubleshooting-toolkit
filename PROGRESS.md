# Development progress

**Checkpoint** — Phase 3 complete · Next up is Phase 4, Milestone 4.1

## Completed

- Phase 1 — Defined the four checks, scope and acceptance criteria. Practised
  distinguishing name resolution, ICMP reachability and service availability.
- Milestone 2.1 — Verified Python 3, Git and the VS Code terminal launcher on
  macOS. Confirmed installation of the Python and Pylance extensions.
- Milestone 2.2 — Initialised Git on `main`, created a local
  virtual environment and verified imports of `socket`, `subprocess` and
  `unittest`. Checked that Git excludes local files and generated output.
  Connected the public GitHub repository as `origin`.
- Milestone 2.3 — Ran `python3 main.py` in the project virtual environment
  with Python 3.9.6. The script printed the five-line version 0.1 banner,
  exited successfully and wrote nothing to standard error.
- Milestone 3.1 — Added a prompt for a network target, trimmed surrounding
  whitespace and displayed either the cleaned target or an error for empty
  input. Verified seven cases with Python 3.9.6 in the project virtual
  environment. A hostname, IPv4 address, `localhost`, padded hostname,
  empty line, five spaces and `hello world` all produced the expected output
  and exited with status 0. No network requests were made.
- Milestone 3.2 — Moved whitespace trimming into `process_target(raw)`.
  The function returns a string. The CLI handles input, checks the returned
  value and displays the result. All seven regression cases matched the
  previous version on Python 3.9.6. Five direct calls in the debugger also
  returned the expected strings before the CLI prompt ran.
- Milestone 3.3 — Handled `KeyboardInterrupt` and `EOFError` around
  `input()`. The `try` statement's `else` block runs target processing and
  validation only after the prompt returns a string. All nine cases passed
  on Python 3.9.6. The seven earlier cases matched Milestone 3.2, and
  Ctrl+C and Ctrl+D each produced one message and exited with status 0
  without a traceback. Redirecting input from `/dev/null` also confirmed
  the end-of-file path.

## Decisions

- Keep the application local to macOS and use the Python standard library.
- Keep the command-line flow in `main.py`. Future diagnostic functions will
  live in `diagnostics.py` and automated tests in `tests/`.
- Write the application and tests as guided exercises. Use standalone Codex
  for review, documentation and Git maintenance.
- Keep the virtual environment local and exclude generated files from Git.

## Learning workflow

Phases 1 and 2 share a session. From Phase 3, start a new chat for each
phase in this project. At each handover, read this file, check the working
tree and Git status, and inspect relevant code and test results.

The learner writes the Python application and tests. Explain each concept
before the exercise, offer progressively more specific hints and review the
learner's saved work. Verify each milestone, update this log and pause for
confirmation before moving on.

## Remaining work

- Implement and test name resolution, connectivity, latency and reporting.
- Review the code, document verified behaviour and complete the learning assessment.

## Known issues and next action

No blocking issues. Version 0.1 checks only for empty input and sends no
network requests. Importing `main.py` runs the interactive prompt, so keep
reusable diagnostic functions in `diagnostics.py` when Phase 4 begins.

Start Phase 4 in a new chat. Use Python's `socket` module for hostname
resolution, report lookup errors and skip lookups for numeric IP addresses.
Leave connectivity and response-time checks for later phases.
