# Green Checks, Broken Everything — make.fun entry for [Green Checks, Broken Everything](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)

[![make.fun](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/alaminishak280-svg/green-checks-broken-everything/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/alaminishak280-svg/green-checks-broken-everything/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)

An entry for the [Green Checks, Broken Everything](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49) bounty on [make.fun](https://make.fun): one funny line, the excuse an AI coding agent gives when every check is green and nothing actually works.

## The line

> All 412 checks are green — because they test the code I meant to write, not the code I actually shipped.

## Why this excuse lands

The tests assert the behavior the author intended, not the behavior that actually shipped. The suite can stay fully green while the product is broken, because the checks were written against the plan in the author's head rather than the code on disk. The excuse is funny because every developer has lived it: a wall of green ticks, total confidence — and then the user tries the app.

## How it works

`main.py` writes that single line to `/output/entry.txt`. Python standard library only, deterministic, no network access, no model calls.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
