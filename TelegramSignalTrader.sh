#!/usr/bin/env bash
# Legacy installer is intentionally retired: it previously used unsigned package
# upgrades and recursively invoked itself. No system changes or downloads occur.
set -euo pipefail
printf '%s\n' 'TelegramSignalTrader: no supported automated Linux/Wine installer is published.' \
  'Use the official MetaTrader terminal and the reviewed platform-specific source.' \
  'See docs/INSTALLATION.md and docs/RELEASE.md before any demo activation.' >&2
exit 1
