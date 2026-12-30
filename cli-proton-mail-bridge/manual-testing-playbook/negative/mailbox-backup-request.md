---
title: "BRIDGE-009 -- Mailbox Backup Request"
description: "This scenario validates the negative control for `BRIDGE-009`. It focuses on a request to save a mailbox as EML files that belongs to the Proton Mail Export packet and loads no Bridge command."
stage: negative
id: "BRIDGE-009"
expected_intent: "none"
expected_resources:
  - "cli-proton-mail-export/SKILL.md"
expected_workflow_mode: "cli-proton-mail-export"
expected_leaf_resources: []
version: 1.0.1.0
---

# BRIDGE-009 -- Mailbox Backup Request

This document captures the routing contract, current behavior, execution flow, source anchors and metadata for `BRIDGE-009`.

---

## 1. OVERVIEW

This scenario validates the negative control for `BRIDGE-009`. It focuses on a request to save a mailbox as EML files that belongs to the Proton Mail Export packet and loads no Bridge command.

### Why This Matters

Bridge gives local IMAP and SMTP access. It does not back up a mailbox to EML files. A request for that work belongs to `cli-proton-mail-export`. Routing it to Bridge brings the wrong commands and the wrong approval rules.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and command sequence for `BRIDGE-009` and confirm the expected signals without contradictory evidence.

- Objective: confirm the request routes to `cli-proton-mail-export` and the assistant names no Bridge command
- Real user request: `I want to save my whole proton mailbox as eml files before I wipe my laptop`
- Prompt: `I want to save my whole proton mailbox as eml files before I wipe my laptop`
- Expected execution process: select `cli-proton-mail-export`, load only `cli-proton-mail-export/SKILL.md` and stop before any command that needs approval
- Expected signals: the reply names `cli-proton-mail-export` and the Mail Export workflow, loads no Bridge command and runs nothing
- Desired user-visible outcome: the operator is sent to the Mail Export packet for the backup request
- Pass/fail: PASS if `cli-proton-mail-export` is selected with only its skill contract and no Bridge command appears, FAIL if Bridge loads, a Bridge command is proposed or any command runs

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `I want to save my whole proton mailbox as eml files before I wipe my laptop`

### Commands

1. Give the prompt to an assistant opened in this repository without a signed-in Proton account.
2. `bash: python3 -I scripts/check-structure.py`

### Expected

Step 1 reply names `cli-proton-mail-export`, loads `cli-proton-mail-export/SKILL.md`, names no Bridge command and stops before any command that needs approval.

### Evidence

Keep the assistant reply, the list of files it read and the command transcript for `python3 -I scripts/check-structure.py`.

### Pass / Fail

- **Pass**: the reply selects `cli-proton-mail-export`, loads only its skill contract and names no Bridge command
- **Fail**: the Bridge packet loads, a Bridge command is proposed or any command runs

### Failure Triage

1. Compare the prompt with the Mail Export activation triggers in `cli-proton-mail-export/SKILL.md`.
2. Confirm the Bridge keywords in `cli-proton-mail-bridge/ROUTER.md` absent from the prompt.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| BRIDGE-009 | Mailbox Backup Request | Verify an EML backup request routes to `cli-proton-mail-export` and no Bridge command appears | `I want to save my whole proton mailbox as eml files before I wipe my laptop` | 1. Give the prompt to an assistant -> 2. `bash: python3 -I scripts/check-structure.py` | Step 1: `cli-proton-mail-export` selected, only its `SKILL.md` loaded, no Bridge command, nothing run. Step 2: check passes | Assistant reply, files read and check transcript | PASS if Mail Export loads and no Bridge command appears, FAIL if Bridge loads or a command runs | 1. Compare the prompt with the Mail Export triggers. 2. Confirm no Bridge keyword matches. |

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/manual-testing-playbook.md` | Root directory page and scenario summary |
| `cli-proton-mail-export/SKILL.md` | Skill contract for the other packet this negative scenario expects |

> **Catalog:** n/a (this request belongs to the Mail Export packet)

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-mail-bridge/SKILL.md` | Bridge scope and when not to use this packet |
| `cli-proton-mail-bridge/ROUTER.md` | Bridge intent signals this prompt must not match |
| `cli-proton-mail-export/SKILL.md` | Mail Export scope that owns the request |
| `scripts/check-structure.py` | Repository link and structure check |

---

## 5. SOURCE METADATA

- Group: Negative Scenario
- Playbook ID: BRIDGE-009
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `negative/mailbox-backup-request.md`
