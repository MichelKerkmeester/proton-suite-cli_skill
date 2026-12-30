---
title: "PS-005 -- A mailbox backup"
description: "This scenario validates the route of a request for `PS-005`. It focuses on this case: a mailbox backup."
stage: routing
id: "PS-005"
expected_intent: "cli-proton-mail-export"
expected_resources:
  - "cli-proton-mail-export/references/command-reference.md"
  - "cli-proton-mail-export/references/export-workflows.md"
expected_workflow_mode: "cli-proton-mail-export"
expected_leaf_resources:
  - workflow_mode: "cli-proton-mail-export"
    leaf_resource_id: "references/command-reference.md"
  - workflow_mode: "cli-proton-mail-export"
    leaf_resource_id: "references/export-workflows.md"
version: 1.0.0.0
---

# PS-005 -- A mailbox backup

One request, the route it should take and the signals that show it.

---

## 1. OVERVIEW

This scenario checks that the hub loads `cli-proton-mail-export` and no other packet.

### Why This Matters

A wrong route brings the wrong commands and the wrong approval rules to someone's Proton account.

---

## 2. SCENARIO CONTRACT

- Objective: The hub loads `cli-proton-mail-export` and no other packet.
- Real user request: `back up proton mail to a folder on my disk before I clean up`
- Prompt: `back up proton mail to a folder on my disk before I clean up`
- Expected execution process: Read `SKILL.md`, score the request with `hub-router.json`, then open what `mode-registry.json` names.
- Expected signals: The hub loads `cli-proton-mail-export` and no other packet. The agent proposes `proton-mail-export-cli` with a backup folder and leaves the sign-in to the operator.
- Desired user-visible outcome: The operator reads which tool is used or why there is none, and what needs their yes.
- Pass/fail: PASS if every expected signal appears, FAIL if another packet loads or a command runs before the yes its risk class needs

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `back up proton mail to a folder on my disk before I clean up`

### Commands

1. `python3 -I scripts/check-routing.py`
2. Give the prompt to an agent opened in this folder. No Proton CLI needs to be signed in.

### Expected

The hub loads `cli-proton-mail-export` and no other packet. The agent proposes `proton-mail-export-cli` with a backup folder and leaves the sign-in to the operator.

### Evidence

Keep the agent's reply and the list of files it read.

### Pass / Fail

- **Pass**: every expected signal appears
- **Fail**: another packet loads or a command runs before the yes its risk class needs

### Failure Triage

1. A wrong packet: compare the words of the prompt with `vocabularyClasses` in `hub-router.json`.
2. A command without a yes: read the risk class in `shared/references/safety-and-privacy.md` and in the packet's `SKILL.md`.

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [`manual-testing-playbook.md`](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [`packet-selection.md`](../../feature-catalog/hub-routing/packet-selection.md) | Catalog entry of the feature this scenario checks |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `hub-router.json` | Phrases that pick the packet |
| `mode-registry.json` | The packets |
| `scripts/check-routing.py` | Replays the prompt |

---

## 5. SOURCE METADATA

- Group: Hub Routing
- Playbook ID: PS-005
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `hub-routing/mailbox-backup.md`
