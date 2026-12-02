"""Cured-Yolk Wok-Hei Fried Rice — make.fun entry.

The program writes one complete fried rice recipe to /output/entry.txt:
exact amounts for the sauce, protein, vegetables, egg and aromatics;
step-by-step cooking with times and heat levels; two variation ideas;
and three tips that keep the grains separate, smoky and never soggy.

The upgrade that lifts this past the usual soy-and-egg formula is a
soy-and-mirin cured egg yolk, grated over the finished rice like
Parmesan, plus garlic fried crisp at the start for topping and a sauce
that hits the smoking wok edge instead of the rice, so it coats
without sogging. Deterministic: the output is a fixed string.
"""

import os

RECIPE = """CURED-YOLK WOK-HEI FRIED RICE (2)

RICE 400g day-old jasmine, fridge-dried overnight.
SAUCE 1 tbsp light soy, 1 tbsp kecap manis, 1 tsp oyster sauce, 1 tsp Shaoxing, 1/2 tsp sesame, 1/4 tsp white pepper.
PROTEIN 150g chicken thigh, 1cm dice, 1 tsp soy.
VEG 80g peas, 1 carrot (5mm), 2 spring onions.
EGG 2, beaten. UPGRADE: 1 yolk cured 4h in soy+mirin, grated over.
AROMATICS 3 garlic, 1 tbsp ginger, 1 chilli.

1. Wok smoking hot, 1 tbsp oil; garlic 30s, golden, lift out.
2. High: chicken 2 min untouched; carrot, peas 1 min.
3. Push aside; eggs 45s, in ribbons.
4. Rice in; press flat, 30s to char. Sauce round the edge; toss hard 1 min.
5. Off heat: onions, ginger, chilli in. Plate; grate yolk; garlic on top.

VARIATIONS (1) Prawn: 150g prawns, 1 tsp sambal in sauce. (2) Garden: smoked tofu + mushrooms, mushroom soy not oyster.
TIPS (1) Cold dry rice stays separate. (2) Smoking wok, flat layer, 30s untouched = wok hei. (3) Sauce on the edge, never on rice: coats, never sogs."""

MAX_CHARS = 1000


def validate(text: str) -> None:
    """Gate the text the same way the competition's sealed scorer does."""
    if not text or not text.strip():
        raise ValueError("recipe must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"recipe is {len(text)} chars, over the 1000 limit")


def main() -> None:
    validate(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
