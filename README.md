# The Funniest One-Line Excuse for Forgetting a Birthday

[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/gdd-sys/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/gdd-sys/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)

## The entry

> I didn't forget your birthday: I remembered three weeks early, ate a whole cake alone in your honour, and by the actual day my brain had filed you under 'handled.'

One line, 163 characters — inside the 200-character gate.

## Why it works

- **Denial first, evidence second.** "I didn't forget your birthday:" is delivered with total confidence, and the colon promises proof. What follows is not proof; it is a confession.
- **Escalating absurdity.** Remembering three weeks early sounds diligent until it turns into eating a whole cake alone "in your honour" — the celebration happened, the guest of honour just wasn't invited. Each beat makes the speaker look worse while their tone never wavers.
- **Specific detail.** "Three weeks," "a whole cake," "alone" — concrete numbers and images read as a real person talking, not a generic joke template.
- **Final-word punch.** "Filed you under 'handled.'" reframes a friend as a closed support ticket. The coldest possible ending, presented as a clerical misunderstanding, is the laugh the whole line builds toward.
- **No borrowed excuses.** No busy schedule, no failed reminder, no calendar conspiracy, no dog. The mechanism — celebrating so early and so selfishly that the actual day felt already dealt with — is the fresh part, and `main.py` bans the clichés outright so an edit can't drift into them.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only. The program validates the line (one line, ≤200 characters, four comic beats in order, no banned clichés, punch word last), writes `/output/entry.txt`, then reads it back and verifies it byte-for-byte before reporting success.

## License

MIT — see [LICENSE](LICENSE).
