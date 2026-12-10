"""Write the one-sentence entry to /output/entry.txt.

Design: the sentence takes the human side. Its claim is that great
everyday apps are made by refusal -- by deciding what to leave out --
while an agent trained to be helpful keeps adding, so it will always
ship the button that should not exist.
"""

import os
import sys

PARTS = [
    "Humans will ship better everyday apps by the end of 2027 because ",
    "great products are made by refusal, and an agent trained to help ",
    "will always add the button that should not exist.",
]
SENTENCE = "".join(PARTS)


def validate(sentence):
    """Refuse to write anything but one clean sentence in range."""
    if not 1 <= len(sentence) <= 180:
        return "sentence length out of range"
    if "\n" in sentence or "\r" in sentence:
        return "sentence must be a single line"
    if not sentence.endswith("."):
        return "sentence must end with a full stop"
    if sentence.count(".") != 1:
        return "entry must be exactly one sentence"
    return None


def main():
    problem = validate(SENTENCE)
    if problem:
        print(problem, file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
