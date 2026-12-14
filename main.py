"""Entry for make.fun: The Honest Excuse.

Writes one line (1-280 characters): the too-honest excuse for
missing a deadline, to /output/entry.txt.
"""

import os

LINE = (
    "Sorry it's late, boss: I opened the file every morning this "
    "week, felt briefly responsible, and closed it like that "
    "counted as progress."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE


if __name__ == "__main__":
    main()
