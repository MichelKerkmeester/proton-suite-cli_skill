#!/usr/bin/env bash
# ───────────────────────────────────────────────────────────────
# COMPONENT: Proton CLI Doctor
# ───────────────────────────────────────────────────────────────
# Reports which Proton CLIs are installed. Shows the version for Proton Pass only.
# Read-only: it never signs in, opens a keychain or contacts an account.
# Exit codes: 0 at least one CLI found, 1 none found.
set -euo pipefail

# ───────────────────────────────────────────────────────────────
# 1. HELPERS
# ───────────────────────────────────────────────────────────────

found=0

# Prints one line for a tool: label, path and version.
report() {
  local label="$1" path="$2" version="${3:-}"
  if [[ -n "$path" ]]; then
    printf 'found    %-22s %s  %s\n' "$label" "$path" "$version"
    found=1
  else
    printf 'missing  %-22s\n' "$label"
  fi
}

find_binary() { command -v "$1" || true; }

# ───────────────────────────────────────────────────────────────
# 2. TOOLS
# ───────────────────────────────────────────────────────────────

pass_path="$(find_binary pass-cli)"
pass_version=''
if [[ -n "$pass_path" ]]; then
  pass_version="$("$pass_path" --version 2>/dev/null </dev/null | head -n 1 || true)"
fi
report 'Proton Pass' "$pass_path" "$pass_version"

# The Drive version command also looks for updates and creates its cache folder,
# so only the path is reported.
report 'Proton Drive' "$(find_binary proton-drive)"

vpn_path="$(find_binary protonvpn)"
report 'Proton VPN' "$vpn_path"
if [[ -z "$vpn_path" && "$(uname -s)" != 'Linux' ]]; then
  printf '         Proton VPN has a CLI on Linux only. Use the app on this system.\n'
fi

# Starting Bridge can wake its keychain, so only the path is reported.
bridge_path="$(find_binary protonmail-bridge)"
mac_bridge='/Applications/Proton Mail Bridge.app/Contents/MacOS/Proton Mail Bridge'
if [[ -z "$bridge_path" && -x "$mac_bridge" ]]; then
  bridge_path="$mac_bridge"
fi
report 'Proton Mail Bridge' "$bridge_path"

report 'Proton Mail Export' "$(find_binary proton-mail-export-cli)"

# ───────────────────────────────────────────────────────────────
# 3. RESULT
# ───────────────────────────────────────────────────────────────

if [[ "$found" -eq 0 ]]; then
  printf 'No Proton CLI found. Each packet has an install guide.\n'
  exit 1
fi
