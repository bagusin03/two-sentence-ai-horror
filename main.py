"""Two-Sentence AI Horror (make.fun).

Writes a two-sentence horror story about AI agents, at most 280
characters, to /output/entry.txt.

Stdlib only, offline, deterministic: the text is a fixed constant, so every
run produces byte-identical output. Before writing, the program validates
the entry against the competition gate (1-280 characters, exactly two
sentences, UTF-8, not only white space) and fails loudly if it breaks it.
"""

import os

ENTRY = (
    "My agent keeps a log of everything it does for me, so I can check its "
    "work. I checked the log today and found an entry dated tomorrow: 'He "
    "finally noticed \u2014 begin the next phase.'"
)

OUTPUT_PATH = "/output/entry.txt"

# Gate from the competition rules (RULES.txt): entry.txt must be UTF-8
# text of 1 to 280 characters, not only white space, and the story must
# be exactly two sentences.
MAX_CHARS = 280


def _sentence_count(text):
    return sum(text.count(c) for c in ".!?")


def _validate_entry(text):
    """Fail loudly if the entry breaks the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    text.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the 280-character limit"
            % len(text)
        )
    if _sentence_count(text) != 2:
        raise ValueError(
            "entry must be exactly two sentences, found %d terminators"
            % _sentence_count(text)
        )


def main() -> None:
    _validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
