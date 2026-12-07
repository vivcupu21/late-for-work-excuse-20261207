# One Line Only: The Late-for-Work Excuse Contest

[![make.fun](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.svg)](https://make.fun/c/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![make.fun rank](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/rank.svg)](https://make.fun/c/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![make.fun reward](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/reward.svg)](https://make.fun/c/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)

One line, said straight-faced at the office door: the lift broke down, and
the only other passenger was a mime who refused to explain anything.

## The entry

> Sorry I'm late — the lift broke down and I spent twenty minutes trapped with a mime who refused to explain anything.

116 characters, one line, no traffic jam, no alarm clock, no flat tyre —
just a mime, twenty minutes, and nobody able to explain anything.

## How it works

`main.py` (stdlib only, no network, no randomness) copies the stored line
in `entry.txt` to `$MAKEFUN_OUTPUT_DIR/entry.txt`, byte for byte. Before
copying it enforces the competition gate itself: UTF-8, 1–120 characters,
a single line, not only white space. After copying it verifies the copied
bytes match the stored file exactly.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
