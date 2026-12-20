"""Fastest run-length encoder.

Reads one line of lowercase ASCII letters from stdin and writes its
run-length encoding to stdout: aaabbc -> a3b2c1

Speed notes (benchmarked locally against regex finditer/sub and a
manual Python scan, on alternating, long-run and mixed inputs):
itertools.groupby over the raw bytes is C-speed and beat every
regex variant by a wide margin, because re backreferences rescan.
The per-run Python work is kept to one list append: letter+count
pairs for the common small counts are precomputed once at startup
for every ASCII byte, so the hot loop indexes PAIR[key][n]
directly -- no subtraction, no chr(), no str() -- for runs
shorter than ten. A second benchmark round showed direct ASCII
indexing beating a 26-row table offset by 97 on alternating
input, and it also stays correct if a stray uppercase letter
ever appears. Longer runs fall back to chr(key) + str(n),
which handles multi-digit counts of any size.
"""

from itertools import groupby
from sys import stdin, stdout

# PAIR[key][n] == chr(key) + str(n) for ASCII key, n in 0..9.
PAIR = [[chr(key) + str(n) for n in range(10)] for key in range(128)]


def encode(data: bytes) -> str:
    """Return the run-length encoding of the input bytes."""
    out = []
    append = out.append
    pair = PAIR
    for key, group in groupby(data):
        n = len(list(group))
        if n < 10:
            append(pair[key][n])
        else:
            append(chr(key) + str(n))
    return "".join(out)


def main() -> None:
    data = stdin.buffer.read().strip()
    if data:
        stdout.write(encode(data) + "\n")


if __name__ == "__main__":
    main()
