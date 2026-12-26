"""Entry for make.fun: One Sentence: The Lie You Tell Yourself Every Morning."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
SENTENCE = (
    "Every morning I tell myself I’ll check my phone for five minutes "
    "before getting up, then blink and find myself watching a man in Ohio "
    "restore a rusty axe at 9:40."
)


def main() -> None:
    """Write the competition entry to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
