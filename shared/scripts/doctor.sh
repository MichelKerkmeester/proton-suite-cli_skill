#!/usr/bin/env bash
# Reports which Proton CLIs are installed and their versions.
# Read-only: it never signs in, opens a keychain or contacts an account.
# Exit codes: 0 at least one CLI found, 1 none found.
set -u

found=0

report() {
  local label="$1" path="$2" version="$3"
  if [ -n "$path" ]; then
    printf 'found    %-22s %s  %s\n' "$label" "$path" "$version"
    found=1
  else
    printf 'missing  %-22s\n' "$label"
  fi
}

first_line() { "$@" 2>/dev/null </dev/null | head -n 1; }

pass_path="$(command -v pass-cli || true)"
report 'Proton Pass' "$pass_path" "$([ -n "$pass_path" ] && first_line "$pass_path" --version)"

# The Drive version command also looks for updates and creates its cache folder,
# so only the path is reported.
report 'Proton Drive' "$(command -v proton-drive || true)" ''

vpn_path="$(command -v protonvpn || true)"
report 'Proton VPN' "$vpn_path" ''
if [ -z "$vpn_path" ] && [ "$(uname -s)" != 'Linux' ]; then
  printf '         Proton VPN has a CLI on Linux only. Use the app on this system.\n'
fi

# Starting Bridge can wake its keychain, so only the path is reported.
bridge_path="$(command -v protonmail-bridge || true)"
mac_bridge='/Applications/Proton Mail Bridge.app/Contents/MacOS/Proton Mail Bridge'
if [ -z "$bridge_path" ] && [ -x "$mac_bridge" ]; then bridge_path="$mac_bridge"; fi
report 'Proton Mail Bridge' "$bridge_path" ''

report 'Proton Mail Export' "$(command -v proton-mail-export-cli || true)" ''

if [ "$found" -eq 0 ]; then
  printf 'No Proton CLI found. Each packet has an install guide.\n'
  exit 1
fi
