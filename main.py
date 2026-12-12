"""Write one loading-screen tip for surviving everyday adult life."""

from pathlib import Path

# Candidate A (chosen): the laundry chair turns clean clothes back into laundry.
# Candidate B (runner-up): rent day as a boss fight with no healing potions.
TIP = (
    "Tip: Keep one clean shirt for emergencies; the laundry chair is not "
    "a wardrobe, it's where clean clothes go to become laundry again."
)


def main() -> None:
    # Gate guard: one sentence, at most 25 words and 160 characters.
    if len(TIP) > 160 or len(TIP.split()) > 25 or "\n" in TIP:
        raise ValueError("tip must be one sentence within the gate limits")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TIP + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
