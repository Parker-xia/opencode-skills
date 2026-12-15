# opencode-skills

A collection of personal skills for opencode / Claude Code, built around Chinese-language workflows: scientific grant proposals, paper analysis and visualization, web research, workflow diagnostics, and more. Each skill ships with both an English version (`SKILL.md`) and a Chinese version (`SKILL_CN.md`).

## Skills

| Skill | Purpose | Trigger examples |
|---|---|---|
| [magnifier](skills/magnifier) | Analyzes local opencode session records and quantifies "detour" signals (retries and rework, context bloat, token waste, duplicated effort, bottleneck stages); produces a diagnostic report and a draft skill | "analyze my workflow" / "review recent sessions" / "magnifier" |
| [research-refs](skills/research-refs) | Tidies messy pasted citation text into uniformly formatted references: split into entries, parse fields, verify/fill via Crossref/PubMed, auto-deduplicate, ask for target format (GB/T/APA/Vancouver), output clean list. Supports all document types and Chinese references | "clean up references" / "format these citations" / "messy citations" |
| [research-diag](skills/research-diag) | Pre-generation alignment and post-generation self-check for technical roadmap / framework / scheme diagrams: dedupe check, confirm 5 requirements, layout selection, overflow/overlap detection, visual verification | "draw a technical roadmap" / "draw a framework diagram" / "check the diagram" |
| [diagram-vision-check](skills/diagram-vision-check) | Visual review of rendered diagram PNGs: run a checklist and delegate to a vision-capable subagent when the current model cannot read images; reports all issues at once | "look at the diagram" / "is the diagram right" / "review the rendered figure" |
| [product-tech-roadmap](skills/product-tech-roadmap) | Builds coarse-to-fine product technical roadmaps (L0 product overview, L1 system architecture, L2 pipeline, L3 modules, optional P phases) as editable SVG/PDF/PNG/PPTX with cross-level consistency checks | "product technical roadmap" / "product architecture diagram" / "break down a new product" |
| [web-research](skills/web-research) | Chinese web research with an escalation ladder for anti-scraping: direct fetch vs proxy, webfetch, search engines, Sogou WeChat, Tianyancha, Playwright real browser, cross-source verification | "search this" / "look up a company" / "find WeChat articles" / "research report" |
| [clash-failover](skills/clash-failover) | Detects external-network failures and auto-starts local Clash Verge proxy, waits for the mixed port, verifies the proxy, then retries the original operation | "can't reach GitHub" / "HuggingFace fails" / "network timeout" / "start proxy" |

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

## License

MIT License. See [LICENSE](LICENSE).

## Contributing

Issues and PRs welcome. When submitting a new skill, please include both `SKILL.md` (English) and `SKILL_CN.md` (Chinese).
