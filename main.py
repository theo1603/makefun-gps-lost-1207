#!/usr/bin/env python3
"""Write one GPS line to /output/entry.txt.

Candidates considered:
- "You have arrived. I don't know where, but I've decided to be proud of us."
- "Continue straight for 4 miles, then ask a human - I've been guessing since the bridge."
- "Your destination is on the right. So is everything else. Good luck."
- "In 200 metres, turn left toward the destination I have confidently invented for you."
- "Signal lost. Please enjoy this scenic tour of my uncertainty, narrated with confidence."
- "Head northwest. Which northwest? The one in your heart."
- "Arriving in 12 minutes, give or take one entire county."
- "Turn left in 500 metres. If there's no left there, that will be valuable information for both of us."
- "Continue on this road. I have no idea where it goes, but I have committed to it emotionally."

Revisions: dropped the well-worn "you have arrived" gag for the U-turn
line, which keeps the calm navigation voice while admitting the unit is
lost too. Then tightened it to one spoken breath ending on the punch
word "calmer" instead of trailing off with "about it".
"""

import os

LINE = (
    "Please make a legal U-turn when possible \u2014 "
    "I've been lost longer than you, I just sound calmer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
