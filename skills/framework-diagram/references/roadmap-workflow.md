# Layered product roadmap (coarse to fine) workflow

Use this file when the user wants a **multi-level, cross-figure consistent product
technical narrative** (a new product/solution set from overview to modules, at least
L0+L1); for a single figure return to the main SKILL.md general workflow.

This is not "one more architecture diagram"; it turns a product discussion into a
**drillable, reviewable, hand-over-ready** chain of figures: each layer answers one
question, the upper layer points to the next with a bold box, and the same concept
keeps the same name and colour in every layer.

> **Windows note: every `.yaml` must be saved as UTF-8 without BOM.** A BOM makes the
> engine read the first key as unknown and silently fall back to the paper default canvas
> (Times + two-column width), changing the figure shape for no obvious reason.
> `check_levels.py` reports a BOM directly as an error. Rendering uses the same `scripts/`
> as the rest of this skill; `$SKILL` is the framework-diagram skill root.

## 1. Read before starting

In order, do not work from memory:

1. [product-contract.md](product-contract.md) — kickoff interview: ask 9 questions first so audience/boundaries are not discovered after drawing.
2. [level-model.md](level-model.md) — what each layer answers, box budgets, when to stop drilling down.
3. [spec-recipes.md](spec-recipes.md) — copyable layout recipes, semantic role mapping, spec syntax quick reference.
4. [product-audit.md](product-audit.md) — product-perspective audit checklist after rendering (things the engine cannot check).

For deeper spec syntax read [spec-language.md](spec-language.md) in this same references
directory. Do not hand-write a spec before reading `spec-recipes.md`. Style is identical to
paper figures (references/house-style.md).

## 2. Workflow (7 steps)

### Step 0 · Collect context

Decide whether this is a new or existing project:

- **New project / verbal idea only**: ask the 9 questions in `product-contract.md` all at once, do not squeeze them out. At minimum: audience, one-sentence product definition, users, 3–5 capabilities, moat, technical constraints, what MVP does not do.
- **Existing repo/docs**: read README, architecture docs, `package.json`/`pyproject.toml`, deployment configs first; fill in what can be inferred and ask only what cannot (e.g. "who is this figure for", "which part is the differentiation").

Audience sets the abstraction level: investors get L0+L1; engineering gets L1+L2 (+ key L3); customers get L0.

### Step 1 · Write `product.yaml` (global semantics, once)

Copy [../templates/product.yaml](../templates/product.yaml). It defines fonts, canvas
semantics and the **role→colour** map for the whole set. Key point: the file is named
`product.yaml`, but every layer spec references it as `paper: product.yaml` (the engine's
shared-style key is called `paper`).

Fixed role mapping:

| Product concept | role | Colour family |
|---|---|---|
| Users / actors | `input` | grey |
| Product surfaces / channels | `encoder` | blue |
| Capabilities / services / moat | `core` | orange |
| State / data stores | `memory` | red |
| Async / scheduled / time-indexed | `temporal` | gold |
| Third-party / external dependencies | `aux` | teal |
| Infrastructure / support | `neutral` | grey |
| Outputs / results | `output` | green |
| Risks / SLOs / blockers | `loss` | red |

The moat is not a new colour: use `core` + `bold: true`, explained in the caption.
**Do not** invent colours per figure; cross-layer consistency depends on this one file.

### Step 2 · Write `roadmap.yaml` (layer index)

This is an index for humans and scripts, not an engine input. Format in [../templates/roadmap.yaml](../templates/roadmap.yaml):

```yaml
title: "Product technical roadmap"
one_liner: "One sentence: what the product is, for whom, why it is different."
levels:
  - id: L0
    kind: zoom
    title: "Product overview"
    spec: l0-context.yaml
    claim: "One-sentence conclusion per layer; reading it tells what the figure argues."
    parent: null
    zoom_into: [engine]
  - id: L1
    kind: zoom
    spec: l1-architecture.yaml
    claim: "..."
    parent: {level: L0, id: engine}
    zoom_into: [query]
```

Rules:

- The `kind: zoom` drill-down chain has **exactly one root** (`parent: null`).
- `kind: phases` is an orthogonal phase view and may be its own root; at most one phase line per product.
- The `id` in `parent: {level, id}` must be a real node id in the parent layer.
- `zoom_into` lists nodes in this layer expanded by the next layer. Parent nodes carry `caption: "detail: L1-architecture.yaml"` so readers know where details live.
- Every layer needs a `claim`. A figure without a claim is an illustration, not an argument.

### Step 3 · Generate layer specs from templates

Copy templates (from `../templates/`), replace labels, keep the structure:

| Layer | Template | Question answered | Box budget |
|---|---|---|---|
| L0 | `templates/l0-context.yaml` | Who uses it, what it touches, which capability creates value, what it depends on | ≤ 20 |
| L1 | `templates/l1-architecture.yaml` | Which services exist, who calls whom, where state lives | ≤ 18 |
| L2 | `templates/l2-pipeline.yaml` | How one key subsystem runs inside, where failures go | ≤ 16 |
| L3 | `templates/l3-detail.yaml` | Interfaces, components, hard steps, numbers of one module | ≤ 14 |
| P | `templates/phases.yaml` | What comes first, which risk each phase buys down, what is out of scope | ≤ 28 |

L2/L3 do not need boxes for everything. Expand only **contested or risky** parts:
build-vs-buy, model selection, latency budget, data contracts. Typically one product has
1 L2 and at most 2–3 L3s.

When editing change only: `text` (label), `role` (semantic colour), `bold` (moat/hard
step), `caption` (drill-down hint or footnote), `edges` (relations). Do not change
`width` unless a wider canvas is really needed.

### Step 4 · Cross-layer check (check before rendering)

```powershell
python "$SKILL\scripts\check_levels.py" "<project>\roadmap.yaml"
```

Checks: parent nodes exist, every `zoom_into` has a child figure, same concept same
colour, per-layer box budget, specs build, BOM. **Proceed to rendering only at 0 errors.**
WARNs are design advice; judge each one, do not blindly ignore them.
To write a level index without file links use `--index <path>`; rendering in the next step
writes `out/index.md` with SVG/PDF/PNG/PPTX links.

### Step 5 · Batch render

```powershell
python "$SKILL\scripts\render_roadmap.py" "<project>\roadmap.yaml" --out "<project>\out"
```

Default exports `svg,pdf,png,pptx`, one file per layer, plus `out/index.md`. Re-render one
layer only: `--only L2`. Higher resolution: `--dpi 300`. Only PDF+SVG: `--formats svg,pdf`.

The two paper-only `validate.py` notes (`no-real-content`, `unconnected`) are filtered
out by default; they mean nothing for product figures. `--raw-validate` shows everything.

### Step 6 · Review (engine + product + visual)

1. **Engine audit**: fix every remaining `error`; judge every `WARN` (validate.py checks text overflow, overlap, in-box blank space, palette, etc.).
2. **Product audit**: walk through [product-audit.md](product-audit.md): one argument per layer? does drill-down start from a bold box? are failure paths and boundaries shown? is "what we do not do" kept on the figure?
3. **Visual review (required)**: follow [vision-check.md](vision-check.md) — read the rendered PNG yourself if the model can read images; if not, **must delegate** to a `subagent_type=general` vision subagent, list all issues at once then fix. Focus on text overflow, arrows over boxes, legend vs line styles, same concept different colours across layers, unbalanced whitespace.

### Step 7 · Deliver

A full render also produces a **top-to-bottom vertical overview**: all layers placed on
one canvas in `roadmap.yaml` order, each with layer id, title and claim. Show
`out/overview.png` first, then the per-layer editable files; default also includes vector
SVG and single-page PDF. With custom formats the overview SVG is always generated, PNG/PDF
follow the chosen formats. `--only` partial renders do not refresh the overview; do one
full render before delivery and check the last layer is fully visible.

```
<project>/
├── product.yaml            # global semantics (written once)
├── roadmap.yaml            # layer index + claim per layer
├── l0-context.yaml         # L0 spec
├── l1-architecture.yaml    # L1 spec
├── l2-<subsystem>.yaml     # L2 spec (multiple allowed)
├── l3-<module>.yaml        # L3 spec (optional)
├── phases.yaml             # phases (optional)
└── out/
    ├── L0.svg / .pdf / .png / .pptx
    ├── L1.* ...
    └── index.md            # claim per layer + file links
```

State in delivery: which figure is for whom, which is the moat, which is the phases; and
that the PPTX is editable by hand but **stop rendering after hand edits** (it would
overwrite), then audit the edited file with this skill's `scripts/audit_pptx.py` /
`scripts/audit_pdf.py`.

## 3. Five hard rules

1. **One claim per layer.** Write a one-sentence conclusion before drawing. A reader who only reads titles and captions gets the argument.
2. **Same name, same colour.** The same concept keeps the same label and role in every layer. Renaming is changing semantics: change globally or do not. `check_levels.py` catches "same concept, different colour" and "same concept, different name".
3. **Every drill-down has an entry.** Parent layer has a bold box + `caption: "detail: ..."`, child layer points back with `parent`, both registered in `roadmap.yaml`. A drill-down without an entry is hidden.
4. **Interfaces first, then failure paths, then vendors.** L3 states input/output contracts and hard steps first, then `fallback` branches, and specific vendors/models last. Reversed, the figure becomes a shopping list.
5. **Stop drilling when it no longer changes decisions.** At most 4 layers (L0–L3). Below that is code and interface docs, not a roadmap. The phase view (P) reuses the same role colours, no separate palette.

## 4. Common failures and fixes

| Symptom | Fix |
|---|---|
| Text overflow / truncated | Shorten labels; use a wider canvas; split into two figures. **Do not** shrink type |
| Arrow through modules | Reorder panels; move feedback loops to the bottom; route with `route: bus` |
| Too many boxes in a layer, blurry figure | Split the figure, do not shrink type; push details down a layer |
| Same concept, two colours | Return to `product.yaml` and use the unified role; do not override `fill` temporarily |
| Wide banner that does not look like a slide | Product roadmaps are banners by default; for 16:9 add whitespace via `figure.height`, or wrap into two rows |
| `no-real-content` / `unconnected` | Paper-only notes, filtered by default for product figures; do not add fake images for them |
| Rendered type size / canvas suddenly changed | Almost certainly a YAML BOM; re-save as UTF-8 without BOM |
| PPTX overwritten after hand edits | Stop rendering after hand edits; audit with this skill's `scripts/audit_pptx.py` |
| Child figure cannot point to parent node | Check `parent.id` is a real parent node id; check `zoom_into` is registered on both sides |

## 5. Pre-delivery checklist

- [ ] Every layer in `roadmap.yaml` has a `claim`, and there is exactly one zoom root
- [ ] Every `zoom_into` has a child figure, and the parent layer has a `detail:` caption
- [ ] Same concept keeps the same label and colour family
- [ ] Per-layer box counts are within budget; split the figure if over
- [ ] `check_levels.py` 0 errors
- [ ] `render_roadmap.py` rendered every layer successfully
- [ ] Engine errors = 0; every WARN judged
- [ ] The rendered PNGs were reviewed (or delegated per references/vision-check.md)
- [ ] `out/index.md` has complete links
- [ ] Delivery says: which figure is for whom, where the moat is, how to read the phases
