#!/usr/bin/env python3
"""Write one iced matcha latte recipe, measured in grams."""

import os

RECIPE = """4 g ceremonial matcha
60 g water at 70°C
150 g cold whole milk
9 g sugar
90 g ice

Sift matcha with sugar into a bowl. Add water and whisk briskly in a W motion for 30 seconds until silky with fine foam. Fill a glass with ice, add milk, then slowly pour matcha over the ice so it layers.

Tip: Gentle 70°C water protects ceremonial matcha's sweet umami without harsh bitterness."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
