"""Midnight Toast entry: one line, 90 bytes.

Golden sourdough + peanut butter + honey + chilli flakes: one slice,
three pantry staples, quantities and order in a single sentence.
The chilli is the twist — sweet heat at midnight, no extra equipment.
"""

import os

RECIPE = "Toast 1 sourdough slice golden, spread 2 tbsp peanut butter, 1 tsp honey, 5 chilli flakes."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
