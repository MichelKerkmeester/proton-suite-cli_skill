---
title: "Proton Mail Bridge: Feature Catalog"
description: "Unified capability inventory for the Proton Mail Bridge packet, covering launch flags, account sign-in, server settings, certificates, diagnostics and local SMTP access."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "proton mail bridge"
  - "protonmail-bridge"
  - "bridge cli"
  - "feature catalog"
  - "privacy and data protection"
  - "proton mail bridge privacy"
  - "proton mail bridge ai access"
  - "what can the ai see"
---

# Proton Mail Bridge: Feature Catalog

## Overview

Proton Mail Bridge gives a mail client or script local IMAP and SMTP access to Proton Mail. The operator runs it to add a Proton account and set up a mail client.

| Category | Features | Details |
|---|---|---|
| [Shell and flags](#shell-and-flags) | 2 | [features--shell-flags-and-diagnostics.md](features--shell-flags-and-diagnostics.md) |
| [Accounts and access](#accounts-and-access) | 3 | [features--accounts-and-settings.md](features--accounts-and-settings.md) |
| [Server and client settings](#server-and-client-settings) | 5 | [features--accounts-and-settings.md](features--accounts-and-settings.md) |
| [Diagnostics and send](#diagnostics-and-send) | 2 | [features--shell-flags-and-diagnostics.md](features--shell-flags-and-diagnostics.md) |
| [Privacy](#privacy) | 1 | [features--accounts-and-settings.md](features--accounts-and-settings.md) |

---

## Shell and flags

| Feature | What it does |
|---|---|
| [Launch And Shell Entry](features--shell-flags-and-diagnostics.md#launch-and-shell-entry) | Launch Bridge into its interactive shell, print the installed version and show the top level help. |
| [Binary Flags And Logging](features--shell-flags-and-diagnostics.md#binary-flags-and-logging) | Set the logging, profiling and rendering flags when you start the Bridge binary and leave the hidden flags to Proton launchers. |

---

## Accounts and access

| Feature | What it does |
|---|---|
| [Sign-In And Account Status](features--accounts-and-settings.md#sign-in-and-account-status) | Add a Proton account to Bridge, check each account status and read the IMAP and SMTP settings for a mail client. |
| [Sign-Out, Delete And Repair](features--accounts-and-settings.md#sign-out-delete-and-repair) | Log out one account, delete one account for good or repair all accounts and their cached mail. |
| [Clear Local Data](features--accounts-and-settings.md#clear-local-data) | Remove every stored account or run a factory reset of all local Bridge data. |

---

## Server and client settings

| Feature | What it does |
|---|---|
| [Ports And Transport Security](features--accounts-and-settings.md#ports-and-transport-security) | Change the local IMAP and SMTP ports and switch their transport security between STARTTLS and SSL. |
| [Account Mode And Cache Location](features--accounts-and-settings.md#account-mode-and-cache-location) | Switch combined and split address mode for an account and choose the message cache folder. |
| [Proxy And Apple Mail Setup](features--accounts-and-settings.md#proxy-and-apple-mail-setup) | Allow alternative routing through a proxy when Proton is blocked and configure Apple Mail on macOS. |
| [TLS Certificates](features--accounts-and-settings.md#tls-certificates) | Check, install, remove on macOS, export and import the Bridge TLS certificate. |
| [Mail Visibility, Updates and Telemetry](features--accounts-and-settings.md#mail-visibility-updates-and-telemetry) | Control All Mail visibility, update channels, automatic updates and usage diagnostics. |

---

## Diagnostics and send

| Feature | What it does |
|---|---|
| [Diagnostics And Bad Events](features--shell-flags-and-diagnostics.md#diagnostics-and-bad-events) | Find the log folder, read help and credits, check the version, answer a bad event and run the mailbox state check. |
| [Local SMTP Send](features--shell-flags-and-diagnostics.md#local-smtp-send) | Send mail through the local SMTP server from a mail client or script with operator approval. |

---

## Privacy

| Feature | What it does |
|---|---|
| [Privacy and data protection](features--accounts-and-settings.md#privacy-and-data-protection) | Explains what your AI can see and do with your Proton Mail Bridge data and how to limit that. |
