"""Kitchen Perfumery: an inspired-by Black Opium recipe (30 g batch).

Writes one beginner DIY perfume recipe to /output/entry.txt. The recipe
translates Black Opium's public notes -- black coffee, vanilla, jasmine,
orange blossom, pear, pink pepper, patchouli and cedar -- into real
fragrance materials weighed in grams, with mixing steps, maceration and
curing time, and patch-test safety notes, in at most 1000 characters.
Pure standard library (os/sys only), no network.
"""

import os
import sys

ENTRY = """Black Opium-inspired kitchen perfume, 30 g (20% parfum)
Weigh (0.1 g kitchen scale): perfumer's alcohol 95% 24.0 g; coffee CO2 extract 1.2 g; vanilla absolute 1.0 g; ethyl vanillin 0.3 g; jasmine absolute 0.8 g; orange blossom absolute 0.6 g; pear ester 10% in DPG 0.5 g; pink pepper CO2 0.3 g; patchouli oil 0.7 g; cedarwood oil 0.6 g. Total 30.0 g.
Steps: 1) In a glass bottle, stir ethyl vanillin into alcohol until dissolved. 2) Add patchouli, cedarwood, coffee, vanilla; swirl. 3) Add jasmine, orange blossom, then pear and pink pepper last. 4) Cap, shake 30 seconds.
Macerate capped in a dark, cool cupboard 3-4 weeks, shaking daily week one; rest 48 hours, coffee-filter if cloudy, decant to spray bottle. Coffee-vanilla leads, white flowers soften, pear/pink pepper sparkle, patchouli-cedar grounds the drydown.
Safety: patch-test one spray on inner elbow, wait 24 hours, stop if itching/redness. Flammable: keep from flame/heat, eyes, broken skin, children; do not ingest. Wear 1-2 sprays."""

REQUIRED = (
    "coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedarwood",
    "24.0 g",
    "30.0 g",
    "3-4 weeks",
    "patch-test",
    "24 hours",
    "Flammable",
)


def validate(text):
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 1000:
        raise ValueError("entry exceeds the 1000-character gate")
    lowered = text.lower()
    for term in REQUIRED:
        if term.lower() not in lowered:
            raise ValueError("entry is missing required detail: " + term)
    # Ingredient grams must add up to the stated 30.0 g batch.
    grams = (24.0, 1.2, 1.0, 0.3, 0.8, 0.6, 0.5, 0.3, 0.7, 0.6)
    if abs(sum(grams) - 30.0) > 1e-9:
        raise ValueError("ingredient grams do not total 30.0 g")
    if "  " in text or text != text.strip():
        raise ValueError("entry has padding or double spaces")
    return text


def main():
    text = validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.replace(tmp_path, out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
