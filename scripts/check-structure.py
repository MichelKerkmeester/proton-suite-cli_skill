#!/usr/bin/env python3
"""Check that the hub files, the packets and the local links agree.

Exit codes: 0 everything agrees, 1 problems found.
"""
import ast
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
PACKET_FILES = ("SKILL.md", "ROUTER.md", "README.md", "changelog/v1.0.0.0.md")
SKIP = {".git", ".claude", ".codex", ".opencode", ".pi", ".skilled", ".vibe", "scratch", "export"}
problems = []


def documents():
    for path in sorted(ROOT.rglob("*.md")):
        parts = path.relative_to(ROOT).parts
        private = parts[:2] == ("specs", "personal") and path.name != "README.md"
        if not SKIP.intersection(parts) and not private:
            yield path


def router_maps(text):
    """Return the plain dictionaries a packet router declares."""
    found = {}
    for block in re.findall(r"```python\n(.*?)```", text, re.S):
        for node in ast.parse(block).body:
            if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
                try:
                    found[node.targets[0].id] = ast.literal_eval(node.value)
                except ValueError:
                    continue
    return found


registry = json.loads((ROOT / "mode-registry.json").read_text("utf-8"))
router = json.loads((ROOT / "hub-router.json").read_text("utf-8"))
modes = [mode["workflowMode"] for mode in registry["modes"]]
if sorted(modes) != sorted(router["routerSignals"]) or sorted(modes) != sorted(router["routerPolicy"]["tieBreak"]):
    problems.append("mode-registry.json and hub-router.json name different modes")

aliases = [alias for mode in registry["modes"] for alias in mode["aliases"]]
problems += [f"alias used by two modes: {a}" for a in sorted({a for a in aliases if aliases.count(a) > 1})]

for mode in registry["modes"]:
    packet = ROOT / mode["packet"]
    missing = [name for name in PACKET_FILES if not (packet / name).is_file()]
    problems += [f"{mode['packet']}: missing {name}" for name in missing]
    if missing:
        continue
    maps = router_maps((packet / "ROUTER.md").read_text("utf-8"))
    signals = maps.get("INTENT_SIGNALS") or maps.get("INTENT_MODEL") or {}
    resources = maps.get("RESOURCE_MAP") or {}
    if not signals or set(signals) != set(resources):
        problems.append(f"{mode['packet']}: router intents and resources differ")
    routed = {path for paths in resources.values() for path in paths} | {maps.get("DEFAULT_RESOURCE", "")}
    problems += [f"{mode['packet']}: router names a missing file {p}" for p in sorted(routed) if p and not (packet / p).is_file()]
    on_disk = {p.relative_to(packet).as_posix() for p in (packet / "references").glob("*.md")}
    problems += [f"{mode['packet']}: no route loads {p}" for p in sorted(on_disk - routed)]

for path in documents():
    text = re.sub(r"```.*?```|`[^`\n]*`", "", path.read_text("utf-8"), flags=re.S)
    for target in re.findall(r"\]\(([^)\s]+)\)", text):
        if re.match(r"[a-z]+:|#", target):
            continue
        if not (path.parent / unquote(target.split("#")[0])).exists():
            problems.append(f"{path.relative_to(ROOT)}: dead link {target}")

for problem in problems:
    print("PROBLEM  " + problem)
print(f"check-structure: {len(problems)} problem(s)" if problems else f"check-structure: {len(modes)} packets agree")
sys.exit(1 if problems else 0)
