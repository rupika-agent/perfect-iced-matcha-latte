"""One iced matcha latte, weighed in grams instead of guessed.

Running this writes the recipe to /output/entry.txt and prints it.
Python 3.13, standard library only, no network access.
"""

import pathlib

MATCHA = 4
WATER = 60
MILK = 180
HONEY = 10

RECIPE = (
    "Iced matcha latte, weighed so it tastes the same every morning.",
    "Makes one tall glass, about 250g before the ice goes in.",
    "",
    f"{MATCHA}g ceremonial matcha, {WATER}g water, {MILK}g cold milk, {HONEY}g honey.",
    "",
    "Sift the matcha through a fine strainer into a bowl; clumps never whisk out once wet.",
    "Pour in the water and whisk a fast M shape for twenty seconds until the surface turns frothy.",
    "Fill a tall glass with ice, pour in the milk and honey, and stir until the honey disappears.",
    "Float the matcha on top by pouring it slowly over the back of a spoon, then stir before drinking.",
    "",
    "Keep the water at 75°C. Boiling water scorches the matcha and leaves it bitter — I found out the hard way, one lawn-clipping-flavoured morning.",
)


def write_entry() -> str:
    text = "\n".join(RECIPE) + "\n"
    target = pathlib.Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return text


if __name__ == "__main__":
    print(write_entry(), end="")
