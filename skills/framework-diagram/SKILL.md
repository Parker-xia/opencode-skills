---
name: framework-diagram
description: >-
  Unified framework / roadmap diagram skill. Draws publication-grade paper figures
  (architecture, pipeline, framework, method overview, teaser, module zoom-in,
  attention/token, study/taxonomy) and research or product technical roadmaps
  (technical roadmap, research framework, scheme schematic, product L0-L3
  layered roadmap + P phases), all in one house style: a deterministic layout
  engine whose palette, typography and geometry were measured out of 349
  published CVPR/ICCV/ECCV/AAAI figure PDFs; exports SVG/PDF/PNG/PPTX/VSDX/EMF,
  audits the result against an anti-AI-look checklist, checks every symbol is
  defined, and audits hand-edited PPTX / exported PDF with --fix. Works from a
  paper section, an abstract, a method description, a PyTorch nn.Module source
  tree, or an mmengine/mmdet `model = dict(...)` config — draw from code or
  from paper content. Also covers system architecture / composition diagrams
  (e.g. designing an agent system, NVIDIA GPU system composition) and diagram
  visual review. Triggers: architecture diagram, pipeline diagram, framework
  figure, method figure, teaser, module figure, Visio-editable figure, technical
  roadmap, research framework, scheme schematic, diagram check, redraw figure,
  review the rendered figure, product technical roadmap, product architecture
  diagram, product framework, layer architecture, module breakdown diagram, MVP
  phases, and Chinese triggers 顶会论文配图、框架图、流程图、pipeline图、方法图、
  teaser图、网络结构图、模型架构图、科研绘图、论文示意图、Visio可编辑图、画技术路线图、
  画框架图、画示意图、图表诊断、图重合、图有空白、文字和图标重合、图稿自检、重排图表布局、
  检查图稿、重画图、看图、图对不对、图稿复核、视觉检查、渲染好了看看、检查一下图、
  我画完图了帮我看看、无视觉模型画图、产品技术路线图、产品架构图、由粗到细、新产品拆解、
  产品方案图、系统架构图、分层架构图、模块拆解图、技术方案汇报图、MVP 分期规划图。
  Do not use for data plots — bar charts, curves, heatmaps, scatter and ablation
  plots belong in matplotlib/seaborn; not for biomedical graphical abstracts; not
  for PRDs (use living-spec).
---

# framework-diagram — unified framework / roadmap router

> **Local install note (opencode, Windows).** The skill root is the folder that
> contains this file. Run every `scripts/...` command with that folder as the
> working directory (e.g. `workdir` in the bash tool), otherwise relative paths
> fail. `python` is usable directly (`python3` is a shim that forwards to it);
> Inkscape is installed, so `-f pdf,png` work. All paths in the references are
> relative to this same root.
>
> **Windows note: every `.yaml` must be saved as UTF-8 without BOM.** A BOM
> makes the engine read the first key as unknown and silently fall back to the
> paper default canvas (Times + two-column width), so the figure changes shape
> for no obvious reason. `check_levels.py` reports a BOM as an error.

The engine is deterministic: you write **what goes where in what order**, and
`scripts/cvprfig` computes geometry in final rendered points. Do not hand-write
SVG coordinates and do not draw with an image model — both produce the generic
"AI look" this skill exists to prevent. Paper figures, research technical
roadmaps and product layered roadmaps all share this one engine and this one
house style; there is no second style.

Read the referenced files as directed below; do not work from memory of this file.

## 0. Scope and routing

| Request | Route |
|---|---|
| Paper architecture / pipeline / framework / teaser / module / attention figure | Step 1 → Template table A |
| Research technical roadmap / research framework / scheme schematic / grant or report figure | Step 1 → Template table A (`pipeline-4stage`, `framework-with-io`, `study-overview`, ...) + layout selection |
| Product technical roadmap (L0–L3 layers + optional P phases), a multi-level set | Step 1 → §4 layered roadmap branch ([references/roadmap-workflow.md](references/roadmap-workflow.md)) |
| Draw from PyTorch nn.Module / mmengine / mmdet code or config | Step 1 → §2b |
| System framework diagram (e.g. design an agent system, NVIDIA GPU system) | Read §0b — first confirm composition view vs internal function / data-flow view |
| Modify / redraw an existing figure, or "diagnose / check / visually review the figure" | Light flow §1 |
| Make PPTX editable / audit after hand edits / export PDF | §5 |
| Bar chart, curve, heatmap, scatter, ablation table, radar | Not this skill → matplotlib/seaborn |
| Biomedical journal graphical abstract | Not this skill |
| Write a PRD, requirements doc or acceptance criteria | Not this skill → living-spec |

## 0b. First ask "what do the boxes stand for + what do the arrows mean", then pick the diagram type (hard rule, never guess)

"Framework diagram / roadmap / schematic" only says "boxes and arrows"; it does
not say **what the boxes represent or what the lines mean**. The same sentence
"draw a framework diagram of photon-counting CT" can mean a physical imaging
chain, a reconstruction algorithm, a research roadmap, a product or system
architecture, a taxonomy of methods, or a clinical workflow.
**Do not offer the jargon labels "method framework / research roadmap / product
framework" as the first question — users often cannot tell them apart.** Ask two
questions the user can always answer, then classify yourself.

**Question 1 · What do the boxes represent? (whose components are being decomposed)**

| Boxes are | Typical context / example | Routes to |
|---|---|---|
| Algorithm / method modules | How data is processed step by step; the method argued in a paper. E.g. photon-counting CT: correction → binning → reconstruction → material decomposition; RAG: retriever → rerank → LLM | Method framework figure (paper figure) → Template table A |
| Physical system / hardware parts | Which parts a device consists of and how signals travel. E.g. X-ray tube → detector → readout → reconstruction computer | System composition figure → Template table A (`pipeline-4stage`, `framework-with-io`, ...) |
| System components / services / technical modules | Designing an agent system or software system: **what technologies/subsystems it consists of and who depends on whom**. E.g. Planner/Orchestrator → LLM/Tools/Memory → vector DB/external API | First distinguish **system composition view** (which blocks make it up, like the GPU five-part decomposition) vs **internal function / data-flow view** (how it works inside, like SM/L2/HBM); see alignment.md. Composition view → system composition figure; software call chain → `templates/system-architecture.yaml` |
| Research tasks / stages | Steps of a research project, deliverables per step, milestones, feedback. E.g. detector modelling → correction → reconstruction → clinical validation | Research technical roadmap → Template table A + layout selection |
| Product / software system users, apps, services, data | Multiple levels for different audiences, with what to build first. E.g. L0 user/UI → capability → data/dependency; L1 expands key services | Product framework / roadmap (L0–L3, +P phases) → §4 |
| Method / approach categories in a field | How a survey classifies methods. E.g. correction / reconstruction / material-decomposition method tree | Taxonomy figure → `templates/taxonomy.yaml` |
| Clinical / business / data-processing steps | End-to-end workflow and system interfaces. E.g. scan → acquisition → reconstruction → viewing → report | Flow / schematic → Template table A |

**Question 2 · What do the lines mean?**

1. Data flow / processing order (output of one step feeds the next)
2. Call / dependency / support (who calls or supports whom)
3. Time order / milestones / feedback loops (first…then…finally)
4. Classification / membership (what belongs to which class)
5. Zoom-down (a box in the parent layer expands in the next layer)

**Ask with the `question` tool like this (copy the options, with examples):**

Question 1 · header "What do the boxes in the figure stand for":

1. **Algorithm / method modules** (data processed step by step; e.g. correction → binning → reconstruction → material decomposition)
2. **Hardware parts of a device / system** (which parts it consists of, how signals travel; e.g. X-ray tube → detector → readout → reconstruction computer)
3. **System components / services / technical modules** (what technologies/subsystems it consists of, who depends on whom; e.g. agent Planner → Orchestrator → LLM/Tools/Memory)
4. **Research tasks / stages** (project steps, deliverables per step, milestones; e.g. modelling → correction → reconstruction → clinical validation)
5. **Product users / apps / services / data** (can be split into L0–L3 for different audiences; e.g. user → capability → data)
6. **Method categories in a field** (how a survey classifies methods)
7. **Workflow steps** (end-to-end workflow, e.g. scan → reconstruction → viewing → report)
8. **Other / not sure** (describe the purpose in one sentence or paste a reference figure; I classify and confirm with you)

**If Question 1 lands on "system components / services / technical modules" (or the user says "a framework diagram of XX system"), you MUST ask one follow-up:**

Follow-up · header "Which layer of the system framework do you want":

1. **What the system is made of (composition / engineering-boundary view)** (parts and their dependencies/containment; e.g. GPU system five parts — GPU chip & memory, graphics card & power/cooling, host & interconnect topology, driver & CUDA software stack, OS & scheduling/monitoring)
2. **How the system works inside (function / data-flow view)** (internal functional modules and scheduling/data flow; e.g. GPU internals: front-end scheduling → SM/CUDA/Tensor Cores → L2/memory → NVLink)
3. **Both / not sure** (default to the composition view first, then drill into one component as a function-view figure if needed)

> Composition view groups by physical / engineering boundary (hardware → software stack → platform/OS); arrows = containment/support/call/interconnect.
> Function view groups by processing pipeline (front-end → compute → memory → interconnect); arrows = scheduling/data flow. **Do not default to a call-chain template just because `system-architecture.yaml` was used.** See references/alignment.md.

Question 2 · header "What do the lines represent":

1. **Data flow / processing order** (output of one step feeds the next)
2. **Call / dependency / support** (who calls or supports whom)
3. **Time order / milestones / feedback** (first…then…finally, including feedback loops)
4. **Classification / membership** (what belongs to which class)
5. **Zoom-down** (a parent-layer box expands in the next layer)

**Mapping (boxes × lines → diagram type / route):**

| Boxes | Lines | Diagram type | Route |
|---|---|---|---|
| Algorithm modules | Data flow / call | Method framework / paper figure | Template table A |
| Hardware parts | Signal / physical data flow | System composition figure | Template table A |
| System components (composition view) | Containment / support / call / interconnect | System composition figure | See alignment.md "system composition view"; GPU five-part example |
| System internal functional modules (function view) | Scheduling / data flow / memory access | Internal function / data-flow figure (microarchitecture) | Template table A (`pipeline-4stage`, `framework-with-io`, ...) |
| Software system components / services / modules | Call / dependency / data flow | System architecture / dependency figure | `templates/system-architecture.yaml` |
| Research tasks / stages | Time order / milestones / feedback | Research technical roadmap | Template table A (`pipeline-4stage`, `framework-with-io`, `study-overview`) + layout selection |
| Product users/apps/services/data | Call dependency + zoom-down (+ phases) | Product framework / roadmap (L0–L3, +P) | §4 layered roadmap branch (references/roadmap-workflow.md) |
| Method categories | Classification | Taxonomy figure | `templates/taxonomy.yaml` |
| Workflow steps | Workflow order | Flow / schematic | Template table A (`pipeline-4stage`, `wrapped-pipeline`) |

If the user already supplied paper text / code / product docs that clearly
classify, do not force the question: state the classification in your reply
(what the boxes are, what the lines are, which diagram type follows) and add
"tell me if it is not this one".

Takeaway: **do not ask "which kind of diagram do you want"; ask "what do the
boxes stand for and what do the arrows mean", plus "system diagram: composition
view or internal function/data-flow view". The diagram type is a consequence of
those answers.**

## 1. Workflow (tiered)

### Light flow — modify an existing figure / redraw / diagnose or review only / user tweaks

1. **Duplicate check first** (hard rule, see [references/alignment.md](references/alignment.md) section 0): check for a same-name SVG/PNG in the same directory modified within 24h, a DESIGN.md design-intent entry, an existing version number. If any hits, ask via `question` "keep editing or start over" first; **never redraw directly**.
2. Read the existing spec and design intent; change only what the user asked for; do not silently re-layout or restyle.
3. Edit spec → re-render → self-check (Step 5) → visual review (Step 6) → collect all feedback at once (Step 7).

### Full flow — first time drawing a new figure (or a layered set)

### Step 1 · Align before drawing (do not skip)

1. Always read [static/core/stance.md](static/core/stance.md) (the non-negotiables and the "machine-generated tell" list this engine suppresses) and [static/core/contract.md](static/core/contract.md) (the 8 questions to answer before drawing, including the symbol table).
2. Read [references/alignment.md](references/alignment.md): duplicate check, requirement confirmation, layout decision tree, 9 interview questions for product layered figures.
3. State the alignment result in your reply (one-sentence claim / diagram type / semantic colours / canvas ratio / real image slots / symbol table / who will hand-edit the PPTX). If the user gave paper text or code, derive it from there and restate in 2–3 lines so corrections are cheap; ask only when two readings would produce materially different figures.
4. Before the first draw, ask any still-missing requirement items in ONE `question` call; **never "user says one thing, you draw one thing"**. Classify the diagram type per §0b (Question 1 = boxes, Question 2 = lines); do not throw the three jargon labels at the user.

### Step 2 · Pick a template

Load [references/archetypes.md](references/archetypes.md), then copy the closest file from `templates/` and edit it.
Starting from a blank spec both wastes effort and loses the proportions that make the archetype work.

**Table A · Paper / research diagram types**

| Diagram type (question answered) | Template |
|---|---|
| Paradigm comparison, page-1 teaser | `templates/teaser-comparison.yaml` |
| Multi-stage pipeline / technical roadmap main line | `templates/pipeline-4stage.yaml` |
| Module zoom-in with tensor shapes | `templates/module-detail.yaml` |
| Token / attention pattern | `templates/attention-tokens.yaml` |
| Recurrent or streaming system | `templates/streaming-worldmodel.yaml` |
| Two-branch, teacher–student, contrastive learning | `templates/dual-branch.yaml` |
| Adapter / gate / "we only train this part" | `templates/gated-module.yaml` |
| Real inputs left, predictions right framework | `templates/framework-with-io.yaml` |
| System architecture / dependency: which technical components exist and who depends on whom (e.g. agent system design) | `templates/system-architecture.yaml` |
| Surround cameras / multi-view perception | `templates/surroundview-pipeline.yaml` |
| Which parameters train, which are frozen | `templates/trainable-frozen.yaml` |
| Cross-modal distillation, teacher–student | `templates/teacher-student.yaml` |
| Single-row pipeline that is too long | `templates/wrapped-pipeline.yaml` |
| Blind-spot teaser: what the standard metric cannot see | `templates/blindspot-teaser.yaml` |
| Shape of an empirical study | `templates/study-overview.yaml` |
| Controlled 2×2 counterfactual / ablation | `templates/factorial-2x2.yaml` |
| Where this work sits in the field | `templates/taxonomy.yaml` |

**Table B · Layered product roadmap** (with §4; templates carry L/P prefixes)

| Layer | Template | Question answered | Box budget |
|---|---|---|---|
| L0 | `templates/l0-context.yaml` | Who uses it, what it touches, which capability creates value, what it depends on | ≤ 20 |
| L1 | `templates/l1-architecture.yaml` | Which services exist, who calls whom, where state lives | ≤ 18 |
| L2 | `templates/l2-pipeline.yaml` | How one key subsystem runs inside, where failures go | ≤ 16 |
| L3 | `templates/l3-detail.yaml` | Interfaces, components, hard steps, numbers of one module | ≤ 14 |
| P | `templates/phases.yaml` | What comes first, which risk each phase buys down, what is out of scope | ≤ 28 |

### Step 2b · Drawing from code

When the user points at a model implementation, draft the spec from source rather than from a reading of it:

```bash
# PyTorch package -- parsed only, never imported or executed
python scripts/from_code.py path/to/models/ --list
python scripts/from_code.py path/to/models/ --model MyNet -o fig.yaml

# mmengine / mmdet / mmdet3d config -- usually the better source, names each stage and its channel widths in pipeline order
python scripts/from_code.py configs/model.py --mm -o fig.yaml
```

The output is a **first draft**: modules, order and branch structure are roughly
right and it has been reshaped to fit the column (the command prints what it
dropped or abbreviated). Treat it as a starting point, not the answer: rename
boxes to the names the paper uses; delete modules the paper does not discuss
(the corpus median framework figure has 11 boxes; a faithful 30-module dump is
unreadable); attach real `src:` crops to input/output slots; check arrows
against `forward`. Then continue at Step 3.

### Step 3 · Write the spec

Read [references/spec-language.md](references/spec-language.md) for the full grammar; read
[references/house-style.md](references/house-style.md) for colours, sizes and stroke weights; read
[references/corpus-report.md](references/corpus-report.md) when the user asks why something looks the way it does
(measurement audit of 349 published figure PDFs); read [references/case-studies.md](references/case-studies.md)
when matching a named paper's figures.

Working rules:

- one `id` per element, named after the concept, not the position;
- write `role:` first and reach for `fill:` only when no role fits;
- let the engine size boxes from their text; set `w`/`h` only for image slots, slabs and deliberate emphasis;
- include real content: 57% of framework figures in the corpus embed rasters, two thirds with inputs at the far left and predictions at the far right (`shape: image`, `imagegrid`, `cameraring`);
- keep `image` slots as placeholders until the user supplies real crops — never invent a result render, never pass off a crop from another paper as your own;
- keep labels to noun phrases of six words or fewer;
- **write every variable as maths** — `"BEV features $z_{1:4}$"`, `"$\tilde c_s$"`, `"$\times L$"` — so it is italic exactly as in the text; fill in `symbols:` and `caption:` (or `caption_tex: sec/3_method.tex#fig:label`) from the contract, see [references/symbols-and-captions.md](references/symbols-and-captions.md);
- several figures in one paper share a `paper.yaml` (`paper: paper.yaml`) holding role colours and the symbol table, so they cannot drift;
- align with `align_x: other` / `align_y: other`, not with hand-measured spacers;
- never use web-UI colours (Tailwind, Material, Bootstrap) — fills are pale Office tints, outlines black, saturated colour only on arrows and labels.

### Step 4 · Render

```bash
python scripts/render.py spec.yaml -o out/overview -f svg,pdf,png,vsdx,pptx --dpi 600
```

`svg`, `vsdx` and `pptx` need no external tool; `pdf`, `png`, `tiff` and `emf`
use whichever of Inkscape / LibreOffice / rsvg-convert / cairosvg / ImageMagick
is installed, reporting which one it used and skipping cleanly when none is.
Rasters are taken from the PDF and the produced pixel size is checked against
`--dpi` (some converters silently emit a 96 dpi screenshot). Use 600 dpi for
camera-ready, 1200 for a poster.

Read the render report: canvas size, node/edge counts, how many PPTX arrows are
glued connectors, and the **effective point size** after scaling to the column.
Body labels are 7.5 pt, stage titles 8.5 pt; under 6.0 pt is a failure,
6.0–6.5 pt a warning, module names stay at 7.0 pt or more. To make everything
bigger set `figure: {type_scale: 1.1}` and re-render; **never** enlarge labels
one by one in PowerPoint. The PDF is written losslessly (LibreOffice with no
downsampling) and audited automatically when PyMuPDF is installed.

For layered batch rendering use `render_roadmap.py` in §4. For later hand
editing read [references/visio-workflow.md](references/visio-workflow.md);
generate the drag-and-drop module palette once per project with
`python scripts/make_stencil.py -o templates/stencil -f vsdx,pptx`.

### Step 5 · Self-check — required before delivering

**a) Engine audit (required):**

```bash
python scripts/validate.py spec.yaml --svg out/overview.svg
```

Fix every `FAIL`; fix or justify every `WARN`. Beyond legibility and palette it
checks: every symbol is defined (`undefined-symbol`, `symbol-not-in-caption`),
legend and figure agree both ways (`legend-unused-entry`, `unexplained-line-style`),
no bent arrow ends too close to its last bend (`short-final-segment`), wires do
not share a corridor, no arrow runs through text, embedded pictures carry 600
ppi at print size, no web-UI default colours (`ai-palette`), text overflow,
element overlap, >30% horizontal blank space in a box, icon–text overlap.

**b) Eye pass**: follow [references/anti-ai-checklist.md](references/anti-ai-checklist.md) — squint test, trace one path, cover the caption, convert to greyscale.

**c) Extra geometry check for hand-written / external SVGs**: engine output is governed by `validate.py`; for a hand-edited or externally generated SVG run `scripts/check_diag.js` for the same overflow/overlap/blank checks (estimation rules in [references/vision-check.md](references/vision-check.md) appendix).

**d) Layered sets**: run `check_levels.py` before rendering (§4), only proceed at 0 errors.

### Step 6 · Visual review — required, cannot be replaced by text diagnostics

Text geometry diagnostics only prove "no overflow / no overlap"; they cannot
prove "looks good, wording right, arrows point correctly". After rendering the
PNG you **must** do a visual review per [references/vision-check.md](references/vision-check.md):

- If the current model can read PNGs (Read image succeeds): read it and check the 6-item list yourself;
- If the current model cannot read images (Read PNG errors / unsupported): **must delegate** to a `subagent_type=general` vision reviewer; never skip and never substitute "text geometry check 0 hits"; delegation prompt template is in the reference;
- The review must **list all issues in one pass** (index → location → issue → suggestion); fix, re-render and re-review until 0 issues;
- If the model has no vision and the user does not request delegation, state explicitly "current model has no vision; the figure needs a human eye check".

### Step 7 · Deliver + collect all feedback at once

Deliver per [references/latex-integration.md](references/latex-integration.md) (paper figures):

- the `\begin{figure*}` block (`width=\linewidth`);
- a caption that states the claim, names the parts, explains the colours and **defines every symbol the figure shows** in reading order — then remind the user to recompile and check the page count;
- the spec file alongside the PDF so the figure can be regenerated;
- an explicit list of `image` slots still holding placeholders;
- the hand-over rule in one line: once the PPTX is hand-edited it becomes the only source — export the PDF from it with `export_pptx.py`, never re-render the spec over it.

After handing over a draft, ask proactively with `question`:

> "Please list all remaining issues in one go (layout / wording / colour / arrows / version) and I will fix them in one round; or reply 'pass'."

Never "user mentions one thing, you change one thing" (real cases: iterative feedback edited the same SVG 56 times). Deliver only when issue count = 0.

## 2. Reference index

| File | When to read |
|---|---|
| [static/core/stance.md](static/core/stance.md) / [contract.md](static/core/contract.md) | Every job at start |
| [references/alignment.md](references/alignment.md) | Alignment: duplicate check, requirements, layout decision tree, interview questions |
| [references/archetypes.md](references/archetypes.md) | Choose a diagram type |
| [references/spec-language.md](references/spec-language.md) | Write a spec |
| [references/house-style.md](references/house-style.md) | Unified style: colours, sizes, stroke weights |
| [references/anti-ai-checklist.md](references/anti-ai-checklist.md) | Self-check |
| [references/vision-check.md](references/vision-check.md) | Visual review (incl. delegation template, check_diag.js estimation rules) |
| [references/symbols-and-captions.md](references/symbols-and-captions.md) | Symbol table and captions |
| [references/roadmap-workflow.md](references/roadmap-workflow.md) | Full layered product roadmap workflow (§4) |
| [references/spec-recipes.md](references/spec-recipes.md) | Layout recipes for product roadmaps |
| [references/product-contract.md](references/product-contract.md) | 9 interview questions for product figures |
| [references/level-model.md](references/level-model.md) | L0–L3 layer responsibilities, box budgets, when to stop drilling down |
| [references/product-audit.md](references/product-audit.md) | Product-perspective audit (what the engine cannot check) |
| [references/corpus-report.md](references/corpus-report.md) | When the user asks "why does it look like this" |
| [references/case-studies.md](references/case-studies.md) | When matching a specific paper's figure |
| [references/after-handover.md](references/after-handover.md) / [app-compatibility.md](references/app-compatibility.md) | After hand-editing PPTX/PDF |
| [references/visio-workflow.md](references/visio-workflow.md) / [latex-integration.md](references/latex-integration.md) | Delivery |

## 3. Style rules (one style for all diagram types)

- Use only `house-style`: pale Office tint fills, black outlines, saturated colour only on arrows/labels/emphasis; no web-UI colours.
- Semantics go through `role:`: the same concept keeps the same name and colour across all figures (including across layers); renaming is changing semantics — either change globally or do not change.
- Type scale: body 7.5 pt, stage titles 8.5 pt, under 6.0 pt is a failure; when too dense, **split the figure or condense wording, never shrink type**.
- Chinese box copy: one noun-phrase title + at most 1–2 short body lines; main pipeline boxes ≤ 4 (if more, merge semantically into a three-stage main line such as "measure → bound → optimise").
- Icon–text horizontal separation: icons left or top-right of the box, text and icon regions fully separated in x; do not put "text + inline schematic" side by side in a narrow box; full-width bars (input/output/footnote) sit at the bottom to remove large blank areas.
- Variables as `$...$`; `symbols:` + `caption:` define every symbol shown.
- Align with `align_x` / `align_y`; wires do not share a corridor, do not cross text, bent-arrow final segments stay long enough.
- System architecture / dependency figures: choose the view first, then group — composition view groups by physical/engineering boundary (hardware → software stack → OS/platform), function view groups by processing pipeline (front-end → compute → memory → interconnect); arrow direction is consistent across the figure and stated in the legend (A → B: A depends on / calls B); each edge expresses only one relation (call / dependency / data flow / async).
- Editing a figure = edit spec → re-render → re-run self-check → visual review, a four-step loop; no hand-written SVG coordinates, no image-model drawing.

## 4. Layered product roadmap branch (coarse to fine)

When the user wants a **multi-level, cross-figure consistent product technical narrative**
(a new product/solution set from overview to modules, at least L0+L1), follow
[references/roadmap-workflow.md](references/roadmap-workflow.md). Summary:

- Write the whole semantic system once in `product.yaml` (fonts / canvas / role→colour
  mapping); each layer spec references it with `paper: product.yaml`;
- Register layers in `roadmap.yaml`: exactly one `kind: zoom` root, optional
  `kind: phases` view as an independent root, every layer needs a `claim`, parent nodes
  carry `caption: "detail: ..."` as the drill-down entry;
- First run `python scripts/check_levels.py "<project>\roadmap.yaml"` (only proceed at 0 errors),
  then `python scripts/render_roadmap.py "<project>\roadmap.yaml" --out "<project>\out"`
  (default exports `svg,pdf,png,pptx` plus a vertical overview `overview.png` and
  `out/index.md`; `--only L2` does not refresh the overview — do one full render before delivery);
- Five hard rules: one claim per layer; same name same colour; every drill-down has an entry;
  interfaces first, then failure path, then vendor; stop drilling when it stops changing
  decisions (max L0–L3);
- Review = engine audit (validate, filtering the two paper-only notes `no-real-content` /
  `unconnected`) + product audit (references/product-audit.md) + visual review (Step 6).

## 5. After hand-editing PPTX / PDF — audit required

When the user returns a hand-edited PPTX or a PDF exported from it, audit what ships,
not the spec. Read [references/after-handover.md](references/after-handover.md):

```bash
python scripts/audit_pptx.py fig.pptx --width 496.8 --spec spec.yaml   # or --ref source.svg
python scripts/audit_pptx.py fig.pptx --width 496.8 --fix fig_fixed.pptx
python scripts/export_pptx.py fig.pptx --width 496.8                   # lossless export, then audits the PDF
python scripts/audit_pdf.py fig.pdf --width 496.8
```

`audit_pptx.py` works on any PPTX (including ones produced by other tools). Pass
the width at which the figure is included in the document. `--fix` writes a copy
and leaves the user's file alone: it switches off theme shadows (LibreOffice draws
them, PowerPoint/Keynote hide them) and re-shifts subscripts LibreOffice would
print detached. Hand the copy back and say what changed. If classes in a render
legend are reported missing, ask whether the full palette is kept on purpose
before deleting entries. Application differences (arrowhead sizes, Keynote
whole-point type, LibreOffice default 300 dpi JPEG) are in
[references/app-compatibility.md](references/app-compatibility.md).

## 6. Revising an existing figure

When the user has a figure to match or fix:

1. read the source PDF's vector content to recover its real palette and sizes — use
   `fitz` (PyMuPDF), documented at the top of [references/house-style.md](references/house-style.md);
2. write a spec that reproduces the structure;
3. change only what the user asked for;
4. self-check and re-render.

Never silently re-layout or recolour a figure the user is happy with.

## 7. Final checklist

- [ ] Duplicate check done (no same-name output within 24h, or user confirmed redraw)
- [ ] Requirement items confirmed; layout matches content; main pipeline boxes ≤ 4 (layer budgets for layered figures)
- [ ] Spec started from a template; semantics via `role`; variables as maths; symbol table and caption filled
- [ ] `validate.py` 0 FAIL (every WARN addressed), hand-written / external SVG also ran `check_diag.js`
- [ ] Layered: `check_levels.py` 0 errors; every layer has a claim; same name same colour; drill-downs have entries; `out/index.md` complete
- [ ] Engine-reported effective type size ≥ 6.0 pt (module names ≥ 7.0 pt); no text overflow, zero overlap, no >30% blank inside boxes
- [ ] PNG rendered and passed visual review (self-read if the model can read images, or general subagent review, issues = 0)
- [ ] One full round of user feedback collected via `question` before closing
- [ ] Delivery states: who the figure is for, image slots still placeholders, and the "stop rendering after hand edits" hand-over rule
