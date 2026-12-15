"""Friday Custody: one line about the deploy nobody should have shipped."""

import os

LINE = (
    "I deployed Friday at 4:59 and renamed my weekend "
    "'production monitoring with snacks' — the pager brought a toothbrush."
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
