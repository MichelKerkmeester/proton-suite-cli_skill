#!/usr/bin/env python3
# ───────────────────────────────────────────────────────────────
# COMPONENT: Structure Check
# ───────────────────────────────────────────────────────────────
"""Check that the hub files, the packets and the local links agree.

Exit codes: 0 everything agrees, 1 problems found.
"""
from __future__ import annotations

import ast
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, Iterator, List
from urllib.parse import unquote

# ───────────────────────────────────────────────────────────────
# 1. SETTINGS
# ───────────────────────────────────────────────────────────────

ROOT = Path(__file__).resolve().parent.parent
PACKET_FILES = ("SKILL.md", "ROUTER.md", "README.md", "PRIVACY.md")
PACKAGES = ("feature-catalog", "manual-testing-playbook")
SKIP = {".git", ".claude", ".codex", ".opencode", ".pi", ".skilled", ".vibe", "scratch"}

# ───────────────────────────────────────────────────────────────
# 2. CHECKS
# ───────────────────────────────────────────────────────────────


def documents() -> Iterator[Path]:
    """Yield every public markdown file."""
    for path in sorted(ROOT.rglob("*.md")):
        parts = path.relative_to(ROOT).parts
        private = parts[:2] == ("specs", "personal") and path.name != "README.md"
        if not SKIP.intersection(parts) and not private:
            yield path


def router_maps(text: str) -> Dict[str, Any]:
    """Return the plain values a packet router declares."""
    found = {}
    for block in re.findall(r"```python\n(.*?)```", text, re.S):
        for node in ast.parse(block).body:
            if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
                try:
                    found[node.targets[0].id] = ast.literal_eval(node.value)
                except ValueError:
                    continue
    return found


def check_registry(registry: Dict[str, Any], router: Dict[str, Any]) -> List[str]:
    """Compare the modes and aliases of the two hub files."""
    problems = []
    modes = sorted(mode["workflowMode"] for mode in registry["modes"])
    if modes != sorted(router["routerSignals"]) or modes != sorted(router["routerPolicy"]["tieBreak"]):
        problems.append("mode-registry.json and hub-router.json name different modes")
    aliases = [alias for mode in registry["modes"] for alias in mode["aliases"]]
    return problems + [f"alias used by two modes: {a}" for a in sorted({a for a in aliases if aliases.count(a) > 1})]


def check_second_stage(router: Dict[str, Any]) -> List[str]:
    """Check that ROUTER.md repeats the phrases of hub-router.json and names real files."""
    maps = router_maps((ROOT / "ROUTER.md").read_text("utf-8"))
    signals, resources = maps.get("INTENT_SIGNALS") or {}, maps.get("RESOURCE_MAP") or {}
    first = sorted(router["vocabularyClasses"][f"{mode}-aliases"]["keywords"] for mode in router["routerSignals"])
    problems = []
    if first != sorted(signal["keywords"] for signal in signals.values()):
        problems.append("ROUTER.md and hub-router.json hold different phrases")
    if set(signals) != set(resources):
        problems.append("ROUTER.md: intents and resources differ")
    paths = [path for group in resources.values() for path in group]
    return problems + [f"ROUTER.md names a missing file {p}" for p in paths if not (ROOT / p).is_file()]


def check_packet(name: str) -> List[str]:
    """Check the files and the routes of one packet."""
    packet = ROOT / name
    missing = [item for item in PACKET_FILES if not (packet / item).is_file()]
    if missing:
        return [f"{name}: missing {item}" for item in missing]
    maps = router_maps((packet / "ROUTER.md").read_text("utf-8"))
    signals, resources = maps.get("INTENT_SIGNALS") or {}, maps.get("RESOURCE_MAP") or {}
    problems = [] if signals and set(signals) == set(resources) else [f"{name}: router intents and resources differ"]
    routed = {path for paths in resources.values() for path in paths} | {maps.get("DEFAULT_RESOURCE", "")}
    problems += [f"{name}: router names a missing file {p}" for p in sorted(routed) if p and not (packet / p).is_file()]
    on_disk = {p.relative_to(packet).as_posix() for p in (packet / "references").glob("*.md")}
    return problems + [f"{name}: no route loads {p}" for p in sorted(on_disk - routed)]


def check_packages(folder: Path) -> List[str]:
    """Check that each catalog and playbook index lists every file below it."""
    problems = []
    for package in PACKAGES:
        base = folder / package
        index = base / f"{package}.md"
        label = index.relative_to(ROOT).as_posix()
        if not index.is_file():
            problems.append(f"missing {label}")
            continue
        text = index.read_text("utf-8")
        leaves = [p.relative_to(base).as_posix() for p in base.rglob("*.md") if p != index]
        problems += [f"{label}: does not list {leaf}" for leaf in sorted(leaves) if leaf not in text]
    return problems


def check_links() -> List[str]:
    """Return every local link that leads nowhere."""
    problems = []
    for path in documents():
        text = re.sub(r"```.*?```|`[^`\n]*`", "", path.read_text("utf-8"), flags=re.S)
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            if re.match(r"[a-z]+:|#", target):
                continue
            if not (path.parent / unquote(target.split("#")[0])).exists():
                problems.append(f"{path.relative_to(ROOT)}: dead link {target}")
    return problems


# ───────────────────────────────────────────────────────────────
# 3. ENTRY POINT
# ───────────────────────────────────────────────────────────────


def main() -> int:
    """Run every check and return the exit code."""
    registry = json.loads((ROOT / "mode-registry.json").read_text("utf-8"))
    router = json.loads((ROOT / "hub-router.json").read_text("utf-8"))
    packets = [mode["packet"] for mode in registry["modes"]]
    problems = check_registry(registry, router) + check_second_stage(router) + check_packages(ROOT)
    for name in packets:
        problems += check_packet(name) + check_packages(ROOT / name)
    problems += check_links()
    for problem in problems:
        print("PROBLEM  " + problem)
    summary = f"{len(problems)} problem(s)" if problems else f"{len(packets)} packets agree"
    print("check-structure: " + summary)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
