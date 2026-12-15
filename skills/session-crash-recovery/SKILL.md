---
name: session-crash-recovery
description: 崩溃/重启/会话意外中断后的断点恢复。用中文触发：电脑死机了/蓝屏重启/上次写到一半/会话断了/恢复刚才的进度/继续刚才没做完的/死机后恢复/崩溃恢复。负责定位上一个中断的 opencode 会话、从数据库提取最后状态（已完成文件、正在执行的步骤、未落盘设计），先盘点磁盘已有产物再补全缺失部分，避免重做与重复考古。凡是用户提到死机、断电、强制重启、会话意外中断后要接着做，一律先加载本 skill；不是用来做日常工作流分析的（那用 magnifier）。
---

# session-crash-recovery（崩溃后断点恢复）

## 铁律

1. **先盘点磁盘，再查数据库**：先用 glob/目录列表确认哪些文件已经写盘，禁止在未看磁盘前认定"全丢了"。
2. **只恢复缺口**：数据库只用来找回“设计意图 / 最后执行到哪一步 / 已完成但未落盘的结论”，不批量复活文件；已有文件不覆盖，除非用户确认。
3. **先写设计/骨架再写实现**：恢复后立即把要补的 SKILL.md/设计文档先落盘（哪怕草稿），再写脚本，防止二次中断全部丢失。
4. **证据最小化**：只查 part 的类型统计、tool input 摘要、最后若干条消息；不导出整段对话，不复制密钥或长外部响应。
5. **一个恢复会话只恢复一个目标**：恢复完成后若还要继续开发/验证/文档，建议用户新开会话或先写交接文件。

## 步骤

1. 确认当前目录和中断时间点：`Get-Date`；最近一次改写文件的时间。
2. 找上一个会话（PowerShell 需先设 `[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()`，否则中文乱码）：

   ```powershell
   opencode db "SELECT id, title, datetime(time_created/1000,'unixepoch','localtime') created, datetime(time_updated/1000,'unixepoch','localtime') updated FROM session WHERE directory='<项目目录>' ORDER BY time_updated DESC LIMIT 5" --format tsv
   ```

   找 `time_updated` 最接近中断时间、且结尾工具状态为 `running`/报错的会话。
3. 看最后执行到哪一步：

   ```powershell
   opencode db "SELECT datetime(p.time_created/1000,'unixepoch','localtime'), json_extract(p.data,'$.type'), json_extract(p.data,'$.tool'), json_extract(p.data,'$.state.status'), substr(COALESCE(json_extract(p.data,'$.state.input.filePath'),json_extract(p.data,'$.state.input.command'),json_extract(p.data,'$.state.input.name'),''),1,160) FROM part p WHERE p.session_id='<sid>' ORDER BY p.time_created DESC LIMIT 40" --format tsv
   ```

4. 找回未落盘的设计/结论（仅在磁盘缺失时）：

   ```powershell
   opencode db "SELECT datetime(p.time_created/1000,'unixepoch','localtime'), substr(json_extract(p.data,'$.text'),1,800) FROM part p JOIN message m ON m.id=p.message_id WHERE p.session_id='<sid>' AND json_extract(p.data,'$.type')='text' AND json_extract(m.data,'$.role')='user' ORDER BY p.time_created" --format tsv
   ```

   tool 的 `write` 入参 `content` 仅在用户要求“逐字还原”时才取，并先与磁盘现有文件比对。
5. 列缺口清单（文件 → 已有 / 缺失 / 半成品），与用户确认后按“设计文档 → 最小脚本 → 渲染/测试 → 收尾文档”顺序补全。
6. 验收：至少运行一次语法检查/最小示例；把恢复结论写到项目 `progress.md`（或新建一个简短交接段落）。

## 来源

2026-11-30 会话 `ses_dd4a8c3e` 在写 `scripts/find_engine.py` 时死机，后续 `ses_dd48761d` 用约 18 次 SQL 考古才恢复 skill 设计，耗 244k token。本 skill 固化该流程以减少摸索与二次中断损失。
