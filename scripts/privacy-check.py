#!/usr/bin/env python3
# ───────────────────────────────────────────────────────────────
# COMPONENT: Privacy Check
# ───────────────────────────────────────────────────────────────
"""Block personal data and secrets from entering this public repository.

Modes:
  --staged          the staged version of every changed file
  --tree            every tracked file at HEAD
  --history         every added line and message in all commits
  --message FILE    a commit message before the commit exists
  --self-test       prove that each rule blocks what it should

Exit codes: 0 clean, 1 findings, 2 usage or git error.
A finding names the rule, the file and the line. It never prints the value.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from typing import List, Tuple

# ───────────────────────────────────────────────────────────────
# 1. RULES
# ───────────────────────────────────────────────────────────────

Finding = Tuple[str, int, str]

ALLOWED_EMAIL = re.compile(
    r"(@(users\.noreply\.github\.com|([\w-]+\.)*example\.(com|org|net))|^git@github\.com)$", re.I)
EMAIL = re.compile(r"(?<![\w.+-])[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[a-z]{2,}(?![\w-])", re.I)
RULES = [
    ("home folder path", re.compile(r"(?:/Users/|/home/|[A-Z]:\\Users\\)(?!<|you\b|user\b|alex\b|\$|\*|\.\.\.)"
                                    r"[A-Za-z0-9._-]{2,}")),
    ("Proton Pass token", re.compile(r"\bpst_(?!x{3})[A-Za-z0-9_-]{16,}")),
    ("one-time password secret", re.compile(r"otpauth://[^\s\"'`]*secret=(?!SECRET|YOUR|EXAMPLE|JBSWY3DPEHPK3PXP)[A-Z2-7]{16,}", re.I)),
    ("private key", re.compile(r"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY(?: BLOCK)?-----")),
    ("GitHub token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})")),
    ("Proton share link", re.compile(r"drive\.proton\.me/urls/[A-Za-z0-9]{8,}(?:#\w+)?")),
]
PERSONAL_OK = {
    "specs/personal/.gitkeep", "specs/personal/README.md",
    "specs/personal/z_archive/.gitkeep", "specs/personal/z_archive/README.md",
}
BLOCKED_PATH = re.compile(
    r"(^|/)(\.env(\..+)?|\.privacy-denylist|local\.key|proton-pass-archive[^/]*\.html|[^/]+\.(eml|mbox|pem|key))$")


# ───────────────────────────────────────────────────────────────
# 2. GIT AND FILES
# ───────────────────────────────────────────────────────────────


def git(*args: str) -> bytes:
    """Run git and return its output, or stop with exit code 2."""
    run = subprocess.run(["git", *args], capture_output=True)
    if run.returncode:
        print("privacy-check: git failed: " + run.stderr.decode("utf-8", "replace").strip(), file=sys.stderr)
        sys.exit(2)
    return run.stdout


def denylist() -> List[str]:
    """Return the private terms of this clone, in lower case."""
    path = Path(git("rev-parse", "--show-toplevel").decode().strip()) / ".privacy-denylist"
    if not path.is_file():
        return []
    lines = (line.strip().lower() for line in path.read_text("utf-8").splitlines())
    return [line for line in lines if len(line) >= 4 and not line.startswith("#")]


# ───────────────────────────────────────────────────────────────
# 3. SCANNERS
# ───────────────────────────────────────────────────────────────


def scan_line(line: str, terms: List[str]) -> List[str]:
    """Return the name of every rule one line breaks."""
    hits = [name for name, rule in RULES if rule.search(line)]
    if any(not ALLOWED_EMAIL.search(match) for match in EMAIL.findall(line)):
        hits.append("email address")
    lowered = line.lower()
    if any(term in lowered for term in terms):
        hits.append("private term")
    return hits


def scan_path(path: str, terms: List[str]) -> List[Finding]:
    """Return the findings for a file name."""
    hits = []
    if path.startswith("specs/personal/") and path not in PERSONAL_OK:
        hits.append("personal spec folder")
    if BLOCKED_PATH.search(path) and not path.endswith(".env.example"):
        hits.append("blocked file name")
    if any(term in path.lower() for term in terms):
        hits.append("private term in path")
    return [(path, 0, hit) for hit in hits]


def scan_text(label: str, text: str, terms: List[str]) -> List[Finding]:
    """Return the findings for each line of a text."""
    return [(label, number, hit)
            for number, line in enumerate(text.splitlines(), 1)
            for hit in scan_line(line, terms)]


def scan_files(paths: List[str], revision: str, terms: List[str]) -> List[Finding]:
    """Return the findings for the given files at one revision."""
    found = []
    for path in paths:
        found += scan_path(path, terms)
        blob = git("show", f"{revision}:{path}")
        if b"\0" not in blob[:8000]:
            # LICENSE names the author on purpose, so only the fixed rules apply there.
            found += scan_text(path, blob.decode("utf-8", "replace"), [] if path == "LICENSE" else terms)
    return found


def names(output: bytes) -> List[str]:
    """Split git output that ends each name with a null byte."""
    return [name for name in output.decode("utf-8", "replace").split("\0") if name]


def scan_history(terms: List[str]) -> List[Finding]:
    """Return the findings for every commit message and changed file."""
    found = []
    for commit in git("rev-list", "--all").decode().split():
        short = commit[:9]
        message = git("show", "-s", "--format=%B", commit).decode("utf-8", "replace")
        found += scan_text(f"{short} message", message, terms)
        changed = git("diff-tree", "--root", "-r", "-m", "--no-commit-id", "--name-only", "-z", "--diff-filter=d", commit)
        for path in names(changed):
            found += [(f"{short} {p}", n, h) for p, n, h in scan_files([path], commit, terms)]
    return found


# ───────────────────────────────────────────────────────────────
# 4. ENTRY POINT
# ───────────────────────────────────────────────────────────────


def self_test() -> int:
    """Prove that each rule blocks what it should and passes clean lines."""
    # Values are assembled at run time so this file itself scans clean.
    at = "@"
    bad = {
        "email address": "write to jane.doe" + at + "proton.me",
        "home folder path": "/Us" + "ers/jane/Documents",
        "Proton Pass token": "ps" + "t_" + "a1B2" * 6,
        "one-time password secret": "otpauth" + "://totp/x?secret=" + "ABCD2345" * 3,
        "private key": "-----BEGIN OPENSSH " + "PRIVATE KEY-----",
        "GitHub token": "gh" + "p_" + "a1B2" * 9,
        "Proton share link": "https://drive.proton" + ".me/urls/ABCDEFGH12#pass",
        "private term": "meeting with Zebra Holding",
    }
    good = ["alex@example.com", "82775228+name@users.noreply.github.com", "~/Documents",
            "pst_xxxx...xxxx::TOKENKEY", "pass://Work/GitHub/password"]
    failed = [name for name, line in bad.items() if name not in scan_line(line, ["zebra holding"])]
    failed += [f"clean line {line!r}" for line in good if scan_line(line, ["zebra holding"])]
    failed += [p for p in ("specs/personal/001-x/spec.md", ".env", "backup/a.eml") if not scan_path(p, [])]
    failed += [p for p in ("specs/personal/README.md", "README.md") if scan_path(p, [])]
    print("self-test failed: " + ", ".join(failed) if failed else "self-test ok")
    return 1 if failed else 0


def main(argv: List[str]) -> int:
    """Run one mode and return the exit code."""
    if argv == ["--self-test"]:
        return self_test()
    if argv == ["--staged"]:
        terms = denylist()
        found = scan_files(names(git("diff", "--cached", "--name-only", "-z", "--diff-filter=d")), "", terms)
    elif argv == ["--tree"]:
        terms = denylist()
        found = scan_files(names(git("ls-tree", "-r", "--name-only", "-z", "HEAD")), "HEAD", terms)
    elif argv == ["--history"]:
        found = scan_history(denylist())
    elif len(argv) == 2 and argv[0] == "--message":
        found = scan_text("commit message", Path(argv[1]).read_text("utf-8", "replace"), denylist())
    else:
        print(__doc__, file=sys.stderr)
        return 2
    for label, number, hit in found:
        print(f"BLOCKED  {label}{':' + str(number) if number else ''}  {hit}")
    print(f"privacy-check: {len(found)} finding(s)" if found else "privacy-check: clean")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
