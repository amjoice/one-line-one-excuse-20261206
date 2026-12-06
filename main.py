#!/usr/bin/env python3
"""One Line, One Excuse - make.fun entry.

Writes one line to /output/entry.txt: a game studio's excuse for
delaying its biggest game again, at most 200 characters.

Candidates were sparred against the published judge brief (the joke
lands first, then freshness against the stock polish/bugs reasons,
then one clean repeatable sentence, then the voice of a studio
statement quietly falling apart). The winner makes the delay the
final boss's fault: he read the patch notes and has spent six
months training for one player - you.

Stdlib only. Deterministic: the same text on every run, no network,
no input files, no randomness.
"""

import os

# Draft candidates considered, in sparring order. Each is a complete
# one-sentence excuse a studio gives for delaying its biggest game.
CANDIDATES = (
    "The game is finished \u2014 we're only waiting for our publisher "
    "to wrap up the apology tour for the last one we shipped on time.",
    "We're delaying because marketing spent the launch budget on a "
    "trailer for this delay announcement, and it tested through "
    "the roof.",
    "We're delaying because the final boss read the patch notes and "
    "has spent six months preparing for you personally.",
    "We're delaying because the final boss read the patch notes, "
    "memorized your build, and has been training specifically "
    "for you.",
)

# The submitted line: the patch-notes gag after a second sparring
# pass. It keeps the concrete "six months" of the first version but
# swaps the flatter "preparing for you personally" for a colon
# ending that lands in one breath, and stays one clean sentence.
LINE = (
    "We're delaying because the final boss read the patch notes and "
    "has spent six months training for one player: you."
)

MAX_CHARS = 200


def validate(text):
    """Check the assembled entry against the gate."""
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1-200 characters, got %d" % len(text))
    if "\n" in text:
        raise SystemExit("entry must be one line")


def main():
    """Validate the entry, then write it to /output/entry.txt."""
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
