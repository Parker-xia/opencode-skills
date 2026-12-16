#!/usr/bin/env python3
"""Render every level of a roadmap and write an index.

This is the batch driver. It shells out to this skill's render.py once per
level, so each figure is independent and a single failure does not stop the
rest. It then optionally runs validate.py on each SVG and writes a Markdown
index that links the outputs.

Usage:
    python render_roadmap.py roadmap.yaml
    python render_roadmap.py roadmap.yaml --out out --formats svg,pdf,png,pptx
    python render_roadmap.py roadmap.yaml --only L0,L1 --dpi 300
    python render_roadmap.py roadmap.yaml --no-validate --no-index
"""

import argparse
import json
import os
import re
import subprocess
import sys

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except Exception:
        pass

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from find_engine import find_engine, add_engine_to_path
except Exception:  # pragma: no cover
    find_engine = add_engine_to_path = None


def _load(engine_scripts, path):
    if engine_scripts and engine_scripts not in sys.path:
        sys.path.insert(0, engine_scripts)
    from cvprfig import load

    with open(path, "r", encoding="utf-8-sig") as fh:
        return load(fh.read())


def render_one(engine, spec, stem, formats, dpi):
    render_py = os.path.join(engine, "scripts", "render.py")
    cmd = [sys.executable, render_py, spec, "-o", stem, "-f", formats,
           "--dpi", str(dpi)]
    proc = subprocess.run(cmd, cwd=os.path.dirname(spec),
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          text=True, encoding="utf-8", errors="replace")
    return proc.returncode, proc.stdout.strip()


def validate_one(engine, spec, svg):
    validate_py = os.path.join(engine, "scripts", "validate.py")
    if not os.path.isfile(validate_py) or not os.path.isfile(svg):
        return 0, ""
    cmd = [sys.executable, validate_py, spec, "--svg", svg]
    proc = subprocess.run(cmd, cwd=os.path.dirname(spec),
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          text=True, encoding="utf-8", errors="replace")
    return proc.returncode, proc.stdout.strip()


PAPER_ONLY = ("note unconnected", "WARN no-real-content")


def filter_validate(text):
    """Drop the two checks that are about paper figures, not product diagrams."""
    kept = []
    dropped_warn = dropped_note = 0
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("note unconnected"):
            dropped_note += 1
            continue
        if stripped.startswith("WARN no-real-content"):
            dropped_warn += 1
            continue
        kept.append(line)
    dropped = dropped_warn + dropped_note
    if dropped:
        summary = re.compile(
            r"^(\d+) error\(s\), (\d+) warning\(s\), (\d+) note\(s\)(.*)$")
        for i, line in enumerate(kept):
            match = summary.match(line.strip())
            if match:
                kept[i] = "%s error(s), %s warning(s), %s note(s)%s" % (
                    match.group(1),
                    max(0, int(match.group(2)) - dropped_warn),
                    max(0, int(match.group(3)) - dropped_note),
                    match.group(4))
                break
        kept.append("filtered %d paper-specific warning(s)/note(s): "
                    "no-real-content / unconnected are expected for product "
                    "diagrams" % dropped)
    return "\n".join(kept)


def main(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("roadmap")
    ap.add_argument("--out", metavar="DIR",
                    help="output directory (default: <roadmap dir>/out)")
    ap.add_argument("--formats", default="svg,pdf,png,pptx",
                    help="comma list passed to render.py (default: svg,pdf,png,pptx)")
    ap.add_argument("--dpi", type=int, default=200)
    ap.add_argument("--only", help="comma list of level ids to render")
    ap.add_argument("--no-validate", action="store_true")
    ap.add_argument("--raw-validate", action="store_true",
                    help="show every validate.py line, including paper-specific notes")
    ap.add_argument("--strict", action="store_true",
                    help="fail when validate.py reports an error")
    ap.add_argument("--no-index", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    roadmap_path = os.path.abspath(args.roadmap)
    root = os.path.dirname(roadmap_path)
    engine = find_engine() if find_engine else None
    if not engine:
        print("framework-diagram engine not found (set CVPRFIG_HOME to the skill root).",
              file=sys.stderr)
        return 2
    engine_scripts = add_engine_to_path(engine) if add_engine_to_path else os.path.join(
        engine, "scripts")
    roadmap = _load(engine_scripts, roadmap_path) or {}
    levels = roadmap.get("levels") or []
    if not levels:
        print("roadmap has no `levels:` list", file=sys.stderr)
        return 2

    only = set(x.strip() for x in args.only.split(",")) if args.only else None
    out_dir = os.path.abspath(args.out or os.path.join(root, "out"))
    os.makedirs(out_dir, exist_ok=True)

    results = []
    failed = 0
    for entry in levels:
        lid = entry.get("id")
        if only and lid not in only:
            continue
        spec_rel = entry.get("spec")
        if not lid or not spec_rel:
            print("skip a level without id/spec", file=sys.stderr)
            failed += 1
            continue
        spec = os.path.join(root, spec_rel)
        if not os.path.isfile(spec):
            print("%s: spec not found: %s" % (lid, spec_rel), file=sys.stderr)
            failed += 1
            results.append({"id": lid, "spec": spec_rel, "ok": False,
                            "error": "spec not found"})
            continue

        stem = os.path.join(out_dir, lid)
        formats = {s.strip().lower() for s in args.formats.split(',')}
        render_formats = args.formats + (',svg' if not only and 'svg' not in formats else '')
        code, output = render_one(engine, spec, stem, render_formats, args.dpi)
        ok = code == 0
        rec = {"id": lid, "spec": spec_rel, "ok": ok,
               "claim": entry.get("claim", ""), "outputs": {}, "render": output}
        for fmt in args.formats.split(","):
            fmt = fmt.strip().lower()
            path = stem + "." + fmt
            if fmt and os.path.isfile(path):
                rec["outputs"][fmt] = os.path.relpath(path, out_dir)

        if ok and not args.no_validate:
            code_v, out_v = validate_one(engine, spec, stem + ".svg")
            if not args.raw_validate:
                out_v = filter_validate(out_v)
            rec["validate"] = out_v
            rec["validate_ok"] = (code_v == 0)
            if code_v != 0 and args.strict:
                failed += 1
                rec["ok"] = False

        if not ok:
            failed += 1
        results.append(rec)

        print("== %s ==" % lid)
        for line in output.splitlines():
            print("  " + line)
        if rec.get("validate"):
            for line in rec["validate"].splitlines():
                print("  " + line)
        print("")

    overview = {}
    if not only and not failed:
        from vertical_sheet import compose
        overview = compose(roadmap, out_dir, formats, args.dpi)
        print('overview: ' + ', '.join(overview.values()))
    if not args.no_index:
        index_path = os.path.join(out_dir, "index.md")
        lines = ["# %s" % (roadmap.get("title") or "Technical roadmap"), ""]
        if roadmap.get("one_liner"):
            lines += [roadmap["one_liner"], ""]
        if overview:
            lines += ['**Overview** · ' + ' · '.join('[%s](%s)' % (fmt.upper(), name) for fmt,name in overview.items()), '']
        lines += ["| Level | Claim | Files |", "|---|---|---|"]
        for rec in results:
            files = " ".join("[%s](%s)" % (fmt, name)
                             for fmt, name in sorted(rec.get("outputs", {}).items()))
            lines.append("| %s | %s | %s |"
                         % (rec["id"], (rec.get("claim") or "").replace("|", "/"),
                            files or "—"))
        lines.append("")
        with open(index_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(lines))
        print("index: %s" % index_path)

    if args.json:
        print(json.dumps({"out": out_dir, "results": results, "overview": overview}, indent=2,
                         ensure_ascii=False))
    print("%d/%d level(s) rendered" % (len(results) - failed, len(results)))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
