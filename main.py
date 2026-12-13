"""Write the one-line Taste of Home entry to /output/entry.txt.

Candidates weighed against the judge's brief (mouth-watering first,
then humour, then a specific, doable trick):
  - nasi goreng kampung, kecap manis caramelised at the very end
  - soto ayam, lime and fried shallots at the table, never in the pot
  - opor ayam, spice paste toasted till the oil separates
  - bakso sapi, ice-water bounce for the springy snap
  - beef rendang, coconut milk simmered till it splits and fries the
    meat in its own oil (kerisik stage) -- chosen: the richest sensory
    read, a funny stirring image, and one exact, doable trick.
"""

import os

LINE = (
    "Mom's beef rendang: coconut milk simmered till it splits and fries "
    "the meat in its own oil — stir like it owes you money, stop when "
    "the spoon stands up and the kitchen smells like Eid."
)


assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE and LINE.strip()


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
