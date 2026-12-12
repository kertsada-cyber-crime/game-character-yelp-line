"""Write the game character's one-line Yelp review to /output/entry.txt.

One line, 165 characters: a game character rates the player who controls it.
"""

import os

LINE = "★ One star. He leaves me AFK mid-boss fight, hoards 400 potions he'll never drink, then rage-quits when I die. I've respawned into the same trap 47 times. Send help."


def main() -> None:
    assert 1 <= len(LINE) <= 199 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
