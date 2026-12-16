# Spec recipes: from template to your product

This document covers only the spec subset needed for product roadmaps. The full syntax is in
`references/spec-language.md` (i.e. `spec-language.md` in the same directory); read it only when you need new shapes or image slots.

## 0. Minimal skeleton

```yaml
figure:
  id: l0-context
  width: 720            # default canvas width in pt; do not change lightly
  # height: 360         # optional: force a minimum height, for 16:9 whitespace

paper: product.yaml     # shared fonts/roles/symbols; the file is product.yaml, the key must be paper

layout: row             # top-level layout: row | col | grid
gap: 16

panels:
  - id: users
    title: "Users & Jobs"
    title_italic: false
    frame: dashed
    body:
      - {id: primary, text: "Primary User", role: input}

edges:
  - {from: users, to: surfaces, color: grey.deep, label: "flow", lw: box}

legend:
  corner: sw
  dir: row
  items:
    - {text: "flow", kind: arrow, color: grey.deep}

caption: >-
  \textbf{One sentence claim.} The explanation. The bold box is detailed at the
  next level.
```

`product.yaml` is written only once:

```yaml
venue: generic
font: helvetica
type_scale: 1.1
roles:
  input: grey.light
  encoder: blue.light
  core: orange.light
  memory: red.light
  temporal: gold.light
  aux: teal.pale
  neutral: grey.pale
  output: green.soft
  loss: red.soft
symbols: {}
```

## 1. Syntax quick reference (enough for product diagrams)

### Containers

| Key | Purpose |
|---|---|
| `panels` | Top-level horizontal/vertical sections; each panel is a titled box |
| `body` | List of child nodes; available on panel/group |
| `row` / `col` / `stack` | Row/column/stack containers; written as `row: [...]` or `row: {gap: 6, body: [...]}` |
| `group` | Sub-region with fill/frame: `group: {id, title, frame: region, fill: orange.pale, body: [...]}` |
| `valign` | Vertical alignment of a panel in the top-level row: `top` `middle` `bottom` |

### Nodes

| Key | Purpose |
|---|---|
| `id` | Referenced by edges and `parent`; must be unique |
| `text` | Label; supports `\n` line breaks and `**bold**` inline markup |
| `role` | Semantic color: `input` `encoder` `core` `memory` `temporal` `aux` `neutral` `output` `loss` |
| `bold` | Bold: moat/hard step/key service |
| `dash` | Dashed border: out of scope, optional, fallback |
| `caption` | Small text below the box: drill-down hint, failure condition, numbers |
| `fill` | Directly override color (use sparingly; bypasses `product.yaml`) |
| `shape` | Default `box`; `text` is plain text; `spacer` is a placeholder; see full syntax for others |

### Edges

| Key | Purpose |
|---|---|
| `from` / `to` | Panel id, node id, or node with port: `node.e` / `node.w` / `node.n` / `node.s` |
| `label` | Text on the edge; short, 2–4 words |
| `color` | Role name (`core`) or palette rung (`grey.deep` `orange.deep` `red.deep`) |
| `lw` | `hairline` `box` `flow` `emphasis`; use `box` for the main path, thin lines for feedback |
| `dash` | `true` or `flow` `thin` `region`; use for feedback/failure paths |
| `route` | `auto` `straight` `hv` `vh` `bus`; `bus` suits multiple lines sharing a corridor |
| `bend` | Detour distance for `bus`, default 12; try 6–9 in complex spots |

### Legend and caption

- `legend.items[].kind`: `arrow` `swatch` `dashed` `line`. The legend lists only line styles and colors **actually used in the diagram**.
- `caption` supports `\textbf{}`; every diagram must have a claim.
- `figure.height` only increases canvas height without moving content; content stays at the top. Use it when you need bottom whitespace.

## 2. Recipes for the five diagrams

### Recipe A · L0 value chain

Four columns: Users → Surfaces → Capabilities → Platform. Moat node gets `bold: true` + `caption: "detail: l1-architecture.yaml"`.

```yaml
figure: {id: l0-context, width: 720}
paper: product.yaml
layout: row
gap: 16
panels:
  - id: users
    title: "Users & Jobs"
    title_italic: false
    frame: dashed
    body:
      - {id: primary, text: "Primary User", role: input}
      - {id: secondary, text: "Secondary User", role: input}
      - {id: admin, text: "Admin / Buyer", role: input}
  - id: surfaces
    title: "Product Surface"
    title_italic: false
    frame: dashed
    body:
      - {id: web, text: "Web UI", role: encoder}
      - {id: mobile, text: "Mobile UI", role: encoder}
      - {id: api, text: "Public API", role: encoder}
  - id: capabilities
    title: "Core Capabilities"
    title_italic: false
    frame: solid
    frame_color: orange.deep
    fill: orange.pale
    body:
      - {id: intake, text: "Data Intake", role: core}
      - {id: engine, text: "Core Engine", role: core, bold: true,
         caption: "detail: l1-architecture.yaml"}
      - {id: deliver, text: "Delivery", role: core}
      - {id: learn, text: "Feedback Loop", role: core}
  - id: platform
    title: "Platform & Dependencies"
    title_italic: false
    frame: dashed
    body:
      - {id: store, text: "Primary Store", role: memory}
      - {id: queue, text: "Queue / Jobs", role: temporal}
      - {id: vendor, text: "Third-party API", role: aux}
      - {id: obs, text: "Observability", role: neutral}
edges:
  - {from: users, to: surfaces, color: grey.deep}
  - {from: surfaces, to: capabilities, color: orange.deep, label: "requests", lw: box}
  - {from: capabilities, to: platform, color: grey.deep, label: "state + calls", lw: box}
```

### Recipe B · L1 layered architecture

Five columns: Clients → Edge → Core Services → State & External. 4–6 core services; the key service is bold and points to L2. Group state and external with `group` to avoid 8 boxes in one column.

```yaml
figure: {id: l1-architecture, width: 720}
paper: product.yaml
layout: row
gap: 14
panels:
  - id: clients
    title: "Clients"
    title_italic: false
    frame: dashed
    body:
      - {id: web, text: "Web Client", role: input}
      - {id: mobile, text: "Mobile Client", role: input}
      - {id: api, text: "Partner API", role: input}
  - id: edge
    title: "Edge & Identity"
    title_italic: false
    frame: dashed
    body:
      - {id: cdn, text: "CDN / cache", role: neutral}
      - {id: gw, text: "API Gateway", role: encoder}
      - {id: auth, text: "Auth & Tenancy", role: encoder}
  - id: services
    title: "Core Services"
    title_italic: false
    frame: solid
    frame_color: orange.deep
    fill: orange.pale
    body:
      - {id: ingest, text: "Ingestion", role: core}
      - {id: query, text: "Query & Answer", role: core, bold: true,
         caption: "detail: l2-pipeline.yaml"}
      - {id: workspace, text: "Workspace", role: core}
      - {id: billing, text: "Billing", role: neutral}
  - id: resources
    title: "State & External"
    title_italic: false
    frame: dashed
    body:
      - group:
          id: state
          title: "Our state"
          title_pos: above
          title_size: 7.0
          frame: region
          gap: 4
          body:
            - {id: pg, text: "Postgres", role: memory}
            - {id: vec, text: "Vector DB", role: memory}
            - {id: obj, text: "Object Store", role: memory}
      - group:
          id: ext
          title: "Third-party"
          title_pos: above
          title_size: 7.0
          frame: region
          gap: 4
          body:
            - {id: llm, text: "LLM Provider", role: aux}
            - {id: oauth, text: "OAuth / Email", role: aux}
edges:
  - {from: clients, to: edge, color: grey.deep}
  - {from: edge, to: services, color: orange.deep, label: "requests", lw: box}
  - {from: services, to: resources, color: grey.deep, label: "read/write · calls", lw: box}
```

### Recipe C · L2 pipeline + failure path

Five columns: Input → Prepare → Core Path → Guardrails → Output. Stack the core steps vertically inside a `group`, with the hard step in bold; put `fallback` in the guardrails column with `dash: true` + `caption: "on low confidence"`. The failure arrow goes from `safety.s` to `fallback.n`, short and not crossing panels.

```yaml
figure: {id: l2-pipeline, width: 720}
paper: product.yaml
layout: row
gap: 12
panels:
  - id: input
    title: "Input"
    title_italic: false
    frame: dashed
    body:
      - {id: request, text: "Request", role: input}
      - {id: context, text: "Tenant context", role: input}
  - id: prepare
    title: "Prepare"
    title_italic: false
    frame: dashed
    body:
      - {id: auth, text: "Auth & quota", role: encoder}
      - {id: rewrite, text: "Normalise input", role: encoder}
  - id: core
    title: "Core Path -> L3"
    title_italic: false
    frame: solid
    frame_color: orange.deep
    fill: orange.pale
    body:
      - group:
          id: steps
          frame: region
          frame_color: orange.deep
          gap: 4
          body:
            - {id: step1, text: "Step 1", role: core}
            - {id: step2, text: "Step 2 (hard part)", role: core, bold: true}
            - {id: step3, text: "Step 3", role: core}
            - {id: step4, text: "Assemble result", role: core}
  - id: guard
    title: "Guardrails"
    title_italic: false
    frame: dashed
    body:
      - {id: check, text: "Policy check", role: temporal}
      - {id: safety, text: "Safety filter", role: temporal}
      - {id: fallback, text: "Fallback result", role: neutral, dash: true,
         caption: "on low confidence"}
  - id: output
    title: "Output"
    title_italic: false
    frame: dashed
    body:
      - {id: result, text: "Result + sources", role: output}
      - {id: feedback, text: "Feedback event", role: output}
edges:
  - {from: input, to: prepare, color: grey.deep}
  - {from: prepare, to: core, color: orange.deep, lw: box}
  - {from: core, to: guard, color: orange.deep, lw: box}
  - {from: guard, to: output, color: grey.deep}
  - {from: safety.s, to: fallback.n, color: red.deep, dash: true, lw: thin}
```

### Recipe D · L3 module detail

Four columns: Interface in → Component (two paths → fuse → Top-k) → Interface out; a separate Risks & SLO column on the right. Place the two paths side by side in a `row`, each flowing down to `fuse.n`, then into `topk`. Use `loss` for the risk column, and write numbers explicitly in labels.

```yaml
figure: {id: l3-detail, width: 720}
paper: product.yaml
layout: row
gap: 10
panels:
  - id: in
    title: "Interface in"
    title_italic: false
    frame: dashed
    body:
      - {id: req, text: "Request object", role: input}
      - {id: filters, text: "Tenant + filters", role: input}
  - id: module
    title: "The Component"
    title_italic: false
    frame: solid
    frame_color: orange.deep
    fill: orange.pale
    body:
      - group:
          id: paths
          frame: region
          frame_color: orange.deep
          body:
            - row:
                gap: 6
                body:
                  - {id: path_a, text: "Path A", role: core}
                  - {id: path_b, text: "Path B", role: core}
      - {id: fuse, text: "Fuse & select", role: core, bold: true}
      - {id: topk, text: "Top-k output", role: core}
  - id: out
    title: "Interface out"
    title_italic: false
    frame: dashed
    body:
      - {id: result, text: "Ranked result", role: output}
      - {id: meta, text: "Scores + provenance", role: output}
  - id: risk
    title: "Risks & SLO"
    title_italic: false
    frame: dashed
    fill: red.pale
    body:
      - {text: "p95 < target", role: loss}
      - {text: "lag < budget", role: loss}
      - {text: "fallback path", role: loss, dash: true}
edges:
  - {from: req.e, to: paths.w, color: black}
  - {from: path_a.s, to: fuse.n, color: orange.deep, lw: box}
  - {from: path_b.s, to: fuse.n, color: orange.deep, lw: box}
  - {from: fuse.s, to: topk.n, color: orange.deep, lw: box}
  - {from: topk.e, to: result.w, color: green.deep}
  - {from: topk.e, to: meta.w, color: green.deep, route: bus, bend: 7}
```

### Recipe E · P phases

Four columns: MVP → V1 → V2 → Not now. One panel per phase, deliverables stacked vertically in body; the last column all uses `dash: true`. Arrows between phases say "which risk was bought down".

```yaml
figure: {id: phases, width: 720}
paper: product.yaml
layout: row
gap: 16
panels:
  - id: mvp
    title: "MVP - weeks 0-8"
    title_italic: false
    frame: dashed
    fill: blue.pale
    body:
      - {id: m1, text: "Thin slice", role: input}
      - {id: m2, text: "Core capability", role: core}
      - {id: m3, text: "Manual eval set", role: neutral}
  - id: v1
    title: "V1 - weeks 9-18"
    title_italic: false
    frame: dashed
    fill: orange.pale
    body:
      - {id: v1a, text: "Multi-tenant", role: encoder}
      - {id: v1b, text: "Quality + feedback", role: core}
      - {id: v1c, text: "Usage billing", role: neutral}
  - id: v2
    title: "V2 - weeks 19-30"
    title_italic: false
    frame: dashed
    fill: green.pale
    body:
      - {id: v2a, text: "Automation", role: core}
      - {id: v2b, text: "Enterprise option", role: encoder}
  - id: later
    title: "Not now"
    title_italic: false
    frame: dashed
    frame_color: grey.mid
    body:
      - {id: n1, text: "Mobile App", role: neutral, dash: true}
      - {id: n2, text: "Marketplace", role: neutral, dash: true}
      - {id: n3, text: "Custom models", role: neutral, dash: true}
edges:
  - {from: mvp, to: v1, label: "value proven", lw: box}
  - {from: v1, to: v2, label: "scale proven", lw: box}
```

## 3. Roles → colors (single source of truth)

| role | Family | Typical use |
|---|---|---|
| `input` | grey | Users, roles, raw input |
| `encoder` | blue | Product surfaces, channels, entry points |
| `core` | orange | Capabilities, services, moat (bold) |
| `memory` | red | State, data stores, caches |
| `temporal` | gold | Async, scheduled, time-indexed |
| `aux` | teal | Third-party, external dependencies |
| `neutral` | grey | Infrastructure, support, commoditized components |
| `output` | green | Outputs, results, predictions, reports |
| `loss` | red | Risk, SLO, blockers, fallback |

Moat = `core` + `bold: true`. Do not invent a new color for the moat; more colors make the diagram fall apart.

Prefer palette rungs for arrow colors: `grey.deep` (normal flow), `orange.deep` (core path), `red.deep` (failure/fallback), `green.deep` (output). Role names like `color: core` also work, but palette names are more intuitive when consistent across levels.

## 4. Edge routing

- **Primary path**: left to right, `lw: box`, no detours.
- **Feedback**: right to left, `dash: true` + `lw: thin`, along the bottom or top, not crossing middle panels.
- **Failure**: down/sideways from the trigger point, `color: red.deep`, short, with a trigger-condition caption.
- **Multiple lines sharing a corridor**: `route: bus` + `bend: 6..9` so lines run side by side instead of overlapping.
- **Using ports**: `from: safety.s, to: fallback.n` explicitly means "exit bottom, enter top" — more stable than `auto`. Especially useful across panels.
- **Do not** let arrows pass through text in the middle of boxes; the engine tries to route around, but bad panel order can prevent it. Adjust panel order first.

## 5. How to write the caption

Template:

> `\textbf{<one-sentence conclusion>.} <one-sentence explanation>. The bold <role> is detailed at <next-level file>.`

Example:

```yaml
caption: >-
  \textbf{Each phase buys down one risk.} The MVP proves the core value on one
  thin slice; V1 proves it survives real tenants; V2 proves it scales. The last
  column is out of scope on purpose.
```

Rules:

- The first sentence must be a **conclusion**, not a description ("four services" is a description; "four services share one state layer" is a conclusion).
- The second sentence explains **why it is split this way**.
- If the diagram has a drill-down, the last sentence points to where the bold box is detailed.
- Do not repeat the box text in the caption.

## 6. Legend

- List only line styles and colors that actually appear in the diagram; extra entries trigger `legend-unused-entry` from the engine.
- 4–6 items is ideal: one flow, one core path, one dashed/fallback, a few swatches.
- `kind: arrow` for lines with arrowheads, `swatch` for color blocks, `dashed` for dashed lines.
- Legend position defaults to bottom-left (`corner: sw`); if the diagram and legend collide, switch to `se` / `ne`.

## 7. Checklist for adapting a template

- [ ] Change `figure.id` to the current level (`l0-context` / `l1-architecture` / ...)
- [ ] Keep `paper: product.yaml`; do not delete it
- [ ] Only change `text` / `role` / `bold` / `caption` / `edges`; do not touch `layout` at first
- [ ] Exactly one moat/hard step, and it is bold
- [ ] Failure paths have a name and a trigger condition
- [ ] Every drill-down box has `caption: "detail: ..."`
- [ ] Labels are phrases, not sentences; at most two lines per box
- [ ] Save the file as UTF-8 without BOM
- [ ] After editing, run `check_levels.py`, then render

## 8. Common engine errors

| Error/symptom | Cause | Fix |
|---|---|---|
| Canvas suddenly smaller, font becomes Times | YAML has a BOM, `figure` was not read | Re-save as UTF-8 without BOM |
| `paper file not found` | spec not in the same directory, or key written as `product:` | Use `paper: product.yaml`, put the file in the same directory |
| Text overflow | label too long / canvas too narrow | Shorten labels, split the diagram; do not shrink fonts |
| Arrows cross boxes | panel order or ports wrong | Adjust panel order; use `.s`/`.n` ports; try `route: bus` |
| `legend-unused-entry` | legend lists an unused line style | Remove that entry |
| `unexplained-line-style` | dashed/colored line used but missing from legend | Add a legend item |
| Boxes squashed/stretched | `col` aligns by widest, `row` aligns by tallest | This is the engine's alignment strategy; split groups or use `row` |
| `no-real-content` | check for paper figures | Ignore for product diagrams; the render script filters it by default |

## 9. Don't

- Do not hand-write SVG coordinates; use the spec.
- Do not use gradients, shadows, or five line weights; the more a product diagram looks like a "default PPT template", the better.
- Do not put 8 colors in one diagram; the role table is enough.
- Do not treat YAML as Word layout; one sentence per box, details go in caption or the next level.
- Do not invent another layout or style; product roadmaps and paper figures share the same `house-style` and engine.
