#!/usr/bin/env python3
"""Fail if any agent instruction file is over a line limit.

Run: python3 scripts/check_claude_md.py [root] [--max-lines N]

Checks every CLAUDE.md, CLAUDE.local.md, .claude/CLAUDE.md and AGENTS.md under root
(default: the current folder). Skips .git, node_modules, _archive and .claude/worktrees.
Every line counts, including lines inside <!-- --> comments, since the model reads them too.
Stdlib only, so any repo can copy this file and run it.
"""
import argparse
import os
import sys
from pathlib import Path

DEFAULT_MAX_LINES = 150
NAMES = {"CLAUDE.md", "CLAUDE.local.md", "AGENTS.md"}  # .claude/CLAUDE.md is matched by name
SKIP_DIRS = {".git", "node_modules", "_archive"}

HOW_TO_FIX = """\
  To bring it under the limit:
  1. Cut rules a hook already enforces. The guardrails plugin blocks pattern kills and deletes,
     and asks before a push to main, so those lines do nothing here.
  2. Move rules about you (voice, sourcing, how you like to work) to ~/.claude/CLAUDE.md,
     which loads in every repo.
  3. Move long procedures into a skill or a linked doc, and leave a one-line pointer here.
  4. Cut anything the agent can learn by reading the code: folder listings, style a linter
     enforces, what a function does.
  Lines inside <!-- --> comments count too. Delete template comments once the file is filled in."""


def count_lines(path):
    return len(Path(path).read_text(encoding="utf-8", errors="replace").splitlines())


def check_file(path, max_lines=DEFAULT_MAX_LINES):
    """Return None if the file is within the limit, else a message saying what to do."""
    n = count_lines(path)
    if n <= max_lines:
        return None
    return f"{path}: {n} lines, {n - max_lines} over the {max_lines}-line limit.\n{HOW_TO_FIX}"


def find_files(root):
    root = Path(root)
    found = []
    for dirpath, dirnames, filenames in os.walk(root):
        here = Path(dirpath)
        dirnames[:] = sorted(
            d for d in dirnames
            if d not in SKIP_DIRS and not (d == "worktrees" and here.name == ".claude")
        )
        found.extend(here / f for f in sorted(filenames) if f in NAMES)
    return found


def main(argv=None):
    parser = argparse.ArgumentParser(description="Fail if any agent instruction file is over a line limit.")
    parser.add_argument("root", nargs="?", default=".", help="folder to search (default: current folder)")
    parser.add_argument("--max-lines", type=int, default=DEFAULT_MAX_LINES,
                        help=f"line limit per file (default: {DEFAULT_MAX_LINES})")
    args = parser.parse_args(argv)

    files = find_files(args.root)
    failures = [msg for msg in (check_file(f, args.max_lines) for f in files) if msg]
    for msg in failures:
        print(f"FAIL {msg}\n")
    print(f"{len(files) - len(failures)}/{len(files)} instruction files at or under {args.max_lines} lines")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
