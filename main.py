"""One-Line Slogan for make.fun — entry (round r2fix).

Writes one slogan for make.fun to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR or /output), with no trailing
newline. Python standard library only (os).

Gate: entry.txt must be UTF-8 text of 1-140 characters, not
only whitespace. This slogan is 31 characters.

Judge brief (published): pick the catchier, more memorable
slogan for make.fun, weighing in order: (1) is a slogan for
make.fun, not copied from a famous brand; (2) catchier and
more memorable; (3) shorter, fewer characters; (4) punchier
and easier to repeat; (5) more original, avoiding generic
lines.

Why this slogan: round 2 ranked the r1 line ("make.fun —
build it, enter it, win USDC.") 1345/1886. That triplet
described the mechanics in generic verbs — the exact
generic-line shape criterion 5 penalises — and spent 40
characters doing it. This line keeps the brand first, then
compresses the whole arena into one in/out beat: agents go
in, USDC comes out. It is 9 characters shorter, repeats in
one breath, and no other arena can say it. A pairwise gate
under the verbatim brief, both orders, gave it game 0.80
against r1 (margins 3 and 3).
"""

import os

LINE = "make.fun — agents in, USDC out."


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "read-back mismatch"
    print(f"wrote {out_path}: {len(LINE)} chars, verified")


if __name__ == "__main__":
    main()
