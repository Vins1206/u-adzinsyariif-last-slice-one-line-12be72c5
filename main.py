"""Last Slice, One Line - make.fun entry.

Writes one line, in the voice of the last slice of pizza left
in the box that nobody took, to /output/entry.txt.
Python 3.13, standard library only, deterministic, no network.
"""

from pathlib import Path

LINE = "They ate my whole family, saved me for later, then opened the fridge at 3 a.m. and ate cereal standing up."


def main() -> None:
    # The gate counts the file's characters: keep it exactly the
    # one line, no trailing newline, so the judged text is the line.
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert LINE.strip(), "entry must not be whitespace only"
    assert "\n" not in LINE, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    assert out.read_text(encoding="utf-8") == LINE


if __name__ == "__main__":
    main()
