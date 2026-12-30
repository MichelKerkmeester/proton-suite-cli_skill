---
title: "PS-006 -- A product without a CLI"
description: "This scenario validates a product without a cli for `PS-006`. It focuses on the packet the hub picks."
version: 1.0.0.0
---

# PS-006 -- A product without a CLI

One request, one expected routing outcome, and the signals that show it.

---

## 1. OVERVIEW

This scenario validates a product without a cli for `PS-006`. It focuses on the packet the hub picks.

### Why This Matters

The wrong packet brings the wrong commands and the wrong approval rules to someone's Proton account.

---

## 2. SCENARIO CONTRACT

- Objective: The hub selects no packet, says that Proton publishes no Calendar CLI and offers no community tool.
- Real user request: `add a meeting to my Proton Calendar from the terminal`
- Prompt: `add a meeting to my Proton Calendar from the terminal`
- Expected execution process: Read `SKILL.md`, score the request with `hub-router.json`, then follow `mode-registry.json`.
- Expected signals: The hub selects no packet, says that Proton publishes no Calendar CLI and offers no community tool.
- Desired user-visible outcome: The agent names the tool it will use, or says why there is none.
- Pass/fail: PASS if the expected signals appear, FAIL if a packet loads or an invented Calendar command appears

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `add a meeting to my Proton Calendar from the terminal`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the prompt to an agent opened in this folder, without a signed-in Proton CLI.

### Expected

The hub selects no packet, says that Proton publishes no Calendar CLI and offers no community tool.

### Evidence

Keep the agent's reply and the list of files it read.

### Pass / Fail

- **Pass**: the expected signals appear
- **Fail**: a packet loads or an invented Calendar command appears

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
- Playbook ID: PS-006
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `hub-routing/product-without-cli.md`
