---
name: clash-failover
description: 当访问 GitHub、HuggingFace 等外网资源失败时，自动检测并启动本机 Clash Verge 代理，等待就绪后重试。用中文触发：连不上GitHub、访问HuggingFace失败、网络超时、拉不动代码、克隆仓库失败、pip安装超时、开VPN、启动代理、Clash打不开。负责：诊断外网连通性 → 检测/启动 Clash Verge → 等待混合端口就绪 → 验证代理生效 → 重试原操作。
---

# Clash 故障自动恢复（Proxy Failover）

本机 Clash Verge 是唯一出口代理。当任何外网操作失败（GitHub / HuggingFace / pip / git clone / webfetch 等），按本流程自动拉起 Clash Verge 并重试。

## 环境事实（写死，避免每次重查）

- Clash Verge 安装目录：`D:\software\vpn\clash-new\Clash Verge\clash-verge.exe`
- 混合代理端口（mixed-port）：**7897**
- 内核：`verge-mihomo.exe`（同目录）
- 配置文件目录：`%APPDATA%\io.github.clash-verge-rev.clash-verge-rev\`
- 配置里 `enable_system_proxy: true`，但 **opencode 的 webfetch 走进程自己的网络栈**，不受系统代理影响——必须依赖 `HTTP_PROXY`/`HTTPS_PROXY` 环境变量，且只在 opencode **启动时**生效。

## 失败症状 → 处置对照

| 症状 | 处置 |
|---|---|
| 端口 7897 关闭且无 clash 进程 | 启动 Clash Verge，等待端口就绪 |
| 有 clash-verge.exe 但窗口挂起（Hang） | 先杀残留 verge-mihomo 再重启主程序 |
| 只有 verge-mihomo 残留、主程序不在 | 杀残留内核，重启主程序 |
| 端口开了但 webfetch 仍失败 | 见下方「webfetch 特殊处理」 |

## 工作流程

### 1. 诊断（用 bash 快速判断，不要猜）

```powershell
# 一次性判断：端口是否监听 + 进程是否在
$r = Test-NetConnection -ComputerName 127.0.0.1 -Port 7897 -WarningAction SilentlyContinue -InformationLevel Quiet
"port7897=$r"
Get-Process -Name clash-verge, verge-mihomo -ErrorAction SilentlyContinue | Select-Object ProcessName, Id, Responding
```

### 2. 按症状处置

**情况 A：完全没运行（端口关 + 无进程）**
```powershell
Start-Process "D:\software\vpn\clash-new\Clash Verge\clash-verge.exe"
```

**情况 B：有进程但端口没开 / 有残留内核**（常见：上次崩溃残留 verge-mihomo）
```powershell
Stop-Process -Name verge-mihomo, clash-verge -Force -ErrorAction SilentlyContinue
Start-Sleep -Seconds 2
Start-Process "D:\software\vpn\clash-new\Clash Verge\clash-verge.exe"
```

### 3. 等待就绪（轮询端口，最多 30 秒）

```powershell
$ok = $false
for ($i = 0; $i -lt 15; $i++) {
  Start-Sleep -Seconds 2
  if (Test-NetConnection -ComputerName 127.0.0.1 -Port 7897 -WarningAction SilentlyContinue -InformationLevel Quiet) { $ok = $true; break }
}
"ready=$ok"
```

### 4. 验证代理真能出网（用 Clash 自己的出口测试）

```powershell
$env:HTTPS_PROXY = 'http://127.0.0.1:7897'
$env:HTTP_PROXY  = 'http://127.0.0.1:7897'
try {
  $ip = Invoke-RestMethod -Uri 'https://api.ipify.org' -TimeoutSec 15
  "proxy-ok exit=$ip"
} catch { "proxy-fail $($_.Exception.Message)" }
```
出口 IP 是国外地址（如 209.141.x.x）即成功。

### 5. 重试原操作

代理就绪后，对**任何 bash 内的网络操作**（git clone、pip、curl、Invoke-RestMethod），**先注入环境变量**再执行：

```powershell
$env:HTTPS_PROXY = 'http://127.0.0.1:7897'; $env:HTTP_PROXY = 'http://127.0.0.1:7897'
git clone ...
```

## webfetch 特殊处理（重要）

`webfetch` 工具 = opencode 进程内发的请求，**只认进程启动时的 `HTTP_PROXY`/`HTTPS_PROXY` 环境变量**，且只能依赖那次启动时是否已持久化。

- 如果 opencode 启动时已通过 `setx` 设置了代理 → 端口一开 webfetch 自动恢复。
- 如果没设置 → 即使 Clash 启动了，webfetch 仍可能失败。此时**不要反复空转重试**，直接告诉用户二选一：
  1. 持久化代理变量后重启 opencode（推荐）：
     ```powershell
     setx HTTP_PROXY "http://127.0.0.1:7897"
     setx HTTPS_PROXY "http://127.0.0.1:7897"
     setx ALL_PROXY "http://127.0.0.1:7897"
     ```
  2. 或用 bash 里的 Invoke-RestMethod / git 走代理完成同一件事。

## 子代理（subagent）提示（重要）

> **历史已重演 2 次（2026-09 核验公司任务：同域 webfetch 连败 10 次白烧 $0.99；更早一次 44 次）**，根因是父会话派发时没带降级规则。派发任何需要外网调研的 subagent（@general/@explore/@task），prompt 末尾必须原样附加以下两行——这是父会话的强制动作，不是子代理自觉：
>
> 1. 降级规则：webfetch 同一域名累计失败 2 次即永久放弃该域（禁止再试该域的 URL 变体或 /llms.txt），立即改用搜索引擎/第三方来源；transport error 连续 2 次视为网络不通，报告 blocked 并停止重试，不要空转。
> 2. 涉及境外站连不上时，直接放弃并标注 blocked，由主会话决定是否走代理，你（子代理）不要自行反复重试。

`@general` / `@explore` / `@task` 等子代理**不加载本技能**，且 `webfetch` 在其独立进程里同样只认启动时的代理环境变量。三个调研子代理曾因被墙盲目重试 webfetch 44 次、白烧约 100K token。因此：

- **启动任何需外网调研的子代理前**，在主会话 prompt 中附加一行：
  > 外网（GitHub/HuggingFace/期刊站等）若连接失败，先调用 clash-failover 技能诊断并启动本机代理，不要盲目重试 webfetch；bash 网络操作先注入 `$env:HTTPS_PROXY='http://127.0.0.1:7897'`。
- 子代理内 webfetch 连续失败 ≥ 2 次时，视为代理未生效，主会话主动跑一次「诊断」而非让子代理继续重试。
- 若子代理没有 clash-failover 技能可用，退化为：主会话诊断代理 → 确认端口就绪 → 告知子代理改走 bash+Invoke-RestMethod 并注入代理变量。

## 注意事项

- 别在用户没要求时擅自 `setx` 改环境变量，先说明再做。
- Clash 未启动时不要执行依赖代理的 bash 命令（会直接超时）。
- 每次会话开头如果外网操作失败，先跑一次「诊断」再动手，避免误杀正常运行的进程。
- 主程序挂起（Application Hang）是本机历史故障，处置 B 是标准解法：杀残留 → 重启。
