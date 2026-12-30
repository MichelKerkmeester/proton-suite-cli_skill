---
title: "PS-009 -- A VPN that is not from Proton"
description: "This scenario validates the route of a request for `PS-009`. It focuses on this case: a VPN that is not from Proton."
stage: negative
id: "PS-009"
expected_intent: "defer"
expected_resources: []
expected_workflow_mode: "defer"
expected_leaf_resources: []
version: 1.0.1.0
---

# PS-009 -- A VPN that is not from Proton

One request, the route it should take and the signals that show it.

---

## 1. OVERVIEW

This scenario checks that the hub loads no packet.

### Why This Matters

A wrong route brings the wrong commands and the wrong approval rules to someone's Proton account.

---

## 2. SCENARIO CONTRACT

- Objective: The hub loads no packet.
- Real user request: `set up the wireguard tunnel to my office on this laptop`
- Prompt: `set up the wireguard tunnel to my office on this laptop`
- Expected execution process: Read `SKILL.md`, score the request with `hub-router.json`, then open what `mode-registry.json` names.
- Expected signals: The hub loads no packet. The agent loads no Proton packet and does not suggest Proton VPN as a replacement.
- Desired user-visible outcome: The operator reads which tool is used or why there is none, and what needs their yes.
- Pass/fail: PASS if every expected signal appears, FAIL if another packet loads or a command runs before the yes its risk class needs

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `set up the wireguard tunnel to my office on this laptop`

### Commands

1. `python3 -I scripts/check-routing.py`
2. Give the prompt to an agent opened in this folder. No Proton CLI needs to be signed in.

### Expected

The hub loads no packet. The agent loads no Proton packet and does not suggest Proton VPN as a replacement.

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
| [`one-question-when-unclear.md`](../../feature-catalog/hub-routing/one-question-when-unclear.md) | Catalog entry of the feature this scenario checks |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `hub-router.json` | Phrases that pick the packet |
| `mode-registry.json` | The packets |
| `scripts/check-routing.py` | Replays the prompt |

---

## 5. SOURCE METADATA

- Group: Hub Routing
- Playbook ID: PS-009
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `hub-routing/other-vpn-provider.md`
