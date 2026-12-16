# Alignment before drawing — duplicate check, requirements, layout selection, interview questions

All diagram types (paper figures / research technical roadmaps / product layered roadmaps)
share this alignment flow. Ask once: "what to draw, who reads it, what structure it has" —
then write the spec. The anti-pattern is "user says a bit, you draw a bit": real cases
showed iteratively revealed requirements editing one SVG 20+ times, and the same figure
drawn twice by two models within an hour burning 553K tokens.

## -1. First classify: what the boxes stand for + what the lines mean (never guess)

"Framework diagram / roadmap / schematic" only says boxes and arrows; it does not say
**what the boxes represent or what the lines mean**. The same sentence "framework diagram
of photon-counting CT" can be a physical imaging chain, a reconstruction algorithm, a
research roadmap, a product or system architecture, a taxonomy of methods, or a clinical
workflow. **Do not throw the terms "method framework / research technical roadmap / product
framework" at the user to pick** — ask the two questions below and classify yourself.

**Question 1 · What do the boxes represent? (whose components are being decomposed)**

| Boxes are | Example (photon-counting CT) | Routes to |
|---|---|---|
| Algorithm / method modules | correction (pile-up / charge sharing / energy calibration) → energy-window binning → reconstruction / material decomposition → denoising | Method framework figure (paper figure) |
| Physical system / hardware parts | X-ray tube → collimator/filter → patient → PCD detector → ASIC readout → binning → reconstruction computer | System composition figure |
| System components / services / technical modules | designing an agent system: Planner/Orchestrator → LLM/Tools/Memory → vector DB/external API; see what technologies compose it and who depends on whom | First distinguish **composition view vs internal function/data-flow view** (next section), then draw system composition / system architecture dependency figure |
| Research tasks / stages | detector response modelling → correction method → reconstruction algorithm → clinical validation, with milestones/feedback | Research technical roadmap |
| Product / software system users, apps, services, data | user (technologist/doctor/researcher) → apps (scan protocol/reconstruction/spectral analysis) → services/data → hardware; L0–L3 (+P) | Product framework / product roadmap |
| Method categories in a field | correction methods / reconstruction methods / material decomposition methods taxonomy | Taxonomy figure |
| Clinical / business workflow steps | scan → acquisition → reconstruction → spectral viewing → report → follow-up | Flow / schematic |

**Question 2 · What do the lines mean?**

1. Data flow / processing order (output of one step feeds the next)
2. Call / dependency / support (who calls / supports whom)
3. Time order / milestones / feedback loops (first…then…finally)
4. Classification / membership (what belongs to which class)
5. Zoom-down (a parent-layer box expands in the next layer)

**How to ask with `question`:**

1. Question 1 "What do the boxes in the figure stand for?": algorithm/method modules; device/system hardware parts; system components/services/technical modules; research tasks/stages; product users/apps/services/data; method categories in a field; workflow steps; other/not sure (one sentence on purpose or paste a reference figure). Give each option a one-line example. **If the answer is "system components / services / technical modules" (or the user says "a framework diagram of XX system"), you MUST ask one follow-up: composition view or internal function/data-flow view?** (see next section).
2. Question 2 "What do the lines represent?": data flow/processing order; call/dependency/support; time order/milestones; classification/membership; zoom-down.
3. Look up boxes × lines to the diagram type (method framework / system composition / system architecture dependency / research technical roadmap / product framework / taxonomy / flow) and restate it for confirmation.

### "A framework diagram of XX system" — must ask: system composition view vs internal function/data-flow view

The same phrase "framework diagram of NVIDIA GPU system" can yield two completely different figures. Ask which one before drawing:

| | System composition / engineering-boundary view | Internal function / data-flow view |
|---|---|---|
| Answers | **Which blocks make up this system**, their boundaries, who depends on whom | How the system **works inside**: who schedules whom, where data passes |
| Boxes are | Components: GPU chip & memory, graphics card & power/cooling, host & interconnect topology, driver & CUDA software stack, OS & scheduling/monitoring | Internal functional modules: Command Processor, GigaThread Engine, SM, CUDA/Tensor Cores, L2, Memory Controller, HBM, NVLink |
| Lines are | Upper layer calls/manages lower layer, containment/support, host↔board interconnect | Thread-block dispatch, load/store, memory access, cross-GPU transfers |
| Suits | Solution design, selection/procurement, deployment/ops, reporting "what it consists of" (five parts / component blocks) | Microarchitecture learning, CUDA performance analysis, architecture research |

**How to ask with `question` (copy):**

header "Which layer of the system framework do you want":

1. **What the system is made of (composition / engineering-boundary view)** (description: components and their dependency/containment; e.g. GPU system five parts — GPU chip & memory, graphics card & power/cooling, host & interconnect topology, driver & CUDA software stack, OS & scheduling/monitoring)
2. **How the system works inside (function / data-flow view)** (description: internal functional modules and scheduling/data flow; e.g. GPU internals: front-end scheduling → SM/CUDA/Tensor Cores → L2/memory → NVLink)
3. **Both / not sure** (default to drawing the composition view first, then drill into one component as a function-view figure if needed)

**Rules:**

- **Do not default to the "entry → orchestration → capability → resource" call chain just because `templates/system-architecture.yaml` was used**; it is only a skeleton for a software call chain, and the grouping must follow the chosen view;
- Composition view groups by **physical / engineering boundary** (hardware → software stack → platform management/OS, or the field's usual component split); components sit side by side inside a group; arrows only mean containment/support/call/interconnect. GPU five-part example: `spec-five-parts.yaml` (hardware layer holds host & interconnect, board & power/cooling, and nested chip & memory; above it sit the driver/CUDA software stack and OS/scheduling/monitoring);
- Function view groups by **processing pipeline / functional layer** (front-end scheduling → compute array → memory hierarchy → interconnect); arrows mean scheduling and data flow; GPU microarchitecture example: `spec.yaml` in the same folder;
- After asking, restate "boxes = …, lines = …, so we use view / diagram type X" for confirmation.

### System architecture / dependency figure rules (boxes = components/technologies, lines = dependency/call)

"Help me design an agent system and draw a framework diagram, to see which technologies compose it and the dependencies" usually belongs to the **composition view** (if the user wants "how a request flows inside", use the internal function/data-flow view):

- Each box = one concrete component/technology/subsystem (Planner, Orchestrator, LLM, Tool Registry, Memory, vector DB, model gateway, sandbox, observability, ...); write the technology name, not a sentence;
- List components first, then add edges; each edge expresses only one relation (call / dependency / data flow / async); do not mix in deployment relations;
- **Unified direction convention over the whole figure**: arrow A → B means "A calls or depends on B", written in legend and caption;
- Layering follows the view: a software call chain may use `templates/system-architecture.yaml` with entry → orchestration → capability → data & infrastructure; the composition view groups by hardware/software/platform with components side by side;
- Self-built/differentiated components use `core` (may set `bold`), external dependencies `aux`, state/data `memory`, infrastructure `neutral`;
- Mark cyclic dependencies explicitly; use dashed lines + labels for async/read-write and explain them in the legend;
- The engine's two paper-only notes `no-real-content` and `unconnected` may be ignored for system figures; `validate` errors, overlap, overflow, type size and palette must still be handled.

When the user already supplied paper/code/product docs that classify clearly, state in the reply "boxes = …, lines = …, so this diagram type/view" and leave a correction exit; no need to force the question.

Takeaway: **do not ask "which kind of diagram do you want"; ask "what do the boxes stand for and what do the arrows mean", and "system figure: composition view or internal function/data-flow view"; the diagram type is a consequence of those answers.**

## 0. Duplicate check first (hard rule)

Before drawing, check three things; if any hits, ask via `question` "keep editing or start over" first; **never redraw directly**:

1. a same-name SVG/PNG in the same directory modified within 24h;
2. a DESIGN.md (or similar design-intent file) with a task entry for the same figure (status = done / in progress);
3. an existing output version number / completion record (e.g. `00_framework_v4`, "completed v4.1" in DESIGN.md).

The right way to redraw is "read the existing version + design intent first, then say what changes".

## 1. Confirm requirement items in one pass (hard rule)

Before starting, confirm via the `question` tool; no item may be left unstated:

1. **Purpose and canvas**: paper body figure (column width = paper column width, e.g. CVPR `\columnwidth` / `\textwidth`) / grant body / presentation slides (16:9) / README / group meeting — sets canvas ratio and information density.
2. **Visual style**: **fixed to this skill's house style; no other style options** (pale Office tints, black outlines, saturated colour only on arrows/labels; see references/house-style.md). If the user asks for another style, explain this skill only produces this one, then decide whether to continue.
3. **Layout form**: linear flow (single column/row) / parallel grid / circular loop / layered (L0–L3) / diagram template — select with the decision tree below.
4. **Content density**: each box a title + at most 1–2 short body lines; judge by the engine's final type size (body 7.5 pt, stage titles 8.5 pt, under 6.0 pt fails); when too much, condense wording or split the figure, **never shrink type**.
5. **Icon preference**: whether every box needs an icon; prefer open-source line icons (Lucide / Tabler, 24 base); icon at left or top-right, fully separated in x from the text region; **do not use AI image generation for icons**.
6. **Language and output formats**: Chinese/English/bilingual; which of SVG/PDF/PNG/PPTX/VSDX are needed; who will hand-edit the PPTX.

For paper scenarios, items 1–5 can be derived from the paper excerpt/code; restate in 2–3 lines so corrections are cheap. Ask only when two readings lead to materially different figures.

## 2. Layout selection decision tree

| Content structure | Layout | Rule |
|---|---|---|
| Single main flow, ≤ 4 steps | Single column or horizontal row | Equal width/height, arrows on the same centre line |
| Parallel / comparison / multi-step | Grid (2×3, 3×2) | Equal row heights, orthogonal arrows, converging buses |
| Feedback loop / iteration | Circular | N/E/S/W four nodes + central ring |
| Main-flow box count | **≤ 4** (>4 merge semantically first) | Merge into a three-stage main line such as "measure → bound → optimise" |

In-box arrangement rules (prevent overlap):

- **Horizontal separation of icon and text**: icon at left / top-right, text region and icon region fully separated in x (gap ≥ 8 px);
- Do not put "text + inline schematic" side by side in a narrow box;
- Full-width bars (input / output / footnotes) at the bottom to remove large blank areas.

For paper diagram types and product layered figures, the specific structures come from
`references/archetypes.md`, `references/level-model.md` and the matching `templates/`;
do not invent a layout for a single figure.

## 3. Contract questions (answer per static/core/contract.md)

For paper/research figures answer these 8 items in your reply (static reference [../static/core/contract.md](../static/core/contract.md)):

1. the one-sentence claim the figure must make;
2. the archetype and the template used;
3. which element is the contribution;
4. the semantic colour map (which role each concept class uses);
5. venue and column width (or canvas ratio);
6. which real crops will fill the `image` slots;
7. the symbol table: every symbol on the figure, its one-sentence meaning, and whether a label or the caption defines it — keep only symbols the text also uses;
8. who will hand-edit the PPTX and which application exports the PDF (WPS, Keynote, LibreOffice, PowerPoint) — sets `pptx_app`.

**Layered product roadmaps** instead ask the 9 questions in `references/product-contract.md`
(audience, one-sentence product definition, users, 3–5 capabilities, moat, technical
constraints, out-of-scope for MVP, delivery formats/language, hand-over). Ask all at once,
do not squeeze them out one by one. When a repo/docs exist, read README, architecture docs,
`package.json`/`pyproject.toml`, deployment configs first, fill in what can be inferred and
ask only what cannot.
