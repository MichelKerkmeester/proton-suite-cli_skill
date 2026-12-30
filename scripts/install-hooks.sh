#!/usr/bin/env bash
# ───────────────────────────────────────────────────────────────
# COMPONENT: Hook Installer
# ───────────────────────────────────────────────────────────────
# Turns on the privacy check for this clone. Run once after cloning.
# Exit codes: 0 installed, other when git or a file command failed.
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"
git config core.hooksPath .githooks
if [[ ! -f .privacy-denylist ]]; then
  cp .privacy-denylist.example .privacy-denylist
  chmod 600 .privacy-denylist
  printf 'created .privacy-denylist: add your own private terms\n'
fi
python3 -I scripts/privacy-check.py --self-test
printf 'privacy check is on for commits and pushes\n'
