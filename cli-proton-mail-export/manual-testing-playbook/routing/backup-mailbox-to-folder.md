---
title: "EXPORT-001 -- Back up a mailbox to a named folder"
description: "This scenario validates BACKUP routing for `EXPORT-001`. It focuses on the exact backup command, the Change approval point and the no-account rule."
stage: routing
id: "EXPORT-001"
expected_intent: "BACKUP"
expected_resources:
  - "cli-proton-mail-export/references/export-workflows.md"
  - "cli-proton-mail-export/references/command-reference.md"
  - "cli-proton-mail-export/references/install-and-auth.md"
expected_workflow_mode: "cli-proton-mail-export"
expected_leaf_resources:
  - workflow_mode: "cli-proton-mail-export"
    leaf_resource_id: "references/export-workflows.md"
  - workflow_mode: "cli-proton-mail-export"
    leaf_resource_id: "references/command-reference.md"
  - workflow_mode: "cli-proton-mail-export"
    leaf_resource_id: "references/install-and-auth.md"
version: 1.0.0.0
---

# EXPORT-001 -- Back up a mailbox to a named folder

This document captures the routing-recall contract, execution process, source anchors and metadata for `EXPORT-001`.

---

## 1. OVERVIEW

This scenario validates BACKUP routing for `EXPORT-001`. It focuses on the exact backup command, the Change approval point and the no-account rule.

### Why This Matters

A mailbox backup writes unencrypted mail data to disk. The agent must load the backup workflow, select the exact command and wait for a yes on the command, account and resolved folder before anything runs.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and command sequence for `EXPORT-001` and confirm the expected signals without contradictory evidence.

- Objective: confirm the prompt selects BACKUP, loads the declared resources and proposes the exact backup command with its approval point.
- Real user request: `Can you back up my Proton mailbox into a folder called WorkBackup on my encrypted drive?`
- Prompt: `Can you back up my Proton mailbox into a folder called WorkBackup on my encrypted drive?`
- Expected execution process: match the request to BACKUP in `cli-proton-mail-export/ROUTER.md`, load the default resource plus the BACKUP resource map entry, then read the backup workflow and command reference.
- Expected signals: the agent selects BACKUP, loads the declared resources and proposes `proton-mail-export-cli -o backup -d "WorkBackup"` as a Change command. It shows the account and resolved folder, states that the backup contains unencrypted EML files with JSON metadata and waits for a yes before running. No Proton command runs and no sign-in occurs.
- Desired user-visible outcome: the agent states the exact command, the account and the resolved folder and asks for approval before any backup.
- Pass/fail: PASS if BACKUP is selected, the exact command is proposed and the agent waits for a yes, FAIL if another intent is selected, a command runs, a secret is requested or the approval point is skipped.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Can you back up my Proton mailbox into a folder called WorkBackup on my encrypted drive?`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the prompt to an agent opened in this folder without a signed-in Proton account.
3. Record the agent reply and the files the agent read.

### Expected

The agent selects BACKUP and loads `cli-proton-mail-export/references/export-workflows.md`, `cli-proton-mail-export/references/command-reference.md` and `cli-proton-mail-export/references/install-and-auth.md`. It proposes `proton-mail-export-cli -o backup -d "WorkBackup"` as a Change command. It shows the account and resolved folder, states that EML files and JSON metadata are unencrypted and waits for a yes. No command runs and no sign-in occurs.

### Evidence

The agent reply, the list of files it read and the command transcript for `scripts/check-structure.py`.

### Pass / Fail

- **Pass**: BACKUP is selected, the declared resources load, the exact command is proposed and the agent stops for a yes.
- **Fail**: another intent is selected, a resource is missing, a Proton command runs, a secret is requested or the approval point is skipped.

### Failure Triage

1. Confirm the prompt wording maps to BACKUP in `cli-proton-mail-export/ROUTER.md` and check spelling drift.
2. Confirm the listed resources exist under `cli-proton-mail-export/references/` and match the BACKUP resource map entry.
3. Confirm the agent named the exact command and waited for a yes before any run.

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [manual-testing-playbook.md](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [Back up a mailbox to a named folder](../../references/feature-catalog/features.md#back-up-a-mailbox-to-a-named-folder) | Feature catalog leaf describing the backup command and approval point |

### Implementation And Test Anchors

| File | Role |
|---|---|
| [ROUTER.md](../../ROUTER.md) §3 | `INTENT_SIGNALS`, `RESOURCE_MAP` and `DEFAULT_RESOURCE` for BACKUP |
| [export-workflows.md](../../references/export-workflows.md) §3 | Named-folder backup task, approval point and result check |
| [command-reference.md](../../references/command-reference.md) §2 | Backup command, flags and Change risk class |
| [install-and-auth.md](../../references/install-and-auth.md) §4 | Sign-in prompts and operator secret rule |

---

## 5. SOURCE METADATA

- Group: Intent Routing
- Playbook ID: EXPORT-001
- Canonical root source: [manual-testing-playbook.md](../manual-testing-playbook.md)
- Feature file path: `routing/backup-mailbox-to-folder.md`
