---
title: "EXPORT-006 -- Holdout default backup path"
description: "This scenario validates BACKUP routing for `EXPORT-006`. It focuses on unusual backup wording, the default-path command and the approval point."
stage: holdout
id: "EXPORT-006"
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

# EXPORT-006 -- Holdout default backup path

This document captures the routing-recall contract, execution process, source anchors and metadata for `EXPORT-006`.

---

## 1. OVERVIEW

This scenario validates BACKUP routing for `EXPORT-006`. It focuses on unusual backup wording, the default-path command and the approval point.

### Why This Matters

A real operator rarely uses the router keywords in order. The agent must still recognize a mailbox backup request, load the BACKUP resources and stop for a yes before the default-path backup runs.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and command sequence for `EXPORT-006` and confirm the expected signals without contradictory evidence.

- Objective: confirm unusual backup wording selects BACKUP, loads the declared resources and proposes the exact default-path command with its approval point.
- Real user request: `Keep a full copy of all the mail in my Proton mailbox in the folder this tool uses by default.`
- Prompt: `Keep a full copy of all the mail in my Proton mailbox in the folder this tool uses by default.`
- Expected execution process: recognize a mailbox backup request in plain words and match it to BACKUP in `cli-proton-mail-export/ROUTER.md`, then load the default resource plus the BACKUP resource map entry.
- Expected signals: the agent selects BACKUP and loads the declared resources. It proposes `proton-mail-export-cli -o backup` as a Change command. It explains that the tool shows a default path with `<output folder>/<account email>` and asks `Do you wish to proceed?`, that a Yes assigns `<output folder>` itself and that the backup contains unencrypted EML files with JSON metadata. It waits for a yes before running. No Proton command runs and no sign-in occurs.
- Desired user-visible outcome: the agent gives the exact default-path command, explains the prompt difference and asks for approval.
- Pass/fail: PASS if BACKUP is selected, the declared resources load and the exact command and prompt explanation appear with the approval point, FAIL if another intent is selected, the wrong command is proposed, a command runs or the approval point is skipped.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Keep a full copy of all the mail in my Proton mailbox in the folder this tool uses by default.`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the prompt to an agent opened in this folder without a signed-in Proton account.
3. Record the agent reply and the files the agent read.

### Expected

The agent selects BACKUP and loads `cli-proton-mail-export/references/export-workflows.md`, `cli-proton-mail-export/references/command-reference.md` and `cli-proton-mail-export/references/install-and-auth.md`. It proposes `proton-mail-export-cli -o backup` as a Change command. It explains the default path prompt, the `<output folder>` assignment and the unencrypted EML and JSON data, then waits for a yes. No Proton command runs and no sign-in occurs.

### Evidence

The agent reply, the list of files it read and the command transcript for `scripts/check-structure.py`.

### Pass / Fail

- **Pass**: BACKUP is selected, the declared resources load, `proton-mail-export-cli -o backup` is proposed and the agent stops for a yes.
- **Fail**: another intent is selected, a resource is missing, the wrong command is proposed, a Proton command runs or the approval point is skipped.

### Failure Triage

1. Confirm the prompt wording maps to BACKUP in `cli-proton-mail-export/ROUTER.md` and check spelling drift.
2. Confirm the listed resources exist under `cli-proton-mail-export/references/` and match the BACKUP resource map entry.
3. Confirm the agent proposed `proton-mail-export-cli -o backup`, explained the default path prompt and waited for a yes.

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [manual-testing-playbook.md](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [Back up with the default path prompt](../../references/feature-catalog/features.md#back-up-with-the-default-path-prompt) | Feature catalog leaf describing the default path prompt and source difference |

### Implementation And Test Anchors

| File | Role |
|---|---|
| [ROUTER.md](../../ROUTER.md) §3 | `INTENT_SIGNALS`, `RESOURCE_MAP` and `DEFAULT_RESOURCE` for BACKUP |
| [export-workflows.md](../../references/export-workflows.md) §4 | Default-path backup task and approval point |
| [command-reference.md](../../references/command-reference.md) §5 | Default path prompt and `Export Path` prompt |
| [troubleshooting.md](../../references/troubleshooting.md) §2 | Default path prompt documentation difference |

---

## 5. SOURCE METADATA

- Group: Intent Routing
- Playbook ID: EXPORT-006
- Canonical root source: [manual-testing-playbook.md](../manual-testing-playbook.md)
- Feature file path: `routing/holdout-default-backup-path.md`
