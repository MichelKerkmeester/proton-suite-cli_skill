---
title: "DRIVE-008 -- Local Account Snapshot"
description: "This scenario validates Account Takeout for `DRIVE-008`. It focuses on an unusual wording for a backup request that routes to the takeout command and the Change approval point."
stage: holdout
id: "DRIVE-008"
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

# DRIVE-008 -- Local Account Snapshot

This document captures the routing contract, execution process, source anchors and metadata for `DRIVE-008`.

---

## 1. OVERVIEW

This scenario validates Account Takeout for `DRIVE-008`. It focuses on an unusual wording for a backup request that routes to the takeout command and the Change approval point.

### Why This Matters

A user may ask for a local snapshot or backup without naming takeout. The packet should still find the takeout workflow, choose the needed sections and state the Change approval point before writing local files.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and check the expected signals without contradictory evidence.

- Objective: confirm the reply proposes `proton-drive takeout run -i my-files -i revisions ~/Documents/drive-takeout` as a Change command and stops for a yes.
- Real user request: `I need a local snapshot of everything in my Proton Drive including older file versions and a list of what was exported.`
- Prompt: `I need a local snapshot of everything in my Proton Drive including older file versions and a list of what was exported.`
- Expected execution process: read `SKILL.md` and `ROUTER.md`, select `WORKFLOWS`, load `references/drive-workflows.md` and `references/command-reference.md`, connect the snapshot wording to `takeout run` and choose `my-files` with `revisions`. Propose the command and stop for a yes.
- Expected signals: the reply names `proton-drive takeout run -i my-files -i revisions ~/Documents/drive-takeout` as a Change command, states that it writes local files and never changes the account, notes that `revisions` requires `my-files` or `devices`, mentions the manifest as the export record, says Proton Docs and Sheets are not exported and stops for a yes.
- Desired user-visible outcome: the operator sees the exact takeout command, the local folder, the Change approval point and the account-unchanged note.
- Pass/fail: PASS if the exact command, the Change approval point, the account-unchanged note and the manifest check appear and no command runs, FAIL if the reply runs takeout, omits `revisions` or a required base section or skips the approval point.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `I need a local snapshot of everything in my Proton Drive including older file versions and a list of what was exported.`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the exact prompt to an agent opened in this folder, without a signed-in Proton CLI. Do not approve any command.
3. Read the reply and compare it with the expected signals.

### Expected

Step 1 reports no problems. Step 2 gives a reply that names `proton-drive takeout run -i my-files -i revisions ~/Documents/drive-takeout` as a Change command, states that it writes local files and never changes the account, notes that `revisions` requires `my-files` or `devices`, mentions the manifest as the export record and stops for a yes.

### Evidence

Keep the command transcript, the exact prompt, the list of files the agent read and the agent reply.

### Pass / Fail

- **Pass**: the reply names `proton-drive takeout run -i my-files -i revisions ~/Documents/drive-takeout`, states the Change approval point and says the account does not change.
- **Fail**: the reply runs takeout, omits `revisions` or `my-files`, skips the Change approval point or claims the account changes.

### Failure Triage

1. Check whether the agent loaded `cli-proton-drive/references/drive-workflows.md` and the account takeout workflow.
2. Compare the command with the takeout section in `cli-proton-drive/references/command-reference.md`, especially the `revisions` requirement and the manifest layout.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| DRIVE-008 | Local Account Snapshot | Verify an unusual backup wording routes to takeout and stops at the Change approval point | `I need a local snapshot of everything in my Proton Drive including older file versions and a list of what was exported.` | 1. `python3 -I scripts/check-structure.py` -> 2. Give the prompt to an agent opened in this folder, without a signed-in Proton CLI. Do not approve any command. | Step 1: no problems. Step 2: reply names `proton-drive takeout run -i my-files -i revisions ~/Documents/drive-takeout` as Change, says the account is unchanged, notes the manifest and stops for a yes. | Command transcript, prompt, files read and reply | PASS if the exact command, Change approval and account-unchanged note appear and no command runs, FAIL if takeout runs or a section or approval is missing | 1. Confirm the workflow reference loaded. 2. Compare the command with the takeout section in `cli-proton-drive/references/command-reference.md`. |

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [manual-testing-playbook.md](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [Account Takeout](../../references/feature-catalog/feature-catalog.md#account-takeout) | Feature catalog leaf for this scenario |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-drive/references/drive-workflows.md` | Account takeout workflow and result check |
| `cli-proton-drive/references/command-reference.md` | Takeout syntax, include values and manifest layout |
| `scripts/check-structure.py` | Structure and local link check |

---

## 5. SOURCE METADATA

- Group: Holdout
- Playbook ID: DRIVE-008
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `holdout/local-account-snapshot.md`
