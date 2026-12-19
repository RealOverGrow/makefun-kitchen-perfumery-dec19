# Kitchen perfumery, weighed on a 0.1 g scale at the kitchen table.
import os

RECIPE = """Kitchen Libre, Inspired-By (an original beginner recipe)
One 30 ml amber spray bottle, made on a 0.1 g kitchen scale.
Ratio top:heart:base = 2:2:1. Ratio oils:alcohol = 1:4.

TOP (2.0 g): lavender oil 0.5 g, mandarin oil 0.5 g,
blackcurrant oil 0.5 g, petitgrain oil 0.5 g.
HEART (2.0 g): lavender oil 0.5 g, orange blossom oil 1.0 g,
jasmine oil 0.5 g.
BASE (1.0 g): musk oil 0.3 g, vanilla oil 0.3 g,
cedar oil 0.2 g, ambergris accord oil 0.2 g.
CARRIER: perfumer's alcohol 20.0 g.
Sum check: 2.0 + 2.0 + 1.0 + 20.0 = 25.0 g total.

Mix: weigh the base oils into the bottle first, then the heart
oils, then the top oils. Add the alcohol, fit the spray top,
and shake for 30 seconds until the oils disappear into it.
Macerate: rest the capped bottle 14 days in a dark cupboard,
shaking it once a day for the first 3 days, then leave it still.
Patch test: spray once on the inner elbow and wait 24 hours;
do not wear it if the skin turns red or itchy.
Tip: write the mixing date on a label and stick it on the bottle.
After 14 days, spray once on each wrist and let it dry untouched.
"""


def main():
    data = RECIPE.encode("ascii")  # ASCII only, counted in bytes
    assert 700 <= len(data) <= 1400, len(data)
    assert b"Sum check: 2.0 + 2.0 + 1.0 + 20.0 = 25.0 g total." in data
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
