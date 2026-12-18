"""Funniest excuse for being late to work."""

ENTRY = (
    "Sorry I'm late—my neighbor's cat sat on my car keys, "
    "and legally that made him my manager until he moved."
)


def validate(entry: str) -> str:
    if "\n" in entry:
        raise SystemExit("one line only")
    if "cat" not in entry:
        raise SystemExit("the cat is the whole excuse")
    return entry


def main() -> None:
    import os
    from pathlib import Path

    out = Path(os.getenv("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(validate(ENTRY) + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
