# Development progress

**Checkpoint** — Phase 3 in progress · Milestone 3.1 complete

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

- Practise functions, conditional logic and exception handling.
- Implement and test name resolution, connectivity, latency and reporting.
- Review the code, document verified behaviour and complete the learning assessment.

## Known issues and next action

No blocking issues. The banner title and statement endings have been
cleaned up. Adding a final newline to `main.py` remains optional.

Next up is Milestone 3.2 in the current Phase 3 chat, after learner
confirmation. Practise functions, parameters, return values and conditional
logic using the target input. Leave network requests for later phases.
