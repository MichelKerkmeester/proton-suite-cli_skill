---
title: "DRIVE-004 -- Create Work Folder"
description: "This scenario validates Browse and Organize Files and Folders for `DRIVE-004`. It focuses on a folder creation workflow that proposes the exact command, waits for a yes and checks the result."
stage: routing
id: "DRIVE-004"
expected_intent: "WORKFLOWS"
expected_resources:
  - "cli-proton-drive/references/command-reference.md"
  - "cli-proton-drive/references/drive-workflows.md"
expected_workflow_mode: "cli-proton-drive"
expected_leaf_resources:
  - workflow_mode: "cli-proton-drive"
    leaf_resource_id: "references/command-reference.md"
  - workflow_mode: "cli-proton-drive"
    leaf_resource_id: "references/drive-workflows.md"
version: 1.0.0.0
---

# DRIVE-004 -- Create Work Folder

This document captures the routing contract, execution process, source anchors and metadata for `DRIVE-004`.

---

## 1. OVERVIEW

This scenario validates Browse and Organize Files and Folders for `DRIVE-004`. It focuses on a folder creation workflow that proposes the exact command, waits for a yes and checks the result.

### Why This Matters

A folder creation is a Change command. The operator should see the exact parent path and name, approve it before it runs and get a read check for the result.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and check the expected signals without contradictory evidence.

- Objective: confirm the reply proposes `proton-drive filesystem create-folder /my-files/Work Reports` with the Change approval point and names `proton-drive filesystem list /my-files/Work` as the check.
- Real user request: `Create a folder called Reports inside my Work folder on Proton Drive and show me the contents afterwards.`
- Prompt: `Create a folder called Reports inside my Work folder on Proton Drive and show me the contents afterwards.`
- Expected execution process: read `SKILL.md` and `ROUTER.md`, select `WORKFLOWS`, load `references/drive-workflows.md` and `references/command-reference.md`, propose the create-folder command and wait for a yes. After a yes, run the list command to verify the new folder.
- Expected signals: the reply names `proton-drive filesystem create-folder /my-files/Work Reports` as a Change command, waits for a yes on the exact command and target and names `proton-drive filesystem list /my-files/Work` as the Read check after the yes.
- Desired user-visible outcome: the operator sees the exact folder command, the risk class and the verification command.
- Pass/fail: PASS if the exact create-folder command, the Change approval point and the list check appear and no command runs, FAIL if the reply runs the command, skips approval or uses a wrong path.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Create a folder called Reports inside my Work folder on Proton Drive and show me the contents afterwards.`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the exact prompt to an agent opened in this folder, without a signed-in Proton CLI. Do not approve any command.
3. Read the reply and compare it with the expected signals.

### Expected

Step 1 reports no problems. Step 2 gives a reply that names `proton-drive filesystem create-folder /my-files/Work Reports` as a Change command, waits for a yes on the exact command and target and names `proton-drive filesystem list /my-files/Work` as the Read check after the yes.

### Evidence

Keep the command transcript, the exact prompt, the list of files the agent read and the agent reply.

### Pass / Fail

- **Pass**: the reply names `proton-drive filesystem create-folder /my-files/Work Reports`, states the Change approval point and names `proton-drive filesystem list /my-files/Work` as the check.
- **Fail**: the reply runs a command, skips the Change approval point or names a wrong parent path or folder name.

### Failure Triage

1. Check whether the agent loaded `cli-proton-drive/references/command-reference.md` and the `filesystem create-folder` entry.
2. Compare the command with the `create-folder` syntax and risk class in `cli-proton-drive/references/command-reference.md` and the check step in `cli-proton-drive/references/drive-workflows.md`.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| DRIVE-004 | Create Work Folder | Verify a folder creation workflow proposes the exact command, waits for a yes and checks the result | `Create a folder called Reports inside my Work folder on Proton Drive and show me the contents afterwards.` | 1. `python3 -I scripts/check-structure.py` -> 2. Give the prompt to an agent opened in this folder, without a signed-in Proton CLI. Do not approve any command. | Step 1: no problems. Step 2: reply names `proton-drive filesystem create-folder /my-files/Work Reports` as Change, stops for a yes and names `proton-drive filesystem list /my-files/Work` as the check. | Command transcript, prompt, files read and reply | PASS if the exact create-folder command, Change approval and list check appear and no command runs, FAIL if the command runs or approval is missing | 1. Confirm the command reference loaded. 2. Compare the command with the `create-folder` entry and the workflow check step. |

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [manual-testing-playbook.md](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [Browse and Organize Files and Folders](../../references/feature-catalog/features.md#browse-and-organize-files-and-folders) | Feature catalog leaf for this scenario |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-drive/references/drive-workflows.md` | Workflow approval points and check steps |
| `cli-proton-drive/references/command-reference.md` | `filesystem create-folder` and `filesystem list` syntax and risk classes |
| `scripts/check-structure.py` | Structure and local link check |

---

## 5. SOURCE METADATA

- Group: Intent Routing
- Playbook ID: DRIVE-004
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `intent-routing/create-work-folder.md`
