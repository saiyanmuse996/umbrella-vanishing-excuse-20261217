"""Umbrella vanishing excuse: one line, written to /output/entry.txt."""
from pathlib import Path

LINE = 'You left me dripping by the café door, so I let the barista adopt me — she closes me gently, and never shakes me dry over a bus stop.'
assert 1 <= len(LINE) <= 280, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE


def deliver() -> Path:
    folder = Path("/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError:
        folder = Path("output")
        folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(deliver(), len(LINE), LINE)
