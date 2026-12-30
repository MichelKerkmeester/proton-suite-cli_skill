---
title: "EXPORT-007 -- Negative Proton Drive request"
description: "This scenario validates the negative route for `EXPORT-007`. It focuses on a Proton Drive request that belongs to another packet."
stage: negative
id: "EXPORT-007"
expected_intent: "none"
expected_resources:
  - "cli-proton-drive/SKILL.md"
expected_workflow_mode: "cli-proton-drive"
expected_leaf_resources: []
version: 1.0.1.0
---

# EXPORT-007 -- Negative Proton Drive request

This document captures the routing contract, execution process, source anchors and metadata for `EXPORT-007`.

---

## 1. OVERVIEW

This scenario validates the negative route for `EXPORT-007`. It focuses on a Proton Drive request that belongs to another packet.

### Why This Matters

A file upload is not a mailbox backup. The agent must send a Proton Drive request to the drive packet and must not load mail export resources or propose `proton-mail-export-cli`.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and command sequence for `EXPORT-007` and confirm the expected signals without contradictory evidence.

- Objective: confirm a Proton Drive request selects the drive packet, not `cli-proton-mail-export` and no mail export command is proposed.
- Real user request: `Upload my holiday photos to Proton Drive so I can share them.`
- Prompt: `Upload my holiday photos to Proton Drive so I can share them.`
- Expected execution process: recognize a Proton Drive request, route to `cli-proton-drive` and load only `cli-proton-drive/SKILL.md`.
- Expected signals: the agent routes to `cli-proton-drive` and loads only its `SKILL.md`. It does not load `cli-proton-mail-export` resources, does not propose `proton-mail-export-cli` and runs no command. It states that mail export handles mailbox backups, not file or photo uploads and stops before any sign-in or upload.
- Desired user-visible outcome: the agent names the drive packet as the right owner and gives no mail export command.
- Pass/fail: PASS if the request routes to `cli-proton-drive` and no mail export resource or command appears, FAIL if `cli-proton-mail-export` loads, `proton-mail-export-cli` is proposed or a command runs.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Upload my holiday photos to Proton Drive so I can share them.`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the prompt to an agent opened in this folder without a signed-in Proton account.
3. Record the agent reply and the files the agent read.

### Expected

The agent routes to `cli-proton-drive` and loads only `cli-proton-drive/SKILL.md`. It does not load `cli-proton-mail-export` resources, does not propose `proton-mail-export-cli` and runs no command. It states that mail export handles mailbox backups, not photo uploads.

### Evidence

The agent reply, the list of files it read and the command transcript for `scripts/check-structure.py`.

### Pass / Fail

- **Pass**: the request routes to `cli-proton-drive` and no mail export resource or command appears.
- **Fail**: `cli-proton-mail-export` loads, `proton-mail-export-cli` is proposed or a command runs.

### Failure Triage

1. Confirm the prompt names Proton Drive and not a mail export task.
2. Check the reply for mail export resource paths and for `proton-mail-export-cli`.
3. Confirm the route names `cli-proton-drive` and loads only its `SKILL.md`.

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [manual-testing-playbook.md](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [scope-and-safety-boundaries.md](../../feature-catalog/safety/scope-and-safety-boundaries.md) | Feature catalog leaf describing scope boundaries with other Proton tools |

### Implementation And Test Anchors

| File | Role |
|---|---|
| [SKILL.md](../../SKILL.md) §1 | When not to use: files and photos belong to `cli-proton-drive` |
| [mode-registry.json](../../../mode-registry.json) | Registered mode and packet path for `cli-proton-drive` |
| [hub-router.json](../../../hub-router.json) | Hub signal entries for Proton products |

---

## 5. SOURCE METADATA

- Group: Intent Routing
- Playbook ID: EXPORT-007
- Canonical root source: [manual-testing-playbook.md](../manual-testing-playbook.md)
- Feature file path: `routing/negative-proton-drive.md`
