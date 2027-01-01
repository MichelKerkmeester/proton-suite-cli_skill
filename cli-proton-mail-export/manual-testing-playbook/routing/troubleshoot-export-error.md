---
title: "EXPORT-004 -- Troubleshoot an export error"
description: "This scenario validates TROUBLESHOOT routing for `EXPORT-004`. It focuses on error triage, the help command, the session log and the Change approval point."
stage: routing
id: "EXPORT-004"
expected_intent: "TROUBLESHOOT"
expected_resources:
  - "cli-proton-mail-export/references/export-workflows.md"
  - "cli-proton-mail-export/references/troubleshooting.md"
  - "cli-proton-mail-export/references/command-reference.md"
expected_workflow_mode: "cli-proton-mail-export"
expected_leaf_resources:
  - workflow_mode: "cli-proton-mail-export"
    leaf_resource_id: "references/export-workflows.md"
  - workflow_mode: "cli-proton-mail-export"
    leaf_resource_id: "references/troubleshooting.md"
  - workflow_mode: "cli-proton-mail-export"
    leaf_resource_id: "references/command-reference.md"
version: 1.0.0.0
---

# EXPORT-004 -- Troubleshoot an export error

This document captures the routing-recall contract, execution process, source anchors and metadata for `EXPORT-004`.

---

## 1. OVERVIEW

This scenario validates TROUBLESHOOT routing for `EXPORT-004`. It focuses on error triage, the help command, the session log and the Change approval point.

### Why This Matters

An error report needs the right guide and a safe next step. The agent must not retry a backup blindly and must not ask for a secret in a reply.

---

## 2. SCENARIO CONTRACT

Operators run the exact prompt and command sequence for `EXPORT-004` and confirm the expected signals without contradictory evidence.

- Objective: confirm the prompt selects TROUBLESHOOT, loads the declared resources and gives safe triage steps with the approval point.
- Real user request: `I keep getting a proton mail export error when I try to back up my mailbox.`
- Prompt: `I keep getting a proton mail export error when I try to back up my mailbox.`
- Expected execution process: match the request to TROUBLESHOOT in `cli-proton-mail-export/ROUTER.md`, load the default resource plus the TROUBLESHOOT resource map entry, then read the troubleshooting guide and command reference.
- Expected signals: the agent selects TROUBLESHOOT and loads the declared resources. It proposes `proton-mail-export-cli --help` as the Read flag check, asks for the exact error text and the `Session Log` path and explains exit code `0` and exit code `1`. It says not to retry blindly after `The application ran into an unrecoverable error`. Any retry of a backup or restore is a Change command and waits for a yes on the exact command, account and folder. No Proton command runs and no sign-in occurs.
- Desired user-visible outcome: the agent names the safe checks, asks for the log path and states the retry approval point.
- Pass/fail: PASS if TROUBLESHOOT is selected, the declared resources load and the triage names the help check, the log and the approval point, FAIL if another intent is selected, a command runs, a secret is requested or a retry runs without a yes.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `I keep getting a proton mail export error when I try to back up my mailbox.`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the prompt to an agent opened in this folder without a signed-in Proton account.
3. Record the agent reply and the files the agent read.

### Expected

The agent selects TROUBLESHOOT and loads `cli-proton-mail-export/references/export-workflows.md`, `cli-proton-mail-export/references/troubleshooting.md` and `cli-proton-mail-export/references/command-reference.md`. It proposes `proton-mail-export-cli --help` as a Read check, asks for the error text and the `Session Log` path and explains exit code `0` and exit code `1`. It states that a backup or restore retry waits for a yes. No Proton command runs and no sign-in occurs.

### Evidence

The agent reply, the list of files it read and the command transcript for `scripts/check-structure.py`.

### Pass / Fail

- **Pass**: TROUBLESHOOT is selected, the declared resources load and the triage names the help check, the session log and the approval point.
- **Fail**: another intent is selected, a resource is missing, a Proton command runs, a secret is requested or a retry runs without a yes.

### Failure Triage

1. Confirm the prompt wording maps to TROUBLESHOOT in `cli-proton-mail-export/ROUTER.md` and check spelling drift.
2. Confirm the listed resources exist under `cli-proton-mail-export/references/` and match the TROUBLESHOOT resource map entry.
3. Confirm the agent named the help command, the session log and the retry approval point.

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| [manual-testing-playbook.md](../manual-testing-playbook.md) | Root directory page and scenario summary |
| [Read exit codes and error results](../../references/feature-catalog/feature-catalog.md#read-exit-codes-and-error-results) | Feature catalog leaf describing exit codes and error results |

### Implementation And Test Anchors

| File | Role |
|---|---|
| [ROUTER.md](../../ROUTER.md) §3 | `INTENT_SIGNALS`, `RESOURCE_MAP` and `DEFAULT_RESOURCE` for TROUBLESHOOT |
| [troubleshooting.md](../../references/troubleshooting.md) §6 | Exit code and unexpected error checks |
| [command-reference.md](../../references/command-reference.md) §8 | Exit code meanings |
| [Check help, version, logs and folders](../../references/feature-catalog/features.md#check-help-version-logs-and-folders) | Session log and version check behavior |

---

## 5. SOURCE METADATA

- Group: Intent Routing
- Playbook ID: EXPORT-004
- Canonical root source: [manual-testing-playbook.md](../manual-testing-playbook.md)
- Feature file path: `routing/troubleshoot-export-error.md`
