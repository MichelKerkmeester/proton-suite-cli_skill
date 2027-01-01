#!/usr/bin/env python3
# ───────────────────────────────────────────────────────────────
# COMPONENT: Structure Check
# ───────────────────────────────────────────────────────────────
"""Check that the hub files, the packets and the local links agree.

Exit codes: 0 everything agrees, 1 problems found.
"""
from __future__ import annotations

import ast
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
SKIP = {".git", ".claude", ".codex", ".opencode", ".pi", ".skilled", ".vibe", "scratch"}
# A catalog lives in references/feature-catalog/ as an index and the category files beside it.
# A playbook keeps its scenarios beside its index and its run reports in z_benchmark/.
CATALOG_INDEX = "references/feature-catalog/feature-catalog.md"
PLAYBOOK_INDEX = "manual-testing-playbook/manual-testing-playbook.md"
PLAYBOOK_RESULTS = "z_benchmark"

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
    """Return the plain values a router declares."""
    found = {}
    for block in re.findall(r"```python\n(.*?)```", text, re.S):
        for node in ast.parse(block).body:
            if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
                try:
                    found[node.targets[0].id] = ast.literal_eval(node.value)
                except ValueError:
                    continue
    return found


def check_hub(maps: Dict[str, Any]) -> List[str]:
    """Check that the hub router names each packet, phrase and page once and correctly."""
    packets, signals = maps.get("PACKETS") or {}, maps.get("INTENT_SIGNALS") or {}
    resources = maps.get("RESOURCE_MAP") or {}
    problems = []
    if not packets or not list(packets) == list(signals) == list(resources):
        problems.append("ROUTER.md: PACKETS, INTENT_SIGNALS and RESOURCE_MAP name different products or orders")
    on_disk = {path.parent.name for path in ROOT.glob("cli-proton-*/SKILL.md")}
    if set(packets.values()) != on_disk:
        problems.append("ROUTER.md: PACKETS and the packet folders differ")
    phrases = [phrase for signal in signals.values() for phrase in signal["keywords"]]
    problems += [f"phrase used by two packets: {p}" for p in sorted({p for p in phrases if phrases.count(p) > 1})]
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
    # The catalog folder below references/ is read on demand, not through a route.
    on_disk = {p.relative_to(packet).as_posix() for p in (packet / "references").glob("*.md")}
    return problems + [f"{name}: no route loads {p}" for p in sorted(on_disk - routed)]


def check_packages(folder: Path) -> List[str]:
    """Check that each catalog and playbook index lists every file below it."""
    problems = []
    # The catalog index lists every category file beside it.
    index = folder / CATALOG_INDEX
    label = index.relative_to(ROOT).as_posix()
    if not index.is_file():
        problems.append(f"missing {label}")
    else:
        text = index.read_text("utf-8")
        leaves = [p.name for p in index.parent.glob("*.md") if p != index]
        problems += [f"{label}: does not list {leaf}" for leaf in sorted(leaves) if leaf not in text]
    # The playbook index lists every scenario below it. Run reports in z_benchmark/ are results, not scenarios.
    index = folder / PLAYBOOK_INDEX
    label = index.relative_to(ROOT).as_posix()
    if not index.is_file():
        problems.append(f"missing {label}")
    else:
        text = index.read_text("utf-8")
        base = folder / "manual-testing-playbook"
        leaves = [p.relative_to(base).as_posix() for p in base.rglob("*.md")
                  if p != index and PLAYBOOK_RESULTS not in p.relative_to(base).parts]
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
    maps = router_maps((ROOT / "ROUTER.md").read_text("utf-8"))
    packets = sorted((maps.get("PACKETS") or {}).values())
    problems = check_hub(maps) + check_packages(ROOT)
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
