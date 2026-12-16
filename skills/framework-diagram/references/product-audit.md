# Product-perspective review: what the engine cannot catch

`validate.py` checks font sizes, overflow, crossings, and palette; `check_levels.py` checks parent-child links and same-name-same-color. None of them can tell you whether **this diagram argues for a trustworthy product**. After rendering, go through the five mirrors below.

## 1. Thesis mirror: each level has exactly one conclusion

- Cover all the boxes; reading only `roadmap.yaml`'s `claim` and the diagram's `caption`, can you restate what this diagram is saying?
- If the claim is a **description** like "four services and one state layer", turn it into a conclusion: "four services share one state layer, so adding a service does not change the data model."
- Do all boxes in a level support that conclusion? If a box is unrelated to the conclusion, delete it or move it down a level.
- Do not title it "System Architecture Diagram"; write the diagram's conclusion, or at least "System Architecture: requests go through a single entry point".

**Failure signal**: after reading the diagram you only remember "there are many things", and cannot say why.

## 2. Drill-down mirror: every bold box has a destination, every child diagram has an origin

- Does the parent level's bold box carry `caption: "detail: ..."`? Can the reader see at a glance where to find details?
- Does the child diagram's `parent` point to a real node in the parent level? `check_levels.py` 0 errors is only the floor.
- Does the child level actually answer the parent node's question? L0 says "Core Engine is the moat", but L1 only draws the gateway and database without expanding the engine — that is a fake drill-down.
- Are there "orphan diagrams": a beautifully drawn L2 that no parent level points to? Reviewers will ask "where did this come from".
- Does the drill-down chain exceed 4 levels? Going deeper usually means no trade-offs were made.

**Failure signal**: the reader has to ask "how does this diagram relate to the previous one?"

## 3. Honesty mirror: failure paths, numbers, boundaries

- Does L2 have a named failure branch? Is the trigger condition written (low confidence/timeout/policy rejection)? What does the fallback return?
- Does L3 have numbers? At least one of p95, cost, accuracy, index lag. An L3 without numbers is a PowerPoint slide.
- Is build vs buy stated? Which parts are built, which are bought, and why?
- Are data boundaries stated? Multi-tenant isolation, data residency, audit logs, permissions.
- Does P have a "Not now" column? A roadmap without out-of-scope items will certainly bloat during review.
- Did you only draw the happy path? For an architecture diagram that only shows success paths, the first question asked will be "what happens when it breaks".

**Failure signal**: the diagram is pretty, but when a reviewer asks "what if X fails?", there is no answer in the diagram.

## 4. Semantics mirror: same name same color, clear hierarchy

- Does the same thing have the same name across all levels? L0 "Data Intake", L1 "Ingestion", and L2 "Ingest Service" will be read as three different things. Either unify them, or state clearly that they are different objects at different levels.
- Does the same concept get the same color? `check_levels.py` catches "same name different color", but not "same color different meaning". Look manually: does orange mean only "our capabilities/moat"? Does red mean only "state/risk"?
- Is there exactly one moat? Two bold boxes equal no emphasis.
- Do commoditized components (login, payments, email, storage) occupy the center of the diagram? They should recede to `neutral`/`aux`.
- Are there unfalsifiable boxes like "AI Platform" or "Data Middle Platform"? Replace them with concrete verb phrases.

**Failure signal**: the reader asks "which one is actually your core?"

## 5. Audience mirror: the 30-second test

Pick a target reader (or pretend to be one) and give them 30 seconds:

1. Can they say who this product helps do what?
2. Can they point out where the moat is?
3. Can they say which diagram to look at next?
4. Do they ask a question whose answer is already in the diagram?

If any item fails, go back to the corresponding level and fix the caption / labels / drill-down hints.

**Audience fit**:

- Investors: L0 must stand on its own; L1 only proves "technically feasible" — do not pile up service names.
- Engineering team: L1's service boundaries must map onto code repositories; L2's failure paths must map onto the on-call runbook.
- Customers: L0 must not contain internal service names; emphasize integration points and data boundaries.
- Executives: P must answer "what we do this quarter, what we do not do, and which risk we buy down".

## 6. Anti-"AI flavor / template flavor" checklist

Product diagrams are easiest to spot as assembled when they have these:

- Three boxes of equal width and height, labelled "Data / AI / Output".
- Every box a different color, like a palette.
- Everything centered, with no reading direction.
- Boxes without edges, or edges without semantics (purely decorative).
- Gradients, shadows, oversized corner radii, icons bigger than text.
- Labels that are sentences, or three bullet points crammed into one box.
- A legend listing line styles not present in the diagram, or one line style with two meanings.
- "Blockchain/AI/Big Data/Middle Platform" used as box names.

Fix: go back to the role table in `product.yaml`; one primary path; one moat; verb-phrase labels; delete decoration.

## 7. Review after manual PPTX edits

The rendered PPTX is editable, but hand edits introduce problems the engine would not produce. After hand editing, **do not re-render**; instead use this skill's review scripts (`$SKILL` is the root directory of this skill):

```powershell
python "$SKILL\scripts\audit_pptx.py" "<project>\out\L1.pptx" --spec "<project>\l1-architecture.yaml"
python "$SKILL\scripts\audit_pdf.py"  "<project>\out\L1.pdf"
```

Focus on: whether connectors detach from boxes, whether arrowheads become 45°, whether subscripts are lost, whether font sizes drop below 6pt, whether theme shadows appear, whether images are downsampled. When problems are found, use `--fix` to output a repaired copy.

## 8. One-page review checklist

Run on every level:

- [ ] There is one claim, and it is a conclusion, not a description
- [ ] All boxes support that claim
- [ ] There is exactly one bold box, and it has a drill-down caption
- [ ] The child diagram's parent points to a real parent node, and actually answers the parent question
- [ ] Failure paths have a name + trigger condition + fallback
- [ ] At least one number (L2/L3)
- [ ] Build/buy and data boundaries are stated (L1/L3)
- [ ] Not now / out-of-scope exists (P)
- [ ] Same name same color, same color same meaning
- [ ] The 30-second test passes
- [ ] None of the issues in the anti-AI-flavor checklist are present
- [ ] audit_pptx / audit_pdf were run after manual PPTX edits

Deliver only after everything passes.
