#!/usr/bin/env python3
"""Tests for scripts/check_claude_md.py. Run: python3 scripts/test_check_claude_md.py"""
import importlib.util
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "check_claude_md.py"
REPO = HERE.parent

spec = importlib.util.spec_from_file_location("check_claude_md", SCRIPT)
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)


def write(root, rel, lines):
    p = Path(root) / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("".join(f"line {i}\n" for i in range(lines)))
    return p


def tree(files):
    """A temp folder holding {relative path: line count}."""
    d = tempfile.mkdtemp()
    for rel, lines in files.items():
        write(d, rel, lines)
    return d


def run_cli(*args):
    r = subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)
    return r.returncode, r.stdout


def main():
    failed = 0
    total = 0

    def expect(ok, label):
        nonlocal failed, total
        total += 1
        if not ok:
            failed += 1
            print(f"FAIL {label}")

    d = tempfile.mkdtemp()

    # The limit itself: one over fails, exactly at it passes.
    expect(check.check_file(write(d, "over/CLAUDE.md", 151)) is not None, "151 lines should fail at 150")
    expect(check.check_file(write(d, "at/CLAUDE.md", 150)) is None, "150 lines should pass at 150")
    no_newline = Path(d) / "nonl/CLAUDE.md"
    no_newline.parent.mkdir()
    no_newline.write_text("x\n" * 150 + "last line, no newline")
    expect(check.check_file(no_newline) is not None, "a last line with no newline should still count")

    # Comment blocks count: the model reads them.
    commented = Path(d) / "comment/CLAUDE.md"
    commented.parent.mkdir()
    commented.write_text("x\n" * 140 + "<!--\n" + "note\n" * 15 + "-->\n")
    expect(check.check_file(commented) is not None, "lines inside <!-- --> should count")

    # Each file name is found, and an oversized one fails the run.
    for rel in ["CLAUDE.md", "CLAUDE.local.md", ".claude/CLAUDE.md", "AGENTS.md", "sub/pkg/AGENTS.md"]:
        root = tree({rel: 151})
        found = [p.relative_to(root).as_posix() for p in check.find_files(root)]
        expect(found == [rel], f"find_files should find {rel}, got {found}")
        code, out = run_cli(root)
        expect(code == 1 and rel in out, f"an oversized {rel} should fail the run (exit {code})")
        code, _ = run_cli(tree({rel: 150}))
        expect(code == 0, f"a {rel} at the limit should pass the run (exit {code})")

    # Other names are ignored.
    root = tree({"README.md": 500, "design-CLAUDE.md": 500, "claude.md.bak": 500})
    expect(check.find_files(root) == [], "only the instruction file names should be checked")

    # Excluded folders are skipped, but a same-named folder elsewhere is not.
    for rel in [".git/CLAUDE.md", "node_modules/pkg/CLAUDE.md", "_archive/CLAUDE.md",
                ".claude/worktrees/feature/CLAUDE.md", "a/node_modules/AGENTS.md"]:
        root = tree({rel: 500, "CLAUDE.md": 10})
        code, out = run_cli(root)
        expect(code == 0 and "1/1" in out, f"{rel} should be skipped (exit {code}): {out.strip()}")
    root = tree({"worktrees/CLAUDE.md": 500})
    expect(len(check.find_files(root)) == 1, "a worktrees folder outside .claude should still be checked")

    # --max-lines changes the limit.
    root = tree({"CLAUDE.md": 20})
    expect(run_cli(root, "--max-lines", "19")[0] == 1, "--max-lines 19 should fail a 20-line file")
    expect(run_cli(root, "--max-lines", "20")[0] == 0, "--max-lines 20 should pass a 20-line file")
    expect(check.check_file(Path(root) / "CLAUDE.md", 19) is not None, "check_file should take a limit")

    # The failure message says what to do, not just what's wrong.
    msg = check.check_file(write(d, "msg/CLAUDE.md", 160)) or ""
    for snippet in ["160 lines", "10 over", "150-line limit", "hook", "~/.claude/CLAUDE.md",
                    "skill or a linked doc", "reading the code", "<!-- -->"]:
        expect(snippet in msg, f"failure message should include {snippet!r}")

    # No files at all is a pass.
    expect(run_cli(tempfile.mkdtemp())[0] == 0, "an empty folder should pass")

    # The bank's own templates pass the check they recommend.
    for rel in ["templates/CLAUDE.md", "templates/design-CLAUDE.md", "templates/user-CLAUDE.md"]:
        expect(check.check_file(REPO / rel) is None, f"{rel} should be at or under the limit")

    print(f"{total - failed}/{total} check_claude_md cases passed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
