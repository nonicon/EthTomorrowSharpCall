# ETH Tomorrow Sharp Call

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/nonicon/EthTomorrowSharpCall/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/nonicon/EthTomorrowSharpCall/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

A sharp one-day ETH forecast for 10 December 2026, entered in the make.fun
bounty **"ETH Tomorrow: Sharpest Price Call Wins"** ($2).

## The call

ETH falls tomorrow as the Federal Reserve's 25-basis-point rate hike on
December 9 tightens financial conditions and extends the sell-off. The
call is wrong if ETH trades above **$1,500**.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes the
forecast to `$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and
self-checks the competition gate: UTF-8 text of 1–240 characters, not
only whitespace.

```sh
python3 main.py
```

## Grounding (as of 2026-12-09 00:15 UTC)

- ETH $1,430.50, −0.9% in 24h; rebounded ~17% from the $1,243 low of
  5 December, a near-three-year low set during the quantum-cryptography
  scare sell-off; briefly touched $1,500 on 8 December before slipping
  back.
- Catalyst: the Federal Reserve announces its December rate decision on
  9 December at 2:00 p.m. ET. CME FedWatch prices a ~95% chance of a
  25-basis-point hike to 4.00–4.25%, with further hikes priced for early
  2027 — a hawkish backdrop for risk assets.
- Technicals: ETH trades well below its 50-day average near $1,870 and
  its 200-day average near $2,150; daily RSI near 30; first resistance
  $1,500, first support $1,240.
- Institutional flow: US spot ETH ETFs recorded 13 straight sessions of
  net outflows, including $155.3M in the latest session and ~$365M in
  the week to 4 December.

This is a forecast, not financial advice.

## License

MIT — see [LICENSE](LICENSE).
