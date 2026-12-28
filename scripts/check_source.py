"""Fail-closed static source hygiene checks; never prints a credential."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
TOKEN = re.compile(r"(?<!\d)\d{6,12}:[A-Za-z0-9_-]{20,}")
ENTRYPOINTS = (
    "MT4/Experts/TelegramSignalTrader.mq4",
    "MT5/Expert/TelegramSignalTrader.mq5",
)
LEGACY_BINARIES = (
    "MT4/Experts/TelegramSignalTrader.ex4",
    "MT5/Expert/TelegramSignalTrader.ex5",
)
RUNTIME_HEADERS = (
    "MT4/Include/DiscordTelegram/CMybot.mqh",
    "MT4/Include/DiscordTelegram/TRADEEXPERT_INPUTS_PARAMETRES.mqh",
    "MT5/Include/DiscordTelegram/TRADEEXPERT_INPUTS_PARAMETRES.mqh",
    ENTRYPOINTS[1],
)
CREDENTIAL_DEFAULT = re.compile(
    r'^\s*(?:(?:input|extern)\s+)?string\s+'
    r'(?:InpToken|InpTocken|InpUserNameFilter|LICENSE_KEY|email|password|'
    r'license_key|user_password|_username|_password|InpChannel|CHANNEL_NAME|'
    r'channel_name|channel|UserName|servers|user_name)\s*=\s*"[^"\r\n]+"',
    re.MULTILINE,
)
ROUTING_DEFAULT = re.compile(
    r"^\s*(?:(?:input|extern)\s+)?long\s+"
    r"(?:ChatID|chatID|InpChannelChatID|InpChatID2|InpChatID)\s*=\s*-?[1-9]\d*",
    re.MULTILINE,
)


def decode_source(raw: bytes) -> str:
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        return raw.decode("utf-16")
    if raw.startswith(b"\xef\xbb\xbf"):
        return raw.decode("utf-8-sig")
    if b"\0" in raw[:256]:
        return raw.decode("utf-16-le" if raw[1:2] == b"\0" else "utf-16-be")
    return raw.decode("utf-8", errors="replace")


def scan_source(relative: str, raw: bytes) -> list[str]:
    try:
        source = decode_source(raw)
    except UnicodeError:
        return ["source encoding could not be validated"]
    findings = []
    if TOKEN.search(source):
        findings.append("Telegram-token-like literal")
    if relative in RUNTIME_HEADERS:
        if CREDENTIAL_DEFAULT.search(source):
            findings.append("nonempty credential or identity default")
        if ROUTING_DEFAULT.search(source):
            findings.append("nonzero private routing default")
    if relative in ENTRYPOINTS:
        # This is a narrow regression guard, not proof that authorization is
        # enforced across all message and execution paths.
        if not re.search(
            r"StringLen\(InpToken\)\s*==\s*0\s*\|\|\s*StringLen\(InpUserNameFilter\)\s*==\s*0",
            source,
        ):
            findings.append("missing startup configuration guard")
    return findings


def check_tree(root: Path) -> list[str]:
    problems = []
    for relative in (*ENTRYPOINTS, *RUNTIME_HEADERS):
        if not (root / relative).is_file():
            problems.append(relative + ": required source missing")
    for relative in LEGACY_BINARIES:
        if (root / relative).exists():
            problems.append(relative + ": unreviewed compiled product file")
    for directory in ("MT4", "MT5"):
        for path in sorted((root / directory).rglob("*")):
            if path.suffix.lower() not in {".mq4", ".mq5", ".mqh"}:
                continue
            relative = path.relative_to(root).as_posix()
            if path.is_symlink():
                problems.append(relative + ": source symlink not allowed")
                continue
            if not path.is_file():
                continue
            try:
                for problem in scan_source(relative, path.read_bytes()):
                    problems.append(relative + ": " + problem)
            except OSError:
                problems.append(relative + ": source unreadable")
    return problems


def main() -> int:
    problems = check_tree(ROOT)
    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        print("Source safety check failed. No release permitted.", file=sys.stderr)
        return 1
    print("Source hygiene checks passed; MetaEditor compilation and demo execution remain unverified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
