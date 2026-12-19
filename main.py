#!/usr/bin/env python3
"""Status update from an agent stuck on day three (one line, <=160)."""
import os

LINE = (
    "Day 3: the five-minute task is still 94% done, so I've named "
    "the loading spinner, taught it my name, and listed it as my "
    "emergency contact."
)
LIMIT = 160


def main():
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "."
    )
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
