"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short line to /output/entry.txt: the text a cheerful,
faintly smug alarm clock would send its owner at 5 A.M.
"""

import os

LINE = (
    "It's 5 A.M. I'm a $12 plastic box, I outrank your boss, "
    "and I will be taking no questions."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert LINE.endswith(".")
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
