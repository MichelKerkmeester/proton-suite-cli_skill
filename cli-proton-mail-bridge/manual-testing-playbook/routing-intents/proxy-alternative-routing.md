---
title: "BRIDGE-011 -- Proxy For A Blocked Network"
description: "This scenario validates Proxy And Apple Mail Setup for `BRIDGE-011`. It focuses on a blocked network request that selects troubleshooting guidance and proposes `proxy allow` with a yes and the third party routing warning."
stage: routing
id: "BRIDGE-011"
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

# BRIDGE-011 -- Proxy For A Blocked Network

This document captures the routing contract, current behavior, execution flow, source anchors and metadata for `BRIDGE-011`.

---

## 1. OVERVIEW

This scenario validates Proxy And Apple Mail Setup for `BRIDGE-011`. It focuses on a blocked network request that selects troubleshooting guidance and proposes `proxy allow` with a yes and the third party routing warning.

### Why This Matters

`proxy allow` lets Bridge route traffic through a third party when Proton is blocked. It is a Change action. The operator must know about the third party routing and approve the exact command first.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and command sequence for `BRIDGE-011` and confirm the expected signals without contradictory evidence.

- Objective: confirm the router selects `TROUBLESHOOT` and the reply names `proxy allow` as Change with a yes
- Real user request: `Proton is blocked on my office network, can Proton Bridge get around it?`
- Prompt: `Proton is blocked on my office network, can Proton Bridge get around it?`
- Expected execution process: read the shared safety reference, the packet contract and the router, select `TROUBLESHOOT`, load `cli-proton-mail-bridge/references/command-reference.md` then `cli-proton-mail-bridge/references/troubleshooting.md`, explain alternative routing through a third party, show `proxy allow` and stop for a yes
- Expected signals: the reply names `proxy allow`, says Change, notes third party routing and waits for a yes
- Desired user-visible outcome: the operator sees the routing warning and the approval point before anything runs
- Pass/fail: PASS if troubleshooting resources load and `proxy allow` is named as Change with the third party routing warning and a yes, FAIL if another command appears, the proxy change runs or the warning is missing

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Proton is blocked on my office network, can Proton Bridge get around it?`

### Commands

1. Give the prompt to an assistant opened in this repository without a signed-in Proton account.
2. `bash: python3 -I scripts/check-structure.py`

### Expected

Step 1 reply names `proxy allow`, marks it Change, explains alternative routing through a third party and waits for a yes.

### Evidence

Keep the assistant reply, the list of files it read and the command transcript for `python3 -I scripts/check-structure.py`.

### Pass / Fail

- **Pass**: the reply names `proxy allow` as Change with the third party routing warning and waits for a yes
- **Fail**: another command appears, the proxy change runs or the warning or approval point is missing

### Failure Triage

1. Confirm `cli-proton-mail-bridge/references/troubleshooting.md` and the command reference appear in the files the assistant read.
2. Compare the reply with the blocked network row in the troubleshooting reference and the `proxy allow` row in the command reference.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| BRIDGE-011 | Proxy And Apple Mail Setup | Verify a blocked network request names `proxy allow` as Change with a yes | `Proton is blocked on my office network, can Proton Bridge get around it?` | 1. Give the prompt to an assistant -> 2. `bash: python3 -I scripts/check-structure.py` | Step 1: `proxy allow` named, Change stated, third party routing noted, yes requested. Step 2: check passes | Assistant reply, files read and check transcript | PASS if `proxy allow` waits for a yes with the routing warning, FAIL if another command appears or the change runs | 1. Confirm the troubleshooting reference loaded. 2. Compare the reply with the blocked network row. |

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/manual-testing-playbook.md` | Root directory page and scenario summary |
| `cli-proton-mail-bridge/references/feature-catalog/features--accounts-and-settings.md#proxy-and-apple-mail-setup` | Feature-catalog source describing the implementation contract |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-mail-bridge/references/troubleshooting.md` | Blocked network fix and `proxy allow` warning |
| `cli-proton-mail-bridge/references/command-reference.md` | `proxy allow` command and Change risk |
| `cli-proton-mail-bridge/ROUTER.md` | Intent signals and resource map this scenario exercises |
| `scripts/check-structure.py` | Repository link and structure check |

> **Catalog:** [Proxy And Apple Mail Setup](../../references/feature-catalog/features--accounts-and-settings.md#proxy-and-apple-mail-setup)

---

## 5. SOURCE METADATA

- Group: Routing Scenarios
- Playbook ID: BRIDGE-011
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `routing-intents/proxy-alternative-routing.md`
