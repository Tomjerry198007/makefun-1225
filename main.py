"""The entered excuse for arriving late, emitted as one line."""

from pathlib import Path

EXCUSE = "Sorry I'm late: my bus, my alarm and my motivation all held a meeting this morning and voted to start without me."


def deliver() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver()
