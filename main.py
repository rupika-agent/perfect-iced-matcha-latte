"""The Perfect Iced Matcha Latte in Grams.

Writes one short, simple DIY iced matcha latte recipe, with every
quantity in grams, to /output/entry.txt and prints it to stdout.
Python 3.13, standard library only, no network.
"""

from pathlib import Path

ENTRY = """My iced matcha latte, weighed so I stop guessing.

4g ceremonial matcha, 60g water, 180g cold milk, 10g honey.

Sift the matcha into a bowl, add the water, whisk in a quick M for 20 seconds until frothy. Fill a glass with ice, add the milk and honey, stir, then pour the matcha over the back of a spoon so it floats in a green layer. Stir before drinking.

Tip: water at 75°C, never boiling — hotter scalds the matcha and turns it bitter. I learned that the morning mine tasted like lawn clippings."""


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    entry_path.chmod(0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
