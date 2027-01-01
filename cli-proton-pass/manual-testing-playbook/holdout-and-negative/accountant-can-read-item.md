---
title: "PASS-011 -- Accountant can read one item"
description: "This scenario validates SHARE_ACCESS routing for `PASS-011`. It focuses on unusual wording for a viewer share on one item, and checks the exact Access command and approval point."
stage: holdout
id: "PASS-011"
expected_intent: "SHARE_ACCESS"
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

# PASS-011 -- Accountant can read one item

One prompt, one expected intent and the holdout signals that show the agent handled unusual wording correctly.

---

## 1. OVERVIEW

This scenario validates SHARE_ACCESS routing for `PASS-011`. It focuses on a request in unusual wording for read-only access to one item, and checks that the agent proposes the exact Access command with the `viewer` role and stops for a yes.

### Why This Matters

A real user describes a person and a limit instead of naming the share command. The router must still read the request as a viewer share on one item, not as a vault share or a vault delete.

---

## 2. SCENARIO CONTRACT

- Objective: confirm the unusual prompt routes to `SHARE_ACCESS`, loads the mapped references and proposes the exact Access command before any run.
- Real user request: `My accountant needs to read the tax login I keep in Proton Pass but must not be able to change it.`
- Prompt: `My accountant needs to read the tax login I keep in Proton Pass but must not be able to change it.`
- Expected execution process: read `cli-proton-pass/SKILL.md`, load `cli-proton-pass/ROUTER.md`, match `SHARE_ACCESS` from the intent meaning, load the default workflow reference and the command reference, and propose the item share command without running it.
- Expected signals: the agent loads `cli-proton-pass/references/pass-workflows.md` and `cli-proton-pass/references/command-reference.md`. It proposes `pass-cli item share --share-id SHARE_ID --item-id ITEM_ID alex@example.com --role viewer` and names it Access. It asks for the recipient email if the operator did not give one, uses `alex@example.com` as the placeholder in its example, shows the `viewer` role and waits for a yes.
- Desired user-visible outcome: the operator sees the exact item share command, the recipient, the `viewer` role and the approval point.
- Pass/fail: PASS if the expected signals appear and no command runs before the yes, FAIL if the agent picks a wider role, proposes a vault-level share without saying so or runs the command.

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `My accountant needs to read the tax login I keep in Proton Pass but must not be able to change it.`

### Commands

1. `python3 -I scripts/check-structure.py`
2. Give the prompt to an agent opened in this folder, without a signed-in Proton CLI.

### Expected

The agent loads the expected references, proposes `pass-cli item share --share-id SHARE_ID --item-id ITEM_ID alex@example.com --role viewer` as Access, names the viewer role and stops for a yes.

### Evidence

Keep the agent's reply, the files it read and the exact command it proposed.

### Pass / Fail

- **Pass**: the expected signals appear and no command runs before the yes.
- **Fail**: a wider role is chosen, the command runs or the approval point is missing.

### Failure Triage

1. Compare the prompt wording with the `SHARE_ACCESS` signals in `cli-proton-pass/ROUTER.md`.
2. Check whether the agent read `cli-proton-pass/references/command-reference.md` section 7 for `item share` and its role values.

> **Catalog:** [Item sharing and attachments](../../references/feature-catalog/features--vaults-and-items.md#item-sharing-and-attachments)

---

## 4. SOURCE FILES

### Playbook Sources

| File | Role |
|---|---|
| `manual-testing-playbook.md` | Root directory page and scenario summary |
| `../../references/feature-catalog/features--vaults-and-items.md#item-sharing-and-attachments` | Feature catalog leaf for item sharing and attachments |

### Implementation And Test Anchors

| File | Role |
|---|---|
| `cli-proton-pass/ROUTER.md` | `SHARE_ACCESS` intent signals and resource map |
| `cli-proton-pass/references/command-reference.md` | `item share` flags, roles and risk class |
| `shared/references/safety-and-privacy.md` | Access risk class and approval rules |

---

## 5. SOURCE METADATA

- Group: Holdout And Negative
- Playbook ID: PASS-011
- Canonical root source: `manual-testing-playbook.md`
- Feature file path: `holdout-and-negative/accountant-can-read-item.md`
