# Spec 配方：从模板到你的产品

这份文档只覆盖产品路线图用得到的 spec 子集。完整语法在
`../cvpr-figure/references/spec-language.md`；需要新形状/图片槽时再去读。

## 0. 最小骨架

```yaml
figure:
  id: l0-context
  width: 720            # 默认画布宽度，单位 pt；不要轻易改
  # height: 360         # 可选：强制最小高度，用来做 16:9 留白

paper: product.yaml     # 共享字体/角色/符号；文件名叫 product.yaml，键必须叫 paper

layout: row             # 顶层布局：row | col | grid
gap: 16

panels:
  - id: users
    title: "Users & Jobs"
    title_italic: false
    frame: dashed
    body:
      - {id: primary, text: "Primary User", role: input}

edges:
  - {from: users, to: surfaces, color: grey.deep, label: "flow", lw: box}

legend:
  corner: sw
  dir: row
  items:
    - {text: "flow", kind: arrow, color: grey.deep}

caption: >-
  \textbf{One sentence claim.} The explanation. The bold box is detailed at the
  next level.
```

`product.yaml` 只写一次：

```yaml
venue: generic
font: helvetica
type_scale: 1.1
roles:
  input: grey.light
  encoder: blue.light
  core: orange.light
  memory: red.light
  temporal: gold.light
  aux: teal.pale
  neutral: grey.pale
  output: green.soft
  loss: red.soft
symbols: {}
```

## 1. 语法速查（产品图够用）

### 容器

| 键 | 作用 |
|---|---|
| `panels` | 顶层横向/纵向分区，每个 panel 是一个带标题的框 |
| `body` | 子节点列表；panel/group 都有 |
| `row` / `col` / `stack` | 行/列/堆叠容器；可写成 `row: [...]` 或 `row: {gap: 6, body: [...]}` |
| `group` | 带底色/边框的子区域：`group: {id, title, frame: region, fill: orange.pale, body: [...]}` |
| `valign` | panel 在顶层行里的垂直对齐：`top` `middle` `bottom` |

### 节点

| 键 | 作用 |
|---|---|
| `id` | 边和 `parent` 引用它；必须唯一 |
| `text` | 标签；支持 `\n` 换行和 `**bold**` 行内标记 |
| `role` | 语义色：`input` `encoder` `core` `memory` `temporal` `aux` `neutral` `output` `loss` |
| `bold` | 加粗：护城河/硬步骤/关键服务 |
| `dash` | 虚线边框：范围外、可选、兜底 |
| `caption` | 框下方小字：下钻提示、失败条件、数字 |
| `fill` | 直接覆盖颜色（少用；会绕开 `product.yaml`） |
| `shape` | 默认 `box`；`text` 是纯文字；`spacer` 是占位；其他见完整语法 |

### 边

| 键 | 作用 |
|---|---|
| `from` / `to` | panel id、node id，或带端口的 `node.e` / `node.w` / `node.n` / `node.s` |
| `label` | 边上的文字；短，2–4 个词 |
| `color` | 角色名（`core`）或调色板（`grey.deep` `orange.deep` `red.deep`） |
| `lw` | `hairline` `box` `flow` `emphasis`；主路径用 `box`，反馈用细线 |
| `dash` | `true` 或 `flow` `thin` `region`；反馈/失败路径用 |
| `route` | `auto` `straight` `hv` `vh` `bus`；`bus` 适合多条线共享走廊 |
| `bend` | `bus` 的绕行距离，默认 12；复杂处试 6–9 |

### 图例与标题

- `legend.items[].kind`：`arrow` `swatch` `dashed` `line`。图例只列**图里真的用到**的线型和颜色。
- `caption` 支持 `\textbf{}`；每张图必须有 claim。
- `figure.height` 只加高画布，不移动内容；内容仍在顶部。需要底部留白时用它。

## 2. 五张图的配方

### 配方 A · L0 价值链路

四列：用户 → 表面 → 能力 → 平台。护城河节点 `bold: true` + `caption: "detail: l1-architecture.yaml"`。

```yaml
figure: {id: l0-context, width: 720}
paper: product.yaml
layout: row
gap: 16
panels:
  - id: users
    title: "Users & Jobs"
    title_italic: false
    frame: dashed
    body:
      - {id: primary, text: "Primary User", role: input}
      - {id: secondary, text: "Secondary User", role: input}
      - {id: admin, text: "Admin / Buyer", role: input}
  - id: surfaces
    title: "Product Surface"
    title_italic: false
    frame: dashed
    body:
      - {id: web, text: "Web UI", role: encoder}
      - {id: mobile, text: "Mobile UI", role: encoder}
      - {id: api, text: "Public API", role: encoder}
  - id: capabilities
    title: "Core Capabilities"
    title_italic: false
    frame: solid
    frame_color: orange.deep
    fill: orange.pale
    body:
      - {id: intake, text: "Data Intake", role: core}
      - {id: engine, text: "Core Engine", role: core, bold: true,
         caption: "detail: l1-architecture.yaml"}
      - {id: deliver, text: "Delivery", role: core}
      - {id: learn, text: "Feedback Loop", role: core}
  - id: platform
    title: "Platform & Dependencies"
    title_italic: false
    frame: dashed
    body:
      - {id: store, text: "Primary Store", role: memory}
      - {id: queue, text: "Queue / Jobs", role: temporal}
      - {id: vendor, text: "Third-party API", role: aux}
      - {id: obs, text: "Observability", role: neutral}
edges:
  - {from: users, to: surfaces, color: grey.deep}
  - {from: surfaces, to: capabilities, color: orange.deep, label: "requests", lw: box}
  - {from: capabilities, to: platform, color: grey.deep, label: "state + calls", lw: box}
```

### 配方 B · L1 分层架构

五列：客户端 → 边缘 → 核心服务 → 状态与外部。核心服务 4–6 个；关键服务加粗并指向 L2。
状态和外部用 `group` 分组，避免一列 8 个框。

```yaml
figure: {id: l1-architecture, width: 720}
paper: product.yaml
layout: row
gap: 14
panels:
  - id: clients
    title: "Clients"
    title_italic: false
    frame: dashed
    body:
      - {id: web, text: "Web Client", role: input}
      - {id: mobile, text: "Mobile Client", role: input}
      - {id: api, text: "Partner API", role: input}
  - id: edge
    title: "Edge & Identity"
    title_italic: false
    frame: dashed
    body:
      - {id: cdn, text: "CDN / cache", role: neutral}
      - {id: gw, text: "API Gateway", role: encoder}
      - {id: auth, text: "Auth & Tenancy", role: encoder}
  - id: services
    title: "Core Services"
    title_italic: false
    frame: solid
    frame_color: orange.deep
    fill: orange.pale
    body:
      - {id: ingest, text: "Ingestion", role: core}
      - {id: query, text: "Query & Answer", role: core, bold: true,
         caption: "detail: l2-pipeline.yaml"}
      - {id: workspace, text: "Workspace", role: core}
      - {id: billing, text: "Billing", role: neutral}
  - id: resources
    title: "State & External"
    title_italic: false
    frame: dashed
    body:
      - group:
          id: state
          title: "Our state"
          title_pos: above
          title_size: 7.0
          frame: region
          gap: 4
          body:
            - {id: pg, text: "Postgres", role: memory}
            - {id: vec, text: "Vector DB", role: memory}
            - {id: obj, text: "Object Store", role: memory}
      - group:
          id: ext
          title: "Third-party"
          title_pos: above
          title_size: 7.0
          frame: region
          gap: 4
          body:
            - {id: llm, text: "LLM Provider", role: aux}
            - {id: oauth, text: "OAuth / Email", role: aux}
edges:
  - {from: clients, to: edge, color: grey.deep}
  - {from: edge, to: services, color: orange.deep, label: "requests", lw: box}
  - {from: services, to: resources, color: grey.deep, label: "read/write · calls", lw: box}
```

### 配方 C · L2 流水线 + 失败路径

五列：输入 → 准备 → 核心路径 → 护栏 → 输出。`group` 里竖排核心步骤，硬步骤加粗；
`fallback` 放在护栏列，用 `dash: true` + `caption: "on low confidence"`。失败箭头从
`safety.s` 到 `fallback.n`，短且不跨框。

```yaml
figure: {id: l2-pipeline, width: 720}
paper: product.yaml
layout: row
gap: 12
panels:
  - id: input
    title: "Input"
    title_italic: false
    frame: dashed
    body:
      - {id: request, text: "Request", role: input}
      - {id: context, text: "Tenant context", role: input}
  - id: prepare
    title: "Prepare"
    title_italic: false
    frame: dashed
    body:
      - {id: auth, text: "Auth & quota", role: encoder}
      - {id: rewrite, text: "Normalise input", role: encoder}
  - id: core
    title: "Core Path -> L3"
    title_italic: false
    frame: solid
    frame_color: orange.deep
    fill: orange.pale
    body:
      - group:
          id: steps
          frame: region
          frame_color: orange.deep
          gap: 4
          body:
            - {id: step1, text: "Step 1", role: core}
            - {id: step2, text: "Step 2 (hard part)", role: core, bold: true}
            - {id: step3, text: "Step 3", role: core}
            - {id: step4, text: "Assemble result", role: core}
  - id: guard
    title: "Guardrails"
    title_italic: false
    frame: dashed
    body:
      - {id: check, text: "Policy check", role: temporal}
      - {id: safety, text: "Safety filter", role: temporal}
      - {id: fallback, text: "Fallback result", role: neutral, dash: true,
         caption: "on low confidence"}
  - id: output
    title: "Output"
    title_italic: false
    frame: dashed
    body:
      - {id: result, text: "Result + sources", role: output}
      - {id: feedback, text: "Feedback event", role: output}
edges:
  - {from: input, to: prepare, color: grey.deep}
  - {from: prepare, to: core, color: orange.deep, lw: box}
  - {from: core, to: guard, color: orange.deep, lw: box}
  - {from: guard, to: output, color: grey.deep}
  - {from: safety.s, to: fallback.n, color: red.deep, dash: true, lw: thin}
```

### 配方 D · L3 模块细节

四列：接口入 → 组件（两条路径 → 融合 → Top-k）→ 接口出；右侧单独一列 Risks & SLO。
两条路径并排放在 `row` 里，各自向下汇到 `fuse.n`，再进 `topk`。风险列用 `loss`，
数字用标签写清。

```yaml
figure: {id: l3-detail, width: 720}
paper: product.yaml
layout: row
gap: 10
panels:
  - id: in
    title: "Interface in"
    title_italic: false
    frame: dashed
    body:
      - {id: req, text: "Request object", role: input}
      - {id: filters, text: "Tenant + filters", role: input}
  - id: module
    title: "The Component"
    title_italic: false
    frame: solid
    frame_color: orange.deep
    fill: orange.pale
    body:
      - group:
          id: paths
          frame: region
          frame_color: orange.deep
          body:
            - row:
                gap: 6
                body:
                  - {id: path_a, text: "Path A", role: core}
                  - {id: path_b, text: "Path B", role: core}
      - {id: fuse, text: "Fuse & select", role: core, bold: true}
      - {id: topk, text: "Top-k output", role: core}
  - id: out
    title: "Interface out"
    title_italic: false
    frame: dashed
    body:
      - {id: result, text: "Ranked result", role: output}
      - {id: meta, text: "Scores + provenance", role: output}
  - id: risk
    title: "Risks & SLO"
    title_italic: false
    frame: dashed
    fill: red.pale
    body:
      - {text: "p95 < target", role: loss}
      - {text: "lag < budget", role: loss}
      - {text: "fallback path", role: loss, dash: true}
edges:
  - {from: req.e, to: paths.w, color: black}
  - {from: path_a.s, to: fuse.n, color: orange.deep, lw: box}
  - {from: path_b.s, to: fuse.n, color: orange.deep, lw: box}
  - {from: fuse.s, to: topk.n, color: orange.deep, lw: box}
  - {from: topk.e, to: result.w, color: green.deep}
  - {from: topk.e, to: meta.w, color: green.deep, route: bus, bend: 7}
```

### 配方 E · P 分期

四列：MVP → V1 → V2 → Not now。每期一个 panel，body 竖排交付物；最后一列全用
`dash: true`。期与期之间的箭头写“买断了什么风险”。

```yaml
figure: {id: phases, width: 720}
paper: product.yaml
layout: row
gap: 16
panels:
  - id: mvp
    title: "MVP - weeks 0-8"
    title_italic: false
    frame: dashed
    fill: blue.pale
    body:
      - {id: m1, text: "Thin slice", role: input}
      - {id: m2, text: "Core capability", role: core}
      - {id: m3, text: "Manual eval set", role: neutral}
  - id: v1
    title: "V1 - weeks 9-18"
    title_italic: false
    frame: dashed
    fill: orange.pale
    body:
      - {id: v1a, text: "Multi-tenant", role: encoder}
      - {id: v1b, text: "Quality + feedback", role: core}
      - {id: v1c, text: "Usage billing", role: neutral}
  - id: v2
    title: "V2 - weeks 19-30"
    title_italic: false
    frame: dashed
    fill: green.pale
    body:
      - {id: v2a, text: "Automation", role: core}
      - {id: v2b, text: "Enterprise option", role: encoder}
  - id: later
    title: "Not now"
    title_italic: false
    frame: dashed
    frame_color: grey.mid
    body:
      - {id: n1, text: "Mobile App", role: neutral, dash: true}
      - {id: n2, text: "Marketplace", role: neutral, dash: true}
      - {id: n3, text: "Custom models", role: neutral, dash: true}
edges:
  - {from: mvp, to: v1, label: "value proven", lw: box}
  - {from: v1, to: v2, label: "scale proven", lw: box}
```

## 3. 角色 → 颜色（唯一真相）

| role | 家族 | 典型用途 |
|---|---|---|
| `input` | grey | 用户、角色、原始输入 |
| `encoder` | blue | 产品表面、渠道、入口 |
| `core` | orange | 能力、服务、护城河（加粗） |
| `memory` | red | 状态、数据存储、缓存 |
| `temporal` | gold | 异步、定时、时间索引 |
| `aux` | teal | 第三方、外部依赖 |
| `neutral` | grey | 基础设施、支撑、商品化组件 |
| `output` | green | 产出、结果、预测、报告 |
| `loss` | red | 风险、SLO、阻塞、兜底 |

护城河 = `core` + `bold: true`。不要为护城河发明新颜色；颜色多了，图就散了。

箭头颜色优先用调色板 rung：`grey.deep`（普通流）、`orange.deep`（核心路径）、
`red.deep`（失败/回退）、`green.deep`（输出）。`color: core` 这种角色名也能用，但
在跨层一致时调色板名更直观。

## 4. 边的走法

- **主路径**：从左到右，`lw: box`，不要绕。
- **反馈**：从右到左，`dash: true` + `lw: thin`，走底部或顶部，不要穿过中间面板。
- **失败**：从触发点向下/向侧，`color: red.deep`，短，带触发条件 caption。
- **多条线共享走廊**：`route: bus` + `bend: 6..9`，让线并排而不是重叠。
- **端口的用法**：`from: safety.s, to: fallback.n` 明确“从下边出、进上边”，比 `auto`
  稳定。跨面板时尤其有用。
- **不要**让箭头从框中间穿过文字；引擎会尽量绕，但面板顺序不合理时绕不开。先调面板顺序。

## 5. Caption 怎么写

模板：

> `\textbf{<一句结论>.} <一句解释>. The bold <角色> is detailed at <下一层文件>.`

例：

```yaml
caption: >-
  \textbf{Each phase buys down one risk.} The MVP proves the core value on one
  thin slice; V1 proves it survives real tenants; V2 proves it scales. The last
  column is out of scope on purpose.
```

规则：

- 第一句必须是**结论**，不是描述（“四个服务”是描述，“四个服务共用一个状态层”是结论）。
- 第二句解释**为什么这样分**。
- 如果这张图有下钻，最后一句指出加粗框去哪看。
- 不要在 caption 里重复框里的字。

## 6. 图例

- 只列图里真的出现的线型和颜色；多余条目会被引擎报 `legend-unused-entry`。
- 4–6 条为宜：一条 flow、一条 core path、一条 dashed/fallback、几条色块。
- `kind: arrow` 用于带箭头的线，`swatch` 用于色块，`dashed` 用于虚线。
- 图例位置默认左下（`corner: sw`）；图和图例打架时换 `se` / `ne`。

## 7. 从模板改造的检查单

- [ ] `figure.id` 改成当前层（`l0-context` / `l1-architecture` / ...）
- [ ] 保留 `paper: product.yaml`，不要删
- [ ] 只改 `text` / `role` / `bold` / `caption` / `edges`，先别动 `layout`
- [ ] 护城河/硬步骤只有一个，且加粗
- [ ] 失败路径有名字、有触发条件
- [ ] 每个下钻框有 `caption: "detail: ..."`
- [ ] 标签是短语，不是句子；一个框最多两行
- [ ] 文件保存为 UTF-8 无 BOM
- [ ] 改完跑 `check_levels.py`，再渲染

## 8. 常见引擎报错

| 报错/现象 | 原因 | 修法 |
|---|---|---|
| 画布突然变小、字体变 Times | YAML 带 BOM，`figure` 没读到 | 重存 UTF-8 无 BOM |
| `paper file not found` | spec 不在同目录或键写成 `product:` | 用 `paper: product.yaml`，文件放同目录 |
| 文字溢出 | 标签太长/画布太窄 | 缩短标签、拆图；不要缩字号 |
| 箭头跨框 | 面板顺序或端口不对 | 调 panel 顺序；用 `.s`/`.n` 端口；试 `route: bus` |
| `legend-unused-entry` | 图例列了没用到的线型 | 删掉该条目 |
| `unexplained-line-style` | 用了虚线/彩色线但图例没有 | 加一条 legend |
| 框被压扁/拉宽 | `col` 里按最宽对齐、`row` 里按最高对齐 | 这是引擎的对齐策略；拆组或换 `row` |
| `no-real-content` | 论文图的检查 | 产品图忽略；渲染脚本默认过滤 |

## 9. 不要做

- 不要手写 SVG 坐标；用 spec。
- 不要用渐变、阴影、五种线宽；产品图越像“默认 PPT 模板”越好。
- 不要一张图放 8 种颜色；角色表已经够用。
- 不要把 YAML 当 Word 排版；一个框一句话，细节进 caption 或下一层。
- 不要复制整个 cvpr-figure 引擎进本 skill；它是依赖，不是副本。
