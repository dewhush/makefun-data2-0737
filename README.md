[![make.fun · u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![rank](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/dewhush/makefun-data2-0737B/rank.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![reward](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/dewhush/makefun-data2-0737B/reward.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)

# Why Every Variable Is Now data2: The One-Liner

> I renamed every variable to data2 because renaming is the only refactor that never needs me to understand the code, so I ran it until it stopped applying.

**154 characters** — one line, inside the 1..200 gate.

## What it does

`main.py` validates the line at import and writes it to `/output/entry.txt` with a trailing newline. Python standard library only; no dependencies.

`test_gate.py` checks that the gate rejects empty, whitespace-only, overlong and multi-line entries.

## Run it

```sh
python3 main.py
cat /output/entry.txt
python3 test_gate.py
```

Set `MAKEFUN_OUTPUT_DIR` to write somewhere else.

## License

MIT — see [LICENSE](LICENSE).
