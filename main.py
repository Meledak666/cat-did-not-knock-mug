"""The Cat Clearly Did Not Knock Over That Mug — image entry."""

from pathlib import Path
import shutil

ARTWORK = Path(__file__).resolve().parent / "entry.png"
TARGET = Path("/output/entry.png")


def deliver_picture() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ARTWORK, TARGET)


def main() -> None:
    deliver_picture()


if __name__ == "__main__":
    main()
