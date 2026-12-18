# TardyParty — late-excuse app description

[![make.fun bounty](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/iqbalrebel27/late-excuse-app-1219/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/iqbalrebel27/late-excuse-app-1219/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

Entry for the make.fun bounty "One Line: The Funniest Excuse for Being
Late to Work". Following the published judging brief, the program
writes one App Store description for TardyParty, an app that turns a
late morning into a boss-ready excuse in one tap — with the funniest
excuse embedded as a sample line the app generates.

## Run

```sh
python3 main.py
```

Stdlib only, deterministic. Writes the description (1-500 chars) to
`$MAKEFUN_OUTPUT_DIR/entry.txt` or `/output/entry.txt`, mirrored to
`output/entry.txt`, with fallbacks that never crash on an unwritable
path.
