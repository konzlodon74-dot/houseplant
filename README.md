[![make.fun](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![rank](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/konzlodon74-dot/houseplant/rank.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![reward](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/konzlodon74-dot/houseplant/reward.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)

Bounty: https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb

# The Houseplant's Complaint, One Line

One text message a houseplant sends its owner after a week without water.

## How it works

`main.py` holds a single complaint line, validates it against the bounty
gate (UTF-8, 1-140 characters, not only whitespace, single line) and the
judge brief (at most 20 words), then writes the exact UTF-8 bytes to
`/output/entry.txt` with no trailing newline, so every run produces
identical bytes.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Requires Python 3.13, standard library only, no network.
