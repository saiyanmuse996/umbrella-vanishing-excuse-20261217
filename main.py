"""Umbrella excuse: adopted by the barista, no regrets."""
import os

EXCUSE = (
    "You left me dripping by the café door, so I let the barista adopt me "
    "— she closes me gently, and never shakes me dry over a bus stop."
)
assert 1 <= len(EXCUSE) <= 280, len(EXCUSE)
assert "\n" not in EXCUSE and EXCUSE.strip() == EXCUSE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print(len(EXCUSE), EXCUSE)


if __name__ == "__main__":
    main()
