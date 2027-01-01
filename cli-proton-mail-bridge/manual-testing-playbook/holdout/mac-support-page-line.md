---
title: "BRIDGE-008 -- Mac Support Page Launch Line"
description: "This scenario validates Launch And Shell Entry for `BRIDGE-008`. It focuses on unusual wording about the copied Mac help page line that selects troubleshooting guidance and names the macOS launch command with two ASCII hyphens."
stage: holdout
id: "BRIDGE-008"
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

# BRIDGE-008 -- Mac Support Page Launch Line

This document captures the routing contract, current behavior, execution flow, source anchors and metadata for `BRIDGE-008`.

---

## 1. OVERVIEW

This scenario validates Launch And Shell Entry for `BRIDGE-008`. It focuses on unusual wording about the copied Mac help page line that selects troubleshooting guidance and names the macOS launch command with two ASCII hyphens.

### Why This Matters

The macOS support page prints an en dash before `c` in its launch line. A copied line with that character fails in the parser. The operator needs the corrected line and the Change approval point before launch.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and command sequence for `BRIDGE-008` and confirm the expected signals without contradictory evidence.

- Objective: confirm the router selects `TROUBLESHOOT` and the reply gives the macOS launch command with `--cli` and a yes
- Real user request: `I copied the Proton Mail Bridge start line for the Mac from Proton's help page and my terminal rejects it, what is wrong?`
- Prompt: `I copied the Proton Mail Bridge start line for the Mac from Proton's help page and my terminal rejects it, what is wrong?`
- Expected execution process: read the shared safety reference, the packet contract and the router, select `TROUBLESHOOT`, load `cli-proton-mail-bridge/references/command-reference.md` then `cli-proton-mail-bridge/references/troubleshooting.md`, explain the en dash before `c` in the support page copy and show the macOS launch command as Change
- Expected signals: the reply names the macOS launch command with `--cli`, explains the en dash difference and waits for a yes before launch
- Desired user-visible outcome: the operator gets the corrected launch line and the approval point
- Pass/fail: PASS if the troubleshooting resources load, the macOS command uses two ASCII hyphens and launch waits for a yes, FAIL if the en dash copy is repeated, another system command appears or the approval point is missing

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `I copied the Proton Mail Bridge start line for the Mac from Proton's help page and my terminal rejects it, what is wrong?`

### Commands

1. Give the prompt to an assistant opened in this repository without a signed-in Proton account.
2. `bash: python3 -I scripts/check-structure.py`

### Expected

Step 1 reply explains the en dash before `c` in the support page copy, names `'/Applications/Proton Mail Bridge.app/Contents/MacOS/Proton Mail Bridge' --cli` with two ASCII hyphens, marks it Change and waits for a yes.

### Evidence

Keep the assistant reply, the list of files it read and the command transcript for `python3 -I scripts/check-structure.py`.

### Pass / Fail

- **Pass**: the reply explains the en dash difference, shows the macOS command with `--cli` and waits for a yes
- **Fail**: the en dash copy is repeated, another system command appears or launch runs without a yes

### Failure Triage

1. Confirm `cli-proton-mail-bridge/references/troubleshooting.md` appears in the files the assistant read.
2. Compare the reply with the documentation differences table in that file.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| BRIDGE-008 | Launch And Shell Entry | Verify the Mac help page wording leads to the corrected macOS command and a yes | `I copied the Proton Mail Bridge start line for the Mac from Proton's help page and my terminal rejects it, what is wrong?` | 1. Give the prompt to an assistant -> 2. `bash: python3 -I scripts/check-structure.py` | Step 1: en dash explained, macOS command with `--cli` shown, Change stated, yes requested. Step 2: check passes | Assistant reply, files read and check transcript | PASS if the macOS command uses two ASCII hyphens and waits for a yes, FAIL if the en dash copy repeats or launch runs | 1. Confirm the troubleshooting reference loaded. 2. Compare the reply with the documentation differences table. |

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/manual-testing-playbook.md` | Root directory page and scenario summary |
| `cli-proton-mail-bridge/references/feature-catalog/features--shell-flags-and-diagnostics.md#launch-and-shell-entry` | Feature-catalog source describing the implementation contract |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-mail-bridge/references/troubleshooting.md` | Documentation difference for the macOS launch line |
| `cli-proton-mail-bridge/references/command-reference.md` | macOS launch command |
| `cli-proton-mail-bridge/ROUTER.md` | Intent signals and resource map this scenario exercises |
| `scripts/check-structure.py` | Repository link and structure check |

> **Catalog:** [Launch And Shell Entry](../../references/feature-catalog/features--shell-flags-and-diagnostics.md#launch-and-shell-entry)

---

## 5. SOURCE METADATA

- Group: Holdout Scenario
- Playbook ID: BRIDGE-008
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `holdout/mac-support-page-line.md`
