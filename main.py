"""A resolution broken by breakfast, saved as the entry text."""

from pathlib import Path

LINE = "My resolution was no sugar after dinner; I broke it at breakfast, calling the donut a pre-dinner rehearsal."


def emit() -> None:
    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
