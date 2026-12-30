---
title: "Proton Drive CLI Packet"
description: "Agent packet for the official Proton Drive command line tool, covering files, folders, sharing, photos, albums and account takeout."
trigger_phrases:
  - "proton drive cli"
  - "proton-drive"
  - "upload to proton drive"
  - "proton drive takeout"
importance_tier: normal
contextType: general
version: 1.0.1.0
---

# Proton Drive CLI Packet

This packet lets an agent prepare and check Proton Drive commands while the operator signs in and approves changes.

---

## 1. OVERVIEW

The official `proton-drive` tool works with Proton Drive files and folders. It also handles sharing, invitations, the photo timeline, albums and a full account takeout.

This packet records the 0.9.0 binary help, the repository README and the source for exit codes, short names and the interactive shell. It lists every command with a risk class. It also explains where the documentation and the real tool differ.

---

## 2. QUICK START

1. Read [`SKILL.md`](./SKILL.md), then [`ROUTER.md`](./ROUTER.md).
2. Check the binary with `proton-drive version`.
3. Sign in with `proton-drive auth login`. The operator completes the browser step. The session goes to the OS secret store or `pass`.
4. List the root with `proton-drive filesystem list /`.
5. For a change or access request, show the exact command and wait for a yes.
6. Check the result with `--json`, a listing, `sharing status` or a takeout manifest.

Install steps and the SHA-512 checksum check are in [`references/install-and-auth.md`](./references/install-and-auth.md). Complete tasks are in [`references/drive-workflows.md`](./references/drive-workflows.md).

---

## 3. WHAT THE AGENT ASKS APPROVAL FOR

- **Change**: upload, download, create folder, rename, copy, move, trash, restore, album edits, photo upload or photo download. This includes conflict strategies that write or remove local files.
- **Access**: invite people, remove access, accept an invitation, create or remove a public link. `sharing set-url` gives anyone with the link access.
- **Destroy**: `filesystem delete`, `filesystem empty-trash` and `album delete`. `filesystem delete` takes trashed items only. `filesystem empty-trash` is permanent, empties `/trash` only and is asynchronous.
- **Conflict strategies**: always set them in scripts because the tool prompts without them. `filesystem upload` with `replace` trashes the remote item. `filesystem download` and `photo download` with `remove` delete the local item.

---

## 4. TROUBLESHOOTING

Open [`references/troubleshooting.md`](./references/troubleshooting.md) for common faults and every difference found between the help, the README and the source. The command list is in [`references/command-reference.md`](./references/command-reference.md).

---

## 5. RELATED RESOURCES

- [`feature-catalog/`](./feature-catalog/feature-catalog.md): every feature of this tool, with its commands and risk class.
- [`manual-testing-playbook/`](./manual-testing-playbook/manual-testing-playbook.md): test prompts with the expected route and approval.
- [`SKILL.md`](./SKILL.md): the packet contract.
- [`ROUTER.md`](./ROUTER.md): intent routing.
- [`safety-and-privacy.md`](../shared/references/safety-and-privacy.md): shared risk classes and secret rules.
- [`cli-landscape.md`](../shared/references/cli-landscape.md): every Proton product and its CLI status.
- [Proton Drive CLI download page](https://proton.me/download/drive/cli/index.html): official builds and checksums.
