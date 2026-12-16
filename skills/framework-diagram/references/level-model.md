# Level model: each level answers exactly one question

"From coarse to fine" does not mean zooming the same diagram four times. Each level is an **independent question** with its own audience, thesis, and stopping condition. Levels are connected by a "drill-down contract": a bold box in the parent level → an entry point in the child level.

## 4+1 levels

| Level | Question answered | Primary reader | Box budget | Visual focus |
|---|---|---|---|---|
| **L0 Product Overview** | Who uses it? What do they touch? Which capabilities create value? What does it depend on? | Investors, customers, new hires | ≤ 20 | Value chain + moat |
| **L1 System Architecture** | What services exist? Who calls whom? Where does state live? | Engineering team, architecture review | ≤ 18 | Service boundaries + data flow |
| **L2 Critical Pipeline** | How does one critical subsystem run internally? Where does failure go? | Engineers owning that flow | ≤ 16 | Stages + failure paths + hard step |
| **L3 Concrete Module** | What is the interface? What are the real components? What are the numbers? | Engineers/reviewers making trade-offs | ≤ 14 | Interface + components + SLO |
| **P Phased Roadmap** | What comes first? Which risk does each phase buy down? What is out of scope? | Executives, product, investors | ≤ 28 | Risk retirement + scope boundaries |

The budget is not a hard limit; it is a warning line. When you exceed it, first ask "can this be split?" — do not shrink the font.

## What to write and not write per level

### L0 · Product Overview

**Write**: roles, product surfaces/channels, 3–5 capabilities (verb phrases), data and external dependencies, value flow direction.
**Do not write**: internal service names, database vendors, model names, deployment topology. L0 must be readable by non-engineers.

The structure is usually four columns:

```
Users/Roles  →  Product Surface  →  Core Capabilities (moat in bold)  →  Platform & External Dependencies
```

- Column 1 answers "for whom".
- Column 2 answers "where they come in".
- Column 3 answers "why it is valuable" — bold exactly one moat.
- Column 4 answers "what it depends on" — use `aux` for external services and `memory` for owned state.

**Exit condition**: someone who never worked on the project can point at the diagram and say "this product helps whom do what, and why it is the one."

### L1 · System Architecture

**Write**: clients, edge/gateway, core services, state layer, external dependencies; one primary flow between services.
**Do not write**: class designs, functions, table schemas, internal steps of each service. L1 is a "service map", not a "code map".

The structure is usually five columns:

```
Clients → Edge/Identity → Core Services → State & External
```

Or four columns (splitting State and External into two groups). Keep core services to 4–6; each service is a **responsibility**, not a technology component. The state layer only shows "which kinds of state exist", not each database's schema.

**Exit condition**: an engineer can say "a new feature should land in which service, reading and writing which kind of state".

### L2 · Critical Pipeline

**Write**: stages of one critical flow, each stage's responsibility, failure branches, hard step, input/output.
**Do not write**: the interior of every subsystem; draw only **one** most important flow. A product usually has only one L2.

The structure is usually:

```
Input → Prepare → Core Path (several steps, hard step in bold) → Guardrails → Output
                                      ↘ fallback (failure/low confidence)
```

- `fallback` must have a name and a trigger condition ("low confidence", "timeout", "policy rejection").
- Bold exactly one hard step: the slowest, most expensive, most error-prone, or most differentiating step.
- Feedback loops (user corrections/logs) can be drawn as a dashed line back to Prepare/Core, but must not cross other panels.

**Exit condition**: an on-call engineer can say "if this flow breaks, where do I look first, and what does the user see on failure".

### L3 · Concrete Module

**Write**: interface input/output, real components, 2–3 implementation paths, fusion/selection logic, SLO/risk numbers, fallback.
**Do not write**: the whole pipeline (that is L2); implementation details irrelevant to the decision.

Only draw an L3 where there is **contention or high risk**:

- build vs buy (in-house retrieval vs buying an API)
- model/algorithm choice (bi-encoder vs cross-encoder)
- latency/cost budget (p95, token cost)
- data contract (tenant isolation, fields, audit)

The structure is usually four columns:

```
Interface in → The Component (multiple paths → Fuse & Select → Top-k) → Interface out
                                                   ↘ Risks & SLO (numbers)
```

**Exit condition**: a reviewer can say pointing at the diagram "why choose A over B, at what cost, and what happens on failure".

### P · Phased Roadmap

**Write**: 2–4 phases, each phase's scope, risk bought down, and explicit non-goals.
**Do not write**: detailed feature lists, Gantt charts, unsupported dates.

The structure is usually four horizontal columns:

```
MVP (weeks 0–8) → V1 (weeks 9–18) → V2 (weeks 19–30) → Not now
```

- One sentence per phase on "what it proves"; arrows between phases say "value proven / scale proven".
- The "Not now" column is not a dumping ground; it is a **scope commitment**: it shows reviewers what you chose to cut.
- If dates are uncertain, write the phase name or "Q1" instead of inventing precise weeks.

**Exit condition**: an executive can say "what we do this quarter, why we do it first, and what we explicitly do not do".

## Drill-down contract

A drill-down must satisfy three things at once; miss one and the reader gets lost:

1. **Parent level**: the expanded node is bold, and carries `caption: "detail: l1-architecture.yaml"`.
2. **Child level**: `parent: {level: L0, id: engine}` in `roadmap.yaml` points back to the parent node.
3. **Index**: the parent level's `zoom_into` lists that node, and the child level's `spec` points to the file.

`check_levels.py` checks 2 and 3; 1 is writing discipline — the script can only hint, human review makes the final call.

## How to decide how many levels to draw

Ask along the decision chain, not along "how detailed do I feel like drawing":

```
What decision will this diagram support?
├─ Just understand what the product is → L0
├─ Review system boundaries / service split → L0 + L1
├─ Review critical flow / failure handling → L0 + L1 + L2
├─ There is one contentious technical trade-off → add one L3 (draw only that part)
├─ Review schedule and scope → add P
└─ Not sure → start with L0 + L1, decide after review
```

**Do not** expand every L1 node into an L2 just for "completeness". The value of a roadmap is in trade-offs, not exhaustive enumeration.

## Stopping rules

Stop when any of these holds:

1. You already have 4 levels (L0–L3); below that is code/API documentation.
2. The next level would not change any decision (technology choice, scope, schedule, risk handling).
3. The next level's box count would exceed budget and cannot be split into independent questions.
4. You start writing fields, functions, SQL, or deployment scripts.
5. The reader can already answer their question within 30 seconds.

## An example: DocPilot (AI document assistant)

| Level | Content | Notes |
|---|---|---|
| L0 | Users (ops/admin) → Surfaces (Web/API/Slack) → Capabilities (ingest/retrieve/answer/workspace) → Platform (vector DB/object store/LLM/OAuth) | Moat = tenant-level retrieval quality + feedback flywheel |
| L1 | Clients → Edge → Ingestion / Query / Workspace → Postgres / vector DB / object store + LLM | 4 services; Query in bold |
| L2 | Request → Prepare → Hybrid Retrieve → Rerank → Grounded Generate → Citation Check → Answer; failure goes to "source passages only + low confidence" | Hard step = Rerank; failure branch must be drawn |
| L3 | Retrieval module: input (query+tenant filters) → two paths (vector/BM25) → RRF fusion → Top-k → output (results+sources); Risks: p95, index lag, fallback | Draw only when "build vs buy an API" is contentious |
| P | MVP (single tenant/single corpus/Web) → V1 (multi-tenant/permissions/billing) → V2 (automation/open API) → Not now (mobile/marketplace/custom models) | One risk bought down per phase |

## Anti-patterns

- **Layering for layering's sake**: every level is drawn, but none has a claim. Readers see four diagrams and no argument.
- **L0.5**: a "semi-abstract" level appears (neither product language nor service boundaries). Either merge it, or state clearly what question it answers.
- **Full expansion**: every L1 service has an L2, every L2 step has an L3. Information overload; the point disappears.
- **Semantic drift**: the same thing is called "Data Intake" in L0, "Ingestion" in L1, and "Ingest Service" in L2. Same name means same thing; different names mean different things.
- **Mixing phases into architecture**: P is an orthogonal view; do not mix timeline and call relationships in the same diagram.
- **No failure path**: a roadmap that only draws the happy path will be broken by the first question in review.
