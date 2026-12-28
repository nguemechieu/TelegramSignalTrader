# Installation and demo configuration

TST runs as an Expert Advisor inside MetaTrader, not as a standalone Windows desktop executable or inside the TradeAdviser web application. Do not use a real-money account with an unverified build.

## Platform setup

- **MT4:** use `MT4/Experts/TelegramSignalTrader.mq4` and the matching `MT4/Include/` tree.
- **MT5:** use `MT5/Expert/TelegramSignalTrader.mq5` and the matching `MT5/Include/` tree. Copy the EA into the terminal's `MQL5/Experts` directory despite the repository folder spelling.
- Install the correct terminal with your broker or MetaTrader's official distribution. Windows is the initial acceptance target. Linux/Wine and Docker are not supported releases at this time.
- Use the terminal's **File → Open Data Folder** command. Merge the corresponding include tree into the `MQL4/Include` or `MQL5/Include` directory of an isolated terminal profile; do not mix libraries between MT4 and MT5.
- Compile in that terminal's MetaEditor; review every warning and error. Existing source directives refer to tester resources; resolve any missing dependencies instead of ignoring compilation or initialization errors.

## Local inputs

Create a new dedicated Telegram bot and private testing chat. Never place the token or any credentials in Git or a shared preset. Select only the endpoints needed for the reviewed test in the terminal's WebRequest allowlist (the Telegram Bot API endpoint is `https://api.telegram.org`); deny unneeded endpoints and DLL imports.

Configure the exact token input (`InpToken`), a nonempty, explicitly approved operator username filter (`InpUserNameFilter`), a private chat identifier for the MT4 `ChatID` field, and any required licensed configuration from the authorized maintainer. The development patch leaves credential and routing defaults unset. Other controls vary between the MT4 and MT5 source trees. Do not assume a blank filter authorizes nobody or rely solely on a username as a durable identity.

The original EA rejects tester execution outside its supported terminal run mode. A compiler pass or Strategy Tester result alone cannot validate network polling or order routing. Use a dedicated demo terminal to test real message handling without risking funds.

## Demo acceptance

1. With trading disabled, attach the fresh EA to a demo chart and verify the account, broker, symbol, configuration and network status. Missing token/allowlist and wrong chat must not accept remote operations.
2. Verify that unauthorized, expired and duplicate messages cannot cause an action, including after restart. Confirm notifications contain no secrets or sensitive account details.
3. In a separately approved demo test, exercise each supported order and cancellation path with explicit limits, then compare the terminal report to the broker's confirmations. An ambiguous submission must be reconciled before retry.
4. Remove the EA, disable AutoTrading/Algo Trading, revoke the test token, and check outstanding orders directly with the broker.

See [release acceptance](RELEASE.md) and [security policy](../SECURITY.md). No actual demonstration results are claimed yet.
