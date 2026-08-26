# opencode-skills

A collection of personal skills for opencode / Claude Code, built around Chinese-language workflows: scientific grant proposals, paper analysis and visualization, web research, workflow diagnostics, and more. Each skill ships with both an English version (`SKILL.md`) and a Chinese version (`SKILL_CN.md`).

## Skills

| Skill | Purpose | Trigger examples |
|---|---|---|
| [magnifier](skills/magnifier) | Analyzes local opencode session records and quantifies "detour" signals (retries and rework, context bloat, token waste, duplicated effort, bottleneck stages); produces a diagnostic report and a draft skill | "analyze my workflow" / "review recent sessions" / "magnifier" |
| [research-refs](skills/research-refs) | Tidies messy pasted citation text into uniformly formatted references: split into entries, parse fields, verify/fill via Crossref/PubMed, auto-deduplicate, ask for target format (GB/T/APA/Vancouver), output clean list. Supports all document types and Chinese references | "clean up references" / "format these citations" / "messy citations" |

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

- `SKILL.md` — English version (primary; read by the agent)
- `SKILL_CN.md` — Chinese version (for human reading)

## License

MIT License. See [LICENSE](LICENSE).

## Contributing

Issues and PRs welcome. When submitting a new skill, please include both `SKILL.md` (English) and `SKILL_CN.md` (Chinese).
