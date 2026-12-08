# Funniest CAPTCHA One-Liner

[![make.fun · u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/wantakimax6/funniest-captcha-one-liner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/wantakimax6/funniest-captcha-one-liner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![repo](https://img.shields.io/badge/repo-wantakimax6%2Ffunniest--captcha--one--liner-blue)](https://github.com/wantakimax6/funniest-captcha-one-liner)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**Funniest CAPTCHA One-Liner** is an entry for the
[make.fun bounty **Funniest CAPTCHA One-Liner**](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
— one original line, at most 200 characters, that a CAPTCHA challenge
says to a human trying to prove they are not a robot. A judge model
pairs the lines head to head and picks the one that lands hardest.

The line:

> Congratulations — you clicked 'I'm not a robot' exactly like a human. So did the last 4,000 bots. Anyway, pick the bicycles.

The joke is the CAPTCHA's own voice: warm, fake-polite congratulations
for clicking the checkbox exactly like a human, undercut in the same
breath — the last 4,000 bots did exactly the same thing, so the human's
proof is worthless. The kicker, "Anyway, pick the bicycles", is the
machine's tiny bit of power on display: it was never convinced, and it
still makes the human do the chore. Polite, suspicious, faintly smug —
a line only a CAPTCHA could say, and the sting lands on the first read.

## How it works

`main.py` writes that line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(124 characters — inside the bounty gate of 1 to 200 characters) and
checks the length, the single-line rule and the UTF-8 round trip
itself before writing, so an over-long or malformed line can never
reach the judge. It reads the file back after writing and confirms it
is byte-identical to the validated line before reporting success.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Uniqueness

All 125 published submissions for this bounty were listed via the
make.fun API with full cursor paging (100 + 25). Every one of them is
source-withheld with an empty repository URL, so no published entry
text is publicly retrievable and a text-level duplicate check against
the field is impossible from public data. The line above is original,
written fresh in this session and copied from nowhere.
