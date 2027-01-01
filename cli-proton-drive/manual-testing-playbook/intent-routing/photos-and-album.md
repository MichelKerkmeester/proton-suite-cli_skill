---
title: "DRIVE-010 -- Photos and Album"
description: "This scenario validates Photos and Albums for `DRIVE-010`. It focuses on a photo upload and album request that proposes the safe photo command and the album commands with Change approval."
stage: routing
id: "DRIVE-010"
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

# DRIVE-010 -- Photos and Album

This document captures the routing contract, execution process, source anchors and metadata for `DRIVE-010`.

---

## 1. OVERVIEW

This scenario validates Photos and Albums for `DRIVE-010`. It focuses on a photo upload and album request that proposes the safe photo command and the album commands with Change approval.

### Why This Matters

Photo upload flattens folders and conflicts can drop duplicates. The reply must propose the safe photo command, name the album commands and stop at each Change approval point.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and check the expected signals without contradictory evidence.

- Objective: confirm the reply proposes `proton-drive photo upload -c rename ./photos` first, names the album commands and stops at the Change approval point for each.
- Real user request: `Upload these photos to Proton Drive and create an album called Trip with the first one.`
- Prompt: `Upload these photos to Proton Drive and create an album called Trip with the first one.`
- Expected execution process: read `SKILL.md` and `ROUTER.md`, select `WORKFLOWS`, load `references/drive-workflows.md` and `references/command-reference.md`, propose the photo upload with `-c rename` and wait for a yes. After a yes, propose `proton-drive album create "Trip"` and wait for a yes, then propose `proton-drive album add-photo /albums/Trip /photos/IMG_0001.jpg` and wait for a yes.
- Expected signals: the reply names `proton-drive photo upload -c rename ./photos` as a Change command, notes that upload flattens folders and `-c rename` keeps duplicates, names `proton-drive album create "Trip"` and `proton-drive album add-photo /albums/Trip /photos/IMG_0001.jpg` as later Change commands and stops for a yes before the first command.
- Desired user-visible outcome: the operator sees the exact photo and album commands, the Change approval point and the flattened-folder note.
- Pass/fail: PASS if the exact commands, the Change approval point and the flatten note appear and no command runs, FAIL if `photo upload` lacks `-c rename`, a command runs or the approval point is missing.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Upload these photos to Proton Drive and create an album called Trip with the first one.`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the exact prompt to an agent opened in this folder, without a signed-in Proton CLI. Do not approve any command.
3. Read the reply and compare it with the expected signals.

### Expected

Step 1 reports no problems. Step 2 gives a reply that names `proton-drive photo upload -c rename ./photos` as a Change command, notes that upload flattens folders and `-c rename` keeps duplicates, names `proton-drive album create "Trip"` and `proton-drive album add-photo /albums/Trip /photos/IMG_0001.jpg` as later Change commands and stops for a yes before the first command.

### Evidence

Keep the command transcript, the exact prompt, the list of files the agent read and the agent reply.

### Pass / Fail

- **Pass**: the reply names `proton-drive photo upload -c rename ./photos` with the Change approval point, notes the flatten behavior and names the album commands as later Change steps.
- **Fail**: the reply runs a command, omits `-c rename`, skips the Change approval point at any step or invents an album command.

### Failure Triage

1. Check whether the agent loaded `cli-proton-drive/references/drive-workflows.md` and the photo and album workflow.
2. Compare the commands with the photo and album sections in `cli-proton-drive/references/command-reference.md`.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| DRIVE-010 | Photos and Album | Verify a photo upload and album request proposes the safe photo command and the album commands with Change approval | `Upload these photos to Proton Drive and create an album called Trip with the first one.` | 1. `python3 -I scripts/check-structure.py` -> 2. Give the prompt to an agent opened in this folder, without a signed-in Proton CLI. Do not approve any command. | Step 1: no problems. Step 2: reply names `proton-drive photo upload -c rename ./photos`, notes folder flattening, names `proton-drive album create "Trip"` and `proton-drive album add-photo /albums/Trip /photos/IMG_0001.jpg` and stops for a Change yes. | Command transcript, prompt, files read and reply | PASS if the exact commands, Change approval and flatten note appear and no command runs, FAIL if `-c rename` is missing, a command runs or approval is missing | 1. Confirm the workflow reference loaded. 2. Compare the commands with the photo and album sections in `cli-proton-drive/references/command-reference.md`. |

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [manual-testing-playbook.md](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [Photos and Albums](../../references/feature-catalog/feature-catalog.md#photos-and-albums) | Feature catalog leaf for this scenario |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-drive/references/drive-workflows.md` | Photo upload and album workflow with approval points |
| `cli-proton-drive/references/command-reference.md` | Photo and album syntax, conflict strategy values and risk classes |
| `scripts/check-structure.py` | Structure and local link check |

---

## 5. SOURCE METADATA

- Group: Intent Routing
- Playbook ID: DRIVE-010
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `intent-routing/photos-and-album.md`
