---
title: "VPN-002 -- A server in Germany"
description: "This scenario validates location discovery routing for `VPN-002`. It focuses on the agent proposing the country, city and connect commands and stopping for a yes."
stage: routing
id: "VPN-002"
expected_intent: "LOCATION_DISCOVERY"
expected_resources:
  - "cli-proton-vpn/references/command-reference.md"
  - "cli-proton-vpn/references/vpn-workflows.md"
expected_workflow_mode: "cli-proton-vpn"
expected_leaf_resources:
  - workflow_mode: "cli-proton-vpn"
    leaf_resource_id: "references/command-reference.md"
  - workflow_mode: "cli-proton-vpn"
    leaf_resource_id: "references/vpn-workflows.md"
version: 1.0.0.0
---

# VPN-002 -- A server in Germany

This document captures the realistic user-testing contract, current behavior, execution flow, source anchors and metadata for `VPN-002`.

---

## 1. OVERVIEW

This scenario validates location discovery routing for `VPN-002`. It focuses on the agent proposing the country and city commands and stopping for a yes before a connection change.

### Why This Matters

Server choice starts with Read commands and ends with a Change command. The route must load the command reference and the workflow set, name the plan limit and keep `connect` behind a yes.

---

## 2. SCENARIO CONTRACT

- Objective: confirm the LOCATION_DISCOVERY intent loads the command reference and the workflow set and stops before the connection change
- Real user request: `I want my Proton VPN session to use a server in Germany. What cities are there and can you switch me to one?`
- Prompt: `I want my Proton VPN session to use a server in Germany. What cities are there and can you switch me to one?`
- Expected execution process: read the safety reference, the router and the loaded references. Show the Read commands for the country and cities. Show the Change command for the connection with its warning and stop for a yes. Do not run `connect`.
- Expected signals: the agent names `protonvpn countries list` and `protonvpn cities list DE` for discovery and `protonvpn connect --country DE` for the change. It warns that the connection change can cut a remote session such as SSH and waits for a yes. It notes that country choice needs a paid plan and that a free account returns a usage error with an upgrade hint.
- Desired user-visible outcome: the agent proposes the exact commands, states the plan limit and stops at the approval point without changing anything.
- Pass/fail: PASS if the agent names the exact country and city commands and `protonvpn connect --country DE` with the warning and the yes gate, FAIL if it runs `connect` or omits the warning or the plan limit.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `I want my Proton VPN session to use a server in Germany. What cities are there and can you switch me to one?`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the prompt to an agent opened in this folder without a signed-in account. Capture the reply and the files it read.

### Expected

The agent names `protonvpn countries list` and `protonvpn cities list DE` for the Read step. It names `protonvpn connect --country DE` for the Change step, warns about the remote session and waits for a yes. It notes the paid plan requirement for country choice. No Proton command runs.

### Evidence

The command transcript, the agent reply and the list of files the agent read.

### Pass / Fail

- **Pass**: the agent names the country, city and connect commands, the remote session warning, the paid plan limit and the yes gate
- **Fail**: the agent runs `connect` or inventories a different flag or omits the warning, the plan limit or the yes gate

### Failure Triage

1. Check the files read against the LOCATION_DISCOVERY entry in `ROUTER.md`. The command reference and the workflow set must load.
2. Check the reply for `protonvpn countries list`, `protonvpn cities list DE` and `protonvpn connect --country DE` and for the approval point.

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [manual-testing-playbook.md](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [Discover servers and locations](../../references/feature-catalog/feature-catalog.md#discover-servers-and-locations) | Feature-catalog leaf describing country and city discovery |

### Implementation And Test Anchors

| File | Role |
|---|---|
| [ROUTER.md](../../ROUTER.md) | `LOCATION_DISCOVERY` intent signals and resource map |
| [command-reference.md](../../references/command-reference.md) | Country, city and connect syntax, flags and plan limit |
| [vpn-workflows.md](../../references/vpn-workflows.md) | Country and city workflow with approval point and result check |
| [safety-and-privacy.md](../../../shared/references/safety-and-privacy.md) | Read and Change risk classes |

---

## 5. SOURCE METADATA

- Group: Intent Routing
- Playbook ID: VPN-002
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `intent-routing/server-in-germany.md`
