---
name: magnifier
description: 用中文触发"分析工作流/绕弯子/工作流进化/回顾最近会话/magnifier"。分析 opencode 本地数据库中的会话记录，量化绕弯子信号（重试返工、上下文膨胀、token 浪费、重复劳动、环节瓶颈），产出诊断报告与新 skill 草案。手动触发，分段确认，只读不写 skill 文件。
---

# magnifier

把 opencode 本地数据库里的会话记录"放大镜"式审一遍，找出做事绕弯子的地方，判断工作流是否有进化空间，最终产出**诊断报告 + skill 草案**（人工确认后落地）。

## 铁律

- **只读**：本 skill 只查询 `opencode db`，**绝不允许**直接修改任何 skill 文件或配置。改进落地一律以报告中的草案为准，由用户确认后手动应用。
- **分段确认**：阶段 1（量化指标）跑完必须停下来给用户看，确认后才进入阶段 2（LLM 解读 + 起草）。全程最多停这一次。
- **数据为准**：任何结论必须能追溯到具体会话/查询结果，禁止凭印象编造绕弯子事例。

## 阶段 0：准备与范围

1. 确定数据库路径：`opencode db path`
2. 确定时间窗口天数 `D`（默认 **30**；用户可指定，如 `magnifier 7`）。开始时间戳：
   ```sql
   SELECT (strftime('%s','now')*1000 - <D>*86400000) AS window_start_ms
   ```
3. 汇报范围：窗口内会话数、总 token、总 cost。数据不足（如 < 3 个会话）时明确告知用户样本量小，结论仅作参考。

## 阶段 1：量化指标采集（SQL）

逐条运行以下查询（`opencode db "<SQL>" --format tsv`）。用 `<W>` 代指窗口开始时间戳（毫秒）。**json_extract 依赖 SQLite JSON1，opencode 内置支持，已验证可用。**

### 1.1 会话总览（每会话一行，倒序）

```sql
SELECT s.id, substr(s.title,1,40) AS title, s.directory,
       s.tokens_input, s.tokens_output, s.tokens_reasoning, s.cost,
       (SELECT count(*) FROM message m WHERE m.session_id=s.id) AS msg_n,
       (SELECT count(*) FROM part p WHERE p.session_id=s.id AND json_extract(p.data,'$.type')='tool') AS tool_n,
       (SELECT count(*) FROM part p WHERE p.session_id=s.id AND json_extract(p.data,'$.type')='text') AS text_n,
       CASE WHEN s.time_compacting IS NOT NULL THEN 'YES' ELSE '' END AS compact
FROM session s
WHERE s.time_created >= <W> AND s.time_archived IS NULL
ORDER BY s.time_created DESC;
```

### 1.2 工具调用分布

```sql
SELECT json_extract(data,'$.tool') AS tool, count(*) AS n
FROM part
WHERE json_extract(data,'$.type')='tool' AND session_id IN (SELECT id FROM session WHERE time_created>=<W>)
GROUP BY tool ORDER BY n DESC;
```

### 1.3 失败与重试（状态为 error 的工具调用）

```sql
SELECT session_id, substr((SELECT title FROM session WHERE id=session_id),1,30) AS title,
       json_extract(data,'$.tool') AS tool, count(*) AS err_n
FROM part
WHERE json_extract(data,'$.type')='tool' AND json_extract(data,'$.state.status')='error'
      AND session_id IN (SELECT id FROM session WHERE time_created>=<W>)
GROUP BY session_id, tool ORDER BY err_n DESC;
```

单会话错误率（错误调用/全部调用）用于横向比较，可在结果中手工计算。

### 1.4 重复编辑同一文件（返工信号）

```sql
SELECT session_id, json_extract(data,'$.state.input.filePath') AS fp, count(*) AS n
FROM part
WHERE json_extract(data,'$.type')='tool'
      AND json_extract(data,'$.tool') IN ('edit','write')
      AND json_extract(data,'$.state.input.filePath') IS NOT NULL
      AND session_id IN (SELECT id FROM session WHERE time_created>=<W>)
GROUP BY session_id, fp
HAVING n >= 3
ORDER BY n DESC;
```

### 1.5 token 效率（浪费信号：reasoning 占比 vs 文本产出）

```sql
SELECT s.id, substr(s.title,1,30) AS title,
       s.tokens_input+s.tokens_output+s.tokens_reasoning AS total,
       s.tokens_reasoning,
       round(100.0*s.tokens_reasoning/(s.tokens_input+s.tokens_output+s.tokens_reasoning+1),1) AS reason_pct,
       (SELECT count(*) FROM part p WHERE p.session_id=s.id AND json_extract(p.data,'$.type')='text') AS text_n
FROM session s
WHERE s.time_created >= <W> AND s.time_archived IS NULL
ORDER BY total DESC;
```

### 1.6 重复劳动（同一目录会话数与 token 累积）

```sql
SELECT directory, count(*) AS n, sum(tokens_input+tokens_output+tokens_reasoning) AS total_tokens
FROM session
WHERE time_created >= <W> AND time_archived IS NULL
GROUP BY directory ORDER BY n DESC;
```

### 1.7 环节瓶颈（skill 实际被调用过哪些）

```sql
SELECT json_extract(data,'$.state.input.name') AS skill_name, count(*) AS n
FROM part
WHERE json_extract(data,'$.type')='tool' AND json_extract(data,'$.tool')='skill'
      AND session_id IN (SELECT id FROM session WHERE time_created>=<W>)
GROUP BY skill_name ORDER BY n DESC;
```

### 1.8 瓶颈环节的会话节奏（可选，定位"高 token 低产出"步骤）

```sql
SELECT session_id, count(*) AS n
FROM part
WHERE json_extract(data,'$.type')='step-start'
      AND session_id IN (SELECT id FROM session WHERE time_created>=<W>)
GROUP BY session_id ORDER BY n DESC;
```

### 呈现与确认

把以上结果整理成紧凑表格向用户呈现，并给出初步红旗标注。判定阈值为参考值：

| 信号 | 阈值 |
|---|---|
| 重试 | 同会话 error 工具调用 ≥ 2 次 |
| 返工 | 同文件 edit/write ≥ 3 次 |
| token 浪费 | reasoning_pct > 50% 且 text_n 少（< 10） |
| 上下文膨胀 | compact 标记为 YES，或单会话 token 异常大 |
| 重复劳动 | 同目录会话 ≥ 5 且累计 token 靠前 |

**然后用提问工具请用户确认**是否进入阶段 2，并让用户指定报告文件路径（**默认：`E:\opencode\magnifier\magnifier-report-<YYYY-MM-DD>.md`**，用户另有约定目录时按约定）。

## 阶段 2：LLM 解读 + 起草

用户确认后：

1. **读重点会话原文**：从阶段 1 的异常会话中挑 2~5 个最值得深挖的，用 `opencode export <session_id>` 导出，找出具体的绕弯子链条（例如：某文件被反复 edit → 报错 → 换写法重试 → 最终仍回退）。
2. **盘点现有 skill**：列出 `D:\opencode\config\opencode\skills/*/SKILL.md` 与 `~/.claude/skills/*/SKILL.md` 的 name + description（用 `Get-ChildItem` + `read` frontmatter），判断哪些环节本应有 skill 覆盖却没有，或现有 skill 边界与本次暴露的痛点不匹配。
3. **逐维根因分析**：对每个命中信号，回答"为什么绕弯"：是上下文管理问题、prompt/计划问题、skill 覆盖缺口、还是任务本身碎片化。
4. **起草**：
   - **新 skill**：给出完整 SKILL.md 草案（frontmatter name/description + 正文），遵循 opencode skill 规范（name 小写连字符、description 第三人称、含触发词）。
   - **改进已有 skill**：指明改哪段、怎么改、为什么。
   - **行动建议**：可操作习惯类建议（何时该开新会话、何时该用哪个 skill、何时该 /clear）。

## 阶段 3：落盘报告

把五章完整写入阶段 1 确认的报告文件：

1. **量化指标总览**（阶段 1 表格，附红旗标注）
2. **重点会话清单**（含深挖出的具体绕弯子链条）
3. **根因分析**（逐信号归因）
4. **skill 改进与新增草案**（完整 SKILL.md 草案 + 改进 diff 描述）
5. **行动建议**（操作级建议）

最后明确告知用户：**报告已写好，改动需人工应用**——skill 文件与配置请自行按草案修改（或让另一个会话应用），本 skill 保持只读。

## 注意事项

- `opencode db` 输出中文可能乱码，重定向到文件用 `Read` 工具查看可避免截断。
- 时间戳均为毫秒（Unix ms）；窗口过滤用 `time_created >= <W>`。
- 会话可能被归档（`time_archived`），默认排除。
- 若某条查询报错（如缺少 JSON 函数），降级为读取 `opencode export` 原始 JSON 手工统计，并把问题记入报告。
