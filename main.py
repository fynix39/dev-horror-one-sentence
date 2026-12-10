"""One-sentence dev horror story entry.

Writes a single horror sentence (<=200 characters) to /output/entry.txt.
"""

import os

LINE = (
    "Friday's deploy went green, but Monday revealed the migration had "
    "dropped the users table, replicated the deletion to every backup, "
    "and the restore password had left with an engineer in March."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and LINE.endswith(".")
    assert LINE.count(".") == 1, "exactly one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
