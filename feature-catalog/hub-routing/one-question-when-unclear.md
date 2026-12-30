---
title: "One Question When Unclear"
description: "Asks one question when a request names no single Proton product."
trigger_phrases:
  - "one question when unclear"
  - "unclear proton request"
  - "proton mail question"
  - "no default mode"
version: 1.0.1.0
---

# One Question When Unclear

## 1. OVERVIEW

Asks one question when a request names no single Proton product.

---

## 2. HOW IT WORKS

There is no default packet. When no phrase matches, the hub loads no packet and asks one question. "Proton Mail" alone is such a case, because it can mean a mail client through Bridge or a backup through Mail Export.

A request about another provider gets no Proton tool at all.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `ROUTER.md` | Router | Fallback checklist |
| `hub-router.json` | Router | `defaultMode` and the `defer` outcome |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `manual-testing-playbook/hub-routing/mail-in-general.md` | Manual playbook | PS-008 |
| `manual-testing-playbook/hub-routing/other-vpn-provider.md` | Manual playbook | PS-009 |
| `scripts/check-routing.py` | Automated test | Replays the prompts |

---

## 4. SOURCE METADATA

- Group: Hub Routing
- Canonical catalog source: [`feature-catalog.md`](../feature-catalog.md)
- Feature file path: `feature-catalog/hub-routing/one-question-when-unclear.md`

Related references:

- [PS-008: Proton Mail without a goal](../../manual-testing-playbook/hub-routing/mail-in-general.md)
- [PS-009: A VPN that is not from Proton](../../manual-testing-playbook/hub-routing/other-vpn-provider.md)
