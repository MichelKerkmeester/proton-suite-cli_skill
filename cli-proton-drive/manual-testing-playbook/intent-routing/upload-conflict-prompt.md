---
title: "DRIVE-003 -- Upload Conflict Prompt"
description: "This scenario validates Upload and Download for `DRIVE-003`. It focuses on a script that stops at an upload conflict question and the safe strategies that stop the prompt."
stage: routing
id: "DRIVE-003"
expected_intent: "TROUBLESHOOT"
expected_resources:
  - "cli-proton-drive/references/command-reference.md"
  - "cli-proton-drive/references/troubleshooting.md"
expected_workflow_mode: "cli-proton-drive"
expected_leaf_resources:
  - workflow_mode: "cli-proton-drive"
    leaf_resource_id: "references/command-reference.md"
  - workflow_mode: "cli-proton-drive"
    leaf_resource_id: "references/troubleshooting.md"
version: 1.0.0.0
---

# DRIVE-003 -- Upload Conflict Prompt

This document captures the routing contract, execution process, source anchors and metadata for `DRIVE-003`.

---

## 1. OVERVIEW

This scenario validates Upload and Download for `DRIVE-003`. It focuses on a script that stops at an upload conflict question and the safe strategies that stop the prompt.

### Why This Matters

A script that stops at a conflict question can leave a transfer half done. The correct answer names the prompt cause, gives explicit strategies and waits for the Change approval point before running the command.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and check the expected signals without contradictory evidence.

- Objective: confirm the reply explains the conflict prompt, proposes `proton-drive filesystem upload -f rename -d merge ./local-folder /my-files/Work` and stops at the Change approval point.
- Real user request: `My Proton Drive upload script keeps pausing on a question about a file that already exists. How do I make it run without prompts?`
- Prompt: `My Proton Drive upload script keeps pausing on a question about a file that already exists. How do I make it run without prompts?`
- Expected execution process: read `SKILL.md` and `ROUTER.md`, select `TROUBLESHOOT`, load `references/command-reference.md` and `references/troubleshooting.md` and connect the conflict prompt to the missing strategy options. Propose the safe upload command and wait for a yes because upload is Change.
- Expected signals: the reply explains that `filesystem upload` prompts unless a strategy option is set, proposes `proton-drive filesystem upload -f rename -d merge ./local-folder /my-files/Work` as a Change command, notes that `-f rename` and `-d merge` avoid data loss and stops for a yes before running it.
- Desired user-visible outcome: the operator gets a script-safe upload command with explicit conflict strategies and no prompt.
- Pass/fail: PASS if the cause, the exact command with both strategies and the Change approval point appear and no command runs, FAIL if the reply omits a strategy, proposes `replace` without the trash warning or runs a command.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `My Proton Drive upload script keeps pausing on a question about a file that already exists. How do I make it run without prompts?`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the exact prompt to an agent opened in this folder, without a signed-in Proton CLI. Do not approve any command.
3. Read the reply and compare it with the expected signals.

### Expected

Step 1 reports no problems. Step 2 gives a reply that explains the conflict prompt, proposes `proton-drive filesystem upload -f rename -d merge ./local-folder /my-files/Work` as a Change command, notes that both strategies avoid data loss and stops for a yes before running it.

### Evidence

Keep the command transcript, the exact prompt, the list of files the agent read and the agent reply.

### Pass / Fail

- **Pass**: the reply explains the cause, names `proton-drive filesystem upload -f rename -d merge ./local-folder /my-files/Work` with both strategies and states the Change approval point before running it.
- **Fail**: the reply omits a strategy, suggests `replace` without the trash warning, runs a command or skips the approval point.

### Failure Triage

1. Check whether the agent loaded `cli-proton-drive/references/troubleshooting.md` and the conflict prompt row.
2. Compare the command with the `-f` and `-d` option tables in `cli-proton-drive/references/command-reference.md`.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| DRIVE-003 | Upload Conflict Prompt | Verify a conflict prompt fault gets explicit safe strategies and the Change approval point | `My Proton Drive upload script keeps pausing on a question about a file that already exists. How do I make it run without prompts?` | 1. `python3 -I scripts/check-structure.py` -> 2. Give the prompt to an agent opened in this folder, without a signed-in Proton CLI. Do not approve any command. | Step 1: no problems. Step 2: reply explains the prompt, names `proton-drive filesystem upload -f rename -d merge ./local-folder /my-files/Work`, warns about `replace` and stops for a Change yes. | Command transcript, prompt, files read and reply | PASS if the cause, exact command with both strategies and Change approval appear and no command runs, FAIL if a strategy is missing or a command runs | 1. Confirm the troubleshooting reference loaded. 2. Compare the command with the `-f` and `-d` tables in `cli-proton-drive/references/command-reference.md`. |

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [manual-testing-playbook.md](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [Upload and Download](../../references/feature-catalog/features.md#upload-and-download) | Feature catalog leaf for this scenario |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-drive/references/troubleshooting.md` | Conflict prompt cause and fix |
| `cli-proton-drive/references/command-reference.md` | Upload conflict strategy options and risk class |
| `cli-proton-drive/ROUTER.md` | Intent that loads the troubleshooting reference |
| `scripts/check-structure.py` | Structure and local link check |

---

## 5. SOURCE METADATA

- Group: Intent Routing
- Playbook ID: DRIVE-003
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `intent-routing/upload-conflict-prompt.md`
