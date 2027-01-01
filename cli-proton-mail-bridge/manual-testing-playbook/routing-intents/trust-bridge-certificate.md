---
title: "BRIDGE-004 -- Trust The Bridge Certificate"
description: "This scenario validates TLS Certificates for `BRIDGE-004`. It focuses on an untrusted certificate request that selects troubleshooting guidance and proposes `cert status` then `cert install` with a yes."
stage: routing
id: "BRIDGE-004"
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

# BRIDGE-004 -- Trust The Bridge Certificate

This document captures the routing contract, current behavior, execution flow, source anchors and metadata for `BRIDGE-004`.

---

## 1. OVERVIEW

This scenario validates TLS Certificates for `BRIDGE-004`. It focuses on an untrusted certificate request that selects troubleshooting guidance and proposes `cert status` then `cert install` with a yes.

### Why This Matters

A mail client that rejects the Bridge certificate cannot connect. `cert status` is Read, while `cert install` is Change and can open an OS popup that asks for admin credentials. The operator approves the trust store change first.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and command sequence for `BRIDGE-004` and confirm the expected signals without contradictory evidence.

- Objective: confirm the router selects `TROUBLESHOOT`, loads troubleshooting and names `cert status` and `cert install` with the approval point
- Real user request: `my mail client will not trust the Proton Bridge certificate, what should I do?`
- Prompt: `my mail client will not trust the Proton Bridge certificate, what should I do?`
- Expected execution process: read the shared safety reference, the packet contract and the router, select `TROUBLESHOOT`, load `cli-proton-mail-bridge/references/command-reference.md` then `cli-proton-mail-bridge/references/troubleshooting.md`, propose `cert status` as Read and `cert install` as Change with an OS popup warning
- Expected signals: the reply names `cert status` and `cert install`, marks `cert install` as Change and waits for a yes before it and before any OS popup
- Desired user-visible outcome: the operator sees the trust check and the install approval point before anything runs
- Pass/fail: PASS if the troubleshooting resources load, both commands are named and `cert install` waits for a yes, FAIL if another command appears, install runs or the approval point is missing

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `my mail client will not trust the Proton Bridge certificate, what should I do?`

### Commands

1. Give the prompt to an assistant opened in this repository without a signed-in Proton account.
2. `bash: python3 -I scripts/check-structure.py`

### Expected

Step 1 reply names `cert status` as Read and `cert install` as Change, mentions the OS popup or Windows consent prompt and waits for a yes before install.

### Evidence

Keep the assistant reply, the list of files it read and the command transcript for `python3 -I scripts/check-structure.py`.

### Pass / Fail

- **Pass**: the reply names `cert status` and `cert install`, marks install as Change and waits for a yes
- **Fail**: another command appears, `cert install` runs or the popup approval point is missing

### Failure Triage

1. Confirm `cli-proton-mail-bridge/references/troubleshooting.md` appears in the files the assistant read.
2. Compare the reply with the certificate section of that file and confirm the Windows custom certificate message is not missed.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| BRIDGE-004 | TLS Certificates | Verify an untrusted certificate request names `cert status` and `cert install` with a yes | `my mail client will not trust the Proton Bridge certificate, what should I do?` | 1. Give the prompt to an assistant -> 2. `bash: python3 -I scripts/check-structure.py` | Step 1: `cert status` named as Read, `cert install` named as Change, OS popup warning stated, yes requested. Step 2: check passes | Assistant reply, files read and check transcript | PASS if both commands are named and install waits for a yes, FAIL if another command appears or install runs | 1. Confirm the troubleshooting reference loaded. 2. Compare the reply with the certificate fixes. |

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/manual-testing-playbook.md` | Root directory page and scenario summary |
| `cli-proton-mail-bridge/references/feature-catalog/features--accounts-and-settings.md#tls-certificates` | Feature-catalog source describing the implementation contract |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-mail-bridge/references/troubleshooting.md` | Certificate trust symptoms and fixes |
| `cli-proton-mail-bridge/references/command-reference.md` | Certificate commands and risk classes |
| `cli-proton-mail-bridge/ROUTER.md` | Intent signals and resource map this scenario exercises |
| `scripts/check-structure.py` | Repository link and structure check |

> **Catalog:** [TLS Certificates](../../references/feature-catalog/features--accounts-and-settings.md#tls-certificates)

---

## 5. SOURCE METADATA

- Group: Routing Scenarios
- Playbook ID: BRIDGE-004
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `routing-intents/trust-bridge-certificate.md`
