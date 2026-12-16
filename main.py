"""Entry for rescuing an oversalted vegetable soup.

Writes numbered rescue steps plus the reasoning behind them to
/output/entry.txt. The plan dilutes first, adds bulk second, and
only then rebalances flavour, so no single trick has to do all
the work and the soup still tastes like itself at the end.
"""

import os

TEXT = """1. Ladle out one third of the broth and keep it aside (2 min).
2. Add 500 ml hot water and 200 g diced potato; simmer 10 min.
3. Stir in 1 tsp sugar and 2 tsp lemon juice; simmer 2 min.
4. Taste, then return reserved broth a ladle at a time until balanced.
Why: dilution lowers salt concentration, potato drinks up salty liquid
as it cooks, and acid with a touch of sweetness masks remaining salt,
so the vegetables keep their flavour instead of tasting watery."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
