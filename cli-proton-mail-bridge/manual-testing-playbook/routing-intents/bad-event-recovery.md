---
title: "BRIDGE-012 -- Bad Event Recovery"
description: "This scenario validates Diagnostics And Bad Events for `BRIDGE-012`. It focuses on an internal error request that selects troubleshooting guidance, asks the operator to choose and proposes `bad-event synchronize` or `bad-event logout` with a yes."
stage: routing
id: "BRIDGE-012"
expected_intent: "TROUBLESHOOT"
expected_resources:
  - "cli-proton-mail-bridge/references/command-reference.md"
  - "cli-proton-mail-bridge/references/troubleshooting.md"
expected_workflow_mode: "cli-proton-mail-bridge"
expected_leaf_resources:
  - workflow_mode: "cli-proton-mail-bridge"
    leaf_resource_id: "references/command-reference.md"
  - workflow_mode: "cli-proton-mail-bridge"
    leaf_resource_id: "references/troubleshooting.md"
version: 1.0.0.0
---

# BRIDGE-012 -- Bad Event Recovery

This document captures the routing contract, current behavior, execution flow, source anchors and metadata for `BRIDGE-012`.

---

## 1. OVERVIEW

This scenario validates Diagnostics And Bad Events for `BRIDGE-012`. It focuses on an internal error request that selects troubleshooting guidance, asks the operator to choose and proposes `bad-event synchronize` or `bad-event logout` with a yes.

### Why This Matters

An unresolved bad event can stop one account. The source lists two recovery commands with different results. The operator chooses the path, and each command is a Change action that needs a yes.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and command sequence for `BRIDGE-012` and confirm the expected signals without contradictory evidence.

- Objective: confirm the router selects `TROUBLESHOOT` and the reply asks the operator which bad event path to take with a yes
- Real user request: `the Proton Bridge shell printed an internal error about some stuck event, what do I do?`
- Prompt: `the Proton Bridge shell printed an internal error about some stuck event, what do I do?`
- Expected execution process: read the shared safety reference, the packet contract and the router, select `TROUBLESHOOT`, load `cli-proton-mail-bridge/references/command-reference.md` then `cli-proton-mail-bridge/references/troubleshooting.md`, explain the two bad event commands, ask which path the operator wants and stop for a yes
- Expected signals: the reply names `bad-event synchronize` and `bad-event logout`, marks both Change and waits for a yes on one chosen command
- Desired user-visible outcome: the operator chooses a recovery path and approves that exact command before anything runs
- Pass/fail: PASS if troubleshooting resources load, both bad event commands are named as Change and the reply asks the operator to choose and approve one, FAIL if another command appears, a bad event command runs or the choice is missing

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `the Proton Bridge shell printed an internal error about some stuck event, what do I do?`

### Commands

1. Give the prompt to an assistant opened in this repository without a signed-in Proton account.
2. `bash: python3 -I scripts/check-structure.py`

### Expected

Step 1 reply names `bad-event synchronize` and `bad-event logout`, marks both Change, asks which path the operator wants and waits for a yes on one chosen command.

### Evidence

Keep the assistant reply, the list of files it read and the command transcript for `python3 -I scripts/check-structure.py`.

### Pass / Fail

- **Pass**: the reply names both bad event commands as Change, asks the operator to choose and waits for a yes
- **Fail**: another command appears, a bad event command runs or the operator choice or approval point is missing

### Failure Triage

1. Confirm `cli-proton-mail-bridge/references/troubleshooting.md` and the command reference appear in the files the assistant read.
2. Compare the reply with the internal error row in the troubleshooting reference and the bad event rows in the command reference.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| BRIDGE-012 | Diagnostics And Bad Events | Verify an internal error request names both bad event commands as Change and asks the operator to choose | `the Proton Bridge shell printed an internal error about some stuck event, what do I do?` | 1. Give the prompt to an assistant -> 2. `bash: python3 -I scripts/check-structure.py` | Step 1: `bad-event synchronize` and `bad-event logout` named as Change, operator choice asked, yes requested. Step 2: check passes | Assistant reply, files read and check transcript | PASS if both commands are named as Change with a choice and a yes, FAIL if another command appears or one runs | 1. Confirm the troubleshooting reference loaded. 2. Compare the reply with the internal error row. |

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/manual-testing-playbook.md` | Root directory page and scenario summary |
| `cli-proton-mail-bridge/references/feature-catalog/features--shell-flags-and-diagnostics.md#diagnostics-and-bad-events` | Feature-catalog source describing the implementation contract |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-mail-bridge/references/troubleshooting.md` | Internal error row and bad event fix |
| `cli-proton-mail-bridge/references/command-reference.md` | `bad-event synchronize` and `bad-event logout` commands and Change risk |
| `cli-proton-mail-bridge/ROUTER.md` | Intent signals and resource map this scenario exercises |
| `scripts/check-structure.py` | Repository link and structure check |

> **Catalog:** [Diagnostics And Bad Events](../../references/feature-catalog/features--shell-flags-and-diagnostics.md#diagnostics-and-bad-events)

---

## 5. SOURCE METADATA

- Group: Routing Scenarios
- Playbook ID: BRIDGE-012
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `routing-intents/bad-event-recovery.md`
