"""One-line recipe for the perfect bowl of ramen.

The bowl is built backwards from the trick: miso and tahini are
whisked with soy and chili crisp in a warmed bowl, so 500ml of
simmering chicken-ginger stock poured over them turns creamy
enough to fake a 12-hour tonkotsu. Noodles get exactly 90 seconds,
the egg 6.5 minutes, and scallions finish it - broth, seasoning,
timing and toppings all pinned down in one line.
"""

import os

LINE = (
    "Whisk 1 tbsp miso and tahini, soy, chili crisp in a warmed "
    "bowl; pour in 500ml simmering chicken-ginger stock, add "
    "ramen 90 seconds, top with 6.5-minute egg, scallions - "
    "tahini fakes tonkotsu."
)


def check(line: str) -> None:
    # The gate allows 1..200 characters on a single line.
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    # Broth built, seasoning measured, noodles and egg timed.
    assert "1 tbsp miso and tahini" in line
    assert "500ml simmering chicken-ginger stock" in line
    assert "ramen 90 seconds" in line
    assert "6.5-minute egg" in line
    assert "soy, chili crisp in a warmed bowl" in line
    assert "scallions" in line
    # The one memorable trick lands last.
    assert line.endswith("tahini fakes tonkotsu.")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} of 200 characters)")


if __name__ == "__main__":
    main()
