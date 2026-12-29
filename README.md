# Network Troubleshooting Toolkit

A Python command-line project for investigating connectivity problems on macOS.

**Status** — Project setup. The diagnostic commands and tests are still to come.
See [development progress](PROGRESS.md) for the current milestone.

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

The first version will use Python 3, the standard library and the macOS
`ping` utility. The goal is to practise writing small functions, handling
network errors and explaining diagnostic results in plain language.

Planned tests will use `unittest`, sample output and simulated failures so
they can run without depending on a public host. Usage instructions and
examples will follow once the corresponding checks work.
