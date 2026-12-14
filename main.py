"""Alarm clock excuse: one funny line in the clock's own voice."""

import os

LINE = (
    "You slapped my snooze button nine times and threw me at the wall, "
    "so I've entered witness protection \u2014 new name, new time zone, no ringing."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    # The clock speaks for itself, with its own hardware in the story.
    assert "my snooze button" in LINE and "I've entered" in LINE
    assert "http" not in LINE and LINE.count(".") == 1 and LINE.endswith(".")
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE.split())} words, {len(LINE)} chars -> {out}")


if __name__ == "__main__":
    main()
