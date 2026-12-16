#!/usr/bin/env python3
"""Locate the framework-diagram layout engine that the roadmap templates render with.

The roadmap scripts (check_levels.py, render_roadmap.py) share the same layout
engine as the rest of this skill; the engine lives in this skill's own scripts/
directory. Search order:

  1. $CVPRFIG_HOME
  2. the skill root above this scripts/ directory (normal case)
  3. a sibling cvpr-figure skill, for setups that keep the engine separately

Usage:
    python find_engine.py            # print the engine root
    python find_engine.py --json     # print the important paths
"""

import argparse
import json
import os
import sys


def _valid(root):
    return bool(root) and all(os.path.isfile(p) for p in (
        os.path.join(root, "scripts", "render.py"),
        os.path.join(root, "scripts", "validate.py"),
        os.path.join(root, "scripts", "cvprfig", "__init__.py"),
    ))


def _candidates():
    env = os.environ.get("CVPRFIG_HOME")
    if env:
        yield os.path.abspath(os.path.expanduser(env))

    here = os.path.dirname(os.path.abspath(__file__))
    skill = os.path.dirname(here)
    yield skill
    yield os.path.join(os.path.dirname(skill), "cvpr-figure")

    home = os.path.expanduser("~")
    for base in (
        os.path.join(home, ".config", "opencode", "skills"),
        os.path.join(home, ".claude", "skills"),
        os.path.join(home, ".opencode", "skills"),
    ):
        yield os.path.join(base, "cvpr-figure")

    cur = os.getcwd()
    for _ in range(6):
        yield os.path.join(cur, "cvpr-figure")
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent


def find_engine():
    seen = set()
    for cand in _candidates():
        cand = os.path.abspath(cand)
        if cand in seen:
            continue
        seen.add(cand)
        if _valid(cand):
            return cand
    return None


def engine_scripts(root=None):
    root = root or find_engine()
    return os.path.join(root, "scripts") if root else None


def add_engine_to_path(root=None):
    scripts = engine_scripts(root)
    if scripts and scripts not in sys.path:
        sys.path.insert(0, scripts)
    return scripts


def main(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    root = find_engine()
    if not root:
        print("framework-diagram engine not found.", file=sys.stderr)
        print("Set CVPRFIG_HOME to this skill's root directory.", file=sys.stderr)
        return 1

    info = {
        "root": root,
        "render": os.path.join(root, "scripts", "render.py"),
        "validate": os.path.join(root, "scripts", "validate.py"),
        "package": os.path.join(root, "scripts", "cvprfig"),
    }
    if args.json:
        print(json.dumps(info, indent=2))
    else:
        print(root)
    return 0


if __name__ == "__main__":
    sys.exit(main())
