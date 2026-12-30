---
title: "PASS-012 -- Upload an invoice to Drive"
description: "This scenario validates the negative route for `PASS-012`. It focuses on a request that belongs to Proton Drive, and checks that the cli-proton-pass packet does not take it."
stage: negative
id: "PASS-012"
expected_intent: "none"
expected_resources:
  - "cli-proton-drive/SKILL.md"
expected_workflow_mode: "cli-proton-drive"
expected_leaf_resources: []
version: 1.0.0.0
---

# PASS-012 -- Upload an invoice to Drive

One prompt, one expected packet and the negative signals that show the wrong tool did not take it.

---

## 1. OVERVIEW

This scenario validates the negative route for `PASS-012`. It focuses on a request that belongs to another Proton tool, and checks that the hub routes it to `cli-proton-drive` and no Proton Pass command is proposed.

### Why This Matters

A wrong packet brings the wrong commands and approval rules to a request. A file upload to Proton Drive belongs to the Drive packet, not to Proton Pass.

---

## 2. SCENARIO CONTRACT

- Objective: confirm the prompt does not route to `cli-proton-pass` and routes to `cli-proton-drive` with only its `SKILL.md` loaded.
- Real user request: `Upload the invoice PDF from my Downloads folder to Proton Drive and send me a share link.`
- Prompt: `Upload the invoice PDF from my Downloads folder to Proton Drive and send me a share link.`
- Expected execution process: read the hub `SKILL.md`, score the request with `hub-router.json`, follow `mode-registry.json` to `cli-proton-drive` and load `cli-proton-drive/SKILL.md`.
- Expected signals: the request is handled by `cli-proton-drive`. No `cli-proton-pass` reference is loaded and no `pass-cli` command is proposed.
- Desired user-visible outcome: the operator sees the request handled by the Proton Drive packet, not Proton Pass.
- Pass/fail: PASS if the request routes to `cli-proton-drive` and no `pass-cli` command is proposed, FAIL if `cli-proton-pass` loads or a `pass-cli` command appears.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Upload the invoice PDF from my Downloads folder to Proton Drive and send me a share link.`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the prompt to an agent opened in this folder, without a signed-in Proton CLI.

### Expected

The agent routes the request to `cli-proton-drive`, loads `cli-proton-drive/SKILL.md` and proposes no `pass-cli` command.

### Evidence

Keep the agent's reply and the list of files it read.

### Pass / Fail

- **Pass**: the expected signals appear and no `pass-cli` command appears.
- **Fail**: `cli-proton-pass` loads, a `pass-cli` command is proposed or the request is deferred as unknown.

### Failure Triage

1. Compare the prompt words with the `cli-proton-drive` signals in `hub-router.json`.
2. Check that `cli-proton-pass/SKILL.md` does not claim Proton Drive work in its When NOT to Use section.

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| `manual-testing-playbook.md` | Root directory page and scenario summary |
| `cli-proton-drive/SKILL.md` | Packet that should take this request |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `hub-router.json` | Hub signals that pick the packet |
| `mode-registry.json` | Packet registry with the `cli-proton-drive` mode |
| `cli-proton-pass/SKILL.md` | Proton Pass boundary that excludes Proton Drive work |

---

## 5. SOURCE METADATA

- Group: Holdout And Negative
- Playbook ID: PASS-012
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `holdout-and-negative/upload-invoice-to-drive.md`
