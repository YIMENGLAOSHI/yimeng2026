<div align="center">

# yimeng2026

**用可审查的证据做研究，并把同一套方法做成能跑的科研基础设施。**

地基线 `TOE-SYLVA → PFE / FLORA` ｜ 工程线 `BloomBloomGarden` ｜ 审计工具族 ｜ 工具产品 `ai-capsule / onefact / seam-audit`

**134 个公开仓库 · 120 活跃 · 14 归档 · 1 个在线 API · 0 个已完成的万物理论**

[30 秒导航](#nav) · [全景地图](#map) · [方法论北极星](#sid) · [全仓索引·134](#repos) · [在线入口](#online) · [边界](#boundary)

</div>

<a id="njmu"></a>
## 文献研究：njmu-literature

[**njmu-literature**](https://github.com/YIMENGLAOSHI/njmu-literature) — 南京医科大学、康达学院及直属附属医院的文献研究：师资名册、论文元数据、开放获取全文索引与三遍批判，以及教师 / 科室 / 院校三级画像。

| 维度 | 现状（据仓库 README，2026-12-19） |
|---|---|
| 师资名册 | 4,174 条 / 3,831 人 / 22 个单位 |
| 论文元数据 | 20,853 篇（开放获取 11,031 · 付费墙 9,822） |
| 开放获取全文 | 531 个 PDF（1.66 GiB），全部通过 `%PDF` 头与 SHA-256 校验 |
| 三遍批判 | 280 篇，每篇 3 遍 + `verdict` |
| 代表作清单 | 6,730 条（2,761 位教师） |

- **三遍批判**：每篇论文分三遍独立成文——方法 / 统计、证据与结论边界、写作与可复现性——`verdict.md` 只做汇总与评级，不重复正文。
- **三级画像**：院校 → 科室 → 教师逐层落表（`hospital_metrics.csv` / `department_metrics.csv` / `person_metrics.csv`），含发文量、年份分布、OA 比例、Top 期刊与合作者。
- **可追溯**：`PROVENANCE.csv` 逐文件登记 path / sha256 / DOI / license / 可否再分发，配合 `RIGHTS.md` 与 `DATA_POLICY.md` 说明口径。
- **边界**：只取开放获取全文，付费墙论文仅留元数据、不落文件；名册只覆盖可核实单位的人，不代表学校全部论文；匹配校准样本高 / 中置信层准确率 96.7%，不用于个人考核、职称等强判断场景。

→ 仓库入口：[github.com/YIMENGLAOSHI/njmu-literature](https://github.com/YIMENGLAOSHI/njmu-literature)

---


---

<a id="nav"></a>
## 30 秒导航

| 你想知道 | 一句话答案 | 去处 |
|---|---|---|
| 这个账户在做什么 | 四条线并行：形式化地基（TOE-SYLVA/SID）、无界面科研工程（BloomBloomGarden）、跨域可证伪审计族、以及把方法论产品化的工具（ai-capsule/OneFact/ScoreIR/seam-audit） | [全景地图](#map) |
| 一共有多少仓 | **134 个公开仓**，120 活跃 / 14 归档；本页下方按体系完整列出 | [全仓索引](#repos) |
| 从哪里进入 | 读方法论看 `TOE-SYLVA` + `evidence-schema`；读工程看 `bloombloomgarden`；读可复用工具看 `ai-capsule` / `onefact` / `seam-audit` | [全仓索引](#repos) |
| 哪个是活的 | 本次重建（2026-12-25）核对：全部 120 个活跃仓近 30 天内均有推送；14 个归档仓只读保留（多为已合并或拆分冷存） | [全仓索引](#repos) |

---

<a id="map"></a>
## 全景地图

```text
地基线（研究「为什么成立 + 何处不可自证」）
  TOE-SYLVA ── SID 内核 ──> PFE / FLORA / sylva-compile-baseline / scale-origination-killtest
        └─ 拆分冷存: toe-verification / sylva-papers / sylva-cnf-theory / sylva-proven-corpus

工程线（研究「怎么跑起来 + 怎么被审查」）
  BloomBloomGarden【枢纽】── garden-ecosystem / garden-widgets / observer-method-gardener
        ├─ 生态适配: garden-openbim-adapter / ai-revit-refactored
        └─ 治理层: garden-registry / garden-index / evidence-schema / garden-crosswalk

审计工具族（第三方可证伪审计）
  sylva-ctia / sylva-sfra / sylva-vea / sylva-sva / flora-vcell-audit / ria-instruments
        └─ garden-imaging-audit / materials-ria-audit / frontier-breakthrough

千界花园研究线（G/H/I/J/K/M/N/P 系，模板 + 零模型 + 判据）
  G 工程门 ─ H 可靠性 ─ I 应用 ─ J 判据 ─ K 对照 ─ M 方法 ─ N 验证 ─ P 器件

独立工具产品（把方法论做成能用的东西）
  ai-capsule（复现胶囊）· onefact（契约单一事实源）· score-universal-ir（乐谱 IR）
  · seam-audit（分块接缝审计）· urban-rural-cluster-sim

SID 金标准节点：node-chwirut-holdout / node-fatigue-surrogate
```

- **层级**：`L0` 形式源头（工程仓不可改写）→ `L1` 对外枢纽 / 应用主线 → `L2` 可独立运行的卫星仓与工具产品。
- **枢纽地位**：`BloomBloomGarden` 是连接多个卫星仓的运行时；卫星仓互不依赖，也不反向控制枢纽。
- **跨线**：`evidence-schema` 定义全生态证据标准；`ai-capsule` 把任意产物封成可重放交付件；`onefact` 把契约变成单一事实源；`seam-audit` 把多 Agent 拼接的接缝变成可数判据，并可把审计结论封进 `ai-capsule` 做 replay 自证。

---

<a id="sid"></a>
## 方法论北极星：合成不完备学说 (SID)

方法底座来自《Who, What, Where, When, Why》九章（跨域谓词迁移的审计学），与哥德尔不完备的结构机制缝合为可判定学说。四条命题：

1. **不能自证**：能内述有效性的判定系统要么平凡要么不一致 → 默认态是 **Suspended 而非 Pass**。
2. **统一桥不完备**：横跨 Metric / Indicator / Normative 三类的统一谓词，要么回避规范层（不完备），要么强行比较规范层（不一致）。
3. **残差须命名**：任何有限模式类型学对失败集本身不完备；六模式只作 **Registry Format**，不作穷尽分类。
4. **倒退终止于外部交接**：有效性上升链不能在系统内闭合，只能由外部收讫终止 → 不完备正是「必须向独立验证者交接」的数学理由。

**可审计性 > 完备性；不完备是被构造出来的，不是被搞砸的。**

落地：`TOE-SYLVA/synthesis/Synthesis.lean` 内核 + `evidence-schema` 第 8 号规范 + CI 门禁（默认 Suspended / 反抹除 / 反偷换）。这一套「判定与生成分离、结论可被独立重算」的哲学在工具产品里也有对应：`seam-audit` 的判定器只读统一 IR、`ai-capsule` 的 replay 可重算报告哈希。

---

<a id="repos"></a>
## 全仓索引（134）

> 由 GitHub API 实取生成。状态按归档标志判定；「最近推送」取自各仓最新提交。语言为 GitHub 主语言判定。

### 门户与治理（10）

| 仓库 | 一句话定位 | 语言 | 状态 | 最近推送 |
|---|---|---|---|---|
| [yimeng2026](https://github.com/YIMENGLAOSHI/yimeng2026) | 一梦的研究门户：TOE-SYLVA → PFE 理论线，BloomBloomGarden 工程线与卫星仓… | Python | 🟢 活跃 | 2026-12-24 |
| [garden-index](https://github.com/YIMENGLAOSHI/garden-index) | 千界花园全花园目录（自动生成）：24 条研究线/公共品线的入口 \| auto-generated cat… | Python | 🟢 活跃 | 2026-12-24 |
| [garden-registry](https://github.com/YIMENGLAOSHI/garden-registry) | 花园自身运营登记：34 仓状态机、依赖需求、可开工判定 | Python | 🟢 活跃 | 2026-12-24 |
| [evidence-schema](https://github.com/YIMENGLAOSHI/evidence-schema) | YIMENGLAOSHI 生态 7 个业务仓证据格式的单一映射源：五级量表、SHA-256 快照、UPS… | Python | 🟢 活跃 | 2026-12-24 |
| [garden-crosswalk](https://github.com/YIMENGLAOSHI/garden-crosswalk) | 跨线映射表：数据/判据/失效模式/契约在 27 条线之间的精确对应关系 | Dockerfile | 🟢 活跃 | 2026-12-24 |
| [garden-templates](https://github.com/YIMENGLAOSHI/garden-templates) | 领域专用模板包：材料/器件/AI/审计四大领域各一套可 fork 的全套模板 | Dockerfile | 🟢 活跃 | 2026-12-24 |
| [garden-demo](https://github.com/YIMENGLAOSHI/garden-demo) | 端到端演示：一条完整主张从提出→预注册→实验→判 null→登记→元审计 | Dockerfile | 🟢 活跃 | 2026-12-24 |
| [yimeng2026.github.io](https://github.com/YIMENGLAOSHI/yimeng2026.github.io) | Redirect to urban-rural-cluster-sim | HTML | 🟢 活跃 | 2026-12-24 |
| [garden-evidence-chain](https://github.com/YIMENGLAOSHI/garden-evidence-chain) | 已合并至 garden-registry（三仓 Jaccard=1.00 同构，数据分析 2026-12… | Markdown | 🔒 归档 | 2026-12-19 |
| [garden-self-audit](https://github.com/YIMENGLAOSHI/garden-self-audit) | 已合并至 garden-registry（三仓 Jaccard=1.00 同构，数据分析 2026-12… | Markdown | 🔒 归档 | 2026-12-19 |

### 地基线 · TOE-SYLVA（11）

| 仓库 | 一句话定位 | 语言 | 状态 | 最近推送 |
|---|---|---|---|---|
| [TOE-SYLVA](https://github.com/YIMENGLAOSHI/TOE-SYLVA) | 可审查的数学物理与形式化研究工程：以明确模型、机器证明、数值计算与证据治理研究跨尺度结构；不宣称已完成万… | Lean | 🟢 活跃 | 2026-12-24 |
| [PFE](https://github.com/YIMENGLAOSHI/PFE) | PFE（Precision Fitting Engineering，精密拟合工程）是 TOE-SYLVA… | Lean | 🔒 归档 | 2026-12-14 |
| [FLORA](https://github.com/YIMENGLAOSHI/FLORA) | FLORA · Language-Prior Guided Biomolecular Sampling … | Python | 🔒 归档 | 2026-12-14 |
| [toe-verification](https://github.com/YIMENGLAOSHI/toe-verification) | TOE-SYLVA 拆分：真实证明率仪表盘 / 血缘校验 / 诚实审计 / 数值验证工具集（零依赖）。 | Python | 🔒 归档 | 2026-12-14 |
| [sylva-cnf-theory](https://github.com/YIMENGLAOSHI/sylva-cnf-theory) | TOE-SYLVA 拆分：CNF/质空论思辨理论 corpus（量子引力/GUT/SUSY/暗部门 + … | Markdown | 🔒 归档 | 2026-12-14 |
| [sylva-papers](https://github.com/YIMENGLAOSHI/sylva-papers) | TOE-SYLVA 拆分：论文/投稿/审计 corpus + papers<->Lean 血缘登记。 | Markdown | 🔒 归档 | 2026-12-14 |
| [sylva-proven-corpus](https://github.com/YIMENGLAOSHI/sylva-proven-corpus) | TOE-SYLVA 拆分：28.8 万 SYLVA_Proven* 批量平凡定理语料 + 生成器源码，作… | Lean | 🔒 归档 | 2026-12-14 |
| [sylva-compile-baseline](https://github.com/YIMENGLAOSHI/sylva-compile-baseline) | Machine-verifiable compile baseline for the TOE-SYLV… | Python | 🟢 活跃 | 2026-12-24 |
| [scale-origination-killtest](https://github.com/YIMENGLAOSHI/scale-origination-killtest) | 窄可证伪 pilot：把 TOE-SYLVA framework/09 的 M_W“涌现推导”判成拟合（… | Python | 🟢 活跃 | 2026-12-24 |
| [ai-lean-math](https://github.com/YIMENGLAOSHI/ai-lean-math) | AI 数学与 Lean 4 生态盘点 + 接口缺口猜想（物理仿真不在此仓库） | Python | 🟢 活跃 | 2026-12-24 |
| [atg-interface-deconstruction](https://github.com/YIMENGLAOSHI/atg-interface-deconstruction) | Arithmetic tensor geometry as an interface-deconstru… | Python | 🟢 活跃 | 2026-12-24 |

### 审计工具族（10）

| 仓库 | 一句话定位 | 语言 | 状态 | 最近推送 |
|---|---|---|---|---|
| [sylva-ctia](https://github.com/YIMENGLAOSHI/sylva-ctia) | CTIA - Clinical Trial Integrity Audit: falsifiable, … | Python | 🟢 活跃 | 2026-12-24 |
| [sylva-sfra](https://github.com/YIMENGLAOSHI/sylva-sfra) | SFRA - Statistical Forensics Reliability Audit: fals… | Python | 🟢 活跃 | 2026-12-24 |
| [sylva-vea](https://github.com/YIMENGLAOSHI/sylva-vea) | VEA - Variant Effect Audit: falsifiable third-party … | Python | 🟢 活跃 | 2026-12-24 |
| [sylva-sva](https://github.com/YIMENGLAOSHI/sylva-sva) | SVA - Splicing Variant Audit: falsifiable third-part… | Python | 🟢 活跃 | 2026-12-24 |
| [flora-vcell-audit](https://github.com/YIMENGLAOSHI/flora-vcell-audit) | VCIA: falsifiable third-party audit of virtual-cell … | Python | 🟢 活跃 | 2026-12-24 |
| [ria-instruments](https://github.com/YIMENGLAOSHI/ria-instruments) | RIA 审计复算脚本：产出 evidence-schema 中每个已发布数字的生成器，附锚点与已知陷阱（… | Python | 🟢 活跃 | 2026-12-24 |
| [garden-imaging-audit](https://github.com/YIMENGLAOSHI/garden-imaging-audit) | 医学影像AI主张可证伪审计协议 | Python | 🟢 活跃 | 2026-12-24 |
| [materials-ria-audit](https://github.com/YIMENGLAOSHI/materials-ria-audit) | RIA audit of materials-science claims & GitHub repos… | Python | 🟢 活跃 | 2026-12-24 |
| [ria-lint](https://github.com/YIMENGLAOSHI/ria-lint) | Read-only CLI + Python API over the RIA L0 verified-… | Python | 🟢 活跃 | 2026-12-24 |
| [proof-kernel-m0](https://github.com/YIMENGLAOSHI/proof-kernel-m0) | M0: certificate -> prescreen -> Lean kernel verdict … | Lean | 🟢 活跃 | 2026-12-24 |

### 工程枢纽与生态（9）

| 仓库 | 一句话定位 | 语言 | 状态 | 最近推送 |
|---|---|---|---|---|
| [bloombloomgarden](https://github.com/YIMENGLAOSHI/bloombloomgarden) | 千界花园（BloomBloomGarden）：Kimi 驱动的无界面研究工程控制系统，提供 Next.j… | TypeScript | 🟢 活跃 | 2026-12-24 |
| [garden-ecosystem](https://github.com/YIMENGLAOSHI/garden-ecosystem) | Auditable offline-first reliability, world-state, ev… | Python | 🔒 归档 | 2026-12-14 |
| [garden-widgets](https://github.com/YIMENGLAOSHI/garden-widgets) | Auditable research widgets, static evidence snapshot… | HTML | 🔒 归档 | 2026-12-14 |
| [observer-method-gardener](https://github.com/YIMENGLAOSHI/observer-method-gardener) | Source-aware method cards and evidence-boundary test… | Python | 🔒 归档 | 2026-12-14 |
| [ai-revit-refactored](https://github.com/YIMENGLAOSHI/ai-revit-refactored) | AI Revit refactored: C# Revit addin + MCP bridge + B… | Python | 🟢 活跃 | 2026-12-24 |
| [garden-openbim-adapter](https://github.com/YIMENGLAOSHI/garden-openbim-adapter) | BIM-IR \| 一语义核+分层后端（Revit API/IFC/Speckle）+ 往返一致审计协议 | Python | 🟢 活跃 | 2026-12-24 |
| [garden-adapter-core](https://github.com/YIMENGLAOSHI/garden-adapter-core) | Verifiable middleware between AI intent and the phys… | Python | 🟢 活跃 | 2026-12-24 |
| [garden-freecad-adapter](https://github.com/YIMENGLAOSHI/garden-freecad-adapter) | Absorbed FreeCAD-MCP surface (MIT upstream, vendored… | Python | 🟢 活跃 | 2026-12-24 |
| [product-forge](https://github.com/YIMENGLAOSHI/product-forge) | AI 产物 → 可验证、可交付产品的通用平台（monorepo：core 平台能力 + vertical… | Python | 🟢 活跃 | 2026-12-24 |

### 千界花园 · 研究线（36）

| 仓库 | 一句话定位 | 语言 | 状态 | 最近推送 |
|---|---|---|---|---|
| [garden-stage-gate](https://github.com/YIMENGLAOSHI/garden-stage-gate) | G0 阶段门与数据纪律平台：预注册、阶段门评审、五态判定、append-only 台账——全部花园研究线… | Python | 🟢 活跃 | 2026-12-24 |
| [garden-enclosure](https://github.com/YIMENGLAOSHI/garden-enclosure) | G1 复合封装便携存储样机：合成热源法迭代热结构 + 分级跌落 + 数据哈希校验；含 HAMR 采购验证… | Python | 🟢 活跃 | 2026-12-24 |
| [garden-vo2](https://github.com/YIMENGLAOSHI/garden-vo2) | G2 VO₂ 动态开关：电触发 vs 热触发三项判别；薄膜基线→器件→循环失效，逐段阶段门 | Dockerfile | 🟢 活跃 | 2026-12-24 |
| [garden-memristor](https://github.com/YIMENGLAOSHI/garden-memristor) | G3 氧化物忆阻器模拟突触：形成窗口→统计状态数→保持与读干扰→STDP 判据与零对照→阵列串扰；仿真侧… | Python | 🟢 活跃 | 2026-12-24 |
| [garden-nv-char](https://github.com/YIMENGLAOSHI/garden-nv-char) | G4 NV 量子辅助表征：校准线→正向模型→伪影分离→不可测清单；为 G2/G3 提供测量服务 | Python | 🟢 活跃 | 2026-12-24 |
| [garden-survey](https://github.com/YIMENGLAOSHI/garden-survey) | G5 前沿与开源复用调研：复用矩阵、GitHub 采纳清单、20 篇前沿论文跟踪；服务全部花园研究线 | Dockerfile | 🟢 活跃 | 2026-12-24 |
| [garden-entropy-protocol](https://github.com/YIMENGLAOSHI/garden-entropy-protocol) | 忆阻器熵源/PUF 评估协议与判据（外协执行） | Python | 🟢 活跃 | 2026-12-24 |
| [garden-benchmark](https://github.com/YIMENGLAOSHI/garden-benchmark) | 忆阻器仿真-实测对齐公开基准集 | Python | 🟢 活跃 | 2026-12-24 |
| [garden-null-registry](https://github.com/YIMENGLAOSHI/garden-null-registry) | 负结果与零模型公开登记库 | Python | 🟢 活跃 | 2026-12-24 |
| [garden-gatekeeper](https://github.com/YIMENGLAOSHI/garden-gatekeeper) | 代理模型五维验收自动化器 | Python | 🟢 活跃 | 2026-12-24 |
| [CDSI](https://github.com/YIMENGLAOSHI/CDSI) | Constraint-Driven Self-Organizing Intelligence — 柔性索… | Python | 🟢 活跃 | 2026-12-24 |
| [garden-archive-decision](https://github.com/YIMENGLAOSHI/garden-archive-decision) | 冷归档介质成本-可靠性决策模型 | Dockerfile | 🟢 活跃 | 2026-12-24 |
| [garden-matfalsify](https://github.com/YIMENGLAOSHI/garden-matfalsify) | 材料假设证伪流水线（FLORA 模式的材料推广） | Python | 🟢 活跃 | 2026-12-24 |
| [garden-claimcheck](https://github.com/YIMENGLAOSHI/garden-claimcheck) | 引文-主张完整性核对器 | Python | 🟢 活跃 | 2026-12-24 |
| [garden-qsafe-edge](https://github.com/YIMENGLAOSHI/garden-qsafe-edge) | 量子安全边缘部署决策模型 | Dockerfile | 🟢 活跃 | 2026-12-24 |
| [garden-sindy-null](https://github.com/YIMENGLAOSHI/garden-sindy-null) | 符号回归（SINDy）的代理数据零模型对照协议 | Python | 🟢 活跃 | 2026-12-24 |
| [garden-medfalsify](https://github.com/YIMENGLAOSHI/garden-medfalsify) | 医学主张证伪协议（FLORA 模式的医学推广） | Python | 🟢 活跃 | 2026-12-24 |
| [garden-forecast-null](https://github.com/YIMENGLAOSHI/garden-forecast-null) | 预测类主张零模型协议 | Python | 🟢 活跃 | 2026-12-24 |
| [garden-leakcheck](https://github.com/YIMENGLAOSHI/garden-leakcheck) | 数据泄露检查器 | Python | 🟢 活跃 | 2026-12-24 |
| [garden-baserate](https://github.com/YIMENGLAOSHI/garden-baserate) | 基率平原检查器（SID-F8 机械化） | Python | 🟢 活跃 | 2026-12-24 |
| [garden-fcf](https://github.com/YIMENGLAOSHI/garden-fcf) | 可证伪声明格式（FCF）· 统一 schema | Python | 🟢 活跃 | 2026-12-24 |
| [garden-opt-baseline](https://github.com/YIMENGLAOSHI/garden-opt-baseline) | 优化/RL 主张的预算对齐对照协议 | Python | 🟢 活跃 | 2026-12-24 |
| [garden-contamination](https://github.com/YIMENGLAOSHI/garden-contamination) | LLM 评测污染检查器 | Python | 🟢 活跃 | 2026-12-24 |
| [garden-sim2real](https://github.com/YIMENGLAOSHI/garden-sim2real) | 仿真器保真度与 sim-to-real 差距量化协议 | Python | 🟢 活跃 | 2026-12-24 |
| [garden-meta-audit](https://github.com/YIMENGLAOSHI/garden-meta-audit) | 元审计调度器（审计其自我审计） | Python | 🟢 活跃 | 2026-12-24 |
| [garden-pipeline](https://github.com/YIMENGLAOSHI/garden-pipeline) | 预注册→实验→零模型→五态→null 登记→元审计，一条命令串完 24 条线的公共底座 | Python | 🟢 活跃 | 2026-12-24 |
| [garden-cases](https://github.com/YIMENGLAOSHI/garden-cases) | 本会话真实犯过的每一个错（假绿/口径混用/仪器 bug/过度更正/引述失真）的完整经过、根因与修复，公开… | TeX | 🟢 活跃 | 2026-12-24 |
| [garden-xai-falsify](https://github.com/YIMENGLAOSHI/garden-xai-falsify) | SHAP/LIME 等解释方法的忠实性检验：随机特征扰动/特征删除/反事实替换后解释是否稳定 | Python | 🟢 活跃 | 2026-12-24 |
| [garden-feasibility](https://github.com/YIMENGLAOSHI/garden-feasibility) | 24 条线可行性评分矩阵 | Python | 🟢 活跃 | 2026-12-24 |
| [garden-opendata-test](https://github.com/YIMENGLAOSHI/garden-opendata-test) | 公开数据零模型实测 | Python | 🟢 活跃 | 2026-12-24 |
| [garden-audit-live](https://github.com/YIMENGLAOSHI/garden-audit-live) | 公开文献主张审计试点 | Python | 🟢 活跃 | 2026-12-24 |
| [garden-device-briefs](https://github.com/YIMENGLAOSHI/garden-device-briefs) | 自供能器件专利交底书（公开模板，账号不持权） | Dockerfile | 🟢 活跃 | 2026-12-24 |
| [garden-cea](https://github.com/YIMENGLAOSHI/garden-cea) | CEA \| 受控环境连续流生物制造迁移研究（平台总论+6领域迁移） | Dockerfile | 🟢 活跃 | 2026-12-24 |
| [garden-simulator](https://github.com/YIMENGLAOSHI/garden-simulator) | 工程相互作用模拟器：把花园各线当节点，用依赖/契约/冗余/失效传播/资源博弈规则推导涌现结论 | Python | 🟢 活跃 | 2026-12-24 |
| [frontier-breakthrough](https://github.com/YIMENGLAOSHI/frontier-breakthrough) | 前沿共生计划：全球 AI for Science 项目目录、证据分级、互补协作与可复现验证。 | Python | 🔒 归档 | 2026-12-19 |
| [bloom-scores](https://github.com/YIMENGLAOSHI/bloom-scores) | Bloom Scores \| 十四套件乐谱工程源（MIDI+总谱PDF+制作报告；母带另存） | Python | 🟢 活跃 | 2026-12-24 |

### 药品线（1）

| 仓库 | 一句话定位 | 语言 | 状态 | 最近推送 |
|---|---|---|---|---|
| [drug-line](https://github.com/YIMENGLAOSHI/drug-line) | Drug line: reproducible evaluation and polypharmacy … | Python | 🟢 活跃 | 2026-12-24 |

### 医学与生命科学（5）

| 仓库 | 一句话定位 | 语言 | 状态 | 最近推送 |
|---|---|---|---|---|
| [ctdna-modeling](https://github.com/YIMENGLAOSHI/ctdna-modeling) | 纵向 ctDNA 定量可解释性审计：可复现论文包、FIM/SBC 诊断与证据分级 | Python | 🟢 活跃 | 2026-12-24 |
| [genome-evolution-platform](https://github.com/YIMENGLAOSHI/genome-evolution-platform) | 跨物种基因组演化研究平台，桥接 ctdna-modeling 的聚合结论 | Python | 🟢 活跃 | 2026-12-24 |
| [bioir-spec](https://github.com/YIMENGLAOSHI/bioir-spec) | BioIR 跨物种基因通用表示契约：v0.1 实测漏洞 -> v0.2 加固，零依赖校验器 + 16 条… | Python | 🟢 活跃 | 2026-12-24 |
| [njmu-literature](https://github.com/YIMENGLAOSHI/njmu-literature) | 南京医科大学、康达学院及直属附属医院文献研究：师资名册、论文元数据与开放获取全文索引 | HTML | 🟢 活跃 | 2026-12-24 |
| [other-med-literature](https://github.com/YIMENGLAOSHI/other-med-literature) | 全国其他医学院校文献研究：师资名册、论文元数据、开放获取全文索引与批判 | HTML | 🟢 活跃 | 2026-12-24 |

### P 系 · 石油替代 / Power-to-X（16）

| 仓库 | 一句话定位 | 语言 | 状态 | 最近推送 |
|---|---|---|---|---|
| [petro-templates](https://github.com/YIMENGLAOSHI/petro-templates) | P系·能源与化工域可fork全套模板(五级证据+SID-F*失效码) | Dockerfile | 🟢 活跃 | 2026-12-24 |
| [petro-registry](https://github.com/YIMENGLAOSHI/petro-registry) | P系·石油替代线仓状态机+可开工判定(复用garden-registry列) | Python | 🟢 活跃 | 2026-12-24 |
| [petro-crosswalk](https://github.com/YIMENGLAOSHI/petro-crosswalk) | P系·六轴×多平台×产品映射+SID-F*失效模式表 | Dockerfile | 🟢 活跃 | 2026-12-24 |
| [petro-index](https://github.com/YIMENGLAOSHI/petro-index) | P系·全线索目录(从repos.csv自动生成) | Python | 🟢 活跃 | 2026-12-24 |
| [petro-lignin-aromatics](https://github.com/YIMENGLAOSHI/petro-lignin-aromatics) | 木质素→BTX/酚/PTA 解聚催化剂+单体分离基准+TEA(产业空白) | Python | 🟢 活跃 | 2026-12-24 |
| [petro-co2-utilization](https://github.com/YIMENGLAOSHI/petro-co2-utilization) | CO2→甲醇/C2+醇/烯烃 开放数据+统一测试标准+TEA | Python | 🟢 活跃 | 2026-12-24 |
| [petro-ptx-modeling](https://github.com/YIMENGLAOSHI/petro-ptx-modeling) | Power-to-X 系统级建模+平准成本锚+可证伪判据(含可复算脚手架) | Python | 🟢 活跃 | 2026-12-24 |
| [petro-plastic-recycling](https://github.com/YIMENGLAOSHI/petro-plastic-recycling) | 废塑料热解油集中提质+质量规格+LCA | Python | 🟢 活跃 | 2026-12-24 |
| [petro-metal-fuel](https://github.com/YIMENGLAOSHI/petro-metal-fuel) | 金属燃料(铁/铝)闭环还原低碳工艺+LCA/TEA | Python | 🟢 活跃 | 2026-12-24 |
| [petro-mes-photosynthesis](https://github.com/YIMENGLAOSHI/petro-mes-photosynthesis) | 微生物电合成/人工光合 放大工程+电子-碳速率基准 | Python | 🟢 活跃 | 2026-12-24 |
| [petro-dac-cu](https://github.com/YIMENGLAOSHI/petro-dac-cu) | DAC→燃料/化学品(DACCU)真实产业链+成本模型 | Python | 🟢 活跃 | 2026-12-24 |
| [petro-mda](https://github.com/YIMENGLAOSHI/petro-mda) | 甲烷无氧芳构化 催化剂连续再生+动力学/寿命数据集 | Python | 🟢 活跃 | 2026-12-24 |
| [petro-green-h2-nh3](https://github.com/YIMENGLAOSHI/petro-green-h2-nh3) | 绿氢/绿氨 产业基准+可复用核算(复用为主) | Python | 🟢 活跃 | 2026-12-24 |
| [petro-geothermal](https://github.com/YIMENGLAOSHI/petro-geothermal) | 地热梯级利用/EGS 工程基准+选址判据 | Python | 🟢 活跃 | 2026-12-24 |
| [petro-bio-platform](https://github.com/YIMENGLAOSHI/petro-bio-platform) | 糖/呋喃/油脂平台分子 PLA/PHA/FDCA/HMF 基准 | Python | 🟢 活跃 | 2026-12-24 |
| [petro-saf](https://github.com/YIMENGLAOSHI/petro-saf) | 可持续航空燃料多路线 LCA/TEA 对比 | Python | 🟢 活跃 | 2026-12-24 |

### SID 金标准节点（2）

| 仓库 | 一句话定位 | 语言 | 状态 | 最近推送 |
|---|---|---|---|---|
| [node-chwirut-holdout](https://github.com/YIMENGLAOSHI/node-chwirut-holdout) | 生态L2真数据金标准节点：NIST Chwirut2 留出协议的独立stdlib复现（双通道+负对照+拟… | Python | 🔒 归档 | 2026-12-19 |
| [node-fatigue-surrogate](https://github.com/YIMENGLAOSHI/node-fatigue-surrogate) | SID v2 生态首个 L2 工程域金标准节点：结构疲劳寿命 surrogate 的可复算验证（拟合/留… | Python | 🔒 归档 | 2026-12-14 |

### 独立工具产品（5）

| 仓库 | 一句话定位 | 语言 | 状态 | 最近推送 |
|---|---|---|---|---|
| [ai-capsule](https://github.com/YIMENGLAOSHI/ai-capsule) | AI 产物复现胶囊：把生成配方、事实源、判据锚点与产物哈希封成可验证、可重放的交付件 | Python | 🟢 活跃 | 2026-12-24 |
| [onefact](https://github.com/YIMENGLAOSHI/onefact) | API contract single source of truth: compile SDK/tes… | Python | 🟢 活跃 | 2026-12-24 |
| [score-universal-ir](https://github.com/YIMENGLAOSHI/score-universal-ir) | 通用乐谱 IR：规则即数据的双向无损编解码 + 跨语料库 AI 桥接。任意记谱法以声明式规则接入，JSO… | Python | 🟢 活跃 | 2026-12-24 |
| [seam-audit](https://github.com/YIMENGLAOSHI/seam-audit) | 通用接缝审计器：把「分块生成再拼接」的接缝变成可数判据（源自 ScoreIR 气口工程的泛化） | Python | 🟢 活跃 | 2026-12-24 |
| [urban-rural-cluster-sim](https://github.com/YIMENGLAOSHI/urban-rural-cluster-sim) | 城乡发展模式层级组合与城市群动态仿真：模型 + 全网实证验证与阈值修正（Myrdal-Hirschman… | Python | 🟢 活跃 | 2026-12-24 |

### 横向基础设施（6）

| 仓库 | 一句话定位 | 语言 | 状态 | 最近推送 |
|---|---|---|---|---|
| [conformance-kit](https://github.com/YIMENGLAOSHI/conformance-kit) | Standards as code: cross-domain conformance kits and… | Python | 🟢 活跃 | 2026-12-24 |
| [delivery-os](https://github.com/YIMENGLAOSHI/delivery-os) | Delivery OS: pilot charters, acceptance receipts and… | Python | 🟢 活跃 | 2026-12-24 |
| [fyp109-map](https://github.com/YIMENGLAOSHI/fyp109-map) | 15th Five-Year Plan 109 projects: source-verified mi… | Python | 🟢 活跃 | 2026-12-24 |
| [scholar-ip-kit](https://github.com/YIMENGLAOSHI/scholar-ip-kit) | Academic and IP dossier kit: literature, prior art, … | Python | 🟢 活跃 | 2026-12-24 |
| [heng](https://github.com/YIMENGLAOSHI/heng) | Heng research compiler v0.1 seed: evidence-centric r… | Python | 🟢 活跃 | 2026-12-24 |
| [vehicle-universal-ir](https://github.com/YIMENGLAOSHI/vehicle-universal-ir) | 通用载具中间表示（VehicleIR）与快慢双车道执行框架：物理裁决层与底盘无关，输入/输出按底盘冻结适… | Python | 🟢 活跃 | 2026-12-24 |

### research-os 方法与执行线（23）

| 仓库 | 一句话定位 | 语言 | 状态 | 最近推送 |
|---|---|---|---|---|
| [research-os](https://github.com/YIMENGLAOSHI/research-os) | 科研+产品流水线：S0–S9、四门五态、猜想登记册与开放模板（千界花园方法层） | Python | 🟢 活跃 | 2026-12-24 |
| [flow-topological-storage](https://github.com/YIMENGLAOSHI/flow-topological-storage) | 流动拓扑存储：research-os 第一个项目，谱指纹码本与抗抽取验证（零硬件实验可复跑） | Python | 🟢 活跃 | 2026-12-24 |
| [axiom-debt-dashboard](https://github.com/YIMENGLAOSHI/axiom-debt-dashboard) | research-os S9 emergence (no patents, public incl. f… | Python | 🟢 活跃 | 2026-12-24 |
| [claim-proof-graph](https://github.com/YIMENGLAOSHI/claim-proof-graph) | research-os S9 emergence (no patents, public incl. f… | Python | 🟢 活跃 | 2026-12-24 |
| [degeneracy-phase-study](https://github.com/YIMENGLAOSHI/degeneracy-phase-study) | research-os S9 emergence (no patents, public incl. f… | Python | 🟢 活跃 | 2026-12-24 |
| [hoptether](https://github.com/YIMENGLAOSHI/hoptether) | HopTether ??-??????:???????(360??)+ ????? + ???????(… | Python | 🟢 活跃 | 2026-12-24 |
| [cave-slam-bench](https://github.com/YIMENGLAOSHI/cave-slam-bench) | ?? 2D LiDAR SLAM ??(????):??????????? + ???????,J1-J… | Python | 🟢 活跃 | 2026-12-24 |
| [cavegs-audit](https://github.com/YIMENGLAOSHI/cavegs-audit) | 3DGS/NeRF ?????????:Chamfer/p95/?????? + ??????? + C… | Python | 🟢 活跃 | 2026-12-24 |
| [cavewire](https://github.com/YIMENGLAOSHI/cavewire) | ???????????:????/?????/??/UHF ??????????(scouting 06… | Python | 🟢 活跃 | 2026-12-24 |
| [solid-state-audit](https://github.com/YIMENGLAOSHI/solid-state-audit) | ???????????? v1.0(GB/T 43568-2026 ???+????+?????) | Python | 🟢 活跃 | 2026-12-24 |
| [ai-compute-audit](https://github.com/YIMENGLAOSHI/ai-compute-audit) | ?? AI ????????? v1.0(????????+??????+PUE ???) | Python | 🟢 活跃 | 2026-12-24 |
| [hopto-audit](https://github.com/YIMENGLAOSHI/hopto-audit) | scouting execution line (see garden-feasibility) | Python | 🟢 活跃 | 2026-12-24 |
| [caveofdr-sim](https://github.com/YIMENGLAOSHI/caveofdr-sim) | scouting execution line (see garden-feasibility) | Python | 🟢 活跃 | 2026-12-24 |
| [minilidar-supply-audit](https://github.com/YIMENGLAOSHI/minilidar-supply-audit) | scouting execution line (see garden-feasibility) | Python | 🟢 活跃 | 2026-12-24 |
| [hop-damping-sweep](https://github.com/YIMENGLAOSHI/hop-damping-sweep) | scouting execution line (see garden-feasibility) | Python | 🟢 活跃 | 2026-12-24 |
| [semi-equip-audit](https://github.com/YIMENGLAOSHI/semi-equip-audit) | scouting execution line (see garden-feasibility) | Python | 🟢 活跃 | 2026-12-24 |
| [humanoid-joint-bench](https://github.com/YIMENGLAOSHI/humanoid-joint-bench) | scouting execution line (see garden-feasibility) | Python | 🟢 活跃 | 2026-12-24 |
| [hydrogen-lcoh](https://github.com/YIMENGLAOSHI/hydrogen-lcoh) | scouting execution line (see garden-feasibility) | Python | 🟢 活跃 | 2026-12-24 |
| [surgical-robot-audit](https://github.com/YIMENGLAOSHI/surgical-robot-audit) | scouting execution line (see garden-feasibility) | Python | 🟢 活跃 | 2026-12-24 |
| [medimaging-audit](https://github.com/YIMENGLAOSHI/medimaging-audit) | scouting execution line (see garden-feasibility) | Python | 🟢 活跃 | 2026-12-24 |
| [evtol-cost-audit](https://github.com/YIMENGLAOSHI/evtol-cost-audit) | scouting execution line (see garden-feasibility) | Python | 🟢 活跃 | 2026-12-24 |
| [leo-constellation-audit](https://github.com/YIMENGLAOSHI/leo-constellation-audit) | scouting execution line (see garden-feasibility) | Python | 🟢 活跃 | 2026-12-24 |
| [eda-coverage-audit](https://github.com/YIMENGLAOSHI/eda-coverage-audit) | scouting execution line (see garden-feasibility) | Python | 🟢 活跃 | 2026-12-24 |

---

<a id="online"></a>
## 在线入口

| 入口 | 地址 | 状态 | 说明 |
|---|---|---|---|
| 花园 Vercel 站点 | **https://bloombloomgarden.vercel.app** | 🟢 生产可用 | 无界面研究 API。根路径公开可读，控制/研究接口需 `Authorization: Bearer` 令牌 |
| widgets 静态画廊 | **待补** | 🟠 未部署 | 仓库含组件与 `index.html`，经 Pages/Deployments/仓库树复核无线上地址；本地预览 `npm run dev -- --host 127.0.0.1 --port 7100` |
| GitHub Pages 跳转站 | **https://yimeng2026.github.io** | 🟢 跳转 | 重定向到 `urban-rural-cluster-sim` |

> **地址来源与边界**：Vercel 地址取自 `bloombloomgarden` 仓库 homepage 字段与 Production 部署记录；查不到的标注「待补」，不编造。

---

<a id="boundary"></a>
## 边界（先读，避免误解）

- 本账户不以文件数、定理数或论文数证明物理真实性；SYLVA 不是已完成的万物理论。
- 依 SID 命题二：自洽且统一的万物理论不在可达集内；凡自称「master framework / 统一一切」者默认 **Suspended**。
- 编译通过不等于语义正确；`machine_checked` 永不自动升级为 `externally_validated`（须外部收讫）；LLM 评议不是独立证明；数值演示不是实验确认。
- 工程仓结果不回写理论仓；PFE 的 `sylva-release/` 只读引用 TOE-SYLVA。
- 归档仓只读保留，内容可能过时；以对应活跃仓或 `garden-registry` 为最新有效版本。
- 所有在线地址均来自仓库元数据或实测；查不到的标注「待补」，不补造。

---

## 建议阅读顺序

1. 本页 → 2. `TOE-SYLVA` 的 `framework/REPO_CONSENSUS_COHERENCE_2026.md` 与 `synthesis/README.md`（SID 内核）→ 3. `evidence-schema` 的 `docs/09-synthesis-incompleteness.md` → 4. `bloombloomgarden` 的 `docs/KIMI_HEADLESS_RESEARCH_GUIDE.md` → 5. 任选审计工具族或工具产品仓 README。

---

<div align="center">

**YIMENGLAOSHI** · 134 个公开仓（120 活跃 / 14 归档）· 方法论：合成不完备学说 (SID)

</div>
