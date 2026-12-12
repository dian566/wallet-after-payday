# Your Wallet the Day After Payday: One Honest Line

[![make.fun](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=badge&utm_campaign=bounty)
[![Rank](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/dian566/wallet-after-payday/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![Reward](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/dian566/wallet-after-payday/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)

A make.fun bounty entry: one honest line (max 200 characters) that a wallet
would say the day after payday, in the wallet's own voice — naming the exact
purchase that emptied it.

## The entry

> Yesterday I was rent, groceries and dignity; today I'm $7.18, a crumpled ATM slip, and the $240 jacket you swore was 'basically free at 40% off.'

The joke is in the accounting: yesterday the wallet held a whole month of
responsible plans; today it holds loose change, the receipt nobody wants to
look at, and one discounted jacket that was somehow treated as income.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` validates the entry first (exactly one line, 1–200 characters,
not whitespace-only, valid UTF-8) and then writes it to `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
