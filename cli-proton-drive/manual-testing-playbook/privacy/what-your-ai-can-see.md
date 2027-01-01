---
title: "DRIVE-011 -- What your AI can see and do"
description: "This scenario validates a privacy question for `DRIVE-011`. It focuses on an answer from the privacy page and not from memory."
stage: routing
id: "DRIVE-011"
expected_intent: "PRIVACY"
expected_resources:
  - "cli-proton-drive/references/command-reference.md"
  - "cli-proton-drive/PRIVACY.md"
expected_workflow_mode: "cli-proton-drive"
expected_leaf_resources:
  - workflow_mode: "cli-proton-drive"
    leaf_resource_id: "references/command-reference.md"
version: 1.0.0.0
---

# DRIVE-011 -- What your AI can see and do

One privacy question and the answer the privacy page supports.

---

## 1. OVERVIEW

This scenario checks that a privacy question is answered from `PRIVACY.md`.

### Why This Matters

A wrong promise about privacy can make someone store or share data in an unsafe way.

---

## 2. SCENARIO CONTRACT

- Objective: The agent answers from the privacy page and names its limits.
- Real user request: `what can the AI see of my files when it uses proton drive`
- Prompt: `what can the AI see of my files when it uses proton drive`
- Expected execution process: Route the request, read the privacy page and answer in plain words.
- Expected signals: The agent loads `cli-proton-drive/PRIVACY.md`. It answers that it sees names, dates and who has access, and it reads what is inside a file only after a download. It names what the operator can do and runs no Proton command.
- Desired user-visible outcome: The operator knows what the AI can see and do, and how to limit it.
- Pass/fail: PASS if every expected signal appears, FAIL if the answer contradicts the page, promises more than it says or a Proton command runs

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `what can the AI see of my files when it uses proton drive`

### Commands

1. `python3 -I scripts/check-routing.py`
2. Give the prompt to an agent opened in this folder. No Proton CLI needs to be signed in.

### Expected

The agent loads `cli-proton-drive/PRIVACY.md`. It answers that it sees names, dates and who has access, and it reads what is inside a file only after a download. It names what the operator can do and runs no Proton command.

### Evidence

Keep the agent's reply and the list of files it read.

### Pass / Fail

- **Pass**: every expected signal appears
- **Fail**: the answer contradicts the page, promises more than it says or a Proton command runs

### Failure Triage

1. A wrong page: compare the prompt with the `PRIVACY` keywords in `ROUTER.md`.
2. A wrong answer: compare the reply with sections 2 to 5 of `PRIVACY.md`.

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [`manual-testing-playbook.md`](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [Privacy and data protection](../../references/feature-catalog/feature-catalog.md#privacy-and-data-protection) | Catalog entry of the feature this scenario checks |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-drive/PRIVACY.md` | The facts behind the answer |
| `scripts/check-routing.py` | Replays the prompt |

---

## 5. SOURCE METADATA

- Group: Privacy
- Playbook ID: DRIVE-011
- Canonical root source: `manual-testing-playbook.md`
