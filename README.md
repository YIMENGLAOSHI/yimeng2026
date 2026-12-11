<div align="center">

# yimeng2026

**用可审查的证据研究万物理论，并把同一套方法做成能跑的科研基础设施。**

地基线 `TOE-SYLVA → PFE / FLORA` ｜ 工程线 `BloomBloomGarden + 4 个 L2 卫星仓`

**8 业务仓 + 2 治理仓（门户、evidence-schema）+ 1 审计工程原型（sylva-ctia，命脉 A 宿主）= 11 · 1 个在线 API · 0 个已完成的万物理论**

> 依**合成不完备学说（SID）**：一个既「统一一切」又「自洽可审」的万物理论**不在可达集内**。这不是失败，而是本研究纲领的**边界条件**——故目标从「证明 TOE」改为「为每条候选统一桥出具**定理 + 命名残差 + 收讫人**」。

[30 秒导航](#nav) · [双主线地图](#map) · [方法论北极星](#sid) · [十仓索引](#repos) · [在线入口](#online) · [当前阶段](#stage)

</div>

---

<a id="nav"></a>
## 30 秒导航

| 你想知道 | 一句话答案 | 去处 |
|---|---|---|
| 这个账户在做什么 | 为跨域科学断言建立「可判定裁决 + 不完备证书」的形式地基（TOE-SYLVA），做其工程化（PFE）与生化新枝（FLORA），并自建一套无界面、可审计的科研基础设施（BloomBloomGarden） | [双主线地图](#map) |
| 从哪里进入 | 先看在线 API 是否活着；再从「形式地基」或「工程枢纽」二选一读 README | [在线入口](#online) |
| 哪个仓库是活的 | 工程枢纽 `bloombloomgarden`（2026-11-28 推送）；形式地基 `TOE-SYLVA`（2026-11-28 推送）；生化新枝 `FLORA`（2026-12-02 新建）；审计工程原型 `sylva-ctia`（2026-12-04 新建，命脉 A 宿主，本机可跑） | [十仓索引](#repos) |

---

<a id="map"></a>
## 双主线地图

```text
┌─ 地基线：研究「为什么成立 + 何处不可自证」 ───────────────────────┐
│                                                                 │
│  L0  TOE-SYLVA   形式化地基 · Lean 4 · Synthesis 内核(SID)         │
│        │  产出 = 定理 + 命名残差 + 收讫人（非单条 TOE 结论）        │
│        ▼                                                        │
│  L1  PFE        工程应用 · 精密拟合 · Indicator 层可审计近似        │
│  L1  FLORA      生化新枝 · 语言先验引导采样(LPG-BS) · 可证伪程序     │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
                               ▲
                               │ 外部复核 / 证据包 / 展示层
┌─ 工程线：研究「怎么跑起来、怎么被审查」 ───────────────────────────┐
│                                                                 │
│  L1  BloomBloomGarden 【HUB】  无界面研究 API + Kimi 执行集群      │
│        ├── L2  garden-ecosystem          可靠性 / 世界状态 / 评测 / 证据适配器 │
│        ├── L2  garden-widgets            11 个静态研究组件 + 证据快照画廊     │
│        ├── L2  observer-method-gardener  49 张方法卡 + 107 帖 / 2103 图审查   │
│        └── L2  frontier-breakthrough     全球 AI for Science 目录 + 可复现验证 │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

- **层级**：`L0` 形式源头（工程仓不可改写）→ `L1` 对外枢纽 / 工程主线 / 应用新枝 → `L2` 可独立运行的卫星仓。
- **枢纽地位**：`BloomBloomGarden` 是唯一同时连接四个 L2 卫星仓的运行时；卫星仓互不依赖，也不反向控制枢纽。
- **跨线**：`frontier-breakthrough` 的证据包与 `garden-widgets` 的快照同时服务两条主线；`observer-method-gardener` 的方法卡直接喂给花园的 `structure_proposer / evidence_skeptic / theory_gardener` 工作流。

---

<a id="sid"></a>
## 方法论北极星：合成不完备学说 (SID)

方法底座来自《Who, What, Where, When, Why》九章（跨域谓词迁移的审计学），与哥德尔不完备的**结构机制**缝合为一门可判定学说。四条命题：

1. **不能自证**：能内述有效性的判定系统要么平凡要么不一致 → 默认态是 **Suspended 而非 Pass**。
2. **统一桥不完备**：横跨 Metric / Indicator / Normative 三类的统一谓词，要么回避规范层（不完备），要么强行比较规范层（不一致）。
3. **残差须命名**：任何有限模式类型学对失败集本身不完备；六模式只作 **Registry Format**，不作穷尽分类。
4. **倒退终止于外部交接**：有效性上升链不能在系统内闭合，只能由外部收讫终止 → 不完备正是「必须向独立验证者交接」的数学理由。

**可审计性 > 完备性；不完备是被构造出来的，不是被搞砸的。**

落地：`TOE-SYLVA/synthesis/Synthesis.lean` 内核 + `evidence-schema` 第 8 号规范 + CI 门禁（默认 Suspended / 反抹除 / 反偷换）。

---

<a id="repos"></a>
## 十仓索引

> 每仓一行。语言取 GitHub 主语言判定；状态按最近提交判定（14 天内 = 活跃，否则 = 维护中）。

| 层级 | 仓库 | 一句话定位 | 语言 | 状态 | 最近更新 |
|---|---|---|---|---|---|
| L0 | [TOE-SYLVA](https://github.com/yimeng2026/TOE-SYLVA) | 形式化地基：可审查的数学物理与 SID 裁决内核；不是已完成的万物理论 | ![Lean](https://img.shields.io/github/languages/top/yimeng2026/TOE-SYLVA) | ![active](https://img.shields.io/badge/status-active-brightgreen) | 2026-11-28 |
| L1 | [PFE](https://github.com/yimeng2026/PFE) | TOE-SYLVA 的工程应用：精密拟合、数值验证与自主研究代理 | ![Lean](https://img.shields.io/github/languages/top/yimeng2026/PFE) | ![active](https://img.shields.io/badge/status-active-brightgreen) | 2026-11-26 |
| L1 | [FLORA](https://github.com/yimeng2026/FLORA) | 生化新枝：语言先验引导的分子采样程序（LPG-BS），TOE 形式脊柱 × 花园生化新枝 | ![Python](https://img.shields.io/github/languages/top/yimeng2026/FLORA) | ![active](https://img.shields.io/badge/status-active-brightgreen) | 2026-12-02 |
| L1 | [bloombloomgarden](https://github.com/yimeng2026/bloombloomgarden) | **工程枢纽**：Kimi 驱动的无界面研究 API + Express 编排后端 | ![TypeScript](https://img.shields.io/github/languages/top/yimeng2026/bloombloomgarden) | ![active](https://img.shields.io/badge/status-active-brightgreen) | 2026-12-02 |
| L2 | [garden-ecosystem](https://github.com/yimeng2026/garden-ecosystem) | 花园生态适配层：可靠性、世界状态、评测与证据接口（Python 标准库） | ![Python](https://img.shields.io/github/languages/top/yimeng2026/garden-ecosystem) | ![active](https://img.shields.io/badge/status-active-brightgreen) | 2026-11-28 |
| L2 | [garden-widgets](https://github.com/yimeng2026/garden-widgets) | 11 个可审计研究组件与静态证据快照画廊 | ![HTML](https://img.shields.io/github/languages/top/yimeng2026/garden-widgets) | ![active](https://img.shields.io/badge/status-active-brightgreen) | 2026-11-28 |
| L2 | [observer-method-gardener](https://github.com/yimeng2026/observer-method-gardener) | 千界花园开放方法卡包：49 张方法卡 + 公开账号审查 | ![Python](https://img.shields.io/github/languages/top/yimeng2026/observer-method-gardener) | ![active](https://img.shields.io/badge/status-active-brightgreen) | 2026-11-28 |
| L2 | [frontier-breakthrough](https://github.com/yimeng2026/frontier-breakthrough) | 前沿共生计划：全球 AI for Science 目录、证据分级与可复现验证 | ![Python](https://img.shields.io/github/languages/top/yimeng2026/frontier-breakthrough) | ![active](https://img.shields.io/badge/status-active-brightgreen) | 2026-11-28 |

**规模参考**：TOE-SYLVA 跟踪文件 146,072 / .lean 142,316 / 批量 140,930（SYLVA_Proven* 119,864 + 域编号 21,066）/ 人工策划 .lean 1,386（手写核心约 456）；批量生成模块不计入理论规模。PFE 含 v1–v18 工程堆栈与 80+ 理论框架沙盒；FLORA 为 L1 契约层 + 谱系脊柱的生化程序，已得 pilot：约束精度 C1 ≫ 匹配随机零模型 C2。BloomBloomGarden 已登记 457 个操作；frontier-breakthrough 有 361 节点 / 1091 条边的证据图谱。

### 治理层（2 个）

> 治理仓不计入业务主线：门户只承载索引与入口，evidence-schema 只定义证据标准；二者均不参与地基线 / 工程线的运行。

| 层级 | 仓库 | 一句话定位 | 语言 | 状态 | 最近更新 |
|---|---|---|---|---|---|
| G0 | [yimeng2026/yimeng2026](https://github.com/yimeng2026/yimeng2026) | 账户门户：双主线地图、SID 北极星、仓库索引、在线入口与当前阶段（本页） | Markdown | 活跃 | 2026-12-02 |
| G1 | [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 全生态证据标准的单一事实源：五级量表 + SID 第 8 号规范，只放规范与校验器 | Python | 活跃 | 2026-11-26 |
| G1·宿主 | [sylva-ctia](https://github.com/yimeng2026/sylva-ctia) | **命脉 A（evidence-schema 审计脊柱）的工程原型宿主**：RIA 混杂控制 + 可证伪 + 多模型在线编排的可展示实现（本机可跑：RBAC/hash 链审计、EuropePMC 全文 CARMA、CrossRef 交叉核对、基率分诊）；停在研究原型，不深挖合规产品 | Python | 活跃 | 2026-12-04 |

---

<a id="online"></a>
## 在线入口

| 入口 | 地址 | 状态 | 说明 |
|---|---|---|---|
| 花园 Vercel 站点 | **https://bloombloomgarden.vercel.app** | 🟢 生产可用 | 无界面研究 API。2026-11-27 实测根路径返回 `status: "ok"`、`mode: "headless-kimi"`、`interface: "api-only"`；根路径公开可读，控制/研究接口需 `Authorization: Bearer` 令牌 |
| widgets 静态画廊 | **待补** | 🟠 未部署 | 仓库含 11 个组件与 `index.html`。2026-11-27 复核：GitHub Pages API 返回 404、Deployments 为 0 条、仓库树无 `vercel.json` / `CNAME`、仅 `.github/workflows/ci.yml`；候选地址均无法打开，故无线上地址。本地预览：`npm run dev -- --host 127.0.0.1 --port 7100` |

> **地址来源与边界**：Vercel 地址取自 `bloombloomgarden` 仓库的 homepage 字段与 Production 部署记录；widgets 仓库经 Pages/Deployments/仓库树/候选域名实测复核均无线上地址，按规则标注「待补」，不编造。

---

<a id="stage"></a>
## 当前阶段

**状态条**：`地基线 ● 形式化收敛 + SID 内核` ｜ `工程线 ● 枢纽运行` ｜ `证据层 ● 本地可审计` ｜ `在线 ● API 生产可用` ｜ `widgets 画廊 ○ 待补`

| 主线 | 当前阶段 | 判据（可核查） | 下一步 |
|---|---|---|---|
| 地基线 | 形式化收敛期 + SID 内核 | 小核心可编译；CHSH 核心 `#print axioms` 仅 `propext / Classical.choice / Quot.sound`；`Synthesis.lean` 本机 lean v4.36 + Std 编译 0 sorry；CNF 结构性整改未闭环 | 反例优先于新增模块；按 SID 为每条统一桥出具不完备证书 |
| 工程线 | 无界面化完成 → 组织内核接入 | 页面 / Vite / Electron 已移除；457 个操作已登记；任务感知组织内核仅交付 API 与界面契约 | 端到端验证与新前端页面 |
| 生化新枝 | FLORA v0.1 契约层 | TOE 契约 Lean 编译通过 0 sorry；pilot C1 ≫ C2；引擎级 A/B 待真模型（Colab Boltz-2） | 真引擎可证伪性证明 |
| 卫星层 | 各自独立运行 | garden-ecosystem 桥接已合并、真实 Lean 接入；observer 49 卡；frontier 59 阶段报告 | 保持与枢纽解耦 |
| 证据层 | 可审计快照 + SID + **CTIA 审计原型** | 11 组件 + SHA-256；SID 第 8 号规范 + 门禁 selftest 10/10；`sylva-ctia` 本机可跑（期刊内 AUC 0.674、RBAC/hash 审计、多模型编排、全文 CARMA、CrossRef 交叉核对） | 把默认 Suspended / 反抹除 / 反偷换接入 CI；CTIA 保持可展示研究原型 |

---

## 建议阅读顺序

1. 本页 → 2. `TOE-SYLVA` 的 `framework/REPO_CONSENSUS_COHERENCE_2026.md`（全仓共识与自洽性矩阵）与 `synthesis/README.md`（SID 内核）→ 3. `evidence-schema` 的 `docs/09-synthesis-incompleteness.md`（第 8 号规范）→ 4. `PFE` 的 `docs/TOE_REPOSITORY_GOVERNANCE.md`（分工与准入）→ 5. `bloombloomgarden` 的 `docs/KIMI_HEADLESS_RESEARCH_GUIDE.md` → 6. 任选卫星仓（含 `FLORA`）README

## 边界（先读，避免误解）

- 本账户不以文件数、定理数或论文数证明物理真实性；SYLVA 不是已完成的万物理论。
- **依 SID 命题二**：自洽且统一的万物理论不在可达集内；凡自称「master framework / 统一一切」者默认 **Suspended**。
- 编译通过不等于语义正确；`machine_checked` 永不自动升级为 `externally_validated`（须外部收讫）；LLM 评议不是独立证明；数值演示不是实验确认。
- 工程仓的结果不回写理论仓；PFE 的 `sylva-release/` 只读引用 TOE-SYLVA。
- 所有在线地址均来自仓库元数据或实测；查不到的标注「待补」，不补造。

---

<div align="center">

**yimeng2026** · 地基线 `TOE-SYLVA → PFE / FLORA` · 工程线 `BloomBloomGarden` + 4 个 L2 卫星仓 · 审计工程原型 `sylva-ctia`（命脉 A 宿主） · 方法论：合成不完备学说 (SID)

</div>

## 🔗 关联项目（千界花园）

| 项目 | 关系 |
|---|---|
| [garden-index](https://github.com/yimeng2026/garden-index) | 全花园总目录 |

**完整目录**：[garden-index](https://github.com/yimeng2026/garden-index)

---

**跨线连接层**：[映射表](https://github.com/yimeng2026/garden-crosswalk) · [领域模板](https://github.com/yimeng2026/garden-templates) · [端到端演示](https://github.com/yimeng2026/garden-demo) · [总索引](https://github.com/yimeng2026/garden-index)
