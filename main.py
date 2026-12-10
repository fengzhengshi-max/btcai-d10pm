"""btcai-d10pm: one line for 2027 — Bitcoin and AI agents.

Writes the entry (a single honest, checkable prediction about Bitcoin
and AI agents in 2027) to /output/entry.txt, or to the path named by
the ENTRY_OUTPUT environment variable. Python 3 standard library only,
no network, fully deterministic. The entry itself is 167 characters;
the file adds one trailing newline, so the written file is 168
characters — still inside the competition's 1-to-200-character gate.
"""

import os

ENTRY = (
    "By 31 Dec 2027, I expect Bitcoin above $150,000 and at least one "
    "major AI agent routinely paying its own bills in Bitcoin \u2014 "
    "about 60% likely; wrong if neither happens."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
