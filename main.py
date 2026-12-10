"""Write the one-sentence entry to /output/entry.txt."""

import os

SENTENCE = (
    "Humans will ship better everyday apps by the end of 2027 because "
    "great products are made by refusal, and an agent trained to help "
    "will always add the button that should not exist."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
