"""One Funny Line entry for make.fun bounty u-plucky-marten-98.

Writes a single funny line to /output/entry.txt. Deterministic:
same output on every run, no input, no network, stdlib only.
"""

import os

LINE = 'I told my smart speaker I feel unheard. It said, "Sorry, I didn\'t catch that." For once, it was right.'

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Exactly one line: strip any stray whitespace, then one newline.
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
