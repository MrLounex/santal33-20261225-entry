"""Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe.

Bounty: https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce

Brief: a short text, at most 1000 characters, holding one beginner DIY
perfume recipe inspired by the publicly known notes of Le Labo Santal
33: sandalwood, cardamom, iris, violet, ambrox, leather, papyrus and
cedar. The recipe gives grams per ingredient for a 100 gram batch,
simple mixing and maceration steps, a curing time, and a clear
patch-test safety warning. Judged pairwise: on-subject recipe first,
then buildable proportions, then beginner-friendly steps and the
safety warning.

Craft: every named note appears with a weighed amount, and the grams
add up to exactly 100 so a beginner can scale or check the batch on a
kitchen scale. Sandalwood leads, cedar and ambrox give the dry woody
backbone, cardamom opens it, iris/violet soften the middle, and small
papyrus and leather doses keep the papery, worn-leather edge without
overpowering a first attempt. Steps are in order (weigh, mix, rest,
shake, cure, filter, bottle) with plain times, and the patch-test
warning is explicit and last, where a beginner will remember it.
"""

import os
import re
import sys

ENTRY = (
    "Kitchen Santal (100 g): 78 g perfumer's alcohol, 8 g sandalwood "
    "oil, 4 g cedarwood oil, 3 g ambroxan 10% solution, 2 g cardamom "
    "oil, 2 g iris-violet accord, 1.5 g papyrus (cypriol) oil, 1 g "
    "leather accord, 0.5 g distilled water. Weigh everything into a "
    "clean glass bottle, alcohol last. Cap, roll gently (do not shake "
    "hard), and macerate in a cool dark cupboard for 14 days, rolling "
    "once a day; the cardamom sparkle settles into creamy sandalwood "
    "and dry cedar. Cure 7 more days untouched, then coffee-filter "
    "into a spray bottle and rest 48 hours. Patch test first: spray "
    "the inner elbow, wait 24 hours, and stop if it itches, burns or "
    "reddens. Keep away from eyes, flames and children."
)

INGREDIENT_GRAMS = [78, 8, 4, 3, 2, 2, 1.5, 1, 0.5]


def validate(entry: str) -> None:
    """Raise ValueError unless entry obeys every rule of the brief."""
    if not isinstance(entry, str) or not entry:
        raise ValueError("entry must be a non-empty string")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single paragraph")
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(entry)}")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing space")
    if re.search(r"https?://|www\.", entry, re.IGNORECASE):
        raise ValueError("entry must not contain a URL")
    if abs(sum(INGREDIENT_GRAMS) - 100.0) > 1e-9:
        raise ValueError("ingredient grams must total 100 g")
    for note in ("sandalwood", "cardamom", "iris", "violet", "ambrox",
                 "leather", "papyrus", "cedar"):
        if note not in entry.lower():
            raise ValueError(f"entry must mention {note}")
    for required in ("macerate", "cure", "patch test"):
        if required not in entry.lower():
            raise ValueError(f"entry must include {required}")


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        out_path = os.path.join(output_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
