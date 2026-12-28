# TelegramSignalTrader (TST)

![TelegramSignalTrader](TelegramSignalTrader_Logo.png)

**Telegram-connected Expert Advisor for MetaTrader 4 and MetaTrader 5.** TST is a separate project from the TradeAdviser web platform and StellarBot.

> Development source only. No independently verified release is published. Do not run historical compiled EX4/EX5 files, especially with real funds.

## What is in this repository

| Component | Repository location | Current evidence |
|---|---|---|
| MT4 Expert Advisor | `MT4/Experts/TelegramSignalTrader.mq4` | Source present; legacy source version 2.01; compilation and broker acceptance pending |
| MT5 Expert Advisor | `MT5/Expert/TelegramSignalTrader.mq5` | Source present; compilation and broker acceptance pending |
| Telegram and trading support | `MT4/Include/DiscordTelegram/`, `MT5/Include/DiscordTelegram/` | Existing integration code; user authorization, order handling and privacy still require end-to-end validation |
| Docker / Linux | `MT4.Dockerfile`, `MT5.Dockerfile` | Legacy experiments; not supported distributions |

The existing EA code contains market-signal generation, order-management paths, chart screenshots and Telegram messaging. These describe the source, not certified real-money capability. Remote execution can expose a trading account to loss; never assume message authenticity, guaranteed fills, or profitability.

## Getting started

1. Use the correct MetaTrader terminal from a trusted broker or official MetaTrader source. Use **only an isolated demo account** during development.
2. Open **File → Open Data Folder** in the terminal; copy the corresponding source tree to `MQL4/Experts` and `MQL4/Include`, or to `MQL5/Experts` and `MQL5/Include` respectively. The repository's MT5 source folder is named `Expert` (singular), while the terminal uses `Experts`.
3. Open the EA in the corresponding MetaEditor. Compile from the reviewed source with zero errors; do not reuse checked-in historical binaries.
4. Read the [installation and demo setup guide](docs/INSTALLATION.md) before attaching the EA. Keep AutoTrading/Algo Trading disabled until the demo acceptance checklist calls for a deliberate test.
5. Use a new dedicated Telegram bot and explicit operator allowlist, and configure any private destinations locally. Never paste tokens or passwords into an issue or repository.

## Documentation

- [Project wiki home](docs/wiki/Home.md)
- [Installation and demo configuration](docs/INSTALLATION.md)
- [Architecture and risk boundaries](docs/ARCHITECTURE.md)
- [Release acceptance and distribution](docs/RELEASE.md)
- [Security policy](SECURITY.md)

Source safety checks:

```bash
python3 scripts/check_source.py
python3 -m unittest discover -s tests -v
```

These checks do not compile MetaTrader source and do not prove broker execution.

## Official distribution

The intended software download center is [TradeAdviser.org](https://www.tradeadviser.org/download). Only a separately reviewed, versioned, checksummed release should be listed there. No public TST release is currently verified. Development archives and CI artifacts are not production installers.

## Support and license

Report ordinary defects with sanitized reproduction steps in [GitHub Issues](https://github.com/nguemechieu/TelegramSignalTrader/issues). Report security vulnerabilities through the process in [SECURITY.md](SECURITY.md). Do not attach credentials, account statements or order records.

Apache License 2.0; see [LICENSE](LICENSE). Third-party includes retain their own notices and require distribution review.
