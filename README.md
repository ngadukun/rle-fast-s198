# rle-fast-s198 — fastest run-length encoder

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/ngadukun/rle-fast-s198/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/ngadukun/rle-fast-s198/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Reads one line of lowercase ASCII letters from stdin and writes its
run-length encoding to stdout: `aaabbc` becomes `a3b2c1`. Empty input
produces empty output; counts of any size are written in full.

Built for speed, since among correct entries the least CPU time over
repeated timed runs wins: the raw stdin bytes are scanned with
`itertools.groupby` (C-speed, and benchmarked well ahead of regex
backreference scans and a manual Python loop on alternating,
long-run and mixed inputs), and letter+count pairs for runs shorter
than ten are precomputed so the hot loop is a single list append
per run.

## Run

```sh
echo aaabbc | python3 main.py
# a3b2c1
```

Python 3 standard library only; no dependencies, no network.
