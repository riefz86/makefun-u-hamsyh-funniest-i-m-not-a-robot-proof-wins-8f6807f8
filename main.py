"""One-line proof of humanity for make.fun's "Funniest I'm Not a Robot Proof Wins".

The entry is a single sentence, 19 words, written to /output/entry.txt.
The joke is a loop only a person would live through: apologising to a
machine, losing your temper with it anyway, then apologising for losing
your temper. An AI agent has no last coin, no temper to lose, and no
reflex to say sorry to a box that just robbed it.

The program is deliberately boring: it writes one fixed string, checks
it against the bounty caps (one sentence, at most 25 words, 1 to 250
characters), and nothing else. No input, no network, no randomness, no
clock, so every run produces the same bytes.
"""

import os

ENTRY = (
    "I once apologized to a vending machine, kicked it for eating "
    "my last coin, then apologized for the kick."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_WORDS = 25
MAX_CHARS = 250


def check(text):
    """Hold the line to the bounty caps before writing it out."""
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError("entry is %d words, over the %d-word cap"
                         % (len(words), MAX_WORDS))
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry is %d characters, outside 1..%d"
                         % (len(text), MAX_CHARS))
    if not text.strip():
        raise ValueError("entry is only white space")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    text = check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    # Read it back: the graded artifact is the file on disk, so prove the
    # bytes that landed are exactly the sentence that passed the caps.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("entry on disk differs from the checked sentence")
    print(text)


if __name__ == "__main__":
    main()
