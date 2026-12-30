---
title: "Risk Classes And Approval"
description: "Sorts every command into read, change, access or destroy and asks for a yes where one is needed."
trigger_phrases:
  - "risk classes and approval"
  - "proton approval rules"
  - "proton risk classes"
  - "ask before delete"
version: 1.0.1.0
---

# Risk Classes And Approval

## 1. OVERVIEW

Sorts every command into read, change, access or destroy and asks for a yes where one is needed.

---

## 2. HOW IT WORKS

A read runs when the request asks for it. A change, an access command or a destroy command is shown first, with its exact target, and waits for a yes. A yes covers the command that was shown and no other.

Access also covers sign-in and every command that shows or writes a secret value. Destroy covers what cannot be undone.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `shared/references/safety-and-privacy.md` | Reference | The four classes and what each one asks |
| `AGENTS.md` | Bootstrap | Approval rules for the agent |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `manual-testing-playbook/hub-routing/delete-needs-a-yes.md` | Manual playbook | PS-011 |
| `scripts/check-structure.py` | Automated test | Files and links |

---

## 4. SOURCE METADATA

- Group: Safety
- Canonical catalog source: [`feature-catalog.md`](../feature-catalog.md)
- Feature file path: `feature-catalog/safety/risk-classes-and-approval.md`

Related references:

- [PS-011: A delete waits for a yes](../../manual-testing-playbook/hub-routing/delete-needs-a-yes.md)
