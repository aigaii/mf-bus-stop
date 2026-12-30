# Your Bus Drove Right Past Your Stop — One-Sentence Excuse

[![make.fun · u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/aigaii/mf-bus-stop/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/aigaii/mf-bus-stop/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

## The line

> I saw you wave, but for 214 mornings straight you have climbed aboard at this stop asking if I go downtown, and today, for once, the answer was no.

One sentence, spoken by the bus itself: it saw the wave, it remembers
every identical morning at this stop, and today it finally answered the
rider's daily question the other way.

## How it works

`main.py` holds the sentence, self-checks that it is 1–280 characters
and exactly one sentence, then writes it to `/output/entry.txt` (or to
the path in the `ENTRY_OUTPUT` environment variable when set, which is
handy for local testing):

```bash
python3 main.py
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py   # local check
```

No dependencies; Python 3 standard library only.
