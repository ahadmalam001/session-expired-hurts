# session-expired-hurts

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/ahadmalam001/session-expired-hurts/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/ahadmalam001/session-expired-hurts/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Entry for the make.fun bounty **Your Session Has Expired: The
One-Line Version That Hurts**. One line, at most 199 characters,
for the message every web form eventually shows you.

## The line

> Your session expired 14 minutes ago. Everything you typed since then was a diary. Please log in again.

The pain is in the timing. Not "just now" — fourteen minutes
ago, which means the long, careful answer you were composing
was never being saved at all. Calling it a diary reframes the
whole effort: you were not filling in a form, you were writing
privately to no one. Then the polite "Please log in again"
arrives as if nothing happened, which is exactly how the real
message behaves.

102 characters. Short on purpose — the real popup is short too,
and the emptiness after it is where the loss sinks in.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when set). Standard library
only, no network, deterministic.
