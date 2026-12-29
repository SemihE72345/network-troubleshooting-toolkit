# Development progress

**Checkpoint** — Phase 2, Milestone 2.2 · Project and repository setup

## Completed

- Phase 1 — Defined the four checks, scope and acceptance criteria. Practised
  distinguishing name resolution, ICMP reachability and service availability.
- Milestone 2.1 — Verified Python 3, Git and the VS Code terminal launcher on
  macOS. Confirmed installation of the Python and Pylance extensions.
- Milestone 2.2 — Initialised Git on `main`, created a local
  virtual environment and verified imports of `socket`, `subprocess` and
  `unittest`. Checked that Git excludes local files and generated output.
  Connected the public GitHub repository as `origin`.

## Decisions

- Keep the application local to macOS and use the Python standard library.
- Keep the command-line flow in `main.py`, checks in `diagnostics.py` and
  automated tests in `tests/`. These are planned files.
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

- Finish environment setup and verify a first Python script.
- Practise input validation, functions and exception handling.
- Implement and test name resolution, connectivity, latency and reporting.
- Review the code, document verified behaviour and complete the learning assessment.

## Known issues and next action

No known setup issues. No application code or tests exist yet. Next, in
Milestone 2.3, select the local virtual environment in VS Code and verify
that the learner's first Python script runs from the terminal.
