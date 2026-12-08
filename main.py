#!/usr/bin/env python3
"""Why every variable is now called data2 — in exactly one line.

make.fun entry for competition
u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.

The program holds the one-line answer, checks it honestly against its
own source (the name data2 really does appear in this file, and the
answer is really one line), then prints it and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt, the file the judges read.

The joke is original work, written for this entry.
"""

import os
from pathlib import Path

LINE = (
    "data1 quit after reading the codebase, data3 is still stuck in code "
    "review, and data2 is the only variable left with the nerve to hold "
    "the value."
)


def self_check(line: str) -> dict:
    """Measure the entry against its own source, honestly."""
    source = Path(__file__).read_text(encoding="utf-8")
    mentions = source.count("data2")
    words = len(line.split())
    return {
        "chars": len(line),
        "words": words,
        "lines": line.count("\n") + 1,
        "data2_mentions_in_source": mentions,
    }


def main() -> None:
    stats = self_check(LINE)
    assert stats["lines"] == 1, "the entry must be exactly one line"
    assert 40 < stats["chars"] < 280, "the entry has a surprising length"
    assert stats["data2_mentions_in_source"] >= 1, (
        "the name data2 must appear in this program's own source"
    )
    for name in ("data1", "data2", "data3"):
        assert name in LINE, f"the joke must name {name}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
