"""Write the entry text for the make.fun late-excuse contest.

The entry is an App Store description for Alibi, an app that generates
funny excuses for being late to work, with one concrete excuse line
embedded as the example.
"""

import os

ENTRY_TEXT = (
    "Late again? Alibi turns any morning disaster into a boss-proof "
    "excuse in one tap. Pick your culprit - traffic, cat, or cursed "
    "alarm - set the tone from sheepish to shameless, and copy a line "
    "that lands: \"Sorry I'm late, my GPS rerouted me through a parade, "
    "a wedding, and my own bad decisions.\" Fresh excuses daily, zero "
    "repeats, believability score included. Download Alibi and walk in "
    "late like you meant it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)

    # Read the file back and verify it round-trips within the gate limits.
    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY_TEXT:
        raise RuntimeError("entry.txt read-back does not match the entry text")
    if not 1 <= len(written) <= 500 or not written.strip():
        raise RuntimeError("entry.txt is outside the 1-500 character gate")


if __name__ == "__main__":
    main()
