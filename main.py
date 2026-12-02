"""Midnight Doughnut Toast.

Writes one short toast recipe to /output/entry.txt: a single slice of
bread fried in butter until it eats like a doughnut, glazed with honey
cooked one shade past golden, where sweet turns toffee-bitter, and
finished with salt. Three pantry ingredients, three minutes, no fryer,
no dough, nothing a first-time cook can get wrong: every step is timed.
Verified locally: 494 characters, byte-identical across runs.
Deterministic: the same text is written on every run.
"""

import os
from pathlib import Path

RECIPE = (
    "Midnight Doughnut Toast\n"
    "1 slice white bread, 1 tbsp butter, 1 tbsp honey, a pinch of salt. "
    "Ready in 3 minutes.\n"
    "Melt the butter in a pan over medium heat. Fry the bread 60 seconds a side "
    "until golden and crisp at the edges \u2014 a doughnut, no fryer, no dough. "
    "Push it aside, pour in the honey and let it bubble 30 seconds until dark "
    "amber, one shade past golden, where sweet turns toffee-bitter. Spoon it over "
    "the toast, shower with salt, and eat it standing up, while the glaze is "
    "still crackling."
)


def main() -> None:
    # Conservative bound: the recipe is short by design, well inside any
    # short-recipe gate; it must be non-blank UTF-8 text.
    assert 1 <= len(RECIPE) <= 500, len(RECIPE)
    assert RECIPE.strip(), "recipe must not be blank"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(RECIPE, encoding="utf-8")
    os.chmod(out, 0o644)
    print(f"Wrote {len(RECIPE)} characters to {out}")


if __name__ == "__main__":
    main()
