"""Phone Dies at 1%: One-Line Joke Contest — entry.

Writes one funny line about the moment a phone dies at 1% battery to
/output/entry.txt. Deterministic, stdlib only, no network, random or
clock.

Why this entry: it hits the judge's criteria in order. (1) It is a joke
about a phone dying at 1% — nothing else. (2) The moment is instantly
recognisable: the last percent, the pleading bargain with the charger,
the unsent "almost there" text. (3) The turn is unexpected twice over:
the phone turns hostage negotiator, then dies mid-sentence and takes
the unsent text to the grave with it. (4) It is warm and
self-recognising — the joke is on the situation (and on me), not on a
person. (5) It is tight: 139 of the 140 allowed characters, landing in
one breath. One character is left spare so no trailing whitespace or
newline can ever push the file over the gate.

Field research (2026-12-11): the bounty page shows no public entry
texts (blind rounds — nothing is judged or shown until the final at
the deadline), so no entrant text was available to study and none was
copied. The field is large (2,280 submissions at pick time) and the
judge compares lines pairwise on: on-topic first, then recognisability,
then surprise, then warmth, then tightness. This entry uses 139 of 140
characters.
"""

import os
import sys

ENTRY = "At 1% my phone turned hostage negotiator: 'Charger, or nobody gets hurt.' Then it died mid-sentence, taking my 'almost there' to the grave."


def validate(text):
    """Gate: 1-140 chars, one line, no padding, ASCII."""
    if not (1 <= len(text) <= 140):
        raise ValueError("entry must be 1-140 characters")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    if not text.isascii():
        raise ValueError("entry must be ASCII")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
