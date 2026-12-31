# Network Troubleshooting Toolkit

A Python command-line project for investigating connectivity problems on macOS.

**Version 0.1** prompts for a hostname or IP address, trims surrounding
whitespace and displays the result. It checks only for empty input.
It does not validate the address format or send network requests.
See [development progress](PROGRESS.md) for the current milestone.

## Run the current version

From the project directory on macOS, run the following command with Python 3.
No third-party packages are required.

```sh
python3 main.py
```

```text
====================================
   NETWORK TROUBLESHOOTING TOOLKIT
====================================
Welcome to the Network Troubleshooting Toolkit
Version 0.1

Enter a hostname or IP address: intranet.example.com
Network target: intranet.example.com
```

If you press Enter without typing anything or enter only whitespace, the
tool prints `Error: Network target cannot be empty.` and exits.

At the prompt, press **Ctrl+C** to cancel or **Ctrl+D** on an empty line
to end input. In either case the tool explains why it stopped and exits
without processing a target or displaying a traceback.

## The support question

An employee can browse other websites but can't open the company intranet.
Can their Mac resolve the intranet hostname? Does the destination reply to
ping? If it replies, how long does the round trip take?

Each answer narrows the investigation. A successful lookup gives the Mac an
address to try. A missing ping reply leaves several possibilities open,
including ICMP filtering. Neither check establishes whether the website works.

## Planned checks

| Check | What the report will show |
| --- | --- |
| Name resolution | Addresses returned for a hostname, a lookup error, or a skipped lookup for a numeric IP address |
| Connectivity | Whether the destination replied to a short, time-limited ping test |
| Round-trip time | Average latency in milliseconds when measured, or “Unavailable” |
| Summary | Which checks ran, which failed and which were skipped |

## Development approach

In `main.py`, `process_target(raw)` returns the trimmed string. The CLI
handles the prompt, checks for an empty result and displays the response.

Planned diagnostics will use Python's standard library and the macOS
`ping` utility. The goal is to practise writing small functions, handling
network errors and explaining diagnostic results in plain language.

Planned tests will use `unittest`, sample output and simulated failures so
they can run without depending on a public host.
