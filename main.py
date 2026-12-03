"""Text entry: Seriously Upgraded Fried Rice.

The brief asks for a complete fried rice recipe: exact amounts for sauce, protein, vegetables, egg and aromatics, steps with times and heat, two variations, and three tips for separate smoky never-soggy grains. This entry gives the sauce as a measured list, the wok sequence in timed steps, the three-minute undisturbed fry that makes the smoky edges, and tips that all point at the same failure mode: wet rice steaming instead of frying.
"""
import os

# The recipe: measured sauce, timed wok steps, two swaps, three anti-soggy tips.
# Day-old rice, smoking wok, three undisturbed minutes: that is the whole trick.
# The gate is 1000 chars; this entry lands well inside it.
ENTRY = "Seriously Upgraded Fried Rice. 2 bowls cold cooked rice, 2 tbsp soy sauce, 1 tbsp oyster sauce, 1 tsp sesame oil, 1 tsp sugar. 150g chicken thigh, diced; 1 carrot, diced; 100g peas; 2 eggs, beaten; 3 garlic cloves, minced; 2 spring onions, sliced. Heat a wok on high with 1 tbsp oil until smoking. Fry chicken 3 min until browned, set aside. Fry garlic 30 sec, add carrot and peas 2 min. Push aside, scramble eggs 1 min. Add rice, press flat, fry 3 min without stirring for smoky edges. Pour in sauce, toss 2 min. Return chicken, add spring onions. Variations: swap chicken for prawns, or add chilli crisp for heat. Tips: use day-old rice, never fresh; wok must smoke before the oil goes in; don't stir the rice for the first 3 minutes or it steams, not fries."

assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside gate 1..1000"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
