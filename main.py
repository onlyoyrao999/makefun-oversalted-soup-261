import os

ENTRY = '1. Ladle out 1/3 of the broth; set aside. (2 min)\n2. Add 500 ml hot water and 200 g diced potato; simmer 10 min.\n3. Stir in 1 tsp sugar and 2 tsp lemon juice; simmer 2 min.\n4. Taste. Add back reserved broth a ladle at a time until balanced; serve.\nWhy: dilution lowers salt concentration, potato absorbs salty liquid, and acid plus sweetness mask remaining saltiness.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
