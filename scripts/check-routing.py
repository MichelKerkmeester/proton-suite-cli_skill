#!/usr/bin/env python3
# ───────────────────────────────────────────────────────────────
# COMPONENT: Routing Check
# ───────────────────────────────────────────────────────────────
"""Replay every playbook prompt through the hub and packet routers.

The hub scores a prompt with hub-router.json. The packet then runs the code in its
own ROUTER.md, so this tests the router an agent reads and not a copy of it.
A scenario names its expected mode, intent and files in its frontmatter.

Exit codes: 0 every prompt routes as expected, 1 at least one does not.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

# ───────────────────────────────────────────────────────────────
# 1. SETTINGS
# ───────────────────────────────────────────────────────────────

ROOT = Path(__file__).resolve().parent.parent
PLAYBOOK = "manual-testing-playbook"
# A quoted sentence is what a mail, file or note says, so it never picks the route.
QUOTED = re.compile(r"(?<!\w)(['\"])(?:(?!\1(?!\w)).){20,}\1(?!\w)", re.S)

# ───────────────────────────────────────────────────────────────
# 2. ROUTERS
# ───────────────────────────────────────────────────────────────


def hub_modes(prompt: str, router: Dict[str, Any]) -> List[str]:
    """Return every mode the request names, in tie-break order."""
    text = QUOTED.sub(" ", prompt.lower())
    named = []
    for mode in router["routerPolicy"]["tieBreak"]:
        classes = router["routerSignals"][mode]["classes"]
        phrases = [phrase for name in classes for phrase in router["vocabularyClasses"][name]["keywords"]]
        if any(re.search(rf"(?<!\w){re.escape(phrase.lower())}(?!\w)", text) for phrase in phrases):
            named.append(mode)
    return named


def packet_router(packet: Path) -> Dict[str, Any]:
    """Load the machine router of one packet from its ROUTER.md."""
    block = re.findall(r"```python\n(.*?)```", (packet / "ROUTER.md").read_text("utf-8"), re.S)[-1]
    space: Dict[str, Any] = {"__file__": str(packet / "ROUTER.md"), "load": lambda path: None}
    exec(compile(block, str(packet / "ROUTER.md"), "exec"), space)
    return space


# ───────────────────────────────────────────────────────────────
# 3. SCENARIOS
# ───────────────────────────────────────────────────────────────


def scenario(path: Path) -> Dict[str, Any]:
    """Read the routing fields and the prompt of one scenario."""
    text = path.read_text("utf-8")
    front = text.split("---", 2)[1]

    def field(name: str) -> str:
        match = re.search(rf"^{name}: *\"?([^\"\n]*)", front, re.M)
        return match[1].strip() if match else ""

    block = re.search(r"^expected_resources:.*\n((?:  - .*\n)*)", front, re.M)
    prompt = re.search(r"^- Prompt: *`+(.+?)`+ *$", text, re.M)
    return {
        "id": field("id"), "intent": field("expected_intent"), "mode": field("expected_workflow_mode"),
        "resources": re.findall(r'- "?([^"\n]+)"?', block[1]) if block else [],
        "prompt": prompt[1] if prompt else "",
    }


def check(path: Path, router: Dict[str, Any], packets: Dict[str, Dict[str, Any]]) -> List[str]:
    """Return what differs between the expected and the real route of one scenario."""
    want = scenario(path)
    if not want["id"] or not want["prompt"]:
        return ["has no id or prompt"]
    modes = hub_modes(want["prompt"], router)
    expected = want["mode"].split("→") if want["mode"] not in ("", "none", "defer") else []
    if modes != expected:
        return [f"hub picked {modes or 'nothing'}, expected {expected or 'nothing'}"]
    if len(modes) != 1 or want["intent"] in ("none", *modes):
        # A hub scenario names a mode as its intent, and its packet needs no replay.
        return []
    space = packets[modes[0]]
    intents = space["select_intents"](want["prompt"])
    if intents[:1] != [want["intent"]]:
        return [f"packet picked {intents or 'nothing'}, expected {want['intent']}"]
    files = [f"{modes[0]}/{name}" for name in space["route_resources"](want["prompt"])["resources"]]
    return [] if files == want["resources"] else [f"loaded {files}, expected {want['resources']}"]


# ───────────────────────────────────────────────────────────────
# 4. ENTRY POINT
# ───────────────────────────────────────────────────────────────


def main() -> int:
    """Replay every scenario and return the exit code."""
    router = json.loads((ROOT / "hub-router.json").read_text("utf-8"))
    packets = {mode: packet_router(ROOT / mode) for mode in router["routerSignals"]}
    paths = sorted(p for base in (ROOT, *(ROOT / mode for mode in packets))
                   for p in (base / PLAYBOOK).glob("*/*.md"))
    failed = 0
    for path in paths:
        for problem in check(path, router, packets):
            failed += 1
            print(f"PROBLEM  {path.relative_to(ROOT)}: {problem}")
    if not paths:
        print("check-routing: no scenarios found")
        return 1
    summary = f"{failed} of {len(paths)} prompts fail" if failed else f"{len(paths)} prompts route as expected"
    print("check-routing: " + summary)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
