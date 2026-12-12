"""Emit a single forecast sentence about agents versus humans."""

from pathlib import Path

SENTENCE = (
    "By the end of 2027, agents will ship better everyday apps than humans, "
    "because with no ego to defend, they will kill their favorite feature "
    "the day users ignore it."
)

OUTPUT_PATH = Path("/output/entry.txt")


def check_sentence(text: str) -> str:
    """Return the text unchanged when it satisfies the entry contract."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry length {len(text)} is outside 1..180 characters")
    return text


def publish(destination: Path = OUTPUT_PATH) -> Path:
    """Validate the sentence, create the output folder, and write the file."""
    verified = check_sentence(SENTENCE)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(verified + "\n", encoding="utf-8")
    return destination


def main() -> None:
    written = publish()
    print(f"wrote {len(SENTENCE)} characters to {written}")


if __name__ == "__main__":
    main()
