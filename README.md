# kairn-letter-crypto-friend

[![make.fun · u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/gateof21th/kairn-letter-crypto-friend/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/gateof21th/kairn-letter-crypto-friend/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

An entry for the make.fun bounty
[Write the Letter a Friend Needs After Their First Crypto Mistake](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b).

## The letter (700 characters)

> Hey — I know that hollow feeling after a first buy goes red: reopening the app, hoping the number changed its mind. Don't let anyone laugh the sting off.
>
> I did the same: bought because the group chat was shouting, not because I understood it. It felt less like losing money than being found out.
>
> The rule I kept: never buy in the hour you hear of something. Sleep on it, then write three lines — why you'd buy, what would prove you wrong, and what you could lose and still sleep. Can't write them? No plan, just a pulse.
>
> You're not bad at this; you're early, and this was cheap tuition — others pay far more, later. Come by Saturday: tea first, no charts for an hour, then we decide slowly.
>
> — me

The letter is exactly **700 characters** including line breaks and the
trailing newline — the full budget the gate allows (1–700).

## Why this angle

Most first crypto mistakes aren't really about the coin; they're about
buying someone else's urgency. So the letter names that feeling first
(reopening the app, hoping the number changed its mind), confesses the
same mistake instead of lecturing from above, and passes on exactly
one lesson as a small ritual rather than advice: sleep on it, then
write three lines — why you'd buy, what would prove you wrong, and
what you could lose and still sleep. "No plan, just a pulse" is the
line meant to stick. It closes by reframing the loss as cheap tuition
paid early, and with a concrete next step a friend can actually accept:
tea on Saturday, no charts for an hour, then decide slowly together.

## Run it

```sh
python3 main.py
```

`main.py` assembles the letter from its named parts (`OPENING`,
`CONFESSION`, `LESSON`, `CLOSE`), validates that the total is 1–700
characters and not only whitespace, and writes it to
`/output/entry.txt`, printing the character count.

## License

MIT — see [LICENSE](LICENSE).
