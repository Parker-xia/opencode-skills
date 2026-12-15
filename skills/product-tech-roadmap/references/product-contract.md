# 开工访谈：画之前必须知道的 9 件事

路线图画错，通常不是语法问题，而是**没对齐**：受众不对、边界不清、把功能清单当产品、
没有“不做什么”。这张访谈表的目标是：一次问完，拿到能直接写进 `roadmap.yaml` 的素材。

## 怎么问

- **一次问完 9 个问题**，不要挤牙膏。每个问题给一个默认答案或示例，降低回答成本。
- **有仓库/文档时先自己推断**：README、架构文档、`package.json` / `pyproject.toml`、
  部署配置、数据库 schema。把推断结果写成“我理解是 X，对吗？”，只问推断不出来的。
- **受众决定深度**：同一个产品，给投资人看 L0+L1，给工程团队看 L1+L2（+关键 L3），
  给客户看 L0。先问受众，再决定画到第几层。
- **不追求完整**：能画出第一版 L0 就可以开工，后面在图上迭代。不要在访谈阶段写 PRD。

## 9 个问题

### 1. 这张图给谁看，要支撑什么决定？

- 投资人：市场规模、差异化、路径可信度 → L0 为主，L1 点到为止。
- 工程团队：服务边界、数据流、关键链路、风险 → L1+L2，争议处加 L3。
- 客户/合作方：能解决什么问题、怎么接入 → L0，少讲内部实现。
- 自己/联合创始人：把口头方案落成可评审的结构 → L0–L2 全画。

**坏答案**：“给所有人看。” → 追问：如果只能给一个人看，是谁？

### 2. 一句话产品定义是什么？

用这个句式逼出取舍：

> 对于 **<谁>**，他们有 **<什么需求/痛点>**，**<产品>** 是一个 **<品类>**，
> 能 **<核心收益>**；与 **<替代方案>** 不同，我们 **<关键差异>**。

**坏答案**：“一个 AI 平台。” → 追问：取代今天用户用什么？为什么非你不可？

### 3. 用户和角色分别是谁？

至少分清：

- **主要用户**：每天/每周用，关心效率。
- **次要用户**：偶尔用，关心结果。
- **购买者/管理员**：不一定用，关心成本、合规、集成。
- **被影响者**：不直接用，但数据或流程被改变（如审核、IT、财务）。

每个角色写一句“他雇这个产品来完成什么 job”。角色决定 L0 的第一列。

### 4. 价值闭环是什么？

写清四段：

1. **输入**：用户/系统给进来什么（文档、工单、传感器、交易）。
2. **转换**：产品做了什么不可替代的处理。
3. **输出**：用户拿走了什么（答案、报告、决策、自动化动作）。
4. **反馈**：什么信号回来让产品变好（采纳/拒绝、修正、使用日志）。

没有反馈段的产品，通常也说不出护城河。反馈不一定要自动，可以是人工标注/周会复盘。

### 5. 3–5 个核心能力是什么，哪个是护城河？

- 每个能力用**动词短语**：不是“知识库”，而是“从私有文档里检索并给出带出处的答案”。
- 标出**护城河**：数据、算法、工作流嵌入、生态、成本结构，选一个主要的。
- 标出**商品化能力**：邮件、登录、支付、存储——这些不该占据图的中心。

L0 的能力列最多 5 个；超过 5 个说明还没想清主次。

### 6. 系统边界：自建、购买、集成各是什么？

- **自建**：差异化所在，通常用 `core`。
- **购买/调用**：LLM API、支付、邮件、地图、OCR——用 `aux`。
- **集成**：客户已有的 ERP/CRM/工单系统——用 `aux` 或 `neutral`。
- **运行形态**：云 / 私有化 / 混合；单租户 / 多租户。
- **硬约束**：延迟（p95）、可用性、数据不能出境、等保/合规、成本上限。

这些直接决定 L1 的面板和 L3 的“Risks & SLO”列。访谈时至少拿到一个数字。

### 7. 关键链路是哪一条，失败时怎么办？

只选**一条**：没有它产品就不成立的那条流。例如“上传文档 → 检索 → 生成带出处的答案”。

问三个问题：

- 这条链路最慢/最贵/最容易错的一步是哪步？
- 这一步失败时，产品返回什么？（兜底答案、人工接管、明确报错）
- 用户怎么知道结果可信？（出处、置信度、可编辑）

L2 模板里保留 `fallback` 分支，就是为了逼出这个答案。**没有失败路径的路线图不诚实。**

### 8. MVP 做什么，明确不做什么？

- **MVP**：证明核心价值的最小切片。不是“功能少”，而是“只服务一个角色、一个场景、一条链路”。
- **V1**：证明能规模化（多租户、权限、计费、集成）。
- **V2**：证明能自动化/平台化（开放 API、模板市场、定制模型）。
- **Not now**：明确列出这一版**不做**的东西，放在 `phases.yaml` 最后一列。

每一期写一句“这一期买断哪个风险”。写不出风险的期，通常可以砍。

### 9. 交付和交接怎么约定？

- 图给谁编辑：PPTX 在 WPS / PowerPoint / Keynote 里改？还是只要 PDF/PNG？
- 语言：中文、英文、双语。
- 尺寸：汇报用 16:9，文档用 A4 横向，网页用 SVG。
- 是否需要 Visio：需要就加 `vsdx`。
- **手改后不要再跑渲染**，否则覆盖；改用 cvpr-figure 的 `audit_pptx.py` / `audit_pdf.py`。

## 访谈产物：一页 contract card

把答案压成一页，贴在 `roadmap.yaml` 顶部或项目 README：

```yaml
# contract
audience: "seed investors + founding engineers"
decision: "approve the MVP scope and the build-vs-buy call on retrieval"
claim: "For SMB teams drowning in documents, DocPilot is an AI workspace that
        answers from their own files with citations, unlike generic chatbots."
users: ["ops staff (daily)", "team admin (buyer)", "compliance (affected)"]
value_loop:
  input: "PDFs, drive folders, past tickets"
  transform: "hybrid retrieval + grounded generation"
  output: "cited answer, summary, draft"
  feedback: "thumbs, edits, missing-source reports"
capabilities: ["ingest", "retrieve", "answer", "workspace"]
moat: "tenant-specific retrieval quality + feedback flywheel"
build: ["ingestion", "retrieval", "answer orchestration"]
buy: ["LLM API", "OAuth", "email"]
constraints: ["p95 < 3s", "data stays in region", "multi-tenant by V1"]
critical_path: "ask -> retrieve -> answer with citations"
fallback: "return top passages + 'low confidence' instead of guessing"
mvp_scope: "one workspace, one corpus, web only"
not_now: ["mobile app", "marketplace", "custom models"]
handoff: "PPTX editable in WPS; also PDF + SVG"
```

## 答案怎么映射到图层

| 访谈项 | 落到哪 |
|---|---|
| 受众 / 决定 | 决定画几层、每层抽象度 |
| 一句话定义 | L0 caption + `roadmap.yaml` 的 `one_liner` |
| 用户/角色 | L0 第一列 |
| 价值闭环 | L0 的边和 caption |
| 能力 / 护城河 | L0 第三列（护城河加粗）→ L1 展开 |
| 系统边界 / 约束 | L1 的面板；L3 的 Risks & SLO |
| 关键链路 / 失败 | L2 的 core 面板 + fallback 分支 |
| MVP / 不做什么 | P 分期图 |
| 交付 / 交接 | 输出格式；PPTX 手改审查 |

## 常见访谈失败

- **把功能清单当产品**：问“去掉哪个功能产品就不成立”，答案就是核心。
- **没有受众**：图和 PRD 一样长，谁都不满意。
- **把“AI”当护城河**：追问“别人调用同一个模型，为什么追不上你？”
- **没有 out-of-scope**：路线图会变成愿望清单，评审时一定被问“为什么不做 X”。
- **没有数字**：延迟、成本、准确率一个都没有，L3 就无法做取舍。
- **在访谈阶段画图**：先拿到 contract card，再开画；否则返工成本最高。
