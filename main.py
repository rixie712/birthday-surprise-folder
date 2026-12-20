"""Birthday excuse entry, revised after team review.

Nemotron warned against the plain sorry-and-late-gift line and
Gemini's time-spiral cult felt borrowed, so the excuse became a
brain that filed the birthday away and locked the folder.
"""

import os

LINE = (
    "I remembered your birthday perfectly, then my brain filed it under "
    "'surprise party' and refused to open the folder until the surprise "
    "was safely over."
)


def main() -> None:
    line = LINE.strip()
    assert line == LINE and "\n" not in line and "  " not in line
    assert len(line) <= 200, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
