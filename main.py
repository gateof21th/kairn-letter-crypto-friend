#!/usr/bin/env python3
"""Build a short letter to a friend after their first crypto mistake.

The letter is assembled from named parts so each beat -- the feeling,
the one lesson, the encouragement -- can be revised on its own. The
finished text is validated against the competition gate (1-700
characters, not only whitespace) before it is written.
"""

from pathlib import Path

# Revision 3: revision 2 was 742 characters. Polish while cutting:
# drop the repeated "buy", sharpen "not a plan" to "No plan", and
# land just under the cap with the Saturday invitation intact.
# (First polish pass measured 701; one word lighter below.)
OPENING = (
    "Hey — I know that hollow feeling after a first buy goes red: "
    "reopening the app, hoping the number changed its mind. "
    "Don't let anyone laugh the sting off."
)

CONFESSION = (
    "I did the same: bought because the group chat was shouting, "
    "not because I understood it. It felt less like losing money "
    "than being found out."
)

LESSON = (
    "The rule I kept: never buy in the hour you hear of "
    "something. Sleep on it, then write three lines — why you'd "
    "buy, what would prove you wrong, and what you could lose "
    "and still sleep. Can't write them? No plan, just a pulse."
)

CLOSE = (
    "You're not bad at this; you're early, and this was cheap "
    "tuition — others pay far more, later. Come by Saturday: "
    "tea first, no charts for an hour, then we decide slowly.\n"
    "\n"
    "— me"
)

PARTS = [OPENING, CONFESSION, LESSON, CLOSE]


def build_letter() -> str:
    """Join the named parts into the finished letter."""
    return "\n\n".join(PARTS) + "\n"


def validate(letter: str) -> None:
    """Enforce the gate: 1-700 characters, not only whitespace."""
    if not letter.strip():
        raise ValueError("letter is only whitespace")
    if not 1 <= len(letter) <= 700:
        raise ValueError(f"letter is {len(letter)} characters; must be 1-700")


def main() -> None:
    letter = build_letter()
    validate(letter)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(letter, encoding="utf-8")
    print(f"wrote {len(letter)} characters to {output}")


if __name__ == "__main__":
    main()
