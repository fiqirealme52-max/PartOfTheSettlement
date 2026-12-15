"""One-line excuse: holding a door escalates into a stranger's divorce."""

from pathlib import Path

SEGMENTS = (
    "Sorry I'm late — I held the door for a sofa, ",
    "then a piano, ",
    "then a stranger's entire divorce, ",
    "and by the wedding photos I was part of the settlement.",
)

ENTRY = "".join(SEGMENTS)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    try:
        Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
