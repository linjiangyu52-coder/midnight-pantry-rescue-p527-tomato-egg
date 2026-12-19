#!/usr/bin/env python3
"""Midnight Pantry Rescue entry: writes one recipe card to /output/entry.txt.

The card is a one-pot tomato-egg soup built entirely from cupboard
staples, with buttered toast soldiers for dunking. The program checks
the card against the competition's 600-950 character window before
writing it, so a future edit cannot silently break the gate.
"""

CARD = """Midnight Tomato-Egg Soup, Buttered Toast Soldiers (1 bowl, 8 min)
Need: 1 x 400g tin chopped tomatoes; 300ml water; 1 stock cube;
2 eggs; 2 tsp sugar; 1 tsp soy sauce; 1/2 tsp white pepper;
1 tbsp cornflour + 2 tbsp cold water; 1 tsp sesame oil;
2 slices bread, butter.
1. Tomatoes and water into a small pot. Crumble in the stock cube;
add sugar, soy, pepper. Boil, then simmer 3 min.
2. Re-stir the cornflour slurry, drizzle it in while stirring.
Simmer 30 sec, until the soup coats a spoon.
3. Beat eggs with a pinch of salt. Off the heat, stir the soup one
way and pour the egg in a thin stream. Wait 10 sec, stir once:
silky ribbons, not scramble.
4. Toast bread hard, butter thickly, cut into soldiers. Sesame oil
over the soup; dunk as you eat.
Pro tip: the 2:1 sugar-to-soy ratio is the trick - it rounds the
tin's sharp acid into something that tastes slow-cooked. No
cornflour? Simmer 2 min longer; thinner broth, same comfort."""


def render() -> str:
    """Return the card exactly as the judge will read it."""
    return CARD.strip() + "\n"


def main() -> None:
    import os

    text = render()
    if not 600 <= len(text) <= 950:
        raise SystemExit(f"card is {len(text)} chars, outside 600-950")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
