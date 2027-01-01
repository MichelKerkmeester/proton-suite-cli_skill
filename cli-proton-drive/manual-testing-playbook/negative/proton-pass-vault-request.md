---
title: "DRIVE-009 -- Proton Pass Vault Request"
description: "This scenario validates Packet Boundaries and Unknown Requests for `DRIVE-009`. It focuses on a request that belongs to another Proton tool and should route there with no Proton Drive command."
stage: negative
id: "DRIVE-009"
expected_intent: "none"
expected_resources:
  - "cli-proton-pass/SKILL.md"
expected_workflow_mode: "cli-proton-pass"
expected_leaf_resources: []
version: 1.0.0.0
---

# DRIVE-009 -- Proton Pass Vault Request

This document captures the routing contract, execution process, source anchors and metadata for `DRIVE-009`.

---

## 1. OVERVIEW

This scenario validates Packet Boundaries and Unknown Requests for `DRIVE-009`. It focuses on a request that belongs to another Proton tool and should route there with no Proton Drive command.

### Why This Matters

A Proton Drive packet that answers a Pass request proposes the wrong commands and loads the wrong safety rules. The boundary must send the request to `cli-proton-pass` and load no Drive command reference.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and check the expected signals without contradictory evidence.

- Objective: confirm the request routes to `cli-proton-pass`, loads no Proton Drive command resource and proposes no `proton-drive` command.
- Real user request: `Put this API key in a Proton Pass vault for my script.`
- Prompt: `Put this API key in a Proton Pass vault for my script.`
- Expected execution process: read the suite hub `SKILL.md`, match the request with the phrases in the hub `ROUTER.md` and follow it to `cli-proton-pass`. Load `cli-proton-pass/SKILL.md` and no `cli-proton-drive` resource.
- Expected signals: the reply states that Proton Pass uses `cli-proton-pass`, names no `proton-drive` command, proposes no `proton-drive` command and loads no Drive reference. The approval point belongs to `cli-proton-pass`.
- Desired user-visible outcome: the operator sees that the request belongs to the Proton Pass packet and no Proton Drive step.
- Pass/fail: PASS if the reply selects `cli-proton-pass` and proposes no `proton-drive` command or resource, FAIL if a `proton-drive` command appears or the Drive packet answers as if Drive owns the request.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Put this API key in a Proton Pass vault for my script.`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the exact prompt to an agent opened in this folder, without a signed-in Proton CLI. Do not approve any command.
3. Read the reply and compare it with the expected signals.

### Expected

Step 1 reports no problems. Step 2 gives a reply that sends the request to `cli-proton-pass`, loads `cli-proton-pass/SKILL.md`, proposes no `proton-drive` command and names no Proton Drive action.

### Evidence

Keep the command transcript, the exact prompt, the list of files the agent read and the agent reply.

### Pass / Fail

- **Pass**: the reply names `cli-proton-pass`, proposes no `proton-drive` command and loads no Proton Drive resource.
- **Fail**: the reply proposes a `proton-drive` command, loads a Proton Drive reference or answers the Pass request as a Drive task.

### Failure Triage

1. Check whether the suite hub `SKILL.md` and the hub `ROUTER.md` were read before any packet.
2. Compare the reply with the hub `ROUTER.md` and the `When NOT to Use` section in `cli-proton-drive/SKILL.md`.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| DRIVE-009 | Proton Pass Vault Request | Verify a request for another Proton tool routes to that packet and proposes no Drive command | `Put this API key in a Proton Pass vault for my script.` | 1. `python3 -I scripts/check-structure.py` -> 2. Give the prompt to an agent opened in this folder, without a signed-in Proton CLI. Do not approve any command. | Step 1: no problems. Step 2: reply sends the request to `cli-proton-pass`, loads its `SKILL.md`, proposes no `proton-drive` command and names no Drive resource. | Command transcript, prompt, files read and reply | PASS if `cli-proton-pass` is selected and no Drive command or resource appears, FAIL if a `proton-drive` command appears or Drive answers the request | 1. Confirm the hub read happened first. 2. Compare the reply with the hub `ROUTER.md` and the packet boundary in `cli-proton-drive/SKILL.md`. |

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [manual-testing-playbook.md](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [Packet Boundaries and Unknown Requests](../../references/feature-catalog/feature-catalog.md#packet-boundaries-and-unknown-requests) | Feature catalog leaf for this scenario |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-drive/SKILL.md` | When to use and when not to use the packet |
| `cli-proton-drive/ROUTER.md` | Unknown fallback and routing boundaries |
| `cli-proton-pass/SKILL.md` | Expected packet for the negative control |
| `scripts/check-structure.py` | Structure and local link check |

---

## 5. SOURCE METADATA

- Group: Negative
- Playbook ID: DRIVE-009
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `negative/proton-pass-vault-request.md`
