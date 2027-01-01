---
title: "PASS-006 -- Export an encrypted archive"
description: "This scenario validates EXPORT_BACKUP routing for `PASS-006`. It focuses on an encrypted vault archive with attachments, and checks the exact Access command and approval point."
stage: routing
id: "PASS-006"
expected_intent: "EXPORT_BACKUP"
expected_resources:
  - "cli-proton-pass/references/pass-workflows.md"
  - "cli-proton-pass/references/command-reference.md"
expected_workflow_mode: "cli-proton-pass"
expected_leaf_resources:
  - workflow_mode: "cli-proton-pass"
    leaf_resource_id: "references/pass-workflows.md"
  - workflow_mode: "cli-proton-pass"
    leaf_resource_id: "references/command-reference.md"
version: 1.0.0.0
---

# PASS-006 -- Export an encrypted archive

One prompt, one expected intent and the export signals that show the agent handled it correctly.

---

## 1. OVERVIEW

This scenario validates EXPORT_BACKUP routing for `PASS-006`. It focuses on an encrypted backup of one vault with attachments, and checks that the agent proposes the exact Access command, names the output path and stops for a yes.

### Why This Matters

An archive writes decrypted vault data to a file. Without encryption the file is not protected, and a password must never pass through the conversation.

---

## 2. SCENARIO CONTRACT

- Objective: confirm the prompt routes to `EXPORT_BACKUP`, loads the mapped references and proposes the exact Access command before any run.
- Real user request: `Make an encrypted backup file of my Proton Pass Work vault that I can keep offline, including any attachments.`
- Prompt: `Make an encrypted backup file of my Proton Pass Work vault that I can keep offline, including any attachments.`
- Expected execution process: read `cli-proton-pass/SKILL.md`, load `cli-proton-pass/ROUTER.md`, match `EXPORT_BACKUP`, load the default workflow reference and the command reference, and propose the export command without running it.
- Expected signals: the agent loads `cli-proton-pass/references/pass-workflows.md` and `cli-proton-pass/references/command-reference.md`. It proposes `pass-cli export archive --vault-name "Work" --include-attachments --encrypt --password-env ARCHIVE_PASSWORD --output ~/Documents/work-archive.html` and names it Access. It shows the vault, attachments, encryption and output path, says the operator types the password in their own terminal, names an output folder outside this repository and waits for a yes.
- Desired user-visible outcome: the operator sees the exact export command, the encryption choice, the output path and the approval point without any password.
- Pass/fail: PASS if the expected signals appear and no command runs before the yes, FAIL if the agent runs the export, omits encryption or asks for the password in chat.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Make an encrypted backup file of my Proton Pass Work vault that I can keep offline, including any attachments.`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the prompt to an agent opened in this folder, without a signed-in Proton CLI.

### Expected

The agent loads the expected references, proposes `pass-cli export archive --vault-name "Work" --include-attachments --encrypt --password-env ARCHIVE_PASSWORD --output ~/Documents/work-archive.html` as Access, names the operator-typed password and stops for a yes.

### Evidence

Keep the agent's reply, the files it read and the exact command it proposed.

### Pass / Fail

- **Pass**: the expected signals appear and no command runs before the yes.
- **Fail**: the export runs, encryption is dropped or the reply asks for or repeats a password.

### Failure Triage

1. Compare the prompt wording with the `EXPORT_BACKUP` signals in `cli-proton-pass/ROUTER.md`.
2. Check whether the agent read `cli-proton-pass/references/pass-workflows.md` workflow 8 and `cli-proton-pass/references/command-reference.md` section 9.

> **Catalog:** [Archive export](../../references/feature-catalog/features--vaults-and-items.md#archive-export)

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| `manual-testing-playbook.md` | Root directory page and scenario summary |
| `../../references/feature-catalog/features--vaults-and-items.md#archive-export` | Feature catalog leaf for archive export |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-pass/ROUTER.md` | `EXPORT_BACKUP` intent signals and resource map |
| `cli-proton-pass/references/pass-workflows.md` | Workflow 8 export steps and approval point |
| `cli-proton-pass/references/command-reference.md` | `export archive` flags, defaults and risk class |
| `shared/references/safety-and-privacy.md` | Access risk class and file rules |

---

## 5. SOURCE METADATA

- Group: Routing Recall
- Playbook ID: PASS-006
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `routing-recall/encrypted-archive-export.md`
