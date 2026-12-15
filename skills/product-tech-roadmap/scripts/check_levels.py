#!/usr/bin/env python3
"""Check a coarse-to-fine roadmap for cross-level coherence.

The per-figure checks live in cvpr-figure's validate.py. This script checks the
things that only make sense across a *set* of figures:

  - every drill-down points at a node that actually exists in its parent;
  - every node marked ``zoom_into`` has a child diagram (or is reported);
  - the same concept keeps the same label and the same colour family;
  - a level stays inside its box budget;
  - specs parse, build, and carry a claim.

Usage:
    python check_levels.py roadmap.yaml
    python check_levels.py roadmap.yaml --index out/index.md
    python check_levels.py roadmap.yaml --json
    python check_levels.py roadmap.yaml --no-build     # skip layout build

Exit code: 0 when there are no errors, 1 when there are, 2 when the engine is
missing. Warnings never fail the run; they are design advice.
"""

import argparse
import codecs
import json
import os
import re
import sys

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except Exception:
        pass

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from find_engine import find_engine, add_engine_to_path
except Exception:  # pragma: no cover - direct import fallback
    find_engine = add_engine_to_path = None


ROLE_FAMILY = {
    "input": "grey", "encoder": "blue", "core": "orange", "memory": "red",
    "temporal": "gold", "aux": "teal", "neutral": "grey", "output": "green",
    "loss": "red",
}

DEFAULT_BUDGET = {"L0": 20, "L1": 18, "L2": 16, "L3": 14, "P": 28}


def _load(engine_scripts, path):
    if engine_scripts and engine_scripts not in sys.path:
        sys.path.insert(0, engine_scripts)
    from cvprfig import load  # noqa: E402

    with open(path, "rb") as fh:
        raw = fh.read()
    has_bom = raw.startswith(codecs.BOM_UTF8)
    return load(raw.decode("utf-8-sig")), has_bom


def _walk(obj, out):
    """Collect every mapping under the layout containers (nodes and groups)."""
    if isinstance(obj, dict):
        out.append(obj)
        for key in ("body", "row", "col", "stack", "items", "group", "panels"):
            if key in obj:
                _walk(obj[key], out)
    elif isinstance(obj, list):
        for item in obj:
            _walk(item, out)


def _collect(spec):
    nodes = []
    _walk(spec.get("panels") or spec.get("body") or spec.get("nodes") or [],
          nodes)
    ids = []
    modules = []
    for node in nodes:
        nid = node.get("id")
        if isinstance(nid, str) and nid not in ids:
            ids.append(nid)
        text = node.get("text")
        if isinstance(text, str) and text.strip() and node.get("shape") != "spacer":
            modules.append(node)
    return nodes, ids, modules


def _norm(text):
    text = str(text).replace("&", " and ")
    text = re.sub(r"\$[^$]*\$", " ", text)
    text = re.sub(r"[^0-9A-Za-z\u4e00-\u9fff]+", " ", text)
    return " ".join(text.lower().split())


def _colour(node):
    fill = node.get("fill")
    if isinstance(fill, str) and fill:
        if fill.startswith("#"):
            return ("hex", fill.upper())
        return ("family", fill.split(".")[0])
    role = str(node.get("role") or "neutral")
    return ("family", ROLE_FAMILY.get(role, role))


def _budget(entry):
    if isinstance(entry.get("max_nodes"), int):
        return entry["max_nodes"]
    if entry.get("kind") == "phases":
        return DEFAULT_BUDGET["P"]
    lid = str(entry.get("id", ""))
    for prefix in ("L3", "L2", "L1", "L0", "P"):
        if lid.upper().startswith(prefix):
            return DEFAULT_BUDGET[prefix]
    return 18


def check(roadmap_path, build=True):
    roadmap_path = os.path.abspath(roadmap_path)
    root = os.path.dirname(roadmap_path)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    engine = find_engine() if find_engine else None
    if not engine:
        return {"error": "cvpr-figure engine not found",
                "hint": "install cvpr-figure as a sibling skill or set CVPRFIG_HOME"}
    engine_scripts = add_engine_to_path(engine) if add_engine_to_path else os.path.join(
        engine, "scripts")

    from cvprfig import Figure  # noqa: E402

    report = {"roadmap": roadmap_path, "engine": engine, "levels": [],
              "errors": [], "warnings": [], "info": []}
    errors, warnings, info = report["errors"], report["warnings"], report["info"]

    roadmap, roadmap_bom = _load(engine_scripts, roadmap_path)
    if roadmap_bom:
        errors.append("roadmap.yaml has a UTF-8 BOM; resave as UTF-8 without BOM")
    roadmap = roadmap or {}
    entries = roadmap.get("levels")
    if not isinstance(entries, list) or not entries:
        errors.append("roadmap has no `levels:` list")
        return report

    seen = set()
    parsed = {}
    for entry in entries:
        if not isinstance(entry, dict):
            errors.append("a level entry is not a mapping")
            continue
        lid = entry.get("id")
        if not lid:
            errors.append("a level entry has no `id`")
            continue
        if lid in seen:
            errors.append("duplicate level id %r" % lid)
        seen.add(lid)
        spec_rel = entry.get("spec")
        if not spec_rel:
            errors.append("%s: no `spec`" % lid)
            continue
        spec_path = os.path.join(root, spec_rel)
        if not os.path.isfile(spec_path):
            errors.append("%s: spec not found: %s" % (lid, spec_rel))
            continue

        spec, spec_bom = _load(engine_scripts, spec_path)
        if spec_bom:
            errors.append("%s: %s has a UTF-8 BOM; the engine will misparse it"
                          % (lid, spec_rel))
        nodes, ids, modules = _collect(spec or {})

        built = None
        if build:
            try:
                fig = Figure(spec, base=os.path.dirname(spec_path))
                built = {"warnings": list(fig.warnings), "meta": fig.meta}
            except Exception as exc:  # noqa: BLE001
                errors.append("%s: layout build failed: %s" % (lid, exc))

        parsed[lid] = {
            "entry": entry, "spec": spec_rel, "path": spec_path,
            "ids": ids, "modules": modules, "built": built,
            "kind": entry.get("kind", "zoom"),
        }
        report["levels"].append({
            "id": lid,
            "title": entry.get("title", ""),
            "kind": entry.get("kind", "zoom"),
            "spec": spec_rel,
            "modules": len(modules),
            "budget": _budget(entry),
            "claim": entry.get("claim", ""),
            "built": built is not None,
        })

    # ---- structural checks ------------------------------------------------
    roots = []
    for lid, data in parsed.items():
        entry = data["entry"]
        claim = entry.get("claim")
        if not claim:
            warnings.append("%s: no `claim`; a level without a claim is a picture, "
                            "not an argument" % lid)

        budget = _budget(entry)
        if len(data["modules"]) > budget:
            warnings.append("%s: %d labelled boxes exceeds the %d-box budget; "
                            "split the figure instead of shrinking the text"
                            % (lid, len(data["modules"]), budget))

        zoom = entry.get("zoom_into") or []
        if isinstance(zoom, str):
            zoom = [zoom]
        for target in zoom:
            if target not in data["ids"]:
                errors.append("%s: zoom_into %r is not a node in %s"
                              % (lid, target, data["spec"]))

        parent = entry.get("parent")
        if not parent:
            roots.append(lid)
            continue
        if isinstance(parent, dict):
            plevel, pid = parent.get("level"), parent.get("id")
            if not plevel or not pid:
                errors.append("%s: parent needs both `level` and `id`" % lid)
                continue
            if plevel not in parsed:
                errors.append("%s: parent level %r does not exist" % (lid, plevel))
                continue
            if pid not in parsed[plevel]["ids"]:
                errors.append("%s: parent node %r does not exist in %s"
                              % (lid, pid, plevel))
                continue
            pzoom = parsed[plevel]["entry"].get("zoom_into") or []
            if isinstance(pzoom, str):
                pzoom = [pzoom]
            if pid not in pzoom:
                warnings.append("%s: parent %s/%s is not listed in its "
                                "`zoom_into`" % (lid, plevel, pid))
        else:
            errors.append("%s: parent must be a mapping like "
                          "{level: L0, id: engine}" % lid)

    zoom_roots = [lid for lid in roots if parsed[lid].get("kind") == "zoom"]
    if len(zoom_roots) != 1:
        errors.append("expected exactly one zoom root (kind: zoom, parent: null), "
                      "found %d: %s"
                      % (len(zoom_roots), ", ".join(sorted(zoom_roots)) or "none"))

    # ---- drill-down coverage ---------------------------------------------
    children = {}
    for lid, data in parsed.items():
        parent = data["entry"].get("parent")
        if isinstance(parent, dict) and parent.get("level") and parent.get("id"):
            children.setdefault((parent["level"], parent["id"]), []).append(lid)
    for lid, data in parsed.items():
        zoom = data["entry"].get("zoom_into") or []
        if isinstance(zoom, str):
            zoom = [zoom]
        for target in zoom:
            kids = children.get((lid, target), [])
            if not kids:
                info.append("%s/%s is marked zoom_into but has no child diagram "
                            "yet" % (lid, target))
            elif len(kids) > 1:
                info.append("%s/%s is expanded by %s (split diagram)"
                            % (lid, target, ", ".join(kids)))

    # ---- naming and colour consistency -----------------------------------
    labels = {}
    for lid, data in parsed.items():
        for node in data["modules"]:
            key = _norm(node.get("text"))
            if not key:
                continue
            labels.setdefault(key, []).append(
                (lid, str(node.get("text")).strip(), _colour(node)))

    for key, uses in labels.items():
        levels = sorted({u[0] for u in uses})
        if len(levels) < 2:
            continue
        variants = sorted({u[1] for u in uses})
        if len(variants) > 1:
            info.append("label drifts across levels: %s"
                        % " | ".join("%s(%s)" % (v, ", ".join(
                            sorted({u[0] for u in uses if u[1] == v})))
                            for v in variants))
        colours = {}
        for lid2, text, colour in uses:
            colours.setdefault(colour, set()).add(lid2)
        if len(colours) > 1:
            detail = "; ".join("%s/%s in %s" % (c[0], c[1], ", ".join(sorted(lv)))
                               for c, lv in colours.items())
            warnings.append("same concept, different colour: %s (%s)"
                            % (" / ".join(variants), detail))

    return report


def write_index(report, roadmap_path, out_path):
    roadmap, _ = _load(None, roadmap_path)
    roadmap = roadmap or {}
    lines = []
    title = roadmap.get("title") or "Technical roadmap"
    lines.append("# %s\n" % title)
    if roadmap.get("one_liner"):
        lines.append("%s\n" % roadmap["one_liner"])
    lines.append("| Level | Spec | Boxes | Claim |")
    lines.append("|---|---|---|---|")
    for lv in report["levels"]:
        lines.append("| %s | `%s` | %d | %s |"
                     % (lv["id"], lv["spec"], lv["modules"],
                        (lv["claim"] or "").replace("|", "/")))
    lines.append("")
    parent = os.path.dirname(os.path.abspath(out_path))
    if parent and not os.path.isdir(parent):
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))
    return out_path


def _print_report(report):
    print("product-tech-roadmap check")
    print("engine: %s" % report.get("engine", "?"))
    print("")
    for lv in report["levels"]:
        mark = "ok" if lv["built"] else "not built"
        print("%-3s %-28s %3d boxes (budget %d)  %-9s %s"
              % (lv["id"], lv["spec"], lv["modules"], lv["budget"], mark,
                 lv["claim"]))
    for tag, items in (("ERROR", report["errors"]),
                       ("WARN", report["warnings"]),
                       ("INFO", report["info"])):
        if not items:
            continue
        print("")
        for item in items:
            print("%-5s %s" % (tag, item))
    print("")
    print("%d error(s), %d warning(s), %d note(s)"
          % (len(report["errors"]), len(report["warnings"]), len(report["info"])))


def main(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("roadmap")
    ap.add_argument("--index", metavar="PATH",
                    help="write a Markdown index of the levels")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--no-build", action="store_true",
                    help="skip the layout build (faster, catches less)")
    args = ap.parse_args(argv)

    report = check(args.roadmap, build=not args.no_build)
    if report.get("error"):
        print(report["error"], file=sys.stderr)
        if report.get("hint"):
            print(report["hint"], file=sys.stderr)
        return 2

    if args.index:
        write_index(report, os.path.abspath(args.roadmap), args.index)
        print("index: %s" % args.index)

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        _print_report(report)
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
