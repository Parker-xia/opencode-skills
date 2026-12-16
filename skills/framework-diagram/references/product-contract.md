# Kickoff interview: 9 things you must know before drawing

Roadmaps go wrong usually not because of syntax, but because of **misalignment**: wrong audience, unclear boundaries, treating a feature list as a product, no "what we do not do". The goal of this interview sheet is to ask everything at once and get material you can write straight into `roadmap.yaml`.

## How to ask

- **Ask all 9 questions at once**; do not squeeze them out one by one. Give each question a default answer or example to lower the cost of answering.
- **When there is a repo/doc, infer first yourself**: README, architecture docs, `package.json` / `pyproject.toml`, deployment configs, database schema. Write your inference as "I understand it is X, correct?", and only ask what cannot be inferred.
- **Audience determines depth**: for the same product, show investors L0+L1, the engineering team L1+L2 (+ key L3), and customers L0. Ask audience first, then decide how many levels to draw.
- **Do not chase completeness**: once you can draw a first version of L0, you can start; iterate on the diagram afterwards. Do not write a PRD during the interview.

## The 9 questions

### 1. Who is this diagram for, and what decision must it support?

- Investors: market size, differentiation, credibility of the path → mostly L0, L1 just enough.
- Engineering team: service boundaries, data flow, critical flow, risk → L1+L2, add L3 at contentious points.
- Customers/partners: what problem it solves, how to integrate → L0, minimal internal detail.
- Yourself/co-founders: turn a verbal plan into a reviewable structure → draw all of L0–L2.

**Bad answer**: "For everyone." → Follow up: if only one person could see it, who would it be?

### 2. What is the one-sentence product definition?

Use this template to force trade-offs:

> For **<who>**, who have **<what need/pain>**, **<product>** is a **<category>**
> that **<core benefit>**; unlike **<alternative>**, we **<key difference>**.

**Bad answer**: "An AI platform." → Follow up: what does the user use today instead? Why must it be you?

### 3. Who are the users and roles?

At minimum distinguish:

- **Primary user**: uses daily/weekly, cares about efficiency.
- **Secondary user**: uses occasionally, cares about results.
- **Buyer/admin**: may not use it, cares about cost, compliance, integration.
- **Affected parties**: do not use it directly, but their data or workflow is changed (e.g., review, IT, finance).

For each role write one sentence: "what job they hire this product to do". Roles determine the first column of L0.

### 4. What is the value loop?

Write four segments clearly:

1. **Input**: what users/systems feed in (documents, tickets, sensors, transactions).
2. **Transform**: what irreplaceable processing the product does.
3. **Output**: what users take away (answers, reports, decisions, automated actions).
4. **Feedback**: what signal comes back to make the product better (accepts/rejects, corrections, usage logs).

A product with no feedback segment usually cannot state a moat either. Feedback need not be automatic; it can be manual labelling / weekly review.

### 5. What are the 3–5 core capabilities, and which is the moat?

- Use a **verb phrase** for each capability: not "knowledge base", but "retrieve from private documents and answer with citations".
- Mark the **moat**: data, algorithm, workflow embedding, ecosystem, cost structure — pick one primary one.
- Mark **commoditized capabilities**: email, login, payments, storage — these should not occupy the center of the diagram.

The L0 capability column has at most 5 items; more than 5 means priorities are not yet clear.

### 6. System boundaries: what is built, bought, integrated?

- **Build**: where differentiation lives, usually `core`.
- **Buy/call**: LLM API, payments, email, maps, OCR — use `aux`.
- **Integrate**: customer's existing ERP/CRM/ticketing systems — use `aux` or `neutral`.
- **Deployment form**: cloud / on-prem / hybrid; single-tenant / multi-tenant.
- **Hard constraints**: latency (p95), availability, data must not leave the region, compliance, cost ceiling.

These directly determine L1's panels and L3's "Risks & SLO" column. Get at least one number during the interview.

### 7. Which is the critical flow, and what happens on failure?

Pick only **one**: the flow without which the product does not exist. For example "upload document → retrieve → generate cited answer".

Ask three questions:

- Which step is the slowest/most expensive/most error-prone in this flow?
- When this step fails, what does the product return? (fallback answer, human takeover, explicit error)
- How does the user know the result is trustworthy? (citations, confidence, editable)

The L2 template keeps a `fallback` branch precisely to force this answer out. **A roadmap without failure paths is dishonest.**

### 8. What does MVP do, and what does it explicitly not do?

- **MVP**: the smallest slice proving core value. Not "few features", but "serves one role, one scenario, one flow".
- **V1**: prove scalability (multi-tenant, permissions, billing, integrations).
- **V2**: prove automation/platformization (open API, template marketplace, custom models).
- **Not now**: explicitly list what this version **does not do**, put it in the last column of `phases.yaml`.

For each phase write one sentence: "which risk this phase buys down". A phase with no risk to name can usually be cut.

### 9. How are delivery and handoff agreed?

- Who edits the diagram: PPTX edited in WPS / PowerPoint / Keynote, or only PDF/PNG?
- Language: Chinese, English, bilingual.
- Size: 16:9 for presentations, A4 landscape for documents, SVG for the web.
- Visio needed: if so, also output `vsdx`.
- **Do not re-render after hand edits** or they will be overwritten; use this skill's `scripts/audit_pptx.py` / `scripts/audit_pdf.py` instead.

## Interview output: a one-page contract card

Condense the answers to one page, paste it at the top of `roadmap.yaml` or in the project README:

```yaml
# contract
audience: "seed investors + founding engineers"
decision: "approve the MVP scope and the build-vs-buy call on retrieval"
claim: "For SMB teams drowning in documents, DocPilot is an AI workspace that
        answers from their own files with citations, unlike generic chatbots."
users: ["ops staff (daily)", "team admin (buyer)", "compliance (affected)"]
value_loop:
  input: "PDFs, drive folders, past tickets"
  transform: "hybrid retrieval + grounded generation"
  output: "cited answer, summary, draft"
  feedback: "thumbs, edits, missing-source reports"
capabilities: ["ingest", "retrieve", "answer", "workspace"]
moat: "tenant-specific retrieval quality + feedback flywheel"
build: ["ingestion", "retrieval", "answer orchestration"]
buy: ["LLM API", "OAuth", "email"]
constraints: ["p95 < 3s", "data stays in region", "multi-tenant by V1"]
critical_path: "ask -> retrieve -> answer with citations"
fallback: "return top passages + 'low confidence' instead of guessing"
mvp_scope: "one workspace, one corpus, web only"
not_now: ["mobile app", "marketplace", "custom models"]
handoff: "PPTX editable in WPS; also PDF + SVG"
```

## How answers map to diagram levels

| Interview item | Where it lands |
|---|---|
| Audience / decision | Determines how many levels and each level's abstraction |
| One-sentence definition | L0 caption + `one_liner` in `roadmap.yaml` |
| Users/roles | L0 first column |
| Value loop | L0 edges and caption |
| Capabilities / moat | L0 third column (moat in bold) → expanded in L1 |
| System boundaries / constraints | L1 panels; L3 Risks & SLO |
| Critical flow / failure | L2 core panel + fallback branch |
| MVP / not doing | P phase diagram |
| Delivery / handoff | Output formats; PPTX hand-edit review |

## Common interview failures

- **Treating a feature list as a product**: ask "if we remove which feature does the product cease to exist" — the answer is the core.
- **No audience**: the diagram is as long as a PRD and satisfies no one.
- **Treating "AI" as the moat**: follow up "if someone calls the same model, why can't they catch up?"
- **No out-of-scope**: the roadmap becomes a wish list, and review will definitely ask "why not do X".
- **No numbers**: no latency, cost, or accuracy at all, and L3 cannot make trade-offs.
- **Drawing during the interview**: get the contract card first, then start drawing; otherwise rework costs are highest.
