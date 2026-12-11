"""Write the dog's one-line Yelp review to /output/entry.txt."""

import os

ENTRY = (
    "4 stars: 'No dogs on the bed,' he says, then takes the cold "
    "18 inches at 3 a.m. so my back paws stay under his blanket. "
    "The rule is real. It applies to him."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
