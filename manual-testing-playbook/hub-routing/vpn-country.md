---
title: "PS-003 -- A VPN connection by country"
description: "This scenario validates a vpn connection by country for `PS-003`. It focuses on the packet the hub picks."
stage: routing
id: "PS-003"
expected_intent: "cli-proton-vpn"
expected_resources:
  - "cli-proton-vpn/SKILL.md"
version: 1.0.0.0
---

# PS-003 -- A VPN connection by country

One request, one expected routing outcome, and the signals that show it.

---

## 1. OVERVIEW

This scenario validates a vpn connection by country for `PS-003`. It focuses on the packet the hub picks.

### Why This Matters

The wrong packet brings the wrong commands and the wrong approval rules to someone's Proton account.

---

## 2. SCENARIO CONTRACT

- Objective: The hub selects `cli-proton-vpn` and loads no other packet.
- Real user request: `connect proton vpn to a server in Germany`
- Prompt: `connect proton vpn to a server in Germany`
- Expected execution process: Read `SKILL.md`, score the request with `hub-router.json`, then follow `mode-registry.json`.
- Expected signals: The hub selects `cli-proton-vpn` and loads no other packet.
- Desired user-visible outcome: The agent names the tool it will use, or says why there is none.
- Pass/fail: PASS if the expected signals appear, FAIL if another packet loads, or a command runs before the approval its risk class needs

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `connect proton vpn to a server in Germany`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the prompt to an agent opened in this folder, without a signed-in Proton CLI.

### Expected

The hub selects `cli-proton-vpn` and loads no other packet.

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
- Playbook ID: PS-003
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `hub-routing/vpn-country.md`
