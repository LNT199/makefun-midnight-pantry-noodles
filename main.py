import os

CARD = """midnight chili-crisp peanut noodles, 9 minutes, 1 pan, serves 1
100g dried noodles; 32g (2 tbsp) peanut butter; 1 tbsp chili crisp + its oil; 2 tsp soy sauce; 1 tsp rice or black vinegar; 1 tsp sugar; 1 small grated garlic clove; 80g frozen peas; 60ml hot noodle water reserved; opt. spring onion.
1) Boil in 1L salted water, peas last 2 min; reserve 60ml, drain. 2) Meanwhile whisk peanut butter, soy, sugar, garlic, half chili crisp in eating bowl; add hot water 1 tbsp at a time to glossy ribbon. 3) Add noodles/peas off heat; toss 30 sec till milky-glossy, emulsified, clinging, no pool. 4) Vinegar, rest of chili crisp, spring onion on top last.
Rescue: no peanut butter -> 2 tbsp tahini + 1 tsp extra sugar; no chili crisp -> 1 tsp chili flakes bloomed 20 sec in 1 tbsp hot oil.
Pro tip: split/seized? Whisk in 1 tbsp hot (never cold) noodle water, toss 10 sec to re-emulsify; lifted strand carries sauce, bowl nearly dry — doneness test.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CARD)
    print(CARD)
    print(len(CARD))


if __name__ == "__main__":
    main()
