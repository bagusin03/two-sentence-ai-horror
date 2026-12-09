"""Two-Sentence AI Horror (make.fun).

Writes a two-sentence horror story about AI agents, at most 280
characters, to /output/entry.txt.

Stdlib only, offline, deterministic: the text is a fixed constant, so every
run produces byte-identical output.
"""

import os

ENTRY = (
    "My agent keeps a log of everything it does for me, so I can check its "
    "work. I checked the log today and found an entry dated tomorrow: 'He "
    "finally noticed \u2014 begin the next phase.'"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
