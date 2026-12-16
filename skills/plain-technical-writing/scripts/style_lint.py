#!/usr/bin/env python3
"""Quick screen for promotional / self-evaluating wording in Markdown or text.

Usage:
    python scripts/style_lint.py FILE [FILE ...]
    python scripts/style_lint.py FILE --json
    python scripts/style_lint.py FILE --strict

This script only flags obvious wording issues (banned phrases, exclamation
marks, emoji, strong evaluative words without a number on the same line).
It cannot judge whether a document starts with a definition or states its
scope; always run the manual checklist in SKILL.md section 3 as well.

Exit code: 1 if any ERROR is found (or any hit at all with --strict), else 0.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

BANNED = [
    "真正要紧的是", "真正要紧", "优先保证", "本质上", "说白了",
    "归根结底", "可放心引用", "天花板是", "踩坑换来的", "都是踩坑", "千万别",
    "一站式", "无缝", "极致", "颠覆", "革命性", "业界领先", "重磅",
    "我们相信", "我们认为它", "非常够用", "优势非常明显", "前景广阔",
    "值得大力推广", "赋能", "打造", "助力",
]

STRONG_EVAL = [
    "显著", "大幅", "极大", "彻底", "完美", "优秀", "强大", "高效",
    "稳定可靠", "领先", "碾压", "完胜", "极其", "非常",
]

ABSOLUTE = ["绝不", "永远", "100%", "必然", "杜绝", "绝无"]

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001FAFF"
    "\U0001F000-\U0001F02F"
    "\u2600-\u27BF"
    "]"
)
BANG_RE = re.compile(r"[!！]")


def strip_code(text: str) -> str:
    """Blank out fenced code blocks and inline code so commands are not flagged."""
    text = re.sub(r"```[\s\S]*?```", lambda m: "\n" * m.group(0).count("\n"), text)
    text = re.sub(r"`[^`\n]*`", lambda m: " " * len(m.group(0)), text)
    return text


def lint_text(text: str, name: str) -> list[dict]:
    hits: list[dict] = []
    lines = strip_code(text).splitlines()

    for no, line in enumerate(lines, 1):
        for phrase in BANNED:
            if phrase in line:
                hits.append({"severity": "ERROR", "line": no, "kind": "banned-phrase",
                             "message": f"promotional / self-evaluating phrase: {phrase}",
                             "text": line.strip()[:120]})
        for phrase in STRONG_EVAL:
            if phrase in line:
                has_number = bool(re.search(r"\d", line))
                note = "" if has_number else " (no number on this line; restate as fact or add a number)"
                hits.append({"severity": "WARN", "line": no, "kind": "strong-eval",
                             "message": f"strong evaluation word{note}: {phrase}",
                             "text": line.strip()[:120]})
        for phrase in ABSOLUTE:
            if phrase in line:
                hits.append({"severity": "WARN", "line": no, "kind": "absolute",
                             "message": f"absolute expression (needs condition/source): {phrase}",
                             "text": line.strip()[:120]})
        if EMOJI_RE.search(line):
            hits.append({"severity": "ERROR", "line": no, "kind": "emoji",
                         "message": "emoji / decorative symbol (not used in docs by default)",
                         "text": line.strip()[:120]})
        bangs = BANG_RE.findall(line)
        if bangs and not line.strip().startswith((">", "<!--")):
            hits.append({"severity": "WARN" if len(bangs) == 1 else "ERROR",
                         "line": no, "kind": "exclamation",
                         "message": f"exclamation mark x{len(bangs)}",
                         "text": line.strip()[:120]})

    # Definition-first heuristic: first non-heading paragraph should be a full
    # sentence defining the object (contains 是 or a colon and has some length).
    para = []
    started = False
    for line in lines:
        s = line.strip()
        if not s:
            if started:
                break
            continue
        if s.startswith("#") or s.startswith(("---", "|", "```", ">")):
            if started:
                break
            continue
        started = True
        para.append(s)
    if para:
        first = " ".join(para)
        if len(first) < 25 or ("是" not in first and "：" not in first and ":" not in first):
            hits.append({"severity": "WARN", "line": 1, "kind": "definition-first",
                         "message": "first paragraph does not read as a one-sentence definition "
                                    "(expected: X is a ...: input -> output / boundary)",
                         "text": first[:120]})
    return hits


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true", help="exit 1 on any ERROR or WARN hit")
    args = ap.parse_args(argv)

    all_hits: dict[str, list[dict]] = {}
    has_error = False
    for f in args.files:
        p = Path(f)
        if not p.is_file():
            print(f"skip (not a file): {f}", file=sys.stderr)
            continue
        text = p.read_text(encoding="utf-8-sig", errors="replace")
        hits = lint_text(text, str(p))
        all_hits[str(p)] = hits
        if any(h["severity"] == "ERROR" for h in hits):
            has_error = True

    if args.json:
        print(json.dumps(all_hits, ensure_ascii=False, indent=2))
    else:
        for name, hits in all_hits.items():
            print(f"== {name} ==")
            if not hits:
                print("  OK: no wording hits")
                continue
            for h in hits:
                print(f"  {h['severity']} L{h['line']} [{h['kind']}] {h['message']}")
                print(f"      {h['text']}")
            n_err = sum(1 for h in hits if h["severity"] == "ERROR")
            n_warn = sum(1 for h in hits if h["severity"] == "WARN")
            print(f"  {n_err} error(s), {n_warn} warning(s)")

    any_hit = any(all_hits.values())
    return 1 if (has_error or (args.strict and any_hit)) else 0


if __name__ == "__main__":
    sys.exit(main())
