---
title: "TLS Certificates"
description: "Check, install, remove, export and import the Bridge TLS certificate."
trigger_phrases:
  - "TLS Certificates"
  - "bridge cert status"
  - "bridge cert install"
  - "bridge cert export"
  - "bridge certificate install"
version: 1.0.0.0
---

# TLS Certificates (cert status, cert install, cert uninstall, cert export, cert import)

## 1. OVERVIEW

Check, install, remove, export and import the Bridge TLS certificate.

The operator uses these commands when a mail client rejects the Bridge certificate or when a client needs its own copy of the certificate. `cert status` reports trust, `cert install` and `cert uninstall` change system trust, `cert export` writes certificate files and `cert import` loads a custom certificate. Approval stays inside the safety rules because install can need an OS popup and export can write a private key.

---

## 2. HOW IT WORKS

### Commands And Risk

| Command | Risk | Effect and prompt |
|---|---|---|
| `cert status` | Read | Lists trust for the active Bridge TLS certificate when the platform supports certificate install. Prints `The system trusts the active Bridge TLS certificate.` or `The system does not trust the active Bridge TLS certificate.` On Windows with a custom certificate it prints `Windows trust for custom certificates is managed outside Bridge.` |
| `cert install` | Change | Installs or repairs trust for the Bridge TLS certificate when the platform supports certificate install. Prints `The Bridge TLS certificate is already trusted.`, `The Bridge TLS certificate is installed.` or `Certificate installation cancelled.`. Windows asks `Install the Bridge certificate so your email client can connect securely?` Other systems open a system popup |
| `cert uninstall` | Change | macOS only. Removes the Bridge TLS certificate from the system trust store. Prints `The Bridge TLS certificate was removed from the trust store.` |
| `cert export` | Access | Prompts `Enter a path to which to export the TLS certificate used for IMAP and SMTP: `. Writes the certificate and on platforms that return a key filename the private key with mode `0600`. Prints `TLS certificate exported to <location>` or `Public TLS certificate exported to <location>` |
| `cert import` | Change | Prompts for the `cert.pem` path and the `key.pem` path. Prints `TLS certificate imported. Restart Bridge to use it.` |

### Approval And Gaps

`cert status` is Read. Show the exact command and wait for a yes before `cert install`, `cert uninstall`, `cert export` or `cert import`. The yes names the system trust store or the export folder. Before `cert export`, say that the command can write the private key and wait for a yes on the target folder. On Windows Bridge asks a consent question. Other systems open a system popup and ask the operator for OS credentials. If the operator cancels the popup Bridge prints `Certificate installation cancelled.`

The platform support check for `cert status` and `cert install` is `certs.NewInstaller().OSSupportCertInstall()` and the Proton sources do not list the platforms it returns. `cert uninstall` exists only on macOS. With a custom certificate on Windows Bridge prints `Windows trust for custom certificates is managed outside Bridge.` and the operator must manage trust in Windows. After `cert import`, restart Bridge to use the certificate. If `cert uninstall` runs with no trusted certificate the source reports `the Bridge TLS certificate is not installed in the OS keychain`. A mail client can still reject a certificate until it restarts and trusts the same store.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Certificate commands, prompts, outputs and risk classes. |
| `cli-proton-mail-bridge/references/bridge-workflows.md` | Shared | Trust the TLS certificate workflow with approval points. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Certificate trust, custom certificate and cancelled popup fixes. |
| `cli-proton-mail-bridge/references/install-and-auth.md` | Shared | Log locations and private data warning that apply to certificate files. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/routing-intents/trust-bridge-certificate.md` | Manual playbook | Checks that an untrusted certificate request names `cert status` and `cert install` and waits for a yes. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

---

## 4. SOURCE METADATA

- Group: Server And Client Settings
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `server-and-client-settings/tls-certificates.md`

Related references:
- [proxy-and-apple-mail-setup.md](proxy-and-apple-mail-setup.md) covers Apple Mail setup which can install the certificate first.
- [ports-and-transport-security.md](ports-and-transport-security.md) covers the ports that use the certificate.
