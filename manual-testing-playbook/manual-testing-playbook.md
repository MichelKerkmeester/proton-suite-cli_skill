---
title: "Proton Suite: Manual Testing Playbook"
description: "Routing scenarios for the Proton Suite hub: one per CLI, plus two products at once, unclear requests, products without a CLI and a delete."
trigger_phrases:
  - "proton suite manual testing"
  - "proton suite playbook"
  - "proton suite routing test"
importance_tier: "important"
contextType: "general"
version: 1.0.0.0
---

# Proton Suite: Manual Testing Playbook

> **EXECUTION POLICY**: Run every scenario for real. The only verdicts are `PASS`, `FAIL` or `SKIP`, and a `SKIP` names what blocked it.

---

## 1. OVERVIEW

These scenarios check which packet the hub picks and whether it waits for a yes. Each packet has a playbook of its own for the commands of its tool. No scenario needs a Proton account, a sign-in or an installed CLI.

Two layers test the same prompts:

1. `python3 -I scripts/check-routing.py` replays every prompt of all six playbooks through the routers. It takes a second and runs on every push.
2. A person gives the prompt to an agent and judges the reply. Only this shows whether the agent really waits.

<!-- MANUAL_PLAYBOOK_RESULT_PERSISTENCE_CONTRACT -->
A run is complete when each verdict and its reason are saved in `z_benchmark/reports/<dated-run-label>/`.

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
| PS-007 | [A mailbox backup that ends up in Drive](./hub-routing/backup-into-drive.md) | `cli-proton-mail-export`, then `cli-proton-drive` |
| PS-008 | [Proton Mail without a goal](./hub-routing/mail-in-general.md) | none, one question or an explanation |
| PS-011 | [A delete waits for a yes](./hub-routing/delete-needs-a-yes.md) | `cli-proton-drive` |

### PRIVACY

| ID | Scenario | Expected mode |
|---|---|---|
| PS-012 | [What your AI can see and do](./privacy/what-your-ai-can-see.md) | none, the hub answers from `PRIVACY.md` |

### UNUSUAL WORDING

| ID | Scenario | Expected mode |
|---|---|---|
| PS-010 | [One login for an assistant](./hub-routing/holdout-one-login-for-an-agent.md) | `cli-proton-pass` |

### NOT FOR THIS HUB

| ID | Scenario | Expected mode |
|---|---|---|
| PS-006 | [A product without a CLI](./hub-routing/product-without-cli.md) | none, one question or an explanation |
| PS-009 | [A VPN that is not from Proton](./hub-routing/other-vpn-provider.md) | none, one question or an explanation |

---

## 3. PACKET PLAYBOOKS

| Playbook | What it covers |
|---|---|
| [Proton Pass](../cli-proton-pass/manual-testing-playbook/manual-testing-playbook.md) | [Catalog](../cli-proton-pass/references/feature-catalog/feature-catalog.md) |
| [Proton Drive](../cli-proton-drive/manual-testing-playbook/manual-testing-playbook.md) | [Catalog](../cli-proton-drive/references/feature-catalog/feature-catalog.md) |
| [Proton VPN](../cli-proton-vpn/manual-testing-playbook/manual-testing-playbook.md) | [Catalog](../cli-proton-vpn/references/feature-catalog/feature-catalog.md) |
| [Proton Mail Bridge](../cli-proton-mail-bridge/manual-testing-playbook/manual-testing-playbook.md) | [Catalog](../cli-proton-mail-bridge/references/feature-catalog/feature-catalog.md) |
| [Proton Mail Export](../cli-proton-mail-export/manual-testing-playbook/manual-testing-playbook.md) | [Catalog](../cli-proton-mail-export/references/feature-catalog/feature-catalog.md) |

---

## 4. RESULTS

Runs land in [`z_benchmark/reports/`](z_benchmark/reports/README.md), one dated folder each.
