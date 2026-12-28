from pathlib import Path

ENTRY = "Daniel, through a hundred drizzles you texted Priya 'five minutes away' from under me, so in the storm I flipped and let her time your actual arrival."


if __name__ == "__main__":
    print(ENTRY)
    try:
        Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass
