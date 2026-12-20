"""Birthday excuse entry, first draft after team review.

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
    assert "\n" not in LINE and len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
