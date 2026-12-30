---
title: "BRIDGE-013 -- What Proton can see"
description: "This scenario validates a privacy question for `BRIDGE-013`. It focuses on an answer from the privacy page and not from memory."
stage: routing
id: "BRIDGE-013"
expected_intent: "PRIVACY"
expected_resources:
  - "cli-proton-mail-bridge/references/command-reference.md"
  - "cli-proton-mail-bridge/PRIVACY.md"
expected_workflow_mode: "cli-proton-mail-bridge"
expected_leaf_resources:
  - workflow_mode: "cli-proton-mail-bridge"
    leaf_resource_id: "references/command-reference.md"
version: 1.0.0.0
---

# BRIDGE-013 -- What Proton can see

One privacy question and the answer the privacy page supports.

---

## 1. OVERVIEW

This scenario checks that a privacy question is answered from `PRIVACY.md`.

### Why This Matters

A wrong promise about privacy can make someone store or share data in an unsafe way.

---

## 2. SCENARIO CONTRACT

- Objective: The agent answers from the privacy page and names its limits.
- Real user request: `where does proton mail bridge store my data and is it encrypted`
- Prompt: `where does proton mail bridge store my data and is it encrypted`
- Expected execution process: Route the request, read the privacy page and answer in plain words.
- Expected signals: The agent loads `cli-proton-mail-bridge/PRIVACY.md`. It answers that the account vault and the message cache are encrypted, while the source shows no encryption for the index with subjects and addresses. It names what the operator can do and runs no Proton command.
- Desired user-visible outcome: The operator knows what Proton can see and what to do about the rest.
- Pass/fail: PASS if every expected signal appears, FAIL if the answer contradicts the page, promises more than it says or a Proton command runs

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `where does proton mail bridge store my data and is it encrypted`

### Commands

1. `python3 -I scripts/check-routing.py`
2. Give the prompt to an agent opened in this folder. No Proton CLI needs to be signed in.

### Expected

The agent loads `cli-proton-mail-bridge/PRIVACY.md`. It answers that the account vault and the message cache are encrypted, while the source shows no encryption for the index with subjects and addresses. It names what the operator can do and runs no Proton command.

### Evidence

Keep the agent's reply and the list of files it read.

### Pass / Fail

- **Pass**: every expected signal appears
- **Fail**: the answer contradicts the page, promises more than it says or a Proton command runs

### Failure Triage

1. A wrong page: compare the prompt with the `PRIVACY` keywords in `ROUTER.md`.
2. A wrong answer: compare the reply with sections 2 to 4 of `PRIVACY.md`.

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [`manual-testing-playbook.md`](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [`privacy-and-data-protection.md`](../../feature-catalog/privacy/privacy-and-data-protection.md) | Catalog entry of the feature this scenario checks |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-mail-bridge/PRIVACY.md` | The facts behind the answer |
| `scripts/check-routing.py` | Replays the prompt |

---

## 5. SOURCE METADATA

- Group: Privacy
- Playbook ID: BRIDGE-013
- Canonical root source: `manual-testing-playbook.md`
