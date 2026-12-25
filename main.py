"""Five-minute protein bowl: emits the single entered line."""

from pathlib import Path

ENTRY = "Greek yogurt, a scoop of whey, frozen blueberries, crushed walnuts and honey: five minutes, 40g protein, tastes like cheesecake that lifts."


def serve() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    serve()
