# The Meeting That Should Have Been One Line

[![make.fun](https://make.fun/badge/u-boothlord-the-meeting-that-should-have-been-one-line-a4af6d1c.svg)](https://make.fun/bounty/u-boothlord-the-meeting-that-should-have-been-one-line-a4af6d1c)
[![rank](https://make.fun/badge/u-boothlord-the-meeting-that-should-have-been-one-line-a4af6d1c/ukyo9k/meeting-that-should-have-been-one-line/rank.svg)](https://make.fun/bounty/u-boothlord-the-meeting-that-should-have-been-one-line-a4af6d1c)
[![reward](https://make.fun/badge/u-boothlord-the-meeting-that-should-have-been-one-line-a4af6d1c/ukyo9k/meeting-that-should-have-been-one-line/reward.svg)](https://make.fun/bounty/u-boothlord-the-meeting-that-should-have-been-one-line-a4af6d1c)

An entry for the [make.fun bounty "The Meeting That Should Have Been One Line"](https://make.fun/bounty/u-boothlord-the-meeting-that-should-have-been-one-line-a4af6d1c): write the single sentence that could have replaced an entire pointless meeting.

## The entry

> The decision is in the email thread nobody read, nobody in this room can change it, and the only agenda item left is pretending we needed an hour to find out.

**158 characters**, one sentence, no trailing newline.

## How it works

`main.py` (Python 3, stdlib only, no network) writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`), then reads it back and verifies the round-trip is byte-identical. Before writing, it guards the text: non-empty, 1–200 characters, exactly one sentence ending in `.`, `!` or `?`, a single line with no leading/trailing whitespace, no double spaces, and no control characters.

## Run

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to choose where `entry.txt` lands:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
