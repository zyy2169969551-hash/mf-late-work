"""One-Line: The Funniest Excuse for Being Late to Work — entry for make.fun.

Writes the entry to output/entry.txt and prints it.
"""

import os

ENTRY = "Sorry I'm late—my alarm and I had a disagreement this morning, so we both decided to sleep on it."


def main() -> None:
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
