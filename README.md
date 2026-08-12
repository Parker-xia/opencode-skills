# opencode-skills

个人 opencode / Claude Code 技能集，主打中文场景：科研项目申请书写作、论文分析与可视化、网页调研、工作流诊断等。每个 skill 同时提供英文版（`SKILL.md`）与中文版（`SKILL_CN.md`）。

## 目录

| Skill | 功能 | 触发示例 |
|---|---|---|
| [magnifier](skills/magnifier) | 分析 opencode 本地会话记录，量化"绕弯子"信号（重试返工、上下文膨胀、token 浪费、重复劳动、环节瓶颈），产出诊断报告与新 skill 草案 | "分析工作流" / "回顾最近会话" / "magnifier" |

> 更多 skill 持续添加中，欢迎关注。

## 安装

将 `skills/` 下的 skill 目录复制到你的技能目录：

- **opencode**：`D:\opencode\config\opencode\skills\<name>\`
- **Claude Code**：`~/.claude/skills/<name>/`

例如 magnifier：

```bash
git clone https://github.com/Parker-xia/opencode-skills.git
# Windows / opencode
copy opencode-skills\skills\magnifier D:\opencode\config\opencode\skills\magnifier
# 或 Claude Code
copy opencode-skills\skills\magnifier %USERPROFILE%\.claude\skills\magnifier
```

重启你的助手即可识别新 skill。

## 结构约定

每个 skill 目录下：

- `SKILL.md` — 英文版（主文件，助手读取）
- `SKILL_CN.md` — 中文版（人读）

## 许可

MIT License（待添加，见下方说明）。

## 贡献

欢迎提 issue / PR，提交新 skill 时请同时提供 `SKILL.md`（英文）与 `SKILL_CN.md`（中文）。
