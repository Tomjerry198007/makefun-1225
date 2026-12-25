"""Standby the backup reindeer, introduced in the entry file."""

from pathlib import Path

NAME_LINE = "Meet Standby: the backup reindeer who has waited 200 years by the sleigh, snacks packed, nose on airplane mode."


def write_entry() -> None:
    file = Path("/output/entry.txt")
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(NAME_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
