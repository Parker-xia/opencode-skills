# opencode-skills

A collection of personal skills for opencode / Claude Code, built around Chinese-language workflows: scientific grant proposals, paper analysis and visualization, web research, workflow diagnostics, and more. Each skill ships with both an English version (`SKILL.md`) and a Chinese version (`SKILL_CN.md`).

## Skills

| Skill | Author | Purpose | Trigger examples |
|---|---|---|---|
| [magnifier](skills/magnifier) | Parker-xia | Analyzes local opencode session records and quantifies "detour" signals (retries and rework, context bloat, token waste, duplicated effort, bottleneck stages); produces a diagnostic report and a draft skill | "analyze my workflow" / "review recent sessions" / "magnifier" |
| [research-refs](skills/research-refs) | Parker-xia | Tidies messy pasted citation text into uniformly formatted references: split into entries, parse fields, verify/fill via Crossref/PubMed, auto-deduplicate, ask for target format (GB/T/APA/Vancouver), output clean list. Supports all document types and Chinese references | "clean up references" / "format these citations" / "messy citations" |
| [framework-diagram](skills/framework-diagram) | Parker-xia (workflow, docs, roadmap & system-figure parts) + [Zhao Liu](https://github.com/ChizkiyahuOhayon/CVPR-Figure) (CVPR-Figure layout engine, MIT) | Unified diagram skill: publication-grade paper figures (framework / pipeline / teaser / module / attention / taxonomy), research technical roadmaps, product layered roadmaps (L0–L3 + phases) and system composition / architecture diagrams (e.g. agent systems, GPU systems). Deterministic layout engine in CVPR house style, SVG/PDF/PNG/PPTX/VSDX export, pre-draw alignment (including composition vs function/data-flow view), anti-AI-look validation and mandatory visual review. **Built on the [CVPR-Figure](https://github.com/ChizkiyahuOhayon/CVPR-Figure) engine by Zhao Liu (MIT)**, extended with personal roadmap / alignment / system-figure workflows | "draw a framework diagram" / "draw a technical roadmap" / "design an agent system diagram" / "product technical roadmap" / "check the diagram" / "review the rendered figure" |
| [plain-technical-writing](skills/plain-technical-writing) | Parker-xia | Definition-first plain technical prose for any written document (README, project intro, technical design, report, manual, model card, release notes, polishing). Fixed order: one-sentence definition → mechanism → evidence with scope → boundaries → usage → constraint/reason table; factual subject, concrete verbs, neutral tone, numbers with scope, no slogans or self-praise; includes rewrite examples, document skeletons and an optional wording lint script | "write a README" / "rewrite this doc in a plain style" / "polish this document" / "写文档" / "统一文风" / "润色文档" |
| [web-research](skills/web-research) | Parker-xia | Chinese web research with an escalation ladder for anti-scraping: direct fetch vs proxy, webfetch, search engines, Sogou WeChat, Tianyancha, Playwright real browser, cross-source verification; includes per-domain circuit breaker for parallel webfetch failures | "search this" / "look up a company" / "find WeChat articles" / "research report" |
| [clash-failover](skills/clash-failover) | Parker-xia | Detects external-network failures and auto-starts local Clash Verge proxy, waits for the mixed port, verifies the proxy, then retries the original operation | "can't reach GitHub" / "HuggingFace fails" / "network timeout" / "start proxy" |
| [session-hygiene](skills/session-hygiene) | Parker-xia | Session splitting guard: hard thresholds for context bloat, mandatory handoff before continuing a long session, high-cost model and subagent model rules | "continue" / "keep going" / "session too long" / "token cost too high" |
| [session-crash-recovery](skills/session-crash-recovery) | Parker-xia | Recovery after crash/reboot/interrupted session: inventory files on disk first, then query opencode DB for the last state and recover missing design before rebuilding | "computer crashed" / "rebooted" / "session broke" / "resume where it stopped" |
| [skill-creator](skills/skill-creator) | Anthropic, PBC (upstream, Apache-2.0); packaged/adapted by Parker-xia | Create new skills, improve existing skills, run evals and optimize skill descriptions; includes crash-safe persistence order and verification checklist. **Adapted from [Anthropic's skill-creator](https://github.com/anthropics/skills) (Apache-2.0)** | "create a skill" / "edit a skill" / "optimize skill description" / "test skill" |

> More skills are being added — follow the repo to stay updated.

## Installation

Copy the skill directory under `skills/` into your skills directory:

- **opencode**: `D:\opencode\config\opencode\skills\<name>\`
- **Claude Code**: `~/.claude/skills/<name>/`

Example for magnifier:

```bash
git clone https://github.com/Parker-xia/opencode-skills.git
# Windows / opencode
copy opencode-skills\skills\magnifier D:\opencode\config\opencode\skills\magnifier
# or Claude Code
copy opencode-skills\skills\magnifier %USERPROFILE%\.claude\skills\magnifier
```

Restart your agent to pick up the new skill.

## Structure

Each skill directory contains:

- `SKILL.md` — primary version read by the agent (English where available; some skills are currently Chinese-only)
- `SKILL_CN.md` — Chinese version (for human reading), where provided

## Credits / Attribution

Not all skills in this repository were written from scratch here. Third-party sources are credited below; each bundled license is kept in its skill directory.

- **framework-diagram** — the deterministic layout engine (`scripts/cvprfig`, `scripts/render.py`, `scripts/validate.py`, audit scripts), paper templates, `static/core` and paper-figure references come from [CVPR-Figure](https://github.com/ChizkiyahuOhayon/CVPR-Figure) by **Zhao Liu**, MIT License — see [`skills/framework-diagram/LICENSE`](skills/framework-diagram/LICENSE) and [`NOTICE.md`](skills/framework-diagram/NOTICE.md). The alignment flow, visual review, layered roadmap workflow, system composition / architecture template and English translation of the personal-workflow parts were merged and extended for this repo.
- **skill-creator** — adapted from **Anthropic's** public skills repository ([anthropics/skills](https://github.com/anthropics/skills)), Apache License 2.0 — see [`skills/skill-creator/LICENSE.txt`](skills/skill-creator/LICENSE.txt) and [`NOTICE.md`](skills/skill-creator/NOTICE.md).
- All other skills in this repo (`magnifier`, `research-refs`, `plain-technical-writing`, `web-research`, `clash-failover`, `session-hygiene`, `session-crash-recovery`) were authored by **Parker-xia** (per-skill authors are also listed in the Skills table above).

## License

MIT License for this repository's own content. See [LICENSE](LICENSE). Files copied or adapted from third parties remain under their respective licenses (see Credits above and the `LICENSE` / `LICENSE.txt` files in each skill directory).

## Contributing

Issues and PRs welcome. When submitting a new skill, please include both `SKILL.md` (English) and `SKILL_CN.md` (Chinese).
