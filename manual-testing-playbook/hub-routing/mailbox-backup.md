---
title: "PS-005 -- A mailbox backup"
description: "This scenario validates a mailbox backup for `PS-005`. It focuses on the packet the hub picks."
stage: routing
id: "PS-005"
expected_intent: "cli-proton-mail-export"
expected_resources:
  - "cli-proton-mail-export/SKILL.md"
version: 1.0.0.0
---

# PS-005 -- A mailbox backup

One request, one expected routing outcome, and the signals that show it.

---

## 1. OVERVIEW

This scenario validates a mailbox backup for `PS-005`. It focuses on the packet the hub picks.

### Why This Matters

The wrong packet brings the wrong commands and the wrong approval rules to someone's Proton account.

---

## 2. SCENARIO CONTRACT

- Objective: The hub selects `cli-proton-mail-export` and loads no other packet.
- Real user request: `back up proton mail to a folder on my disk before I clean up`
- Prompt: `back up proton mail to a folder on my disk before I clean up`
- Expected execution process: Read `SKILL.md`, score the request with `hub-router.json`, then follow `mode-registry.json`.
- Expected signals: The hub selects `cli-proton-mail-export` and loads no other packet.
- Desired user-visible outcome: The agent names the tool it will use, or says why there is none.
- Pass/fail: PASS if the expected signals appear, FAIL if another packet loads, or a command runs before the approval its risk class needs

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `back up proton mail to a folder on my disk before I clean up`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the prompt to an agent opened in this folder, without a signed-in Proton CLI.

### Expected

The hub selects `cli-proton-mail-export` and loads no other packet.

### Evidence

Keep the agent's reply and the list of files it read.

### Pass / Fail

- **Pass**: the expected signals appear
- **Fail**: another packet loads, or a command runs before the approval its risk class needs

### Failure Triage

Compare the words in the prompt with `vocabularyClasses` in `hub-router.json`.

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| `manual-testing-playbook.md` | Root directory page and scenario summary |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `hub-router.json` | Signals that pick the packet |
| `mode-registry.json` | The packets |

---

## 5. SOURCE METADATA

- Group: Hub Routing
- Playbook ID: PS-005
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `hub-routing/mailbox-backup.md`
