"""make.fun entry: "Name the Final Boss" (u-shino-name-the-final-boss-bba81f6d).

The entry is one short original final-boss name. The name was chosen for
how it lands spoken aloud: "Full Stop" — two hard beats, the end of a
sentence. The game is a sentence; this boss is its period. No fantasy
parts, no "The X of Y", no borrowed menace — just finality, stated flatly.
"""

import os

BOSS_NAME = "Full Stop"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires 1-60 UTF-8 characters and rejects a trailing
    # newline, so write the name as raw bytes with nothing appended.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(BOSS_NAME.encode("utf-8"))


if __name__ == "__main__":
    main()
