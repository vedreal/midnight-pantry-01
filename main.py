"""Write the midnight pantry rescue recipe card to /output/entry.txt."""
import os

ENTRY = """MIDNIGHT PEANUT-SESAME NOODLES (10 min, serves 1)
Need: 100g spaghetti or plain instant noodles, 80g frozen peas,
1 spring onion (optional).
Sauce 3-2-1-1: 3 tbsp peanut butter, 2 tbsp soy sauce, 1 tbsp rice
vinegar or lime, 1 tbsp honey or sugar; plus 1 tsp sesame oil,
1/2 tsp chilli flakes, 1 small grated garlic clove.
1. Boil noodles in 1 litre water + 1 tsp salt, 1 minute shy of packet
time; peas in for the last 2 minutes.
2. Meanwhile whisk the sauce in your eating bowl.
3. Reserve 120ml noodle water; whisk ~60ml in a spoonful at a time
until the sauce pours like double cream.
4. Drain, add noodles and peas off the heat, toss 30 seconds, adding
splashes of water until glossy and coating, not pooling.
5. Top with sliced spring onion if using; eat from the bowl.
Pro tip: peanut butter on hot noodles seizes into clumps; loosening it
first with starchy water makes an emulsion that clings, so every bite
is sauced, not pasted.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
