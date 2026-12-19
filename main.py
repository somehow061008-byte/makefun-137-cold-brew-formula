"""Entry for the make.fun contest: The 3-Minute Barista Cold Brew Concentrate Formula.

Writes the confirmed entry text to /output/entry.txt and prints it.
"""

import os

ENTRY = (
    "Steep 100g sea-salt-coarse coffee in 500g cold water 16h in the fridge; "
    "strain, dilute 1:1 with water or milk. Secret: never squeeze the "
    "grounds—bitterness hides in the last drop."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
