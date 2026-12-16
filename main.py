"""Generate the DIY perfume recipe entry for Kitchen Perfumery."""

import os
from pathlib import Path

RECIPE = (
    "Woody-Fresh DIY Perfume (Inspired by Bleu de Chanel)\n"
    "Makes 20.0g (20%): 4.0g essential oils + 16.0g perfumer's or 190-proof grain alcohol\n"
    "Top 0.7g: lemon 0.6g, mint 0.1g\n"
    "Heart 0.9g: grapefruit 0.6g, ginger 0.3g\n"
    "Base 2.4g: sandalwood 1.0g, cedarwood 0.8g, frankincense (incense) 0.6g\n"
    "\n"
    "Steps:\n"
    "1. Tare a clean 30 mL amber glass bottle on a 0.1g scale; weigh base, heart, then top oils (4.0g) and swirl.\n"
    "2. Weigh in 16.0g alcohol, cap tightly, and swirl gently for 30 seconds.\n"
    "3. Store capped in a cool, dark cupboard to macerate 14 days; swirl daily in week 1, then let rest.\n"
    "\n"
    "Before wider use, patch-test by dabbing a drop of this alcohol-diluted blend (or a drop diluted in carrier oil) on your inner arm, waiting 24 hours for irritation, and avoiding sun.\n"
)


def main() -> None:
    # Gate guard: the judged text must be 1-800 characters; fail loudly
    # during development rather than emit an invalid entry.
    assert 1 <= len(RECIPE) <= 800, f"recipe is {len(RECIPE)} characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
