"""Emit the midnight pantry recipe card as the competition entry.

Why this recipe works, in my own words:

Everything comes from a cupboard or a freezer, so it can be made
at midnight without a shop run.  The whole dish hinges on one
ratio: 25 grams of peanut butter loosened with about 60 millilitres
of hot noodle water.  That hot, starchy water is the trick - cold
water makes peanut sauce seize into clumps, while hot water melts
it into a glossy sauce, roughly the consistency of thin tahini,
that clings to every strand instead of pooling in the bowl.

The flavour balance is deliberate: soy for salt, vinegar for
brightness, chili for heat, a little sugar to round the edges,
and garlic underneath it all.  Frozen peas go in for the last
minute of boiling so they stay sweet and green, and they make a
packet of instant noodles feel like an actual meal.  Reserving
extra noodle water and splashing it in 15 millilitres at a time
gives control over the final consistency, and a short rest off
the heat lets the sauce settle onto the noodles before eating.
"""

import os

# The card is assembled line by line so each line stays short,
# readable, and easy to audit against the reasoning above.
LINES = [
    "MIDNIGHT CHILI-PEANUT NOODLES (1 bowl, 8 min)",
    (
        "Cupboard: 85g instant noodles (discard soup packet), "
        "25g peanut butter, 15ml soy sauce, "
        "10ml rice/black vinegar, "
        "5ml chili oil or 1/2 tsp chili flakes, "
        "5g sugar, 60g frozen peas, "
        "1 garlic clove or 1/2 tsp garlic powder."
    ),
    (
        "Sauce: whisk peanut butter, soy, vinegar, chili, sugar "
        "and garlic with 60ml hot noodle water until glossy, "
        "like thin tahini."
    ),
    "1) Boil noodles 2 min; add peas for final 60 sec. Reserve 120ml water, drain.",
    (
        "2) Return pan to low heat. Add noodles, peas and sauce; "
        "toss 45-60 sec, splashing in reserved water 15ml at a time "
        "until every strand shines and sauce clings, not pools."
    ),
    "3) Rest 30 sec off heat; toss once more. Eat straight from the bowl.",
    (
        "Pro tip: never add cold water to peanut sauce - it seizes "
        "into clumps. Hot starchy noodle water melts it silky and "
        "helps it grip."
    ),
]

ENTRY = "\n".join(LINES) + "\n"


def main() -> None:
    """Write ENTRY to /output/entry.txt with plain readable permissions."""
    assert ENTRY.strip(), "entry must not be empty"
    assert ENTRY.endswith("\n"), "entry should end with a newline"
    # Cheap sanity check: the card must keep its title and its key ratio.
    assert ENTRY.startswith("MIDNIGHT") and "25g peanut butter" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # Only the file itself gets chmodded, never the /output directory.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
