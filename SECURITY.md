# Security policy

## Release status

No independently verified production TST release is currently published. Historical source and compiled EX4/EX5 artifacts must not be assumed safe. The repository previously contained hardcoded Telegram bot tokens, account-routing defaults and credential-like input strings. The development correction removes the known literals and requires explicit operator configuration at startup; removing them does **not** revoke the credentials or remove them from Git history.

### Required owner action before distribution

- Rotate historically exposed Telegram bot tokens with BotFather and revoke the old tokens. Review bot membership, permissions and access.
- Rotate any account passwords, license credentials, API keys or other secrets that appeared in source, builds, or shared configuration. Revoke old credentials and investigate unexpected activity.
- Do not reuse old EX4/EX5 files, copies, caches, Docker images, archives or configuration presets. Build new binaries from an independently reviewed source commit.
- Keep terminal logins, bot tokens and private chat identifiers off Git, release archives, screenshots, logs and support records. Use a dedicated minimal-permission bot and private demo account.
- Source safety CI detects known credential patterns, not every possible secret. Review full history, dependencies, authorization paths, parser behavior, order idempotency and executable provenance independently before release.
- An allowlisted Telegram username alone is **not** robust proof of authorization. Validate numeric Telegram identities, message freshness and replay protection, current broker account identity and explicit permission boundaries. Never enable real-money remote trading until the independent acceptance gates pass.

Report suspected incidents privately via the repository's GitHub security advisory reporting interface if available; otherwise contact the maintainer privately through the official TradeAdviser support channel. Do not include raw tokens, brokerage login details, personal chat content or account records in public issues.

For urgent suspected unauthorized trading, disconnect the EA from the terminal, disable AutoTrading/Algo Trading, revoke the bot token, and check the broker directly for actual pending or filled orders. Do not blindly retry or cancel an uncertain operation.
