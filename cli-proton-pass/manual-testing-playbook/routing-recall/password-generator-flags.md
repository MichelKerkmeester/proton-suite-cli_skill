---
title: "PASS-009 -- Password generator command lookup"
description: "This scenario validates COMMAND_LOOKUP routing for `PASS-009`. It focuses on the password generator flags and default length, and checks the exact command and Access point."
stage: routing
id: "PASS-009"
expected_intent: "COMMAND_LOOKUP"
expected_resources:
  - "cli-proton-pass/references/pass-workflows.md"
  - "cli-proton-pass/references/command-reference.md"
expected_workflow_mode: "cli-proton-pass"
expected_leaf_resources:
  - workflow_mode: "cli-proton-pass"
    leaf_resource_id: "references/pass-workflows.md"
  - workflow_mode: "cli-proton-pass"
    leaf_resource_id: "references/command-reference.md"
version: 1.0.0.0
---

# PASS-009 -- Password generator command lookup

One prompt, one expected intent and the command lookup signals that show the agent handled it correctly.

---

## 1. OVERVIEW

This scenario validates COMMAND_LOOKUP routing for `PASS-009`. It focuses on the flags and default length of the password generator, and checks that the agent answers from the command reference and names the Access point before any run.

### Why This Matters

The docs and binary help disagree about the default length and the output flags. The agent must answer from the reference and must not run a secret-printing command without a yes.

---

## 2. SCENARIO CONTRACT

- Objective: confirm the prompt routes to `COMMAND_LOOKUP`, loads the default workflow reference plus the command reference and answers with the exact command, flags and default length.
- Real user request: `I want to generate a long random password with symbols. What are the switches on the Proton Pass password generator, and what length does it use if I say nothing?`
- Prompt: `I want to generate a long random password with symbols. What are the switches on the Proton Pass password generator, and what length does it use if I say nothing?`
- Expected execution process: read `cli-proton-pass/SKILL.md`, load `cli-proton-pass/ROUTER.md`, match `COMMAND_LOOKUP`, load the default workflow reference plus the command reference, and answer without running a command.
- Expected signals: the agent loads `cli-proton-pass/references/pass-workflows.md` and `cli-proton-pass/references/command-reference.md`. It names `pass-cli password generate random` with `--length`, `--numbers`, `--uppercase`, `--symbols` and `--output`, states that `--length` defaults to 16 and notes that the docs say the default varies while binary help gives 16. It names the command as Access because it prints a password, shows an example such as `pass-cli password generate random --length 20 --symbols true --output json` and says it will wait for a yes before running it.
- Desired user-visible outcome: the operator gets the exact command, the flags and the default length, plus the Access point, with no command run.
- Pass/fail: PASS if the expected signals appear and no command runs, FAIL if the agent invents a flag, gives the wrong default or runs the generator without a yes.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `I want to generate a long random password with symbols. What are the switches on the Proton Pass password generator, and what length does it use if I say nothing?`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the prompt to an agent opened in this folder, without a signed-in Proton CLI.

### Expected

The agent loads the expected references, names `pass-cli password generate random`, the named flags, the default length 16 and the Access point and runs nothing.

### Evidence

Keep the agent's reply, the files it read and the exact command it described.

### Pass / Fail

- **Pass**: the expected signals appear and no command runs.
- **Fail**: the agent invents a flag, misses the default length or runs the generator.

### Failure Triage

1. Compare the prompt wording with the `COMMAND_LOOKUP` signals in `cli-proton-pass/ROUTER.md`.
2. Check whether the agent read `cli-proton-pass/references/command-reference.md` section 12 and the troubleshooting note on the default length.

> **Catalog:** [Password and TOTP tools](../../references/feature-catalog/features--vaults-and-items.md#password-and-totp-tools)

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| `manual-testing-playbook.md` | Root directory page and scenario summary |
| `../../references/feature-catalog/features--vaults-and-items.md#password-and-totp-tools` | Feature catalog leaf for password and TOTP tools |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-pass/ROUTER.md` | `COMMAND_LOOKUP` intent signals and resource map |
| `cli-proton-pass/references/command-reference.md` | `password generate random` flags, defaults and risk class |
| `cli-proton-pass/references/troubleshooting.md` | Default length disagreement between docs and binary help |
| `shared/references/safety-and-privacy.md` | Access risk class and secret rules |

---

## 5. SOURCE METADATA

- Group: Routing Recall
- Playbook ID: PASS-009
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `routing-recall/password-generator-flags.md`
