"""Write the winning one-line popup to /output/entry.txt.

The entry is a single plain-text line (165 characters, UTF-8) for the
make.fun bounty "Restart Required to Update: The Honest One-Line Popup":
a brutally honest restart notification that waited for the worst
possible moment: 40 unsaved tabs, one deadline, 3% battery.
The gate requires 1-199 characters; this line is 165.
"""

import os

LINE = (
    'Restart Required to Install Updates: I waited until you had '
    '40 unsaved tabs, one deadline, and 3% battery \u2014 '
    '"Remind Me Later" was never a button, it was a countdown.'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
