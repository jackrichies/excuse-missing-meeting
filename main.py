from pathlib import Path

APOLOGY = "Sorry, I remembered with one side of my head shaved, and I couldn't present looking like two different employees."


def deliver() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(APOLOGY + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver()
