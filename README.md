# Do weekend Bitcoin moves stick?

After **44 of 51 weekends in 2026**, Bitcoin touched its Friday price again within 5 days.

**Live tracker for this weekend:** https://squelchalerts.github.io/bitcoin-weekend-tracker/

![Weekend card](card_weekend_1226.png)

| Year | Weekends that came back | Share |
|---|---|---|
| 2018 | 43 of 52 | 83% |
| 2019 | 37 of 52 | 71% |
| 2020 | 37 of 52 | 71% |
| 2021 | 42 of 52 | 81% |
| 2022 | 45 of 53 | 85% |
| 2023 | 40 of 52 | 77% |
| 2024 | 39 of 52 | 75% |
| 2025 | 44 of 52 | 85% |
| 2026 | 44 of 51 | 86% |
| All | 371 of 468 | 79% |

## The catch

This is a habit, not a trade signal. Weekend moves are usually small, and small moves are easier to undo. In 2026, when Bitcoin did not come back, it typically ran about 10% further away at its worst within 5 days.

## Method

Coinbase BTC-USD hourly prices. Friday price = midnight UTC as Friday ends. Weekend = the next 48 hours. "Came back" = touched the Friday price at least once in the 5 days after that. The same rule on two-day moves starting Monday to Thursday gives about 60%.

`bitcoin_weekends_2018_2026.csv` has all 468 weekends. Missing hours in Coinbase's data are skipped.

## Who made this

[Squelch](https://squelchalerts.com), a Telegram bot for big moves, liquidations, whale transfers and news. [Try it free for 24 hours](https://t.me/SquelchAlertsBot?start=gh_weekend_1226).

This shows what happened, not what will happen. Not financial advice. Not affiliated with Coinbase. Data free to use with a link back (CC BY 4.0).
