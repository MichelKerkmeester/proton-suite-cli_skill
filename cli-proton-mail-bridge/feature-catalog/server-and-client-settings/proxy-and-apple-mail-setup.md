---
title: "Proxy And Apple Mail Setup"
description: "Allow alternative routing through a proxy and configure Apple Mail on macOS."
trigger_phrases:
  - "Proxy And Apple Mail Setup"
  - "bridge proxy allow"
  - "bridge alternative routing"
  - "configure apple mail bridge"
  - "bridge configure-apple-mail"
version: 1.0.1.0
---

# Proxy And Apple Mail Setup (proxy allow, proxy disallow, configure-apple-mail)

## 1. OVERVIEW

Allow alternative routing through a proxy and configure Apple Mail on macOS.

The operator uses these commands when Proton is blocked on the network or when Apple Mail needs Bridge configuration on macOS. Each command is a Change action and waits for a yes on the exact command and target.

---

## 2. HOW IT WORKS

### Commands And Risk

| Command | Argument | Risk | Effect and prompt |
|---|---|---|---|
| `proxy allow` | none | Change | Allows alternative routing through a third party when Proton is blocked. Asks `Are you sure you want to allow bridge to do this?` |
| `proxy disallow` | none | Change | Disallows alternative routing. Asks `Are you sure you want to stop bridge from doing this?` |
| `configure-apple-mail` | optional index or account name | Change | macOS only. Configures Apple Mail for the account. Asks `Are you sure you want to configure Apple Mail for <user> with address <address>?`. Installs the TLS certificate first when it is not trusted |

### Approval And Gaps

Show the exact command and target and wait for a yes before each command runs. For `proxy allow`, say that traffic can route through a third party. For `configure-apple-mail`, name the account and address. If the TLS certificate is not trusted, the command installs it first and an OS popup or admin credentials can be needed. `configure-apple-mail` exists on macOS only. The source gives no other proxy provider detail.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Proxy and Apple Mail commands, prompts and risk classes. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Proton blocked network fix and certificate install context. |
| `cli-proton-mail-bridge/references/bridge-workflows.md` | Shared | Certificate trust workflow that can run before Apple Mail setup. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/routing-intents/proxy-alternative-routing.md` | Manual playbook | Checks that a blocked network request proposes `proxy allow` and waits for a yes. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

---

## 4. SOURCE METADATA

- Group: Server And Client Settings
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `server-and-client-settings/proxy-and-apple-mail-setup.md`

Related references:
- [tls-certificates.md](tls-certificates.md) covers certificate trust and export.
- [ports-and-transport-security.md](ports-and-transport-security.md) covers the local ports Apple Mail reaches.
