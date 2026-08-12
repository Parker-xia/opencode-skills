---
name: magnifier
description: Analyze workflows / detect detours / workflow evolution / review recent sessions / magnifier. Reviews session records in the local opencode database, quantifies detour signals (retries and rework, context bloat, token waste, duplicated effort, bottleneck stages), and produces a diagnostic report plus a draft skill. Manually triggered, confirmed in stages, read-only (never writes skill files).
---

# magnifier

Reviews the session records in the local opencode database under a "magnifying glass" to find places where work went around in circles, judge whether the workflow has room to evolve, and finally produces a **diagnostic report + skill draft** (applied only after human confirmation).

## Iron rules

- **Read-only**: this skill only queries `opencode db` and is **never allowed** to directly modify any skill file or configuration. Improvements are always delivered as drafts in the report and applied manually by the user after confirmation.
- **Stage confirmation**: stage 1 (quantitative metrics) must stop and show the user, and only after confirmation may stage 2 (LLM interpretation + drafting) begin. At most one such pause for the whole run.
- **Data-driven**: every conclusion must trace back to a concrete session/query result; fabricating detour examples from memory is forbidden.

## Stage 0: preparation and scope

1. Determine the database path: `opencode db path`
2. Determine the time-window length in days `D` (default **30**; the user may specify, e.g. `magnifier 7`). Window start timestamp:
   ```sql
   SELECT (strftime('%s','now')*1000 - <D>*86400000) AS window_start_ms
   ```
3. Report scope: number of sessions in the window, total tokens, total cost. If the sample is too small (e.g. fewer than 3 sessions), tell the user explicitly that conclusions are for reference only.

## Stage 1: quantitative metric collection (SQL)

Run each query below (`opencode db "<SQL>" --format tsv`). Use `<W>` for the window start timestamp (milliseconds). **json_extract relies on the SQLite JSON1 extension, which opencode supports out of the box (verified).**

### 1.1 Session overview (one row per session, descending)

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

### 1.2 Tool call distribution

```sql
SELECT json_extract(data,'$.tool') AS tool, count(*) AS n
FROM part
WHERE json_extract(data,'$.type')='tool' AND session_id IN (SELECT id FROM session WHERE time_created>=<W>)
GROUP BY tool ORDER BY n DESC;
```

### 1.3 Failures and retries (tool calls whose state is error)

```sql
SELECT session_id, substr((SELECT title FROM session WHERE id=session_id),1,30) AS title,
       json_extract(data,'$.tool') AS tool, count(*) AS err_n
FROM part
WHERE json_extract(data,'$.type')='tool' AND json_extract(data,'$.state.status')='error'
      AND session_id IN (SELECT id FROM session WHERE time_created>=<W>)
GROUP BY session_id, tool ORDER BY err_n DESC;
```

Per-session error rate (error calls / all calls) can be computed by hand from the results for cross-comparison.

### 1.4 Repeated edits to the same file (rework signal)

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

### 1.5 Token efficiency (waste signal: reasoning share vs text produced)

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

### 1.6 Duplicated effort (sessions per directory and accumulated tokens)

```sql
SELECT directory, count(*) AS n, sum(tokens_input+tokens_output+tokens_reasoning) AS total_tokens
FROM session
WHERE time_created >= <W> AND time_archived IS NULL
GROUP BY directory ORDER BY n DESC;
```

### 1.7 Bottleneck stages (which skills were actually invoked)

```sql
SELECT json_extract(data,'$.state.input.name') AS skill_name, count(*) AS n
FROM part
WHERE json_extract(data,'$.type')='tool' AND json_extract(data,'$.tool')='skill'
      AND session_id IN (SELECT id FROM session WHERE time_created>=<W>)
GROUP BY skill_name ORDER BY n DESC;
```

### 1.8 Session pacing of bottleneck stages (optional; locate "high token, low output" steps)

```sql
SELECT session_id, count(*) AS n
FROM part
WHERE json_extract(data,'$.type')='step-start'
      AND session_id IN (SELECT id FROM session WHERE time_created>=<W>)
GROUP BY session_id ORDER BY n DESC;
```

### Presentation and confirmation

Tidy the results into compact tables for the user with preliminary red-flag annotations. Reference thresholds:

| Signal | Threshold |
|---|---|
| Retry | >= 2 error tool calls in one session |
| Rework | >= 3 edit/write to the same file |
| Token waste | reasoning_pct > 50% and few text messages (< 10) |
| Context bloat | compact flagged YES, or a single session with unusually many tokens |
| Duplicated effort | >= 5 sessions in the same directory and tokens rank high |

**Then use the question tool to ask the user whether to proceed to stage 2, and ask the user to specify the report file path (default: `E:\opencode\magnifier\magnifier-report-<YYYY-MM-DD>.md`; use the user's preferred directory if one is agreed).**

## Stage 2: LLM interpretation + drafting

After the user confirms:

1. **Read the key session transcripts**: pick the 2-5 most suspicious sessions from stage 1 and export them with `opencode export <session_id>`; find concrete detour chains (e.g. a file edited repeatedly -> error -> retried with a different approach -> eventually reverted anyway).
2. **Inventory existing skills**: list the name + description of `D:\opencode\config\opencode\skills/*/SKILL.md` and `~/.claude/skills/*/SKILL.md` (via `Get-ChildItem` + reading the frontmatter); determine which stages should have had skill coverage but do not, or whose existing skill boundaries do not match the pain points surfaced this run.
3. **Root-cause analysis per dimension**: for each hit signal, answer "why the detour": is it a context-management problem, a prompt/planning problem, a skill-coverage gap, or the task itself being fragmented.
4. **Draft**:
   - **New skill**: give a complete SKILL.md draft (frontmatter name/description + body), following the opencode skill conventions (lowercase hyphenated name, third-person description, including trigger words).
   - **Improve existing skill**: specify which part to change, how, and why.
   - **Action advice**: actionable habit-level advice (when to open a new session, when to use which skill, when to /clear).

## Stage 3: write the report

Write the complete five chapters into the report file confirmed in stage 1:

1. **Quantitative overview** (stage 1 tables with red-flag annotations)
2. **Key session list** (including the specific detour chains dug out)
3. **Root-cause analysis** (attribution per signal)
4. **Skill improvements and new drafts** (complete SKILL.md drafts + improvement diff descriptions)
5. **Action advice** (operational-level suggestions)

Finally tell the user clearly: **the report is written; changes must be applied manually** — apply skill files and configuration yourself per the drafts (or have another session apply them). This skill stays read-only.

## Notes

- `opencode db` output may garble Chinese characters; redirect to a file and view with the `Read` tool to avoid truncation.
- Timestamps are in milliseconds (Unix ms); filter the window with `time_created >= <W>`.
- Sessions may be archived (`time_archived`); excluded by default.
- If a query errors (e.g. missing JSON functions), fall back to reading `opencode export` raw JSON and counting by hand, and record the problem in the report.
