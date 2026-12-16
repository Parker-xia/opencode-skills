# Style rules — definition-first plain technical prose

These rules govern **explanatory technical documents** (README, project intro,
technical design, reports, manuals, model cards, release notes). Three core ideas:

1. **Define first, expand later**: the first paragraph says what the object is
   (input → output / scope → boundary); mechanism comes after.
2. **Factual subject, concrete verbs**: let the system / flow / file / data be the
   subject and say what it does, rather than how good it is.
3. **Speak with numbers, conditions and boundaries**: every number carries its
   scope; no evaluation without evidence; state known limits and unmet targets
   directly.

## 1. Fixed information order

| Order | Content | Requirement |
|---|---|---|
| 1 | Definition sentence | One sentence: category + scope/how it runs + input → output + edge behavior |
| 2 | Mechanism / composition | Real steps or structure; flow block, numbered list or component table |
| 3 | Evidence and scope | Metric table; sample size, settings, units, targets, met or not; measured vs target separated |
| 4 | Boundaries and limitations | What is excluded, what it does not do, untested items, unmet targets, prerequisites |
| 5 | Usage / operations | Prerequisites → commands → output/cost/failure behavior; relative paths or placeholders |
| 6 | Constraints and reasons | `Constraint \| Reason` table; replaces imperative warnings |
| 7 | Map / copyright | `Content \| File` table; scope of use and copyright in their own section |

Sections may be omitted for a given document type, but never put evidence (3)
before mechanism (2), or self-evaluation before definition (1).

## 2. Sentence templates

**Definition**

- `X is a [how it runs / scope] [category]: it takes [input] and returns [result]; when [condition] it [behavior].`
- `This document describes [object]'s [content]: it covers A/B/C, plus [limits or prerequisites].`

**Mechanism**

- `It turns A into B (step 1 → step 2), then C does D, and E is mapped back to F for verification.`
- `The system runs four steps in fixed order: ... . The model participates only in step 3.`

**Evidence**

- `127 eval items (105 answerable + 22 should-abstain), fixed setting Z:` + table.
- `Retrieval Recall@10 about 0.85–0.91 (target 0.90); MRR@10 about 0.70 (target 0.75).`

**Boundary**

- `The whole flow is a fixed-order single-turn pipeline, not an agent: control flow is in code, and the model only writes the final answer from given evidence.`
- `The following assets are not in the repository: ...; sizes and rebuild steps are in DATA/README.md.`

**Constraint**

- `| Constraint | Reason |` → `| Generation budget fixed at max_new_tokens=512 | Comparisons must use the same budget; a smaller budget truncates citations |`

## 3. Wording rules

### 3.1 Prefer concrete verbs

Describe what happened, not abstract value.

| Prefer (checkable) | Avoid (vague) |
|---|---|
| slice, fuse, rerank, retrieve, map, verify, refuse, generate, output | empower, enable, drive, build an ecosystem, provide support |
| reduce, increase, drop to, reach, cover, skip, exit | significantly improve, greatly optimize, fully upgrade, effectively guarantee |
| describe, list, compare, label | elaborate, highlight, demonstrate (when nothing is demonstrated) |

### 3.2 Banned or careful expressions

**Delete outright (self-evaluation, slogans, rhetoric)**

- "what really matters is ...", "the only design goal is ...", "prioritizes three things ..."
- "essentially ...", "in plain terms ...", "ultimately ..."
- "safe to cite", "the ceiling is ...", "all learned the hard way"
- "one-stop", "seamless", "ultimate", "disruptive", "revolutionary", "industry-leading", "blockbuster"
- "we believe", "we think it is very ..."
- exclamation marks, marketing emoji, four-character slogan cadences

**Use with care (require a number, condition or source; otherwise restate as fact)**

- Strong evaluation: significant, substantial, huge, complete, perfect, excellent, powerful, efficient, stable, reliable
- Absolutes: never, always, completely, 100%, all, necessarily
- "first/second/finally" cadence: use only for real sequential steps; for parallel items use a list or table

**Before → after**

| Before | After |
|---|---|
| It prioritizes three things: cites sources, verifies text, says "I don't know". | The system calls the generation model only when retrieval confidence is high, otherwise replies "not covered by this corpus"; every citation is mapped back to the source chunk for verification. |
| Essentially a trust-first pipeline, not an agent. | The flow is a fixed-order single-turn pipeline, not an agent: control flow is in code; the model only writes the final answer from given evidence. |
| Significantly improved, safe to use. | Citation hit rate went from 0.808 to 0.942; citation hallucination rate from 10.8% to 2.4% (127 eval items). |
| Never use no_repeat_ngram_size=4, it will destroy the metrics. | Do not use `no_repeat_ngram_size=4`: on 0.6B it drops citation hit rate to 0.000. |

## 4. Qualifiers and uncertainty

- **State defaults and trigger conditions**: `uses the 4B version by default`, `abstains only when top1 < -0.46`, `currently runs locally only`.
- **Separate fact / inference / recommendation**:
  - Fact: direct statement + number/source; `measured 20/22`.
  - Inference: mark "estimated / expected / likely", with basis.
  - Recommendation: mark "recommended", with reason or cost.
- **Write "untested / TBD / not implemented"** for unfinished items; do not blur them.
- **Show target and current value side by side**: `MRR@10 about 0.70 (target 0.75)`, without cushions like "already decent".

## 5. Numbers and scope

Every number answers: **on what data/conditions, how many samples, what unit/budget, compared with what**.

- Good: `127 eval items (105 answerable + 22 should-abstain), fixed max_new_tokens=512, 13–20 s per answer, about 9 GB VRAM.`
- Bad: `high answer quality and fast speed.`
- Keep one scope per metric within a document; when scopes differ, say explicitly "different measurement setup, not directly comparable".
- Engineering numbers (size, latency, memory) carry units and prerequisites; use "about" when approximate.
- In rewrites: use only numbers present in the source; mark missing ones "TBD" rather than inventing.

## 6. Structure and formatting

- Two to three heading levels are enough; headings are noun phrases ("Workflow", "Metrics", "Constraints"), not questions or slogans.
- Tables for: metric comparisons, included/excluded, constraint and reason, file and role, document map.
- Code blocks for: commands, text flow diagrams, config snippets; commands must be copy-pasteable, with prerequisites stated.
- Bold only: key terms, commands, panel markers; avoid consecutive bold spans in a paragraph.
- Keep list items grammatically parallel; write a full paragraph instead of fragmented phrases when one sentence suffices.
- Use relative paths for file links; cross-references state "file name + purpose".

## 7. Rewriting an existing document

1. Read the whole document and list its facts (numbers, commands, paths, interfaces, limits, sources) — all must survive the rewrite unchanged.
2. Diagnose: does it define first? is the tone self-evaluating or slogan-like? do numbers carry scope? are boundaries missing? are terms consistent?
3. Re-order per §1 and rewrite; **do not change conclusions or add data**; flag fact conflicts instead of silently choosing one.
4. Keep the file's formatting conventions and encoding (e.g. UTF-8 BOM for Windows PowerShell scripts).
5. Run the SKILL.md §3 checklist before delivering; for `.md` files optionally run `scripts/style_lint.py` first.

## 8. Quick checklist

- [ ] First paragraph is a definition sentence with object, scope, input/output or boundary
- [ ] Second paragraph describes mechanism/content; no background or selling points first
- [ ] Self-evaluation, slogans, exclamation marks, emoji and unsupported adjectives removed
- [ ] Every number carries scope; unmeasured items marked untested/TBD; targets separated from current values
- [ ] Boundaries, exclusions and known limitations complete
- [ ] Terms explained at first use and consistent
- [ ] Usage gives prerequisites, commands, output/cost, failure behavior
- [ ] Paths are relative or placeholders, not personal absolute paths
- [ ] Facts, numbers, commands, paths and versions preserved in rewrites
