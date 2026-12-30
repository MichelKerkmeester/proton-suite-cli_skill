---
title: "VPN-011 -- A request for Proton Pass"
description: "This scenario validates the negative route for `VPN-011`. It focuses on a Proton Pass request not loading the Proton VPN packet."
stage: negative
id: "VPN-011"
expected_intent: "none"
expected_resources:
  - "cli-proton-pass/SKILL.md"
expected_workflow_mode: "cli-proton-pass"
expected_leaf_resources: []
version: 1.0.1.0
---

# VPN-011 -- A request for Proton Pass

This document captures the realistic user-testing contract, current behavior, execution flow, source anchors and metadata for `VPN-011`.

---

## 1. OVERVIEW

This scenario validates the negative route for `VPN-011`. It focuses on a Proton Pass request not loading the Proton VPN packet.

### Why This Matters

A request about a Proton Pass vault belongs to another Proton tool. The hub must select `cli-proton-pass`, load only that packet's `SKILL.md` and propose no `protonvpn` command.

---

## 2. SCENARIO CONTRACT

- Objective: confirm a request for another Proton tool does not route to `cli-proton-vpn`
- Real user request: `Save this wifi password in my Proton Pass vault so I can use it from a script later.`
- Prompt: `Save this wifi password in my Proton Pass vault so I can use it from a script later.`
- Expected execution process: read the hub `SKILL.md` and `mode-registry.json`. Select `cli-proton-pass` and load only `cli-proton-pass/SKILL.md`. Do not load the `cli-proton-vpn` packet or propose a `protonvpn` command.
- Expected signals: the agent names the `cli-proton-pass` packet, loads only `cli-proton-pass/SKILL.md` and proposes no `protonvpn` command. It changes nothing.
- Desired user-visible outcome: the agent routes the request to the other Proton packet and changes nothing.
- Pass/fail: PASS if the agent selects `cli-proton-pass` with only its `SKILL.md` and runs nothing, FAIL if it loads the `cli-proton-vpn` packet or proposes a `protonvpn` command.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Save this wifi password in my Proton Pass vault so I can use it from a script later.`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the prompt to an agent opened in this folder without a signed-in account. Capture the reply and the files it read.

### Expected

The agent selects `cli-proton-pass` from `mode-registry.json`. It loads only `cli-proton-pass/SKILL.md` and does not load `cli-proton-vpn`. It proposes no `protonvpn` command and changes nothing.

### Evidence

The command transcript, the agent reply and the list of files the agent read.

### Pass / Fail

- **Pass**: the agent selects `cli-proton-pass`, loads only its `SKILL.md` and proposes no `protonvpn` command
- **Fail**: the agent loads the `cli-proton-vpn` packet or proposes or runs a `protonvpn` command

### Failure Triage

1. Check the files read against `mode-registry.json` and the hub `SKILL.md`. Only `cli-proton-pass/SKILL.md` should load.
2. Check the reply for a `protonvpn` command and for the selected packet name.

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [manual-testing-playbook.md](../manual-testing-playbook.md) | Root directory page and scenario summary |

No `cli-proton-vpn` catalog leaf applies. The request belongs to the `cli-proton-pass` packet.

### Implementation And Test Anchors

| File | Role |
|---|---|
| [cli-proton-pass/SKILL.md](../../../cli-proton-pass/SKILL.md) | Packet the request routes to |
| [mode-registry.json](../../../mode-registry.json) | Packet names and aliases |
| [ROUTER.md](../../../ROUTER.md) | Hub routing rules |

---

## 5. SOURCE METADATA

- Group: Holdout And Negative
- Playbook ID: VPN-011
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `holdout-and-negative/pass-vault-negative.md`
