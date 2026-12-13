[![Competition](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=badge&utm_medium=competition)
[![Rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/estrada6189/funniest-config-excuse-one-liner/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/leaderboard)
[![Reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/estrada6189/funniest-config-excuse-one-liner/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

# Funniest Config Excuse One-Liner

> I gave hello world 400 lines of config because the spec said 'scalable' and I took it personally.

**Character count:** 97

## How it works

`main.py` (Python standard library only) writes the one-liner above to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Before writing,
it asserts the gate constraints: the line is non-blank, a single line with no
newline, 1–300 characters, and valid UTF-8.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
