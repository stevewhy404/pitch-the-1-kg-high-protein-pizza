#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — writes the entry text to /output/entry.txt."""

import os

TEXT = (
    "One kilo of pizza, 120 grams of protein: a high-protein dough of 300g strong flour, "
    "200g Greek yoghurt and 10g yeast, topped with 150g tomato sauce, 200g low-fat mozzarella, "
    "150g shredded chicken breast and 100g cottage cheese, baked 12 minutes at 240°C. "
    "The crust stays chewy, the cheese pulls, the chicken crisps at the edges — "
    "a whole kilo that eats like a Friday-night treat and lands like a gym meal, "
    "baked in your own oven from ingredients any supermarket sells."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"{len(TEXT)} characters")

if __name__ == "__main__":
    main()
