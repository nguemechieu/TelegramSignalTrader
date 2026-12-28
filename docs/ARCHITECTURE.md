# Architecture and risk boundaries

TST is a legacy MetaTrader Expert Advisor with two distinct entrypoints. It is not a TradeAdviser server worker, and no supported web execution API is established.

```text
Telegram update / chart event / market tick
    → platform-specific EA entrypoint
    → DiscordTelegram support modules and input configuration
    → signal/command interpretation and EA trading paths
    → MetaTrader terminal/broker
    → terminal and Telegram reporting
```

MT4 source is in `MT4/Experts/TelegramSignalTrader.mq4`; its main support entrypoint uses `DiscordTelegram/CMybot.mqh`. The MT5 entrypoint is `MT5/Expert/TelegramSignalTrader.mq5` and uses its own `DiscordTelegram` support tree. Both contain timer-driven Telegram initialization and chart/tick logic. They are not interchangeable binaries. Existing trading code includes more paths than the main entrypoint; therefore a startup check is not a complete transaction authorization design.

## Release-critical risks requiring independent validation

- Credential exposure: source safety checks and explicit configuration remove known default literals only. Rotate historical secrets; review all code, third-party libraries, history and binaries.
- Identity: username-filter configuration is insufficient as a sole durable authorization proof. Require immutable Telegram operator/chat IDs, account binding, message freshness, and duplicate/replay handling.
- Execution: legacy order-send logic needs independent review for pending-order prices, broker lot-step/minimum rules, uncertain results, bounded trade-context waiting, and position/account limits. Never resend an unconfirmed transaction simply because the response is missing.
- Operating mode: normal-terminal operation is not equivalent to a demo-account safety gate. Do not expose real-money remote execution on the strength of compiler or source checks.
- Privacy: screenshots, chat events and logs can expose account information. Verify explicit destination consent, no credential leakage and a minimal retention policy.
- Distribution: both legacy Docker configurations depend on old external installer/Wine tooling. They are not release candidates and must not be automatically published.

A full MT4 and MT5 MetaEditor build plus demo terminal acceptance is required before listing production downloads. No claim of approved or safe real-money trading is made.
