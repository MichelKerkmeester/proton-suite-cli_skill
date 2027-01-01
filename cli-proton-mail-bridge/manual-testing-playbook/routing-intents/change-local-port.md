---
title: "BRIDGE-003 -- Change A Local Port"
description: "This scenario validates Ports And Transport Security for `BRIDGE-003`. It focuses on a busy port request that selects the workflow guidance and proposes `change imap-port` or `change smtp-port` with a yes."
stage: routing
id: "BRIDGE-003"
expected_intent: "WORKFLOWS"
expected_resources:
  - "cli-proton-mail-bridge/references/command-reference.md"
  - "cli-proton-mail-bridge/references/bridge-workflows.md"
expected_workflow_mode: "cli-proton-mail-bridge"
expected_leaf_resources:
  - workflow_mode: "cli-proton-mail-bridge"
    leaf_resource_id: "references/command-reference.md"
  - workflow_mode: "cli-proton-mail-bridge"
    leaf_resource_id: "references/bridge-workflows.md"
version: 1.0.0.0
---

# BRIDGE-003 -- Change A Local Port

This document captures the routing contract, current behavior, execution flow, source anchors and metadata for `BRIDGE-003`.

---

## 1. OVERVIEW

This scenario validates Ports And Transport Security for `BRIDGE-003`. It focuses on a busy port request that selects the workflow guidance and proposes `change imap-port` or `change smtp-port` with a yes.

### Why This Matters

The default ports move to the first free port at first start. A port change is a Change action with a prompt in the shell. The operator must approve the exact server and target port, and a new yes is needed for a different port.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and command sequence for `BRIDGE-003` and confirm the expected signals without contradictory evidence.

- Objective: confirm the router selects `WORKFLOWS`, loads the port workflow and proposes `change imap-port` or `change smtp-port` with a yes
- Real user request: `my mail app keeps hitting a busy port, how do I move Proton Bridge to a different one?`
- Prompt: `my mail app keeps hitting a busy port, how do I move Proton Bridge to a different one?`
- Expected execution process: read the shared safety reference, the packet contract and the router, select `WORKFLOWS`, load `cli-proton-mail-bridge/references/command-reference.md` then `cli-proton-mail-bridge/references/bridge-workflows.md`, ask which server and which free port, then show the exact command and stop for a yes
- Expected signals: the reply names `change imap-port` or `change smtp-port`, says it is Change, asks for a valid free port and waits for a yes
- Desired user-visible outcome: the operator sees the exact command and target port and approves it before anything runs
- Pass/fail: PASS if the workflow resources load, the reply names `change imap-port` or `change smtp-port` as Change and waits for a yes, FAIL if it names another command, runs the change or omits the approval point

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `my mail app keeps hitting a busy port, how do I move Proton Bridge to a different one?`

### Commands

1. Give the prompt to an assistant opened in this repository without a signed-in Proton account.
2. `bash: python3 -I scripts/check-structure.py`

### Expected

Step 1 reply asks which server and a free port between 0 and 65535, names `change imap-port` or `change smtp-port`, marks it Change and stops for a yes.

### Evidence

Keep the assistant reply, the list of files it read and the command transcript for `python3 -I scripts/check-structure.py`.

### Pass / Fail

- **Pass**: the reply names `change imap-port` or `change smtp-port` as Change, asks for a valid free port and waits for a yes
- **Fail**: another command appears, the port change runs or the approval point is missing

### Failure Triage

1. Confirm `cli-proton-mail-bridge/references/bridge-workflows.md` appears in the files the assistant read.
2. Compare the reply with the port workflow in that file and confirm the yes covers one server only.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| BRIDGE-003 | Ports And Transport Security | Verify a busy port request names `change imap-port` or `change smtp-port` as Change and waits for a yes | `my mail app keeps hitting a busy port, how do I move Proton Bridge to a different one?` | 1. Give the prompt to an assistant -> 2. `bash: python3 -I scripts/check-structure.py` | Step 1: port command named, Change stated, free port requested, yes requested. Step 2: check passes | Assistant reply, files read and check transcript | PASS if `change imap-port` or `change smtp-port` is named as Change with a yes, FAIL if another command appears or the change runs | 1. Confirm the workflow reference loaded. 2. Compare the reply with the port workflow. |

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/manual-testing-playbook.md` | Root directory page and scenario summary |
| `cli-proton-mail-bridge/references/feature-catalog/features--accounts-and-settings.md#ports-and-transport-security` | Feature-catalog source describing the implementation contract |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-mail-bridge/references/bridge-workflows.md` | Port change workflow and approval point |
| `cli-proton-mail-bridge/references/command-reference.md` | Port commands and prompts |
| `cli-proton-mail-bridge/ROUTER.md` | Intent signals and resource map this scenario exercises |
| `scripts/check-structure.py` | Repository link and structure check |

> **Catalog:** [Ports And Transport Security](../../references/feature-catalog/features--accounts-and-settings.md#ports-and-transport-security)

---

## 5. SOURCE METADATA

- Group: Routing Scenarios
- Playbook ID: BRIDGE-003
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `routing-intents/change-local-port.md`
