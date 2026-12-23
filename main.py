"""One Egg, One Seriously Upgraded Breakfast entry.

One smart addition does all the work: a frozen hash-brown patty
becomes the crisp base, the egg steams on top under a lid, and
the contrast between shattering potato and jammy yolk carries it.
"""

import os

LINE = (
    "Crisp a frozen hash-brown patty, crack the egg right on top, "
    "lid on for two minutes: shattering potato, jammy yolk, one pan, "
    "zero toast required."
)


def main() -> None:
    if "\n" in LINE or not (1 <= len(LINE) < 180):
        raise ValueError(f"entry must be one line under 180 chars, got {len(LINE)}")
    if "http" in LINE or "#" in LINE:
        raise ValueError("entry must not contain URLs or hashtags")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} chars")


if __name__ == "__main__":
    main()
