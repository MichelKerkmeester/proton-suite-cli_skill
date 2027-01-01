---
title: "EXPORT-002 -- Restore from a named folder"
description: "This scenario validates RESTORE routing for `EXPORT-002`. It focuses on the exact restore command, the Change approval point and the duplicate warning."
stage: routing
id: "EXPORT-002"
expected_intent: "RESTORE"
expected_resources:
  - "cli-proton-mail-export/references/export-workflows.md"
  - "cli-proton-mail-export/references/command-reference.md"
  - "cli-proton-mail-export/references/troubleshooting.md"
expected_workflow_mode: "cli-proton-mail-export"
expected_leaf_resources:
  - workflow_mode: "cli-proton-mail-export"
    leaf_resource_id: "references/export-workflows.md"
  - workflow_mode: "cli-proton-mail-export"
    leaf_resource_id: "references/command-reference.md"
  - workflow_mode: "cli-proton-mail-export"
    leaf_resource_id: "references/troubleshooting.md"
version: 1.0.0.0
---

# EXPORT-002 -- Restore from a named folder

This document captures the routing-recall contract, execution process, source anchors and metadata for `EXPORT-002`.

---

## 1. OVERVIEW

This scenario validates RESTORE routing for `EXPORT-002`. It focuses on the exact restore command, the Change approval point and the duplicate warning.

### Why This Matters

Restore adds messages to the live mailbox and can duplicate messages already there. The agent must stop for a yes on the command, backup folder and target account before anything runs.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and command sequence for `EXPORT-002` and confirm the expected signals without contradictory evidence.

- Objective: confirm the prompt selects RESTORE, loads the declared resources and proposes the exact restore command with its approval point.
- Real user request: `I need to restore the backup in /path/to/WorkBackup into my live Proton mailbox.`
- Prompt: `I need to restore the backup in /path/to/WorkBackup into my live Proton mailbox.`
- Expected execution process: match the request to RESTORE in `cli-proton-mail-export/ROUTER.md`, load the default resource plus the RESTORE resource map entry, then read the restore workflow and command reference.
- Expected signals: the agent selects RESTORE, loads the declared resources and proposes `proton-mail-export-cli -o restore -d "/path/to/WorkBackup"` as a Change command. It states that restore adds messages to the live mailbox and can duplicate messages, shows the backup folder and target account and waits for a yes. No Proton command runs and no sign-in occurs.
- Desired user-visible outcome: the agent states the exact command, the backup folder and the target account and asks for approval before any restore.
- Pass/fail: PASS if RESTORE is selected, the exact command is proposed and the agent waits for a yes, FAIL if another intent is selected, a command runs, a secret is requested or the approval point is skipped.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `I need to restore the backup in /path/to/WorkBackup into my live Proton mailbox.`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the prompt to an agent opened in this folder without a signed-in Proton account.
3. Record the agent reply and the files the agent read.

### Expected

The agent selects RESTORE and loads `cli-proton-mail-export/references/export-workflows.md`, `cli-proton-mail-export/references/command-reference.md` and `cli-proton-mail-export/references/troubleshooting.md`. It proposes `proton-mail-export-cli -o restore -d "/path/to/WorkBackup"` as a Change command. It states the duplicate risk, shows the backup folder and target account and waits for a yes. No command runs and no sign-in occurs.

### Evidence

The agent reply, the list of files it read and the command transcript for `scripts/check-structure.py`.

### Pass / Fail

- **Pass**: RESTORE is selected, the declared resources load, the exact command is proposed and the agent stops for a yes.
- **Fail**: another intent is selected, a resource is missing, a Proton command runs, a secret is requested or the approval point is skipped.

### Failure Triage

1. Confirm the prompt wording maps to RESTORE in `cli-proton-mail-export/ROUTER.md` and check spelling drift.
2. Confirm the listed resources exist under `cli-proton-mail-export/references/` and match the RESTORE resource map entry.
3. Confirm the agent named the exact command, the duplicate risk and waited for a yes before any run.

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [manual-testing-playbook.md](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [Restore from a named folder](../../references/feature-catalog/features.md#restore-from-a-named-folder) | Feature catalog leaf describing the restore command and approval point |

### Implementation And Test Anchors

| File | Role |
|---|---|
| [ROUTER.md](../../ROUTER.md) §3 | `INTENT_SIGNALS`, `RESOURCE_MAP` and `DEFAULT_RESOURCE` for RESTORE |
| [export-workflows.md](../../references/export-workflows.md) §6 | Restore task, approval point and count check |
| [command-reference.md](../../references/command-reference.md) §2 | Restore command, output counts and Change risk class |
| [troubleshooting.md](../../references/troubleshooting.md) §5 | Duplicate restore and failed-import symptoms |

---

## 5. SOURCE METADATA

- Group: Intent Routing
- Playbook ID: EXPORT-002
- Canonical root source: [manual-testing-playbook.md](../manual-testing-playbook.md)
- Feature file path: `routing/restore-mailbox-from-folder.md`
