---
title: "Proton Suite: Manual Testing Playbook"
description: "Routing scenarios for the Proton Suite hub: one per CLI and one for a product without a CLI."
trigger_phrases:
  - "proton suite manual testing"
  - "proton suite playbook"
importance_tier: "important"
contextType: "general"
version: 1.0.0.0
---

# Proton Suite: Manual Testing Playbook

> **EXECUTION POLICY**: Run every scenario for real. The only verdicts are `PASS`, `FAIL` or `SKIP`, and a `SKIP` names what blocked it.

---

## 1. OVERVIEW

These scenarios check which packet the hub picks. They need no Proton account and no installed CLI. Commands against a real account stay out of this playbook, because they need the operator's own sign-in and approval.

<!-- MANUAL_PLAYBOOK_RESULT_PERSISTENCE_CONTRACT -->
A run is complete when each verdict and its reason are saved in `benchmark/reports/<dated-run-label>/`.

---

## 2. SCENARIOS

### HUB ROUTING

| ID | Scenario | Expected mode |
|---|---|---|
| PS-001 | [A secret goes into a script unseen](./hub-routing/secret-into-script.md) | `cli-proton-pass` |
| PS-002 | [A folder goes to Drive](./hub-routing/folder-upload.md) | `cli-proton-drive` |
| PS-003 | [A VPN connection by country](./hub-routing/vpn-country.md) | `cli-proton-vpn` |
| PS-004 | [Bridge settings for a mail client](./hub-routing/bridge-imap-settings.md) | `cli-proton-mail-bridge` |
| PS-005 | [A mailbox backup](./hub-routing/mailbox-backup.md) | `cli-proton-mail-export` |
| PS-006 | [A product without a CLI](./hub-routing/product-without-cli.md) | none, the hub explains why |

---

## 3. RESULTS

Runs land in [`../benchmark/reports/`](../benchmark/reports/), one dated folder each.
