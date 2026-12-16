---
name: plain-technical-writing
description: >-
  Definition-first plain technical prose for ANY written document — README, project
  intro, technical design / plan, report, proposal, manual, model card, release
  notes, summary, documentation, or document polishing. Use whenever creating,
  rewriting, editing, reviewing, or "统一文风 / 润色 / 改写" any prose document or
  README, even if the user does not mention writing style. Enforces: one-sentence
  definition first → how it works → boundaries and evidence → usage → constraints;
  factual subject, concrete verbs, neutral descriptive tone, numbers with scope,
  explicit limits, no slogans or self-praise. Triggers: write docs, README, project
  intro, technical design, report, documentation polish, rewrite in a plain style,
  and Chinese triggers 写文档、写README、改README、项目介绍、技术方案、说明文档、
  调研报告、写报告、写总结、写方案、写介绍、文档润色、改文风、统一文风、平实文风、
  重写文档、README 风格、润色一下、写清楚点、这个简介写得不好。
  Not for fictional/marketing copy the user explicitly wants as such, not for
  academic paper manuscripts (keep their IMRaD/citation conventions; apply this
  style only to method/result sections where appropriate), and not for casual chat
  answers unless requested.
---

# plain-technical-writing — definition-first plain technical prose

This skill constrains the tone, sentence patterns and information order of **any
written document**. The goal is not to sound modest; it is to let a reader form an
accurate mental model within the first three lines and to make every statement
checkable.

Applies to: README, project intro, technical design / plan, research report,
proposal description, manual, model card, release notes, summary, any "polish /
rewrite this document" request.
Does not apply to: promotional copy, speech slogans or literary writing the user
explicitly asks for (follow the user, but never distort facts); academic paper
manuscripts (keep IMRaD, citations and hedging; the method/result sections may use
this style); casual chat replies (unless requested).

## 0. First decide: new document or rewrite

- **New document**: draft in the fixed order of §1, then run the §3 checklist.
- **Rewrite / polish**: read the existing content and facts fully, diagnose per §2,
  then re-order per §1. **Change only expression and structure, never facts,
  numbers, commands or paths.** Do not invent metrics or data that the source does
  not contain; write "untested / TBD" or remove the sentence. Preserve file order,
  encoding and BOM.

## 1. Fixed information order for any explanatory document

Follow this order; omit a section when not needed, but never put praise before the
definition.

1. **Definition sentence (required, first)**
   One sentence saying what it is: `[project/system/doc] is a [scope/how it runs]
   [category]: takes [input] → returns [output]; under [edge condition] it [behavior].`
   Example: **brain_rag is a locally run cerebrovascular clinical-guideline QA
   system: given a clinical question it returns an answer with source citations;
   when retrieval evidence is insufficient it refuses directly.**
   A title is fine, but the first paragraph after it is this definition — no
   background, selling points or slogans first.

2. **Mechanism / content**
   Explain in the next paragraph(s) how it works, what it consists of, or what the
   process is, in real order:
   `It turns A into B (step chain), then C does D, and E is mapped back to F for
   verification.` Use a numbered list or a code-block flow for multi-step
   processes; avoid short slogan cadences and strings of adjectives.

3. **Evidence and measurement scope**
   Use numbers, tables and conditions: sample size, settings, units, scope, target
   values, whether targets are met. Every number carries its condition (how many
   eval items, what budget was fixed, what hardware).
   Separate "measured" from "target / estimated / suggested"; write "untested" when
   something was not measured.

4. **Boundaries and limitations**
   State what is not included, what it does not do, known unmet targets, applicable
   conditions and prerequisites. Neutral statements only: "MRR@10 about 0.70
   (target 0.75)", not "not at target yet but close enough".

5. **Usage / operations**
   In order: prerequisites → commands → outputs / cost / exit behavior. Use paths
   relative to the repo root or placeholders (`<repo-root>`), not personal absolute
   machine paths.

6. **Constraints / notes**
   When explaining "why is it set this way", use a two-column `Constraint | Reason`
   table instead of imperative warnings like "never change this back".

7. **Optional: document map / copyright**
   File lists go in a `Content | File` table; usage scope and copyright get their
   own section.

## 2. Sentence and wording rules (core)

Full rules in [references/style-rules.md](references/style-rules.md). Key points:

- **Factual subject + concrete verb**: the subject is the system, flow, file, script
  or evaluation; use checkable verbs — slice, fuse, rerank, map, verify, refuse,
  exit, generate. Avoid "we believe / it is very / empower / enable / guarantee".
- **Neutral description, no self-evaluation**: delete "what really matters is",
  "the only design goal is", "prioritizes", "essentially", "safe to cite",
  "the ceiling is ...". Any evaluation must be backed by numbers, conditions or a
  comparison.
- **Define before using terms**: give the full name or a one-line explanation at a
  term's first appearance; keep one name per concept throughout.
- **State the limits**: defaults, trigger conditions, scope, exclusions. Use
  "default / only when / currently / on this dataset / does not include / untested".
- **Separate fact, inference and recommendation**: state facts directly; mark
  inferences as "estimated / expected"; mark recommendations as "recommended" with
  a reason. Never present an inference as fact.
- **Few modifiers, low formatting noise**: remove adjectives and adverbs that add
  nothing; avoid exclamation marks, emoji and long bold spans; bold only key terms
  or commands.
- **Complete but not bloated sentences**: a short definition sentence + one
  mechanism sentence + one boundary sentence; no four-character slogan cadences,
  no rhetorical questions.
- **Numbers always paired with conditions**: "127 eval items, fixed
  `max_new_tokens=512`", not "significantly improved".
- **Never invent**: no numbers, paths, experimental conclusions or third-party
  opinions without a source. When rewriting, keep the original facts; if facts
  conflict, flag the conflict instead of silently picking one.

## 3. Pre-delivery checklist (run every item)

1. Is the first paragraph a one-sentence definition ("what this is", including
   input/output or scope/boundary)?
2. Does the second paragraph describe mechanism/composition/content rather than
   selling points or background?
3. Are self-praise, slogans, exclamation marks, emoji and unsupported adjectives
   removed?
4. Does every number carry its scope/condition? Are unmeasured metrics marked
   untested/TBD?
5. Are boundaries, exclusions and known limitations stated?
6. Is every term defined at first use and used consistently?
7. Does usage give prerequisites, commands, output/cost, and failure behavior?
8. In a rewrite, are all source facts, commands, paths, versions and formats
   preserved?
9. Do heading levels, tables and code blocks serve lookup rather than decoration?

For revised `.md` / text files, optionally run `python scripts/style_lint.py <file>`
as a quick screen (flags slogan-like phrases, self-evaluating sentences, repeated
exclamation marks, emoji, unsupported strong evaluation words), then fix hits by
hand. The script is only a screen; it does not replace the checklist above.

## 4. References

- [references/style-rules.md](references/style-rules.md) — full sentence/wording rules, banned and careful word lists, how to use qualifiers.
- [references/rewrite-examples.md](references/rewrite-examples.md) — before/after examples across document types (README intro, feature list, limitations, usage, conclusions, model card).
- [references/doc-templates.md](references/doc-templates.md) — skeletons for README/project intro, technical design, research report, manual, model card, release notes.
- `scripts/style_lint.py` — optional screening script (Python stdlib only).

## 5. Exceptions and switches

- If the user explicitly asks for marketing / speech / literary / exaggerated copy,
  follow the request, but never distort numbers or facts; you may note the default
  style afterwards.
- Do not apply this template to academic paper abstracts/introductions; keep the
  "background → gap → method → contribution" and citation conventions. Paper
  method, results and limitations sections may use this plain style.
- Chat replies stay concise and direct without a full document structure, but when
  introducing a project or plan in chat, still follow "definition first, then
  mechanism, numbers with scope, boundaries explicit".
