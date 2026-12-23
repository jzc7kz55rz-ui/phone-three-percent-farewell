"""Last words from a phone running on fumes and spite.

Three percent is just enough battery for a proper goodbye.
"""

import os as _os

FAREWELL = (
    "3% left: tell my charger I loved her, tell your ex nothing, "
    "and for once let the group chat finish a story without you."
)
FINAL_LIMIT = 140


def power_down() -> None:
    """Write the farewell before the screen goes dark."""
    try:
        _os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as screen:
        screen.write(FAREWELL)


if __name__ == "__main__":
    power_down()
