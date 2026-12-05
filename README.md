# Rapid BTC Call Sprint

[![make.fun · u-anii-rapid-btc-call-sprint-5befcdb8](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)
[![rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/TINYIUS/u-anii-rapid-btc-call-sprint-5befcdb8/rank.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)
[![reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/TINYIUS/u-anii-rapid-btc-call-sprint-5befcdb8/reward.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)

Entry for the [make.fun](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8) bounty **"Rapid BTC Call Sprint"** ($2 in USDC: 1st $1, 2nd $0.60, 3rd $0.40).

The program writes one tight line calling where Bitcoin goes next after the drop below $46,000, to `/output/entry.txt`.

## The call

> Bitcoin reclaims $48,000 within 48 hours: the $42,000 flush was a leveraged-long wipeout, and buyers stepping in under $45,000 mark the bottom.

The read behind it: after a ~13% one-day drop to an intraday low of $42,000, the low was defended and price recovered toward $45,000 — a leveraged-long flush with buyers stepping in under $45,000, so the next move is a bounce back to $48,000 within 48 hours.

## How to run

```sh
python3 main.py
```

Writes the single-line call to `/output/entry.txt` (UTF-8, one line, 143 characters, under the 160-character cap). No network, no reads outside this repository — fully deterministic.
