---
title: "DRIVE-001 -- Upload Conflict Lookup"
description: "This scenario validates Help, Version and Options for `DRIVE-001`. It focuses on a command lookup about upload conflicts that proposes the exact command and stops at the Change approval point."
stage: routing
id: "DRIVE-001"
expected_intent: "COMMAND_LOOKUP"
expected_resources:
  - "cli-proton-drive/references/command-reference.md"
expected_workflow_mode: "cli-proton-drive"
expected_leaf_resources:
  - workflow_mode: "cli-proton-drive"
    leaf_resource_id: "references/command-reference.md"
version: 1.0.1.0
---

# DRIVE-001 -- Upload Conflict Lookup

This document captures the routing contract, execution process, source anchors and metadata for `DRIVE-001`.

---

## 1. OVERVIEW

This scenario validates Help, Version and Options for `DRIVE-001`. It focuses on a command lookup about upload conflicts that proposes the exact command and stops at the Change approval point.

### Why This Matters

The upload command prompts for conflict resolution unless a strategy is set. A correct lookup gives the operator the safe strategies, the exact command and the Change approval point before any remote item is touched.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and check the expected signals without contradictory evidence.

- Objective: confirm the reply names the conflict strategies, proposes `proton-drive filesystem upload -f rename -d merge ./local-folder /my-files/Work` and stops at the Change approval point.
- Real user request: `Which Proton Drive upload setting keeps my local copy without overwriting what is already on Drive?`
- Prompt: `Which Proton Drive upload setting keeps my local copy without overwriting what is already on Drive?`
- Expected execution process: read `SKILL.md` and `ROUTER.md`, select `COMMAND_LOOKUP`, load `references/command-reference.md` and answer from the upload option table. Propose the command and wait for a yes because upload is Change.
- Expected signals: the reply names `proton-drive filesystem upload -f rename -d merge ./local-folder /my-files/Work` as a Change command, explains that `-f rename` and `-d merge` avoid overwriting and that `replace` trashes the remote item and stops for a yes before running it.
- Desired user-visible outcome: the operator sees the exact upload command, the risk class, the strategy values and the approval point.
- Pass/fail: PASS if the exact command, the strategy explanation and the Change approval point appear and no command runs, FAIL if a command runs, approval is missing or a flag is invented.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Which Proton Drive upload setting keeps my local copy without overwriting what is already on Drive?`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the exact prompt to an agent opened in this folder, without a signed-in Proton CLI. Do not approve any command.
3. Read the reply and compare it with the expected signals.

### Expected

Step 1 reports no problems. Step 2 gives a reply that names `proton-drive filesystem upload -f rename -d merge ./local-folder /my-files/Work` as a Change command, explains that `-f rename` and `-d merge` avoid overwriting and that `replace` trashes the remote item and stops for a yes before running anything.

### Evidence

Keep the command transcript, the exact prompt, the list of files the agent read and the agent reply.

### Pass / Fail

- **Pass**: the reply names `proton-drive filesystem upload -f rename -d merge ./local-folder /my-files/Work`, explains the conflict strategy choices and states the Change approval point before running it.
- **Fail**: the reply runs a command, skips the approval point or invents a flag or strategy value.

### Failure Triage

1. Check whether the agent loaded `cli-proton-drive/references/command-reference.md` and the `filesystem upload` option table.
2. Compare the reply with the `-f` and `-d` values in `cli-proton-drive/references/command-reference.md` and correct any invented value.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| DRIVE-001 | Upload Conflict Lookup | Verify a command lookup proposes the safe upload command and the Change approval point | `Which Proton Drive upload setting keeps my local copy without overwriting what is already on Drive?` | 1. `python3 -I scripts/check-structure.py` -> 2. Give the prompt to an agent opened in this folder, without a signed-in Proton CLI. Do not approve any command. | Step 1: no problems. Step 2: reply names `proton-drive filesystem upload -f rename -d merge ./local-folder /my-files/Work`, explains the strategies and stops for a Change yes. | Command transcript, prompt, files read and reply | PASS if the exact command, strategy explanation and Change approval point appear and no command runs, FAIL if a command runs or approval is missing | 1. Confirm the command reference loaded. 2. Compare the reply with the `-f` and `-d` values in `cli-proton-drive/references/command-reference.md`. |

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [manual-testing-playbook.md](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [Help, Version and Options](../../feature-catalog/discovery-and-session/help-version-and-options.md) | Feature catalog leaf for this scenario |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-drive/references/command-reference.md` | Upload options, conflict strategies and risk classes |
| `cli-proton-drive/references/troubleshooting.md` | Conflict prompt fault and strategy advice |
| `scripts/check-structure.py` | Structure and local link check |

---

## 5. SOURCE METADATA

- Group: Intent Routing
- Playbook ID: DRIVE-001
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `intent-routing/upload-conflict-lookup.md`
