"""Wallet Horoscopes for Next Week — make.fun entry.

Reads the one-line horoscope from entry.txt and writes it to
/output/entry.txt, where the sealed scorer reads it.
"""

import os
import sys


def load_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        return f.read().strip()


def validate_entry(text):
    """Check the sealed scorer's gate: 1-140 chars, one line, <=20 words."""
    words = text.split()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert "\n" not in text, "entry must be a single line"
    assert len(words) <= 20, f"entry is {len(words)} words, cap is 20"
    assert text.strip(), "entry must not be only whitespace"
    return len(words)


def main():
    text = load_entry()
    word_count = validate_entry(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"[wallet-horoscopes] wrote {len(text)} chars, {word_count} words to /output/entry.txt")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
