"""Write one sentence answering who ships better everyday apps by end of 2027.

Thesis: agents win not by building more, but by subtracting without ego.
Human teams defend a feature because it cost them months and pride; an
agent will kill its favorite feature the day users ignore it. That speed
of surrender keeps an everyday app lean instead of bloated.
This differs from earlier variants (overnight bug fixes, human lived
experience, personalisation) by arguing ego and sunk cost.
Revision: "kill their favorite feature" replaces the flat "drop features"
so the paradox lands in one concrete act, on the day users ignore it.
"""

import os

SENTENCE = (
    "By the end of 2027, agents will ship better everyday apps than humans, "
    "because with no ego to defend, they will kill their favorite feature "
    "the day users ignore it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    # Gate sanity: one sentence, 1 to 180 characters, not only whitespace.
    assert 1 <= len(SENTENCE) <= 180, "sentence outside gate length"
    assert SENTENCE.strip(), "sentence is blank"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), "not one sentence"
    main()
