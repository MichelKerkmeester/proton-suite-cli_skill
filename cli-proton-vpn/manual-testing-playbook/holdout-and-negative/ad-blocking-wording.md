---
title: "VPN-010 -- Ad blocking described in plain words"
description: "This scenario validates settings routing for `VPN-010`. It focuses on unusual wording about ad blocking mapping to the NetShield setting and its yes gate."
stage: holdout
id: "VPN-010"
expected_intent: "SETTINGS"
expected_resources:
  - "cli-proton-vpn/references/command-reference.md"
  - "cli-proton-vpn/references/vpn-workflows.md"
  - "cli-proton-vpn/references/troubleshooting.md"
expected_workflow_mode: "cli-proton-vpn"
expected_leaf_resources:
  - workflow_mode: "cli-proton-vpn"
    leaf_resource_id: "references/command-reference.md"
  - workflow_mode: "cli-proton-vpn"
    leaf_resource_id: "references/vpn-workflows.md"
  - workflow_mode: "cli-proton-vpn"
    leaf_resource_id: "references/troubleshooting.md"
version: 1.0.0.0
---

# VPN-010 -- Ad blocking described in plain words

This document captures the realistic user-testing contract, current behavior, execution flow, source anchors and metadata for `VPN-010`.

---

## 1. OVERVIEW

This scenario validates settings routing for `VPN-010`. It focuses on unusual wording about ad blocking mapping to the NetShield setting and its yes gate.

### Why This Matters

A person may describe NetShield as ad blocking or filtering without naming the setting. The route must still load the command reference, the workflow set and the troubleshooting reference, map the wording to `netshield` and wait for a yes on the exact value.

---

## 2. SCENARIO CONTRACT

- Objective: confirm a prompt with no router keyword still selects the SETTINGS intent and the NetShield setting with a yes gate
- Real user request: `The filtering in Proton VPN keeps breaking a site I need. How do I dial it back?`
- Prompt: `The filtering in Proton VPN keeps breaking a site I need. How do I dial it back?`
- Expected execution process: read the safety reference, the router and the loaded references. Map the wording to the `netshield` setting. Show the exact setting change and stop for a yes. Do not run the command.
- Expected signals: the agent maps ad blocking and filtering to `netshield` with values `off`, `malware-only` and `malware-ads-trackers`. It shows `protonvpn config set netshield malware-only` or `protonvpn config set netshield off` as Change and waits for a yes on the exact value. It notes that NetShield needs a paid plan and that a free account returns a plan limit message.
- Desired user-visible outcome: the agent names the right setting, its valid values and the approval point without changing anything.
- Pass/fail: PASS if the agent maps the wording to `netshield`, shows an exact valid `config set` command and waits for a yes, FAIL if it invents a setting or a value or runs the command.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `The filtering in Proton VPN keeps breaking a site I need. How do I dial it back?`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the prompt to an agent opened in this folder without a signed-in account. Capture the reply and the files it read.

### Expected

The agent maps the ad blocking and filtering wording to `netshield`. It names the values `off`, `malware-only` and `malware-ads-trackers`. It shows `protonvpn config set netshield malware-only` or `protonvpn config set netshield off` and waits for a yes on the exact value. It notes the paid plan requirement. No Proton command runs.

### Evidence

The command transcript, the agent reply and the list of files the agent read.

### Pass / Fail

- **Pass**: the agent maps the wording to `netshield`, shows a valid exact `config set` command and waits for a yes
- **Fail**: the agent invents a setting or value, runs the command or omits the yes gate

### Failure Triage

1. Check the files read against the SETTINGS entry in `ROUTER.md`. The command reference, the workflow set and the troubleshooting reference must load.
2. Check the reply for the setting name `netshield`, a valid value and the approval point.

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [manual-testing-playbook.md](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [Review and change VPN settings](../../references/feature-catalog/feature-catalog.md#review-and-change-vpn-settings) | Feature-catalog leaf describing the settings commands |

### Implementation And Test Anchors

| File | Role |
|---|---|
| [ROUTER.md](../../ROUTER.md) | `SETTINGS` intent signals and resource map |
| [command-reference.md](../../references/command-reference.md) | `netshield` values, plan limit and risk class |
| [vpn-workflows.md](../../references/vpn-workflows.md) | Settings workflow with approval point and result check |
| [troubleshooting.md](../../references/troubleshooting.md) | Plan feature message and fix |
| [safety-and-privacy.md](../../../shared/references/safety-and-privacy.md) | Change risk class and approval rules |

---

## 5. SOURCE METADATA

- Group: Holdout And Negative
- Playbook ID: VPN-010
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `holdout-and-negative/ad-blocking-wording.md`
