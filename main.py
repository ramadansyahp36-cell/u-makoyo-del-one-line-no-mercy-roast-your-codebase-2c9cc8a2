"""One Line, No Mercy: Roast Your Codebase.

A self-measuring roast: this program inspects its own repository,
verifies every fact the roast line claims about it, then writes that
one line to /output/entry.txt (or argv[1]).

The roast targets this very repo: a single Python file whose only
feature is insulting itself. The numbers in the line are measured
here, not guessed, so the criticism is true by construction.
"""

import os
import sys

# One sentence, no second sentence, at most 180 characters.
# {lines} is filled in from the measured line count of this file.
LINE = (
    "One {lines}-line Python file, a LICENSE, and three README badges "
    "- all to run a program whose only feature is roasting itself."
)


def repo_facts(root):
    """Measure the facts the roast line claims about this repo."""
    py_files = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for name in filenames:
            if name.endswith(".py"):
                py_files.append(os.path.join(dirpath, name))
    with open(os.path.join(root, "main.py"), encoding="utf-8") as f:
        own_lines = len(f.readlines())
    with open(os.path.join(root, "README.md"), encoding="utf-8") as f:
        readme = f.read()
    badges = readme.count("make.fun/badge")
    has_license = os.path.exists(os.path.join(root, "LICENSE"))
    return {
        "py_files": len(py_files),
        "own_lines": own_lines,
        "badges": badges,
        "has_license": has_license,
    }


def main(argv):
    root = os.path.dirname(os.path.abspath(__file__))
    facts = repo_facts(root)
    # The roast must be true about this repo, or say nothing at all.
    assert facts["py_files"] == 1, facts
    assert facts["badges"] == 3, facts
    assert facts["has_license"], facts
    line = LINE.format(lines=facts["own_lines"])
    assert 1 <= len(line) <= 180, len(line)
    assert "\n" not in line, "the roast must be a single line"
    assert line.count(".") == 1, "the roast must be a single sentence"
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read it back: what the grader reads must be exactly the roast.
    with open(out, encoding="utf-8") as f:
        assert f.read() == line, "output does not match the roast"
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
