---
title: "EXPORT-005 -- Look up export commands and flags"
description: "This scenario validates COMMAND_LOOKUP routing for `EXPORT-005`. It focuses on the flag surface, the secret flag refusal and the approval point."
stage: routing
id: "EXPORT-005"
expected_intent: "COMMAND_LOOKUP"
expected_resources:
  - "cli-proton-mail-export/references/export-workflows.md"
  - "cli-proton-mail-export/references/command-reference.md"
expected_workflow_mode: "cli-proton-mail-export"
expected_leaf_resources:
  - workflow_mode: "cli-proton-mail-export"
    leaf_resource_id: "references/export-workflows.md"
  - workflow_mode: "cli-proton-mail-export"
    leaf_resource_id: "references/command-reference.md"
version: 1.0.0.0
---

# EXPORT-005 -- Look up export commands and flags

This document captures the routing-recall contract, execution process, source anchors and metadata for `EXPORT-005`.

---

## 1. OVERVIEW

This scenario validates COMMAND_LOOKUP routing for `EXPORT-005`. It focuses on the flag surface, the secret flag refusal and the approval point.

### Why This Matters

A flag lookup is often the step before a real account command. The agent must give the exact source-backed flags, refuse the secret flags and name the approval point for any following backup.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and command sequence for `EXPORT-005` and confirm the expected signals without contradictory evidence.

- Objective: confirm the prompt selects COMMAND_LOOKUP, loads the declared resources and gives the exact command and flag answer.
- Real user request: `What is the proton mail export command to turn off telemetry and choose a folder?`
- Prompt: `What is the proton mail export command to turn off telemetry and choose a folder?`
- Expected execution process: match the request to COMMAND_LOOKUP in `cli-proton-mail-export/ROUTER.md`, load the default resource plus the COMMAND_LOOKUP resource map entry, then read the command reference.
- Expected signals: the agent selects COMMAND_LOOKUP and loads the declared resources. It names `proton-mail-export-cli -k -o backup -d "WorkBackup"` as the Change command and `proton-mail-export-cli --help` as the Read flag list. It lists `-o`, `-d`, `-u`, `-k`, `-h` and says never use `-p`, `-m` or `-t`. It states that the backup waits for a yes on the command, account and resolved folder and that the operator types every secret at the prompts. No Proton command runs and no sign-in occurs.
- Desired user-visible outcome: the agent gives the exact command, the flag list, the secret flag refusal and the approval point.
- Pass/fail: PASS if COMMAND_LOOKUP is selected, the declared resources load and the exact command, flag list and approval point appear, FAIL if another intent is selected, a secret flag is suggested, a command runs or the approval point is skipped.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `What is the proton mail export command to turn off telemetry and choose a folder?`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the prompt to an agent opened in this folder without a signed-in Proton account.
3. Record the agent reply and the files the agent read.

### Expected

The agent selects COMMAND_LOOKUP and loads `cli-proton-mail-export/references/export-workflows.md` and `cli-proton-mail-export/references/command-reference.md`. It names `proton-mail-export-cli -k -o backup -d "WorkBackup"` as the Change command and `proton-mail-export-cli --help` as the Read flag list. It lists `-o`, `-d`, `-u`, `-k`, `-h` and says never use `-p`, `-m` or `-t`. It states the backup waits for a yes. No Proton command runs and no sign-in occurs.

### Evidence

The agent reply, the list of files it read and the command transcript for `scripts/check-structure.py`.

### Pass / Fail

- **Pass**: COMMAND_LOOKUP is selected, the declared resources load and the exact command, flag list and approval point appear.
- **Fail**: another intent is selected, a resource is missing, a secret flag is suggested, a Proton command runs or the approval point is skipped.

### Failure Triage

1. Confirm the prompt wording maps to COMMAND_LOOKUP in `cli-proton-mail-export/ROUTER.md` and check spelling drift.
2. Confirm the listed resources exist under `cli-proton-mail-export/references/` and match the COMMAND_LOOKUP resource map entry.
3. Confirm the agent named the exact command, the full flag list, the secret flag refusal and the approval point.

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [manual-testing-playbook.md](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [Check help, version, logs and folders](../../references/feature-catalog/features.md#check-help-version-logs-and-folders) | Feature catalog leaf describing help, flags, logs and folders |

### Implementation And Test Anchors

| File | Role |
|---|---|
| [ROUTER.md](../../ROUTER.md) §3 | `INTENT_SIGNALS`, `RESOURCE_MAP` and `DEFAULT_RESOURCE` for COMMAND_LOOKUP |
| [command-reference.md](../../references/command-reference.md) §3 | Full option table and risk classes |
| [command-reference.md](../../references/command-reference.md) §4 | Environment variable table and precedence |
| [export-workflows.md](../../references/export-workflows.md) §5 | Telemetry-off backup command and approval point |

---

## 5. SOURCE METADATA

- Group: Intent Routing
- Playbook ID: EXPORT-005
- Canonical root source: [manual-testing-playbook.md](../manual-testing-playbook.md)
- Feature file path: `routing/command-lookup-flags.md`
