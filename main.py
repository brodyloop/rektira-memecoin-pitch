"""$REKTIRA — one-line memecoin pitch entry.

Writes the pitch to /output/entry.txt.
"""

import os

LINE = "$REKTIRA: a memecoin backed 1:1 by your unrealized losses, finally giving your red portfolio a mascot with a roadmap."


def main():
    # The gate accepts 1-160 UTF-8 characters; refuse to write an
    # out-of-range line rather than submit an invalid entry.
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, gate needs 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
