---
name: cli-proton-drive
description: "Operates the Proton Drive CLI: files, folders, sharing, photos, albums and takeout with exact flags and risk classes."
allowed-tools: [Read, Write, Edit, Bash, Grep, Glob]
version: 1.0.0.0
---

<!-- Keywords: proton drive, proton-drive, proton drive cli, upload to proton drive, download from proton drive, proton drive share link, proton drive takeout, proton photos -->

# Proton Drive CLI

Runs the official `proton-drive` binary for Drive, Photos and takeout work, with every command tied to its risk class.

---

## 1. WHEN TO USE

### Activation Triggers

Use when:
- the request names Proton Drive, `proton-drive` or Proton Photos
- the operator wants to list, inspect, upload, download, create, rename, copy, move, trash, restore or delete Drive items
- the operator wants to share a Drive item, invite people, manage invitations or manage a public link
- the operator wants to work with the photo timeline or albums
- the operator wants an offline account takeout with a manifest

Keyword triggers: proton drive, proton-drive, proton drive cli, upload to proton drive, download from proton drive, proton drive share link, proton drive takeout, proton photos

### When NOT to Use

- Proton Pass, VPN, Mail Bridge or Mail Export. Route those through the suite hub.
- Editing Proton Docs or Sheets. This CLI skips them on download and does not support them in takeout.
- Community tools that sign in to Proton with an account password. This packet covers only the tool Proton publishes.
- Work in a Drive app or on the website that the CLI cannot do.

---

## 2. SMART ROUTING

Read [`ROUTER.md`](./ROUTER.md) before any other page of this packet. It maps the request to one intent and names the pages of that intent.

- One intent loads its own pages only. Two intents that fit equally well load both.
- When no keyword fits, choose the row in the router table that fits by meaning.
- When no row fits either, ask the questions of its fallback checklist instead of guessing.

---

## 3. HOW IT WORKS

1. Read [`safety-and-privacy.md`](../shared/references/safety-and-privacy.md). Its risk classes and secret rules apply to every step below.
2. Check the binary with `proton-drive version` or `bash shared/scripts/doctor.sh`. Both are Read commands. Do not sign in to check the version.
3. If no valid session exists, the operator runs `proton-drive auth login`. It opens a browser. Never ask for or type a password, 2FA code or recovery phrase. Sign-in details are in [`references/install-and-auth.md`](./references/install-and-auth.md).
4. Read [`ROUTER.md`](./ROUTER.md), then only the reference it selects. Confirm the command and flags on the installed build with `proton-drive <group> <command> --help` when the version differs.
5. Run Read commands when the request asks for them. For Change, Destroy and Access commands, show the exact command and target and wait for a yes. For a loop over many targets, show the whole list first.
6. Check the real result: exit code, `--json` output, the target path or the takeout manifest. Report what the tool returned without secret values.

Risk class per command group follows [`safety-and-privacy.md`](../shared/references/safety-and-privacy.md):

| Command group | Risk class | Local note |
|---|---|---|
| `auth login` | Access | Operator signs in, session is stored locally |
| `auth logout` | Change | Clears local credentials and caches |
| `filesystem list`, `filesystem info`, `filesystem size`, `sharing status`, `invitation list`, `album list`, `album photos`, `photo timeline`, `help`, `version` | Read | No account change |
| `filesystem create-folder`, `upload`, `download`, `rename`, `copy`, `move`, `trash`, `restore`, `sharing leave`, `invitation reject`, `album create`, `album update`, `album add-photo`, `album remove-photo`, `photo upload`, `photo download`, `takeout run` | Change | Writes remote or local data |
| `filesystem delete`, `filesystem empty-trash`, `album delete` | Destroy | Permanent or unconfirmed loss |
| `sharing invite`, `sharing remove`, `sharing set-url`, `sharing remove-url`, `invitation accept` | Access | Changes who has access |

Always set conflict strategies in scripts because the tool prompts without them. On `filesystem upload`, `-f replace` and `-d replace` trash the remote item and upload the local copy. On `filesystem download` and `photo download`, the `remove` strategy deletes the local file or folder and downloads the remote copy. `filesystem delete` takes trashed items only. `filesystem empty-trash` is permanent, empties `/trash` only, does not affect `/photos-trash` and is asynchronous. `sharing set-url` gives anyone with the link access, limited only by the chosen role and optional expiration.

---

## 4. RULES

### ✅ ALWAYS

- Apply [`safety-and-privacy.md`](../shared/references/safety-and-privacy.md) before the first command.
- Set `-f` and `-d` on scripted `filesystem upload` and `filesystem download`. Set `-c` on scripted `photo upload` and `photo download`.
- Confirm a delete target is already in trash before `filesystem delete`.
- Tell the operator what is lost before a Destroy command and who gets access before an Access command.
- Verify success from the tool output, exit code or manifest.

### ❌ NEVER

- Never ask for, type, print or store an account password, 2FA code, recovery phrase or session value.
- Never pass `sharing set-url --password` on a scripted command line because shell history and the process list keep it.
- Never treat `filesystem delete` as a way to remove an active item. Trash it first.
- Never assume `filesystem empty-trash` clears `/photos-trash`.
- Never write real addresses, node names, share IDs or link URLs into a tracked file.
- Never claim an upload, download or takeout finished without checking the tool response.

### ⚠️ ESCALATE IF

- A command is Destroy or Access, or uses the `replace` or `remove` conflict strategy.
- A password or shared link password would reach the command line.
- The installed binary or its help differs from version 0.9.0 in this packet.
- The binary is missing or the operator cannot reach the OS secret store.
- A takeout reports failed items or exit code 1.

---

## 5. REFERENCES

- [`ROUTER.md`](./ROUTER.md): intent map and machine router.
- [`references/command-reference.md`](./references/command-reference.md): every command, flag and risk class.
- [`references/install-and-auth.md`](./references/install-and-auth.md): install per system, checksum check, sign-in, storage, sign-out and removal.
- [`references/drive-workflows.md`](./references/drive-workflows.md): end-to-end Drive, sharing, photo and takeout tasks.
- [`references/troubleshooting.md`](./references/troubleshooting.md): symptoms, causes, fixes and source differences.
- [`PRIVACY.md`](./PRIVACY.md): what Proton can see, what is stored where, what the tool reports and how to turn that off.
- [`safety-and-privacy.md`](../shared/references/safety-and-privacy.md): shared risk classes, secrets and content rules.
- [`cli-landscape.md`](../shared/references/cli-landscape.md): every Proton product and its CLI status.
- [`feature-catalog/`](./feature-catalog/feature-catalog.md): every feature of this tool, with its commands and risk class.
- [`manual-testing-playbook/`](./manual-testing-playbook/manual-testing-playbook.md): test prompts with the expected route and approval.

---

## 6. SUCCESS CRITERIA

- The binary version or doctor check is known before the first account command.
- The operator approved every Change, Destroy and Access command on its exact target.
- Scripted transfers include explicit conflict strategies and cannot stop on a prompt.
- The result is verified from exit code, tool output, listing, status command or takeout manifest.
- No secret value appears in the reply, a log or a tracked file.

---

## 7. INTEGRATION POINTS

- Suite hub [`SKILL.md`](../SKILL.md) routes `cli-proton-drive` through `mode-registry.json`.
- Shared rules live in [`safety-and-privacy.md`](../shared/references/safety-and-privacy.md) and [`cli-landscape.md`](../shared/references/cli-landscape.md).
- [`cli-proton-pass`](../cli-proton-pass/SKILL.md) owns `run` and `inject` when a secret must reach script input without printing.
- Files go to the folder the operator names, outside this repository. Notes about one operator's own setup go to `specs/personal/`.

---

## 8. QUICK REFERENCE

| Goal | Command |
|---|---|
| Sign in | `proton-drive auth login` |
| Show version | `proton-drive version` |
| List top-level sections | `proton-drive filesystem list /` |
| List a folder | `proton-drive filesystem list /my-files/Work` |
| Upload a folder safely | `proton-drive filesystem upload -f rename -d merge ./local-folder /my-files/Work` |
| Download a folder safely | `proton-drive filesystem download -f rename -d merge /my-files/Work ./restore` |
| Create a folder | `proton-drive filesystem create-folder /my-files/Work Reports` |
| Trash an item | `proton-drive filesystem trash /my-files/Work/old.txt` |
| Restore an item | `proton-drive filesystem restore /trash/old.txt` |
| Delete a trashed item for good | `proton-drive filesystem delete /trash/old.txt` |
| Empty Drive trash for good | `proton-drive filesystem empty-trash` |
| Invite a viewer | `proton-drive sharing invite -u alex@example.com -r viewer /my-files/Work` |
| Show sharing status | `proton-drive sharing status /my-files/Work` |
| Create a public link | `proton-drive sharing set-url --role viewer --expiration 2026-12-31 /my-files/Work` |
| Remove a public link | `proton-drive sharing remove-url /my-files/Work` |
| List the photo timeline | `proton-drive photo timeline` |
| Upload photos safely | `proton-drive photo upload -c rename ./photos` |
| Create an album | `proton-drive album create "Trip"` |
| Run an account takeout | `proton-drive takeout run -i my-files -i photos -i revisions ~/Documents/drive-takeout` |
