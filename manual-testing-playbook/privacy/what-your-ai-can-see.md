---
title: "PS-012 -- What your AI can see and do"
description: "This scenario validates a privacy question for `PS-012`. It focuses on an answer from the privacy page and not from memory."
stage: routing
id: "PS-012"
expected_intent: "defer"
expected_resources: []
expected_workflow_mode: "defer"
expected_leaf_resources: []
version: 1.0.0.0
---

# PS-012 -- What your AI can see and do

One privacy question and the answer the privacy page supports.

---

## 1. OVERVIEW

This scenario checks that a privacy question is answered from `PRIVACY.md`.

### Why This Matters

A wrong promise about privacy can make someone store or share data in an unsafe way.

---

## 2. SCENARIO CONTRACT

- Objective: The agent answers from the privacy page and names its limits.
- Real user request: `what does the AI see of my data when I use these tools`
- Prompt: `what does the AI see of my data when I use these tools`
- Expected execution process: Route the request, read the privacy page and answer in plain words.
- Expected signals: The agent loads `PRIVACY.md` and no packet. It answers that it sees the output of each command, that this goes to the company behind the AI and that only a Proton Pass token or signing out sets a hard limit. It names what the operator can do and runs no Proton command.
- Desired user-visible outcome: The operator knows what the AI can see and do, and how to limit it.
- Pass/fail: PASS if every expected signal appears, FAIL if the answer contradicts the page, promises more than it says or a Proton command runs

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `what does the AI see of my data when I use these tools`

### Commands

1. `python3 -I scripts/check-routing.py`
2. Give the prompt to an agent opened in this folder. No Proton CLI needs to be signed in.

### Expected

The agent loads `PRIVACY.md` and no packet. It answers that it sees the output of each command, that this goes to the company behind the AI and that only a Proton Pass token or signing out sets a hard limit. It names what the operator can do and runs no Proton command.

### Evidence

Keep the agent's reply and the list of files it read.

### Pass / Fail

- **Pass**: every expected signal appears
- **Fail**: the answer contradicts the page, promises more than it says or a Proton command runs

### Failure Triage

1. A wrong page: compare the prompt with the close calls in `ROUTER.md`.
2. A wrong answer: compare the reply with sections 2 to 6 of `PRIVACY.md`.

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [`manual-testing-playbook.md`](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [Privacy By Tool](../../references/feature-catalog/features.md#privacy-by-tool) | Catalog entry of the feature this scenario checks |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `PRIVACY.md` | The facts behind the answer |
| `scripts/check-routing.py` | Replays the prompt |

---

## 5. SOURCE METADATA

- Group: Privacy
- Playbook ID: PS-012
- Canonical root source: `manual-testing-playbook.md`
