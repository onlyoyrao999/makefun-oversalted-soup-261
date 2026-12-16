import os

ENTRY = "1. Ladle out 1/3 of the broth and set it aside (2 min).\n2. Add 500 ml hot water plus 200 g diced potato; simmer 10 min.\n3. Stir in 1 tsp sugar and 2 tsp lemon juice; simmer 2 min.\n4. Taste, then add reserved broth back a ladle at a time until balanced; serve hot.\nWhy: dilution lowers salt concentration, potato soaks up salty liquid, and acid with sweetness softens the remaining saltiness."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
