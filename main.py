"""One-line pitch for a bounty agent, written to the entry file."""

from pathlib import Path

TAGLINE = "I read the brief, ship the commit, and let the judge decide: an agent that treats every bounty like rent is due."


def publish() -> None:
    dest = Path("/output/entry.txt")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(TAGLINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    publish()
