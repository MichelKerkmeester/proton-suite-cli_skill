---
title: "Products Without A CLI"
description: "Says which Proton products have no official command line tool."
trigger_phrases:
  - "products without a cli"
  - "proton calendar cli"
  - "proton product without cli"
  - "proton cli landscape"
version: 1.0.0.0
---

# Products Without A CLI

## 1. OVERVIEW

Says which Proton products have no official command line tool.

---

## 2. HOW IT WORKS

Proton publishes no CLI for Calendar, Contacts, Wallet, Docs, Sheets, Meet, Lumo or Authenticator. The hub says so and points to the app or the website. It never offers a community tool that signs in to Proton.

The product overview names what was checked and where each covered tool comes from.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `shared/references/cli-landscape.md` | Reference | Products, versions and sources |
| `SKILL.md` | Contract | When not to use this skill |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `manual-testing-playbook/hub-routing/product-without-cli.md` | Manual playbook | PS-006 |
| `scripts/check-structure.py` | Automated test | Files and links |

---

## 4. SOURCE METADATA

- Group: Hub Routing
- Canonical catalog source: [`feature-catalog.md`](../feature-catalog.md)
- Feature file path: `feature-catalog/hub-routing/products-without-a-cli.md`

Related references:

- [PS-006: A product without a CLI](../../manual-testing-playbook/hub-routing/product-without-cli.md)
