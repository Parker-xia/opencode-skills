---
name: web-research
description: 中文网页调研与信息检索。用中文触发：搜一下/查资料/查公司/尽调/找公众号文章/工商信息/查企业/搜索反爬/Playwright 抓网页/查指南/查竞品/调研报告/网页总是打不开。负责按升级阶梯完成检索：先判断直连还是走代理，再按渠道分工（webfetch → 搜索引擎 → 搜狗微信 → 天眼查 → Playwright 真实浏览器），逐层破解反爬，多源交叉验证后输出结论；"搜不到"本身也是结论。任何涉及"上网找公开资料"的任务（含英文/国际站的指南、竞品、论文外网页）都应加载本 skill，避免对同一站点反复试 URL 撞墙；纯学术文献走 academic-search。
---

# Web Research（网页调研与反爬检索）

针对中文互联网的信息检索。核心思路：**按渠道分工、按反爬层级升级、多源交叉验证**。避免在一个入口上反复空转。

## 铁律

0. **触发即加载**：只要任务涉及"上网找资料/查论文/搜信息"，第一步就加载本 skill 再动手。不要先 webfetch 撞墙 5 次才想起来加载。撞墙（webfetch 失败）2 次以内就升级到 Playwright 或换渠道，禁止反复用同一方式重试。
1. **先判断直连还是代理**：国内站（`.cn`、`.qq.com`、`.baidu.com`、`.sogou.com`、天眼查等）走**直连**（NO_PROXY 已含白名单），不要带代理；境外站（Google、GitHub、api.ipify.org 等）才走 `127.0.0.1:7897`。带错代理会被"按 IP 封"（境外出不了国内站，反之亦然）。
2. **按反爬层级升级，不硬刚**：webfetch 失败 → 换渠道/换搜索词 → Playwright 真实浏览器 → 人类在环。同一入口失败 2 次就降级，别空转。
3. **渠道对事不对网**：搜公众号文章走搜狗微信，查工商主体走天眼查，搜通用信息走百度/必应——找对渠道胜过到处乱试。
4. **多源交叉验证**：结论至少两个独立来源支撑。"查无此名/无公开信息"在尽调里是有价值的确凿结论，别当成失败。
5. **学术文献另走 academic-search skill**：查论文/arxiv/按引用排序找高被引论文时，加载 `academic-search`（arxiv 按标题搜、OpenAlex 按期刊过滤），不要用本 skill 的通用搜索去硬搜学术。

## 本机渠道可用矩阵（硬事实，先信这个，不要重新试探）

| 渠道 | 实测结果 | 结论 |
|---|---|---|
| 百度 | 29/29 成功 | 通用搜索**首选** |
| 必应 | 11/11 成功 | 通用搜索**次选** |
| Google 网页搜索 | 0/7 成功（transport/429） | **禁止作为首选，不要重试** |
| html.duckduckgo.com | 0/4 成功 | **禁止使用** |
| 搜狗网页搜索 | 偶发 403 | 仅用于搜狗微信入口 |
| 高校 rsc.*/zp.* 子站 | 常见 412/transport | 直接换搜索引擎或机构镜像，不猜 URL 变体 |

> 数字随本机网络变化，以 `session-guard` 熔断提示里的实测数为准；但「百度/必应优先、Google/DDG 不可靠」这一结论稳定成立。

## 派发子代理时必须下传

用 task/general subagent 做批量检索时，**必须**把上面的矩阵（至少「百度/必应优先，禁用 Google/html.duckduckgo」这句）复制进子代理 prompt。否则每个子代理都会把 Google/DDG 重新撞一遍、再被熔断，重复付学费（实测 6 个招聘调研子代理各自重走了一遍）。

## 渠道分工表

| 需求 | 首选渠道 | 方式 |
|---|---|---|
| 有具体链接（微信文章/网页） | 目标站 | webfetch 直连 |
| 通用关键词搜索 | 百度 → 必应 | webfetch |
| 公众号文章检索 | 搜狗微信（weixin.sogou.com） | Playwright |
| 公司/产品信息 | 百度/必应 → 搜狗微信 | webfetch / Playwright |
| 工商主体（法律名/注册/法代/股东） | 天眼查 | Playwright |
| 融资/媒体报道 | 百度资讯、必应新闻 | webfetch |
| 英文/海外站 | Google / Bing（走代理） | webfetch / Playwright |

## 反爬四层与对策

| 层级 | 特征 | 对策 |
|---|---|---|
| 无反爬 | 正常返回 HTML | webfetch / curl |
| JS 挑战 | 返回加密乱码/空白/JS 需要执行 | **Playwright 真实浏览器**（浏览器自己执行 JS）|
| 图片验证码 | 滑块/选图/拖动图片转正 | 需图像识别，投入产出比低 → 直接**人类在环** |
| 按 IP 封 | 提示"访问被阻断"、405、429 | 换出口（国内站直连、境外站走代理）或人类在环 |

## 升级阶梯（决策流程）

```
1. 有链接 → webfetch 目标 URL
   ├─ 成功 → 阅读/整理/交差
   └─ 失败（验证码/JS/429）→ 步骤 2
2. 关键词搜索（webfetch）
   ├─ 百度 / 必应 → 有结果则深入
   └─ 无结果或全部无关 → 步骤 3
3. 换专项渠道
   ├─ 公众号内容 → Playwright + 搜狗微信
   ├─ 工商主体   → Playwright + 天眼查
   └─ 媒体报道   → 百度资讯
4. 仍不行 → 换搜索词（中文名/英文名/产品名/法人名分头搜）
5. 验证码墙 → 人类在环：请用户浏览器操作后贴结果
6. 输出：整理 + 交叉验证 + 来源标注 + 置信度
```

## 来源失败熔断（403 / 404 / 429 / timeout）

"同一方式失败 2 次就换"还不够——对同一站点反复猜 URL 变体，会在单次调研里攒出几十次无效调用。改为**以域名/API 为单位计数并熔断**：

- 同一精确 URL 失败一次：不得原样立即重试，直接进入下一步决策。
- 同一域名累计 2 次 403/404：**熔断该域**，停止继续猜该站的同类 URL；改用搜索引擎、结构化数据库（如 CrossRef/PubMed/ClinicalTrials）、作者主页或机构镜像。
- 429：记录限流并退避；退避后仍失败则换数据源，禁止对同一 API 并行轰炸。
- Transport error：先判断是否全局网络问题（同时段其他主机也失败才走 `clash-failover`）；仅单主机失败则按上表换源，不要重复点同一地址。
  - 同一并行批次里同一域名出现 2 次 transport error（例：`caiso.com/todays-outlook/supply` 与 `/demand` 同秒失败）即视为该域不可用，本会话不再重试该域任何 URL；只有多域同时 transport error 才判全局网络。
- 并行 webfetch 每批 ≤ 5 个 URL；同批部分成功部分失败时，不自动重试失败项，先按域名记录状态再换源。
- 每个来源记录状态：`verified / partial / blocked / unavailable`；最终结论必须保留"不可获取"项，不得悄悄丢弃。学术/权威内容尤其要写清"该站未公开、无法核实"，而不是留白。

对应到升级阶梯：webfetch 首次失败进入第 2 步前先记下该域名失败次数；域名已被熔断时，直接从第 3/4 步换渠道，不再回到第 1 步试同站其他 URL。

## Playwright 工具（本机已装）

- 安装位置：`E:\opencode\Invest\scraper\`（`playwright-core`，用系统 Edge 无头，不下载 Chromium）。
- 核心用法（Node）：
  ```js
  const { chromium } = require('playwright-core');
  const browser = await chromium.launch({
    channel: 'msedge', headless: true,
    args: ['--disable-blink-features=AutomationControlled', '--no-proxy-server']
  });
  // newContext 里显式设置真实 Chrome UA（避免被 HeadlessChrome 特征识别）
  ```
- 已内置脚本：
  - `node tyc-search.js "关键词"` → 天眼查搜公司，输出结果数与列表（国内站，带 `--no-proxy-server` 直连）。
- 实测可用矩阵：搜狗微信 ✅（绕过验证码）、天眼查 ✅（直连无障碍）、爱企查 ❌（滑块）、企查查 ❌（按 IP 封境外出口）、Google ❌（429）。
- 需要时按此模式写新脚本：launch msedge → newContext(UA) → goto → waitForTimeout → 提取 innerText/title → close。用完必须 `browser.close()`。

## 微信内容检索（特别说明）

- 有文章链接 → webfetch 直连 `mp.weixin.qq.com/s/...`（`.qq.com` 在 NO_PROXY，直连）。
- 只有关键词 → 搜狗微信 `weixin.sogou.com/weixin?type=2&query=<词>`，必须 Playwright（webfetch 必被验证码拦）。
- 微信 App 内"搜一搜"无网页接口 → 请用户手机上搜完发链接，别硬刚。

## 常见坑

- **假阳性**：搜索命中同名不同人（例："猿渡"能命中日籍译者"猿渡静子"）。交叉核对行业、地区、法人后再下结论。
- **品牌名 ≠ 法律主体名**：天眼查查不到"品牌名"不代表公司不存在，可能挂在创始人其他公司名下；把这条写进结论。
- **webfetch 失败 ≠ 公司不存在**：先区分"反爬拦截"和"真无信息"（换个渠道/浏览器再确认）。
- **代理出口 IP 影响**：境外 IP 访问国内工商站会被 405/验证码拦截，务必 `--no-proxy-server` 直连。
