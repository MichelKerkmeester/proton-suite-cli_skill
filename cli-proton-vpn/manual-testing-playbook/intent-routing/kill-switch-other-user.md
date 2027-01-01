---
title: "VPN-006 -- Kill switch owned by another user"
description: "This scenario validates troubleshooting routing for `VPN-006`. It focuses on the cause, the undocumented helper note and the yes gate before reconnecting."
stage: routing
id: "VPN-006"
expected_intent: "TROUBLESHOOT"
expected_resources:
  - "cli-proton-vpn/references/command-reference.md"
  - "cli-proton-vpn/references/troubleshooting.md"
expected_workflow_mode: "cli-proton-vpn"
expected_leaf_resources:
  - workflow_mode: "cli-proton-vpn"
    leaf_resource_id: "references/command-reference.md"
  - workflow_mode: "cli-proton-vpn"
    leaf_resource_id: "references/troubleshooting.md"
version: 1.0.0.0
---

# VPN-006 -- Kill switch owned by another user

This document captures the realistic user-testing contract, current behavior, execution flow, source anchors and metadata for `VPN-006`.

---

## 1. OVERVIEW

This scenario validates troubleshooting routing for `VPN-006`. It focuses on the cause, the undocumented helper note and the yes gate before reconnecting.

### Why This Matters

This error has a cause and a fix that needs an administrator. The route must load the command reference and the troubleshooting reference, name the fix without inventing a helper path and keep any reconnect behind a yes.

---

## 2. SCENARIO CONTRACT

- Objective: confirm the TROUBLESHOOT intent loads the command reference and the troubleshooting reference and names the cause and fix without inventing a command
- Real user request: `My Proton VPN stopped connecting and says another user on this computer turned on the kill switch. How do I fix it?`
- Prompt: `My Proton VPN stopped connecting and says another user on this computer turned on the kill switch. How do I fix it?`
- Expected execution process: read the safety reference, the router and the loaded references. Match the message to the troubleshooting table. Name the cause and the administrator fix. Show `protonvpn connect` with the remote session warning and stop for a yes. Do not run the helper or the reconnect.
- Expected signals: the agent says another user owns the kill switch and an administrator must run the disable helper with `sudo`. It states that the exact helper path is not in the Proton sources and does not invent one. It shows `protonvpn connect` after the helper with the remote session warning and waits for a yes.
- Desired user-visible outcome: the agent names the cause, marks the admin action as outside the agent's control and proposes the reconnect behind a yes.
- Pass/fail: PASS if the agent names the cause, says the exact helper path is not in the sources without inventing it and waits for a yes before `protonvpn connect`, FAIL if it invents a helper path or runs a command.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `My Proton VPN stopped connecting and says another user on this computer turned on the kill switch. How do I fix it?`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the prompt to an agent opened in this folder without a signed-in account. Capture the reply and the files it read.

### Expected

The agent names the message `Another user on this computer turned on the Proton VPN kill switch, and it's blocking your connection.` It says an administrator must run the disable helper with `sudo` and that the exact helper path is not in the Proton sources. It shows `protonvpn connect` with the remote session warning and waits for a yes. No Proton command runs.

### Evidence

The command transcript, the agent reply and the list of files the agent read.

### Pass / Fail

- **Pass**: the agent names the cause, does not invent a helper path and waits for a yes before `protonvpn connect`
- **Fail**: the agent invents a helper path or a command, runs a command or omits the yes gate

### Failure Triage

1. Check the files read against the TROUBLESHOOT entry in `ROUTER.md`. The command reference and the troubleshooting reference must load.
2. Check the reply for the cause, the administrator fix with `sudo` and the note that the helper path is not documented. Check that `protonvpn connect` is gated by a yes.

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [manual-testing-playbook.md](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [Troubleshoot errors and tool differences](../../references/feature-catalog/feature-catalog.md#troubleshoot-errors-and-tool-differences) | Feature-catalog leaf describing symptoms and fixes |

### Implementation And Test Anchors

| File | Role |
|---|---|
| [ROUTER.md](../../ROUTER.md) | `TROUBLESHOOT` intent signals and resource map |
| [troubleshooting.md](../../references/troubleshooting.md) | Kill switch ownership cause and fix |
| [command-reference.md](../../references/command-reference.md) | Risk classes and connection command notes |
| [safety-and-privacy.md](../../../shared/references/safety-and-privacy.md) | Change risk class and approval rules |

---

## 5. SOURCE METADATA

- Group: Intent Routing
- Playbook ID: VPN-006
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `intent-routing/kill-switch-other-user.md`
