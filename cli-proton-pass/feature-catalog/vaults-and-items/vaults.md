---
title: "Vault lifecycle"
description: "List, create, rename and permanently delete Proton Pass vaults."
trigger_phrases:
  - "Vault lifecycle"
  - "proton pass vault"
  - "pass-cli vault"
  - "vault create"
version: 1.0.1.0
---

# Vault lifecycle (pass-cli vault)

## 1. OVERVIEW

List, create, rename and permanently delete Proton Pass vaults.

A vault holds items and folders. The lifecycle commands cover listing vaults with their share IDs, creating a vault, renaming one and deleting one for good. Delete removes every item in the vault and has no undo per docs.

---

## 2. HOW IT WORKS

### Core Behavior

`pass-cli vault list` is Read and lists vaults with share IDs. It accepts `--output` of `human` or `json`. `pass-cli vault create --name <NAME>` is Change and creates a vault. `pass-cli vault update --name <NAME>` is Change and renames a vault. It takes `--share-id <SHARE_ID>` or `--vault-name <VAULT_NAME>`, and the docs require one vault selector. `pass-cli vault delete` is Destroy and deletes the vault and all items in it with no undo per docs. It takes `--share-id` or `--vault-name`, and the docs require one vault selector. A default vault setting also exists through the settings commands.

### Approval Points

`vault list` is Read and runs when the request asks for it. `vault create` and `vault update` are Change. Show the exact command, the vault name and the new name, then wait for a yes. `vault delete` is Destroy. Show the vault name or share ID, say every item in it is lost and there is no undo, then wait for a yes on that exact vault.

### Edge Cases and Known Gaps

Binary help 2.8.2 shows both `--share-id` and `--vault-name` as optional in its usage line, while the docs say to provide exactly one selector. Choose `--share-id` or `--vault-name` explicitly in scripts. The troubleshooting guide notes that commands fail after the default vault is deleted or access is revoked, and that a new default is set with `settings set default-vault` or by passing a selector. Vault names can be duplicated, so prefer a share ID or vault name that the operator confirms.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | Vault commands, flags and risk classes |
| `cli-proton-pass/references/pass-workflows.md` | Shared | Vault listing steps in the sharing and login workflows |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Default vault and selector symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `VAULT_ITEMS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/routing-recall/share-vault-viewer.md` | Manual playbook | Checks routing and the Access approval point for a vault change |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

---

## 4. SOURCE METADATA

- Group: Vaults And Items
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `vaults-and-items/vaults.md`

Related references:
- [vault-sharing-and-invites.md](vault-sharing-and-invites.md) covers sharing and members
- [folders.md](folders.md) covers folders inside a vault
