---
title: "Multi-Product Order"
description: "Loads two or more packets in the order the work needs them."
trigger_phrases:
  - "multi-product order"
  - "two proton tools"
  - "proton backup to drive"
  - "ordered bundle"
version: 1.0.1.0
---

# Multi-Product Order

## 1. OVERVIEW

Loads two or more packets in the order the work needs them.

---

## 2. HOW IT WORKS

A request can name more than one product, such as a mailbox backup that ends up in Drive. The hub then loads each named packet in `tieBreak` order: VPN, Pass, Mail Bridge, Mail Export and Drive last. A connection or a secret comes before the step that uses it, and storage comes after the step that makes the file.

Every step keeps its own risk class, so a plan of two changes asks for two approvals.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `hub-router.json` | Router | `tieBreak` and the `orderedBundle` outcome |
| `ROUTER.md` | Router | Close calls |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `manual-testing-playbook/hub-routing/backup-into-drive.md` | Manual playbook | PS-007 |
| `scripts/check-routing.py` | Automated test | Replays the prompts |

---

## 4. SOURCE METADATA

- Group: Hub Routing
- Canonical catalog source: [`feature-catalog.md`](../feature-catalog.md)
- Feature file path: `feature-catalog/hub-routing/multi-product-order.md`

Related references:

- [PS-007: A mailbox backup that ends up in Drive](../../manual-testing-playbook/hub-routing/backup-into-drive.md)
