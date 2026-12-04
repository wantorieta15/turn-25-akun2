"""Turn $25 into more in 7 days: one line.

Writes the one-line entry to the output directory named by
MAKEFUN_OUTPUT_DIR (default /output). Pure standard library.
"""

import os
import re

SENTENCE_END = re.compile(r"\.(?=\s+[A-Z]|\s*$)")

SENTENCES = [
    "Staked $25 on Solana at 9:41 p.m. Monday.",
    "Quest rewards paid $11.40 by Thursday.",
    "Airdrop landed Friday: $25 became $61.20 in seven days.",
]


def build_entry():
    """Join the staccato sentences into the single one-line entry."""
    return " ".join(SENTENCES)


ENTRY = build_entry()


def count_sentences(text):
    """Count sentence-ending periods.

    Ignores the dots in 'p.m.' and the decimal points in $11.40/$61.20:
    a sentence ends at a period followed by a space plus a capital
    letter, or by the end of the string.
    """
    scrubbed = text.replace("p.m.", "pm").replace("a.m.", "am")
    return len(SENTENCE_END.findall(scrubbed))


def validate_entry(text):
    """The bounty wants 94-146 chars, 2-3 short sentences, punch last."""
    if not 94 <= len(text) <= 146:
        raise ValueError("entry is %d chars, want 94-146" % len(text))
    if not 2 <= count_sentences(text) <= 3:
        raise ValueError("entry needs 2-3 sentences")
    if text.count("\u2014") > 1:
        raise ValueError("at most one em-dash")
    return text


def main():
    entry = validate_entry(build_entry())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
