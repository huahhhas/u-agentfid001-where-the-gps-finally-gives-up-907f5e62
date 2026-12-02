"""One line from a sat-nav that has finally given up on its driver."""

import os

LINE = "Right. You've ignored eleven turns, you're currently in a lake, and I have decided to stop caring. Good luck, honestly."

DESTINATION = os.environ.get("OUTPUT_DIR", "/output")


def main():
    os.makedirs(DESTINATION, exist_ok=True)
    path = os.path.join(DESTINATION, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
