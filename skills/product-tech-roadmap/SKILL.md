---
name: product-tech-roadmap
description: >-
  为一个新产品（或已有产品）画出「由粗到细」的技术路线图：L0 产品全景、L1 系统架构、
  L2 关键流水线、L3 具体模块，外加可选的 P 分期路线；基于 cvpr-figure 引擎输出可编辑的
  SVG/PDF/PNG/PPTX，并做跨层一致性检查。用于产品技术路线图、产品架构图、由粗到细、
  新产品拆解、产品方案图、系统架构图、分层架构图、模块拆解图、技术方案汇报图、MVP 分期
  规划图，以及在讨论新产品时把口头方案落成一套能评审的图。不用于论文方法图（用
  cvpr-figure）、不用于数据图表（用 matplotlib）、不用于单张流程图（用 research-diag）。
---

# 产品技术路线图（由粗到细）

> **本地安装说明（opencode / Windows）。** 本文件所在目录就是 skill 根目录。所有
> `scripts/...` 命令都以它为工作目录，或使用绝对路径。`python` 直接可用；Inkscape 已安装，
> 因此 `pdf,png` 能导出。渲染引擎不在本 skill 内，而在同级的 `cvpr-figure`；脚本会自动
> 找到它，找不到时用 `CVPRFIG_HOME` 指定。
>
> **Windows 必读：所有 `.yaml` 必须保存为 UTF-8 无 BOM。** 带 BOM 会让引擎把第一个键
> 读成未知键，静默退回论文默认画布（Times + 双栏宽），图会莫名其妙变形。
> `check_levels.py` 会直接把 BOM 报成 error。

这套 skill 不是“再画一张架构图”，而是把产品讨论变成一条**可逐级下钻、可评审、可交接**
的图链：每一层只回答一个问题，上一层用一个加粗框指向下一层，同名概念在每一层保持同名同色。

## 0. 什么时候用 / 别用

| 请求 | 走哪 |
|---|---|
| 新产品/新方案要一套从全景到模块的技术路线图 | 用本 skill |
| “由粗到细”讲清楚产品、系统、关键链路、核心模块 | 用本 skill |
| 要一张产品架构图 / 分层架构图 / 模块拆解图 | 用本 skill（至少 L0+L1） |
| 要给领导/投资人/工程团队做技术方案汇报图 | 用本 skill（L0+L1+可选 P） |
| 只要一张论文里的方法框架图 / pipeline | 用 `cvpr-figure` |
| 只要一张研究技术路线图/示意图 | 用 `research-diag` |
| 柱状图、曲线、热力图、消融表 | 用 matplotlib/seaborn，不要用本 skill |
| 写 PRD、需求文档、验收标准 | 用 `living-spec`；本 skill 只画技术路线 |

判断标准：用户要的是**多层级、跨图一致的产品技术叙事**，还是**一张图**。前者用本 skill。

## 1. 开工前先读

按顺序读，不要凭记忆：

1. [references/product-contract.md](references/product-contract.md) — 开工访谈：先问清 9 件事，避免画完才发现受众/边界不对。
2. [references/level-model.md](references/level-model.md) — 每层回答什么问题、框数预算、何时停止下钻。
3. [references/spec-recipes.md](references/spec-recipes.md) — 可复制的版式配方、语义角色映射、spec 语法速查。
4. [references/product-audit.md](references/product-audit.md) — 出图后的产品视角审查清单（引擎查不出来的问题）。

需要更深的 spec 语法时，再读 `../cvpr-figure/references/spec-language.md`。不要在没读
`spec-recipes.md` 的情况下手写 spec。

## 2. 工作流（7 步）

### Step 0 · 收集上下文

先判断是新项目还是已有项目：

- **新项目/只有口头想法**：按 `product-contract.md` 问 9 个问题。一次问完，不要挤牙膏。
  最少要有：受众、一句话产品定义、用户、3–5 个能力、护城河、技术约束、MVP 不做什么。
- **已有仓库/文档**：先读 README、架构文档、`package.json`/`pyproject.toml`、部署配置，
  把能推断的先填上，只问推断不出来的（例如“这张图给谁看”“哪块是差异化”）。

受众决定抽象层级：给投资人看 L0+L1；给工程团队看 L1+L2（+关键 L3）；给客户看 L0。

### Step 1 · 写 `product.yaml`（全局语义，只写一次）

复制 [templates/product.yaml](templates/product.yaml)。它定义整套图的字体、画布语义和
**角色→颜色**映射。关键点：文件名是 `product.yaml`，但每个层级 spec 里要用
`paper: product.yaml` 引用它（引擎的共享样式键叫 `paper`）。

角色映射固定为：

| 产品概念 | role | 颜色家族 |
|---|---|---|
| 用户 / 角色 | `input` | grey |
| 产品表面 / 渠道 | `encoder` | blue |
| 能力 / 服务 / 护城河 | `core` | orange |
| 状态 / 数据存储 | `memory` | red |
| 异步 / 定时 / 时间索引 | `temporal` | gold |
| 第三方 / 外部依赖 | `aux` | teal |
| 基础设施 / 支撑 | `neutral` | grey |
| 产出 / 结果 | `output` | green |
| 风险 / SLO / 阻塞 | `loss` | red |

护城河不是新颜色：用 `core` + `bold: true`，并在 caption 里说明。**不要**为每张图重新
发明颜色；跨层一致性就靠这一份文件。

### Step 2 · 写 `roadmap.yaml`（层级清单）

这是给人和脚本看的索引，不是引擎输入。格式见 [templates/roadmap.yaml](templates/roadmap.yaml)：

```yaml
title: "产品技术路线图"
one_liner: "一句话说清产品是什么、给谁、凭什么不同。"
levels:
  - id: L0
    kind: zoom
    title: "产品全景"
    spec: l0-context.yaml
    claim: "一层一句结论，读完这句就知道这张图在论证什么。"
    parent: null
    zoom_into: [engine]
  - id: L1
    kind: zoom
    spec: l1-architecture.yaml
    claim: "..."
    parent: {level: L0, id: engine}
    zoom_into: [query]
```

规则：

- `kind: zoom` 的下钻链**有且只有一个根**（`parent: null`）。
- `kind: phases` 是正交的分期视图，可以独立成根；一个产品最多一条分期线。
- `parent: {level, id}` 里的 `id` 必须是父层某个真实节点 id。
- `zoom_into` 列出本层哪些节点会被下一层展开。父层节点加
  `caption: "detail: L1-architecture.yaml"`，让读者知道去哪看细节。
- 每层必须有 `claim`。没有 claim 的图只是插图，不是论证。

### Step 3 · 从模板生成各层 spec

复制模板，替换标签，保留结构：

| 层 | 模板 | 回答的问题 | 框数预算 |
|---|---|---|---|
| L0 | [templates/l0-context.yaml](templates/l0-context.yaml) | 谁用、碰什么、什么能力创造价值、依赖什么 | ≤ 20 |
| L1 | [templates/l1-architecture.yaml](templates/l1-architecture.yaml) | 有哪些服务、谁调谁、状态在哪 | ≤ 18 |
| L2 | [templates/l2-pipeline.yaml](templates/l2-pipeline.yaml) | 一个关键子系统内部怎么跑、失败走哪 | ≤ 16 |
| L3 | [templates/l3-detail.yaml](templates/l3-detail.yaml) | 具体模块的接口、组件、硬步骤、数字 | ≤ 14 |
| P | [templates/phases.yaml](templates/phases.yaml) | 先做什么、每期买断哪个风险、不做什么 | ≤ 28 |

L2/L3 不是每个框都要画。只展开**有争议或有风险**的部分：build-vs-buy、模型选型、
延迟预算、数据契约。一个产品通常 1 张 L2，最多 2–3 张 L3。

编辑时只改这些字段：`text`（标签）、`role`（语义色）、`bold`（护城河/硬步骤）、
`caption`（下钻提示或脚注）、`edges`（关系）。不要改 `width`，除非确实需要更宽的画布。

### Step 4 · 跨层检查（先查再渲染）

```powershell
python "$SKILL\scripts\check_levels.py" "<project>\roadmap.yaml"
```

`$SKILL` 是本 skill 根目录。检查内容：父节点是否存在、`zoom_into` 是否都有子图、
同名概念是否同色、每层框数是否超预算、spec 是否能成功布局、是否有 BOM。
**0 error 才进入渲染。** WARN 是设计建议，逐条判断，不要盲目忽略。
需要单独生成一份不含文件链接的层级索引时，可加 `--index <path>`；下一步的渲染会写一份
带 SVG/PDF/PNG/PPTX 链接的 `out/index.md`。

### Step 5 · 批量渲染

```powershell
python "$SKILL\scripts\render_roadmap.py" "<project>\roadmap.yaml" --out "<project>\out"
```

默认导出 `svg,pdf,png,pptx`，每个层级一个文件，并写 `out/index.md`。只想重画一层：
`--only L2`。要更高分辨率：`--dpi 300`。只想要 PDF+SVG：`--formats svg,pdf`。

`validate.py` 的两条论文专用提示（`no-real-content`、`unconnected`）默认被过滤；
它们对产品图没有意义。用 `--raw-validate` 可以看全量。

### Step 6 · 审查（引擎 + 产品 + 视觉）

1. **引擎审查**：渲染输出里如果还有 `error`，必须修；`WARN` 逐条判断。
2. **产品审查**：按 [references/product-audit.md](references/product-audit.md) 过一遍：
   每层是否只有一个论点？下钻是否从加粗框进入？是否写了失败路径和边界？是否把“不做什么”
   留在图上？
3. **视觉审查**：如果当前模型能读图，直接看渲染出的 PNG；不能读图就加载
   `diagram-vision-check` 委派视觉子代理，一次列出所有问题再改。重点看：文字溢出、箭头
   压框、图例与线型不符、跨层同名不同色、留白失衡。

### Step 7 · 交付

```
<project>/
├── product.yaml            # 全局语义（只写一次）
├── roadmap.yaml            # 层级索引 + 每层 claim
├── l0-context.yaml         # L0 spec
├── l1-architecture.yaml    # L1 spec
├── l2-<subsystem>.yaml     # L2 spec（可多张）
├── l3-<module>.yaml        # L3 spec（可选）
├── phases.yaml             # 分期（可选）
└── out/
    ├── L0.svg / .pdf / .png / .pptx
    ├── L1.* ...
    └── index.md            # 每层 claim + 文件链接
```

交付时说明：哪张图给谁看、哪张是护城河、哪张是分期；以及 PPTX 可以手改，但**手改后不要
再跑渲染**（会覆盖），改用 cvpr-figure 的 `audit_pptx.py` / `audit_pdf.py` 审查手改稿。

## 3. 五条硬规则

1. **一层一个 claim。** 每层先写一句结论，再画图。读者只读标题和 caption 也能拿到论证。
2. **同名同色。** 同一个概念在所有层级用同一个标签、同一个角色。改名就是改语义，要么全局
   改，要么别改。`check_levels.py` 会抓“同名不同色”和“同概念不同名”。
3. **每个下钻都有入口。** 父层有加粗框 + `caption: "detail: ..."`，子层 `parent` 指回去，
   `roadmap.yaml` 两边都登记。没有入口的下钻等于藏起来。
4. **先接口，再失败路径，最后供应商。** L3 先写清输入/输出契约和硬步骤，再写 `fallback`
   分支，最后才出现具体厂商/模型。反过来画，图会变成采购清单。
5. **不改变决策就停止下钻。** 最多 4 层（L0–L3）。再往下是代码和接口文档，不是路线图。
   分期视图（P）复用同一套角色色，不另起一套。

## 4. 常见失败与修法

| 症状 | 修法 |
|---|---|
| 文字溢出/被截断 | 缩短标签；换更宽的画布；拆成两张。**不要**缩小字号 |
| 箭头穿过模块 | 重排面板顺序；把反馈环改到底部；用 `route: bus` 绕行 |
| 一层框太多、图变糊 | 拆图，不要缩字；把细节降级到下一层 |
| 同名概念两种颜色 | 回 `product.yaml` 用统一 role；不要临时改 `fill` |
| 图是宽横幅，不像幻灯片 | 产品路线图默认就是横幅；需要 16:9 时给 `figure.height` 留白，或拆两行 |
| `no-real-content` / `unconnected` | 论文专用提示，产品图默认过滤；不要为它们加假图 |
| 渲染出来字号/画布突然变了 | 十有八九是 YAML 带 BOM；重存 UTF-8 无 BOM |
| PPTX 手改后又被覆盖 | 手改后停止渲染；用 cvpr-figure 的 `audit_pptx.py` 审查 |
| 子图指不到父节点 | 检查 `parent.id` 是否是父层真实节点 id；`zoom_into` 是否两边都登记 |

## 5. 与其他 skill 的边界

- **cvpr-figure**：提供渲染引擎、spec 语法、论文图风格、PPTX/PDF 手改审查。本 skill 只做
  产品领域的层级模型和跨层检查，不复制引擎。
- **research-diag**：单张技术路线图/框架图的布局选型与自检。需要多层级一致性时用本 skill。
- **diagram-vision-check**：渲染后视觉复核；当前模型无视觉能力时用它委派。
- **living-spec**：产品需求与验收；本 skill 读取它的产品定义，但不写 PRD。

## 6. 交付前清单

- [ ] `roadmap.yaml` 每层都有 `claim`，且只有一个 zoom 根
- [ ] 每个 `zoom_into` 都有子图，且父层有 `detail:` caption
- [ ] 同名概念同标签、同颜色家族
- [ ] 每层框数在预算内；超了就拆图
- [ ] `check_levels.py` 0 error
- [ ] `render_roadmap.py` 全部层级渲染成功
- [ ] 引擎 error 为 0；WARN 已逐条判断
- [ ] 看过渲染出的 PNG（或委派视觉子代理）
- [ ] `out/index.md` 链接齐全
- [ ] 交付说明写清：哪张给谁看、护城河在哪、分期怎么读
