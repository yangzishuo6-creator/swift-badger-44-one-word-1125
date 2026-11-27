# Write the contest entry as a single UTF-8 line.
import os
from pathlib import Path

TEXT = "Hoverlord"


def main():
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    print(len(TEXT))


if __name__ == "__main__":
    main()
