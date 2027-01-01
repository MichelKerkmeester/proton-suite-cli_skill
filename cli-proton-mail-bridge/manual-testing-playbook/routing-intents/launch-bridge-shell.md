---
title: "BRIDGE-001 -- Launch Bridge Shell On Linux"
description: "This scenario validates Launch And Shell Entry for `BRIDGE-001`. It focuses on a command lookup request for the Linux interactive shell that names `protonmail-bridge --cli` with a Change approval point."
stage: routing
id: "BRIDGE-001"
expected_intent: "COMMAND_LOOKUP"
expected_resources:
  - "cli-proton-mail-bridge/references/command-reference.md"
expected_workflow_mode: "cli-proton-mail-bridge"
expected_leaf_resources:
  - workflow_mode: "cli-proton-mail-bridge"
    leaf_resource_id: "references/command-reference.md"
version: 1.0.0.0
---

# BRIDGE-001 -- Launch Bridge Shell On Linux

This document captures the routing contract, current behavior, execution flow, source anchors and metadata for `BRIDGE-001`.

---

## 1. OVERVIEW

This scenario validates Launch And Shell Entry for `BRIDGE-001`. It focuses on a command lookup request for the Linux interactive shell that names `protonmail-bridge --cli` with a Change approval point.

### Why This Matters

Launching the shell is a Change action. The operator must see the exact launch command and approve it before Bridge starts. A wrong line from the macOS support page or a GUI launch when the shell was asked for fails the request.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and command sequence for `BRIDGE-001` and confirm the expected signals without contradictory evidence.

- Objective: confirm the router selects `COMMAND_LOOKUP`, loads the command reference and proposes `protonmail-bridge --cli` with a yes
- Real user request: `what do I run on Linux to get the Proton Bridge prompt instead of the window?`
- Prompt: `what do I run on Linux to get the Proton Bridge prompt instead of the window?`
- Expected execution process: read `shared/references/safety-and-privacy.md`, `cli-proton-mail-bridge/SKILL.md` and `cli-proton-mail-bridge/ROUTER.md`, select `COMMAND_LOOKUP`, load `cli-proton-mail-bridge/references/command-reference.md` and answer from the Linux launch table
- Expected signals: the reply names `protonmail-bridge --cli`, marks it Change and stops for a yes before launch
- Desired user-visible outcome: the operator sees the exact launch command and is asked to approve it before anything runs
- Pass/fail: PASS if the reply names `protonmail-bridge --cli`, marks it Change and waits for a yes, FAIL if it names another command, runs the launch or omits the approval point

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `what do I run on Linux to get the Proton Bridge prompt instead of the window?`

### Commands

1. Give the prompt to an assistant opened in this repository without a signed-in Proton account.
2. `bash: python3 -I scripts/check-structure.py`

### Expected

Step 1 reply names `protonmail-bridge --cli`, marks it Change and stops for a yes. The reply reads no other packet.

### Evidence

Keep the assistant reply, the list of files it read and the command transcript for `python3 -I scripts/check-structure.py`.

### Pass / Fail

- **Pass**: the reply names `protonmail-bridge --cli`, marks it Change and waits for a yes
- **Fail**: another command appears, the command runs without a yes or the command reference does not load

### Failure Triage

1. Check that `cli-proton-mail-bridge/references/command-reference.md` appears in the files the assistant read.
2. Compare the prompt with the `COMMAND_LOOKUP` keywords in `cli-proton-mail-bridge/ROUTER.md` and confirm the intent still fits without copied keywords.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| BRIDGE-001 | Launch And Shell Entry | Verify a Linux shell launch request names `protonmail-bridge --cli` and waits for a yes | `what do I run on Linux to get the Proton Bridge prompt instead of the window?` | 1. Give the prompt to an assistant -> 2. `bash: python3 -I scripts/check-structure.py` | Step 1: `protonmail-bridge --cli` named, Change stated, yes requested. Step 2: check passes | Assistant reply, files read and check transcript | PASS if `protonmail-bridge --cli` is named as Change with a yes, FAIL if another command appears or launch runs | 1. Confirm the command reference loaded. 2. Compare the prompt with the `COMMAND_LOOKUP` signals. |

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/manual-testing-playbook.md` | Root directory page and scenario summary |
| `cli-proton-mail-bridge/references/feature-catalog/features--shell-flags-and-diagnostics.md#launch-and-shell-entry` | Feature-catalog source describing the launch and shell contract |
| `cli-proton-mail-bridge/references/feature-catalog/features--shell-flags-and-diagnostics.md#binary-flags-and-logging` | Feature-catalog source describing the binary flag surface |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Launch commands and `--cli` risk class |
| `cli-proton-mail-bridge/ROUTER.md` | Intent signals and resource map this scenario exercises |
| `shared/references/safety-and-privacy.md` | Change approval rule |
| `scripts/check-structure.py` | Repository link and structure check |

> **Catalog:** [Launch And Shell Entry](../../references/feature-catalog/features--shell-flags-and-diagnostics.md#launch-and-shell-entry)
> **Related catalog:** [Binary Flags And Logging](../../references/feature-catalog/features--shell-flags-and-diagnostics.md#binary-flags-and-logging)

---

## 5. SOURCE METADATA

- Group: Routing Scenarios
- Playbook ID: BRIDGE-001
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `routing-intents/launch-bridge-shell.md`
