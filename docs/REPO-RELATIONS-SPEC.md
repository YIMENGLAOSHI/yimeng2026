---
title: "仓库关系与命名规范书（REPO-RELATIONS-SPEC）"
author: "TOE-SYLVA"
date: "2026-12-25"
version: "v1.0"
status: DRAFT
keywords:
  - "这份规范解决什么"
  - "分层模型"
  - "关系类型与方向"
  - "1 逐类型示例"
---
# 仓库关系与命名规范书（REPO-RELATIONS-SPEC）

- 版本：v1.1（2026-12-16）
- 适用范围：`yimeng2026` 名下全部公开仓库（登记时点 97 个：83 活跃 / 14 归档）
- 事实源：`relations/relations.yaml`（手写）　校验与生成：`tools/repo_graph.py`
- 决策记录：`docs/DECISION-2026-12-16-toe-pfe-bloom.md`（TOE-PFE-BLOOM 关系判定：分叉非桥、运行期依赖与契约漂移、补丁回写链断裂）
- 生成物：`RELATIONS.md`、`relations.json`、`relations/relations.mmd`（禁止手改）
- 边界：**不改仓库名、不删仓、不手改生成表体；归档仓只读；任何位置不出现访问令牌。**

---

## 0. 这份规范解决什么

仓与仓之间存在上下游、消费、产出、替代、归档、交叉映射、镜像、发布等关系，但此前只散落在各仓 README 的「关联项目」表、`docs/复用矩阵.md`、脚本里的跨仓路径与少数图示中，从未系统登记，也无法校验。

本规范把这些关系变成**机器可校验的数据**：

| 层 | 文件 | 作用 |
|---|---|---|
| 规范 | `docs/REPO-RELATIONS-SPEC.md` | 口径、类型、命名、引用规则、评审规则（本文件） |
| 数据 | `relations/relations.yaml` | 逐仓登记 + 关系边 + 证据 + 命名例外 + 产业链主干 |
| 工具 | `tools/repo_graph.py` | 零依赖校验（R001–R010）+ 生成三份产物 + `--check` 一致性 |
| 产物 | `RELATIONS.md` / `relations.json` / `relations/relations.mmd` | 人读表、机器读图、Mermaid 关系图 |
| 门禁 | `tests/test_repo_graph.py` + `.github/workflows/ci.yml` | 关系校验、生成一致性、命名规则 |
| 决策记录 | `docs/DECISION-2026-12-16-toe-pfe-bloom.md` | 单次关系判定的实证依据、证据命令、取舍与回滚 |

一句话口径：**判定与生成分离**——`relations.yaml` 是人写的唯一事实源，表体与图由脚本生成；**拿不准的标 `unverified`，不编关系**。

---

## 1. 分层模型

每个仓**只有一个层**（layer），层看「这个仓为别人提供什么」，不看它属于哪条产线（line）。层 id 登记在 `relations.yaml` 的 `layers`，工具校验取值合法。

| 层 | 名称 | 判定标准 | 典型仓 | 禁止 |
|---|---|---|---|---|
| `foundation` | 地基/基础设施 | 被多条产线共同依赖，自身不产出业务结论 | `TOE-SYLVA`、`evidence-schema`、`garden-stage-gate`、`garden-fcf`、`bloombloomgarden` | 写入某条产线的实验结论 |
| `vertical` | 垂直产线 | 产出具体领域的研究/工程结论或交付物 | `garden-memristor`、`petro-saf`、`drug-line`、`bloom-scores`、`ai-revit-refactored` | 反向控制枢纽或公共品 |
| `tooling` | 工具与审计 | 可复用工具、审计器、检查器、模拟器 | `ria-lint`、`sylva-vea`、`garden-gatekeeper`、`garden-simulator`、`ai-capsule` | 把自评 PASS 当外部验证 |
| `portal` | 门户与治理 | 目录、注册表、映射表、状态机、评分与案例 | `yimeng2026`、`garden-registry`、`garden-crosswalk`、`garden-null-registry`、`garden-feasibility` | 手改表体；放业务代码 |
| `template` | 模板与索引 | 可 fork 的模板包、流水线底座、自动生成目录 | `garden-templates`、`petro-templates`、`garden-pipeline`、`garden-index`、`petro-index` | 放实验结果；手改 `INDEX.md` |

层的边界（沿用团队既有约定，本规范只是把它写死）：

1. 索引/注册表类只放**目录、状态与锚点**，表体由脚本生成；`INDEX.md`、`data/repos.csv` 一律不手改。
2. 模板类只放**可 fork 的预注册/阶段门/流水线**，不放实验结果。
3. `evidence-schema` 只放**规范与校验器**，不放业务代码。
4. 改动顺序固定为：**先 `evidence-schema` 规范 → 再消费仓产物与复算脚本 → 最后重跑生成器回填 registry/index**。
5. 枢纽与卫星：`bloombloomgarden` 是运行时枢纽，卫星仓互不依赖、也不反向控制枢纽（门户 README L56–L57）。

> 「模板与索引」层与「门户与治理」层的区别：`-index` 是**自动生成目录**（可被任何产线重建），`-registry` 是**运营状态机**（有四态与可开工判定）；两者都只放目录/状态/锚点，但生成方式与评审口径不同。

---

## 2. 关系类型与方向

关系是**有向边** `(subject, type, object)`。每条边**只登记一次**，登记在**主体仓**（subject）的列表里；工具据此派生对侧视图。类型注册表在 `relations.yaml` 的 `relation_types`，工具按注册表判定方向、供给方与成环规则。

| 类型 | 主体(subject) | 客体(object) | 供给方 | 登记在主体的 | 允许成环 | 定义 |
|---|---|---|---|---|---|---|
| `depends_on` | 依赖方 | 被依赖方 | object | `upstream` | 否 | A 的运行/复算/构建需要 B（代码、引擎、运行环境） |
| `consumes` | 消费方 | 产出方 | object | `upstream` | 否 | A 读取或复用 B 的产物、数据、模板、口径（不含运行期 import） |
| `produces` | 产出方 | 承接方 | subject | `downstream` | 否 | A 的脚本/流程产出 B 的表体、条目或上游原料口径 |
| `publishes` | 发布方 | 被发布内容仓 | subject | `downstream` | 否 | A 把 B 的内容对外发布/暴露（站点、跳转、在线入口） |
| `supersedes` | 新仓 | 旧仓 | 无 | `upstream` | 否 | A 取代 B（B 为被替代的旧版本） |
| `fork_of` | 分叉仓 | 源仓 | object | `upstream` | 否 | A 是 B 的历史复制分叉（共享提交历史 + 自有提交），内容自 B 复制而来；不表示运行期桥接 |
| `archived_into` | 已归档仓 | 承接方 | 无 | `downstream` | 否 | A 已归档，内容并入或冷存进 B；承接方必须活跃且唯一 |
| `mirror` | 镜像仓 | 权威源 | object | `upstream` | **是** | A 是 B 的派生镜像/只读快照（generate-don't-author） |
| `crosswalk` | 声明方 | 被映射仓 | 无 | `upstream` | **是** | A 与 B 之间存在跨线映射或同构/姊妹关系（对称） |

### 2.1 逐类型示例（均取自当前 `relations.yaml`）

- `depends_on`：`evidence-schema → ria-lint`（10 条通用判据委托给 ria-lint，运行前 `pip install "ria-lint==0.5.0"`）；`onefact → ai-capsule`（`snapshot` 复用 ai-capsule 内核，replay 需 `PYTHONPATH=/path/to/ai-capsule`）；`drug-line → ria-lint`（`env/requirements-dev.txt` 含 `ria-lint==0.6.0`）；`bloombloomgarden → TOE-SYLVA`（sync/lean 自检在 TOE 检出目录内跑 `git pull`、`rev-parse`、`lake`）。
- `consumes`：`PFE → bloombloomgarden`（千界花园架构模式与 API 口径迁入 PFE，方向 bloom→PFE，与 bloom 共享提交 0 个）；`garden-null-registry → garden-matfalsify`（null 来源）；`petro-saf → petro-templates`（`templates/预注册模板.md` 与母版 sha256 逐字节一致）；`petro-index → petro-registry`（`gen_index.py` 读 `../petro-registry/data/repos.csv`）。
- `produces`：`score-universal-ir → bloom-scores`（`compositions/*.py` 的产出仓）；`ria-instruments → evidence-schema`（产出已发布数字的生成器）；`petro-co2-utilization → petro-saf`（P 系数据流映射 P1）；`flora-vcell-audit → garden-null-registry`（`NR-2026-vcia-g1-null` 登记）。
- `publishes`：`yimeng2026.github.io → urban-rural-cluster-sim`（`index.html` 重定向）。
- `supersedes`：当前无登记（拆分/替代关系已由 `archived_into` 表达；未来出现「新版仓取代旧版活跃仓」时使用）。
- `fork_of`：`PFE → TOE-SYLVA`（与 TOE-SYLVA 共享 187 个提交、恰为 PFE 最旧的 187 条历史，另加 65 个自有提交；PFE∩bloombloomgarden=0，判定为历史复制分叉而非桥接，见决策记录）。
- `archived_into`：`sylva-papers → TOE-SYLVA`（拆分冷存，TOE-SYLVA 树中仍含 `papers/`、`sylva_papers/`、`academic/`）；`garden-evidence-chain → garden-registry`（已合并，三仓 Jaccard=1.00 同构）；`PFE → garden-registry`（仅 README 指针，记 `unverified`）。
- `mirror`：`ria-lint → materials-ria-audit`（`scripts/sync_anchor.py` 从权威源同步 `registry/anchors.json`、`criteria.json`，「派生镜像，勿手改」）；`evidence-schema → materials-ria-audit`（`tools/sync_anchors.py`）。
- `crosswalk`：`garden-crosswalk → garden-memristor`（失效模式映射列）；`petro-crosswalk → petro-lignin-aromatics`；`garden-openbim-adapter ↔ score-universal-ir`（同构先例）；`product-forge ↔ ai-revit-refactored`（借鉴思路、独立实现）。

### 2.2 方向与成环规则

1. **流向图**：把 `depends_on / consumes / produces / publishes / supersedes / archived_into / fork_of` 按「供给方 → 消费方」展开（`supersedes`、`archived_into` 为 `subject → object`；`fork_of` 由源仓流向分叉仓），得到有向图。该图**必须无环**（R004）。
2. `mirror` 与 `crosswalk` **不进入流向图**，允许双向；`mirror` 与反向 `depends_on/consumes` 共存时给 `W001` 提醒（数据与引擎方向相反，属已知双向关系，如 `materials-ria-audit ↔ ria-lint`）。
3. 同一对仓**不得**登记两条方向相反的流向边（构成二元环，R003）；同一 `(subject, type, object)` 不得重复登记。
4. `archived_into`：主体必须是归档仓、承接方不得归档、**每个归档仓恰好一条**（R006）。
5. 每条边必须登记在类型规定的列表里（`stored_in`），工具校验（R001）。

### 2.3 verified / unverified 判定

| 状态 | 判定 |
|---|---|
| `verified` | 有**文字或代码证据**：README 句子、`docs/复用矩阵.md` 条目、契约文档条款、脚本路径与关键行、钉版依赖清单、内容哈希一致 |
| `unverified` | 只来自**图示**（`dependency-graph.md`、`data/graph.json`）、**模板统一链接**（各仓页首/页尾导航）、**方向待定**（「待定（直接依赖/fork模板/只读参考）」）、**路径未核验**（README 声称的目录在仓库树里不存在） |

- 仓级 `status` 是**保守口径**：只要该仓登记的边里有任意一条 `unverified`，整仓记 `unverified`（默认 Suspended，不自动升级）。因此 `evidence-schema` 这类证据最全的仓，也会因为个别方向待定的边而记 `unverified`——这是刻意的，不做「多数表决」。
- 证据写法：`<仓>/<文件> L<行号>：<原文要点>`；跨仓证据写清双方文件；代码证据写文件路径与关键行；哈希证据写 sha256 与取值日期。**不写「整个仓库」**。
- 典型 `unverified` 来源（当前 52 条边）：README 指针式归档 8 条、拆分承接未核验 2 条、双向/冲突声明 9 条、方向未核验或「同风格/能力声明」8 条、「证据记录格式见 evidence-schema」口径指向 7 条、案例/条目同源未逐条核验 4 条、采纳方式「待定」4 条、路径未核验 5 条、谱系声明（`母工程`）4 条、药品线口径对齐意向 1 条。

### 2.4 归档仓被当上游（R005）

- 供给方（`depends_on/consumes/mirror` 的 object、`produces/publishes` 的 subject）**不得是归档仓**。
- 确属**谱系引用**（格式、方法、先例、判据出处）时，在该边登记 `archived_upstream: true` + `reason`（说明为什么不是运行期依赖）。豁免只允许 `depends_on / consumes / mirror`，且 `reason` 必填。
- 当前 18 条豁免：格式谱系 5（`evidence-schema` 的 5 个归档上游）、`FLORA`/`PFE` 模式与方法谱系 8、先例引用 3（`garden-widgets` × 3）、运行期例外 1（`bloombloomgarden` 部署需挂载 `FLORA engine/`）、谱系声明 1（`flora-vcell-audit` 自称 FLORA 升级臂）。
- `archived_into` / `supersedes` / `crosswalk` 没有供给语义，不受此规则约束。

### 2.5 双向或冲突声明的处理

当两端（或同一仓内）对同一对仓声明**相反方向**时，**登记为 `crosswalk` + `unverified`**，并把两条原文都写进 `evidence`。当前 9 处：

| 仓对 | 冲突声明 |
|---|---|
| `garden-vo2` ↔ `garden-nv-char` | 「表征服务」vs「表征对象」 |
| `garden-memristor` ↔ `garden-nv-char` | 同上 |
| `garden-memristor` ↔ `garden-benchmark` | 「仿真参数注入」vs「实测分布来源」 |
| `garden-enclosure` ↔ `garden-archive-decision` | 「选型上游」vs「HAMR 采购验证工作包」 |
| `garden-leakcheck` ↔ `garden-gatekeeper` | 「五维验收前置门」vs 复用「对抗自测模式」 |
| `garden-opt-baseline` / `garden-sim2real` ↔ `garden-gatekeeper` | 复用矩阵「H10 五维表」vs C3 契约「H2/K3 → H10」 |
| `garden-claimcheck` ↔ `garden-fcf` | 「claimcheck 字段内嵌」vs 复用「I2 claimcheck 字段」 |
| `evidence-schema` ↔ 7 个格式来源仓 | 「证据记录格式见 evidence-schema」vs `UPSTREAM.md` 的固定提交格式谱系 |
| `bloombloomgarden` ↔ `TOE-SYLVA` | bloom 运行时读 TOE 源树（`depends_on`，已核验）vs bloom→TOE 的 Lean 补丁回写链（源提交 `06cb70e…` 在公开 TOE 不存在、三处 sha256 不符）与 TOE 侧按 Zhipu key 调用 bloom |

> 最后一处同时存在**已核验**的单向流向边：反向声明要么证据不足、要么链路已断，只登记 `crosswalk` + `unverified`，**不另立反向流向边**——同一对仓登记两条方向相反的流向边会构成二元环（R003/R004）。取舍与证据见 `docs/DECISION-2026-12-16-toe-pfe-bloom.md`。

---

## 3. 命名规范

### 3.1 字符集与长度

- 仓名必须匹配 `^[a-z0-9]+(-[a-z0-9]+)*$`（小写 kebab-case），长度 ≤ 40。
- 禁止大写、下划线、空格、点号、中文；禁止以连字符开头/结尾或连续连字符。
- 禁止复用**已归档仓名**（归档仓名永久保留）；禁止复活归档仓后改名顶替。

### 3.2 前缀注册表（产线前缀）

新仓名必须以注册前缀开头；前缀对应 `relations.yaml` 的 `line`。

| 前缀 | 产线 | 说明 |
|---|---|---|
| `garden-` | 千界花园 | 研究线与公共底座（G/H/I/J/K/M/N/P 系） |
| `petro-` | P 系能源化工 | 石油替代 / Power-to-X |
| `sylva-` | 形式化地基线 | TOE-SYLVA 体系（含拆分与审计工具） |
| `bloom-` | 音乐线 | 乐谱工程源 |
| `ria-` | 审计工具族 | RIA 研究完整性 |
| `drug-` | 药品线 | 可复算基线与多药证据层 |
| `fyp<编号>-` | 五年规划专题 | 如 `fyp109-map` |
| `ai-` | AI 产物工具 | 复现胶囊、工程适配 |
| `node-` | SID 金标准节点 | 真数据 / 工程域节点 |

**冻结前缀**：`toe-`、`flora-` 因品牌仓 `TOE-SYLVA`、`FLORA` 已归档而冻结，新仓不得复用；`materials-`、`urban-`、`score-`、`seam-` 未注册，若对应产线扩张须先注册前缀再开仓。

**跨产线仓**：不得拼接两个产线前缀（如 `garden-petro-x`）；跨线关系用 `crosswalk` 表达，跨线公共品用独立名并在 `exceptions` 登记。

### 3.3 后缀语义（保留后缀 → 允许的层）

保留后缀只约束**名称结尾**（按连字符分段匹配）；名称中间出现保留词不触发规则，但应避免混淆（如 `garden-audit-live` 不受 `-audit` 约束）。

| 后缀 | 允许的层 | 语义与硬约束 |
|---|---|---|
| `-index` | `template` | 自动生成目录；表体必须由脚本生成，禁止手改 `INDEX.md` |
| `-registry` | `portal` | 注册表/状态机；只放目录、状态与锚点 |
| `-templates` | `template` | 可 fork 模板包；不得放实验结果 |
| `-pipeline` | `template` | 流水线底座；不得放实验结果 |
| `-crosswalk` | `portal` | 跨线映射表 |
| `-audit` | `tooling` | 可证伪审计器 |
| `-check` | `tooling` | 检查器 |
| `-lint` | `tooling` | 只读判据 lint 工具 |
| `-sim` | `vertical` / `tooling` | 仿真器或仿真研究 |
| `-benchmark` | `vertical` / `tooling` | 基准集 |
| `-kit` | `tooling` | 工具包 |
| `-os` | `template` / `tooling` | 交付流程与回执骨架 |
| `-line` | `vertical` | 产线主干仓 |

> 本版新增 `-lint`、`-line`、`-crosswalk` 三个保留后缀（对应 `ria-lint`、`drug-line`、`garden-crosswalk`/`petro-crosswalk`）。

### 3.4 禁止模式

| 模式（按连字符分段匹配） | 原因 |
|---|---|
| `final`、`v<数字>`、`new`、`old`、`tmp`、`temp`、`test`、`copy`、`bak`、`backup`、`wip`、`draft` | 版本与临时状态不得进仓名：用 tag、branch 或归档表达 |
| `master`、`unified`、`everything`、`ultimate`、`omni` | SID 命题二：自称统一/终极的命名默认 Suspended |

### 3.5 存量例外（grandfathering）

- **不要求批量改名**；现有不合规命名只登记例外与迁移建议（`relations.yaml` 的 `exceptions`：`repo / rule / reason / migration`）。
- 工具**双向校验**（R007）：有违规必须有例外；例外必须仍对应真实违规，失效例外必须删除——避免例外表腐化。
- 当前 **25 条例外 / 21 个仓**：

| 类别 | 仓 | 规则 | 迁移建议 |
|---|---|---|---|
| 品牌仓 | `TOE-SYLVA`、`PFE`、`FLORA` | `charset` + `prefix` | 保持不变；新仓不得再用全大写品牌名，`flora-`/`toe-` 前缀冻结 |
| 门户与 Pages | `yimeng2026`、`yimeng2026.github.io` | `prefix`（后者另含 `charset`） | 保持不变（账户名 / Pages 保留名） |
| 枢纽品牌 | `bloombloomgarden` | `prefix` | 保持不变；卫星仓一律 `garden-` |
| 跨线公共品 | `evidence-schema`、`onefact`、`product-forge`、`seam-audit`、`score-universal-ir` | `prefix` | 保持不变；同族新仓用已注册前缀（`ai-`、`bloom-`） |
| 单仓产线 | `urban-rural-cluster-sim` | `prefix` | 保持不变；该线扩张前先注册 `urban-` |
| 冻结前缀继承 | `materials-ria-audit`、`flora-vcell-audit`、`toe-verification` | `prefix` | 保持不变；后续同类仓改用 `ria-`/`sylva-` |
| 已归档仓 | `observer-method-gardener`、`frontier-breakthrough` | `prefix` | 保持不变（只读），不作为新仓命名参考 |
| 地基 pilot | `scale-origination-killtest` | `prefix` | 保持不变；后续 pilot 用 `sylva-` |
| 新建未合规 | `conformance-kit`、`delivery-os` | `prefix` | **建议补产线前缀或登记为跨线公共品**；改名需另立任务，本次不改 |
| 语义歧义 | `garden-opendata-test` | `forbidden`（`-test`） | 保持不变；新仓表达「实测」用 `-measured`/`-holdout` 等词 |

---

## 4. 产业链引用规则

### 4.1 上游/下游怎么写

1. **登记位置**：在主体仓登记。`depends_on / consumes / mirror / supersedes / crosswalk` 写进主体仓的 `upstream`；`produces / publishes / archived_into` 写进主体仓的 `downstream`。对侧视图由工具派生，**不要两端各写一遍**。
2. **上游/下游的定义**：上游 = 谁向本仓供给产物/数据/模板/口径/引擎；下游 = 本仓向谁供给。`RELATIONS.md` 的逐仓表是派生视图（每条边在两端各出现一次；`crosswalk` 为对称关系，两端的上游与下游表都会出现）。
3. **证据必填**：写清文件、节/行号与原文要点；代码证据写路径与关键行；哈希证据写 sha256 与取值日期。
4. **产业链主干**：`relations.yaml` 的 `chains[].trunk` 是有序仓列表，工具校验相邻两仓之间**必须存在流向边**（R009）。主干只写**已核验**的流向；并行支线写在 `note` 里，不硬塞进主干。
5. **跨仓路径**：按同级目录解析（如 `petro-index` 读 `../petro-registry/data/repos.csv`），需并排 checkout；单独 clone 会断链，这类边必须在证据里写明脚本路径。

### 4.2 跨链共享基础设施如何被引用

| 公共品 | 引用方式 | 硬约束 |
|---|---|---|
| `evidence-schema` | 任何产线可 `consumes`（口径、判据、预注册模式）；被引用的格式谱系由它自己 `consumes` 上游 | 只放规范与校验器；不复制上游数据；不把 `verified` 自动升级为 `externally_validated` |
| `ria-lint` | 需要判据的仓 `depends_on` 并**钉版**（`ria-lint==0.5.0` / `0.6.0`） | 判据引擎单一事实源；不得各自复制判据实现 |
| `materials-ria-audit` | 作为 L0 锚点图谱**权威源**被 `mirror` | 镜像方必须 generate-don't-author（只复制 + 记录 `source`/`sha256`/`mirrored_at`，绝不手改 `verified`） |
| `ria-instruments` | `produces` 已发布数字的生成器；被复算方引用 | 脚本即证据；数字由脚本生成，不手写 |
| 索引/注册表生成器 | `garden-index` / `petro-index` 的表体由脚本生成；消费方只读 `consumes` | 禁止手改 `INDEX.md`、`data/repos.csv` |
| `garden-stage-gate` / `garden-fcf` | 研究线 `consumes` 其契约与 schema（C1–C5、FCF） | 契约变更先改公共品，再改消费仓 |

**不允许反向**：产线仓不得要求公共品为其定制口径；公共品的变更顺序永远是「先规范 → 再消费仓 → 最后重跑生成器回填 registry/index」。

### 4.3 归档仓如何标注

1. **必须恰好一条 `archived_into`**，承接方必须活跃（R006）。承接方按证据强度选：
   - 内容仍在某活跃仓 → 指向该仓（如四个 TOE-SYLVA 拆分仓指向 `TOE-SYLVA`，以仓库树核验）。
   - 已合并 → 指向合并方（`garden-evidence-chain`、`garden-self-audit` → `garden-registry`，`verified`）。
   - 只有 README 的「最新有效版本见 X」指针 → 指向 X 但记 `unverified`（当前 8 条）。
2. **不得作为供给方**（R005）；被引用时只能出现在 `crosswalk` / `archived_into` / `supersedes` 的对象侧，或带 `archived_upstream` + `reason` 豁免的 `consumes/depends_on/mirror`。
3. **只读**：不改内容、不复活、不复用仓名；其结论以活跃承接方或 `garden-registry` 为准。
4. 归档仓的 README 指针（`最新有效版本见 garden-registry`）是**指针声明**，不等于内容承接——登记时必须区分（`verified` 仅用于已核验内容承接）。

---

## 5. 新增仓库检查清单与评审规则

### 5.1 开仓前（命名）

- [ ] 仓名符合字符集与长度；不以禁止词结尾/中缀。
- [ ] 前缀来自 §3.2 注册表；若是新产线，先在 `relations.yaml` 的 `lines` + `naming.prefixes` 注册前缀（同一 PR）。
- [ ] 若使用保留后缀，仓的层与 §3.3 允许的层一致。
- [ ] 不复用已归档仓名；不使用冻结前缀（`toe-`、`flora-`）。
- [ ] 不跨产线拼前缀；跨线关系留给 `crosswalk`。

### 5.2 开仓后 24 小时内（登记）

- [ ] 在 `relations.yaml` 新增 `repos` 条目：`id / line / layer / role / status / archived / relation_type / evidence / upstream / downstream`。
- [ ] 至少登记与公共品的关系（`evidence-schema`、`ria-lint`、`garden-stage-gate` 等），并写清证据；拿不准标 `unverified`。
- [ ] 跑 `python3 tools/repo_graph.py`（重新生成三份产物）并提交；CI 会跑 `--check`。
- [ ] 若该仓属于门户索引范围，同步更新 `tools/build_index.py` 的 `GROUPS` 并重跑 `python3 tools/build_index.py`（否则 R010 告警、`build_index.py` 拒绝运行）。
- [ ] 空仓（无提交）在补上 README/代码前，`status` 必须为 `unverified`，且不得登记任何关系边。

### 5.3 PR 评审规则（必过）

| 规则 | 内容 |
|---|---|
| R001 | 结构与字段完整；层/产线/关系类型已注册 |
| R002 | 无悬空引用（边、例外、产业链主干引用的仓必须已登记） |
| R003 | 无重复边；无方向相反的流向边（二元环） |
| R004 | 流向图无环 |
| R005 | 归档仓未被当作供给方（豁免须 `archived_upstream` + `reason`） |
| R006 | 归档仓恰好一条 `archived_into`，主体归档、承接方活跃 |
| R007 | 命名违规均有例外；无失效例外 |
| R008 | `relation_type` 与登记的边一致；`verified` 仓/边必须有证据 |
| R009 | 产业链主干是流向图上的真实路径 |
| R010 | 与门户索引 `GROUPS` 的覆盖差异（**警告**，需在 PR 描述里说明） |
| W001 | 镜像对与反向引擎依赖共存（**警告**，需说明数据/引擎方向） |

- 评审人不得接受「先合后补」：证据缺失就标 `unverified`，不要编关系，也不要把图示当证据。
- 归档仓只读；不改仓库名；不手改 `RELATIONS.md` / `relations.json` / `relations.mmd` / `INDEX.md`。
- 涉及 `ai-revit-refactored` 的验证结论，缺 Windows + Revit 实机时一律记 `NOT_VERIFIED`。

### 5.4 归档 / 合并 / 替代时

- [ ] 归档前补 `archived_into`（承接方唯一）与 `archived: true`；指针式承接记 `unverified`。
- [ ] 检查所有以该仓为供给方的边：能改 `crosswalk` 的改 `crosswalk`，确属谱系的加 `archived_upstream` + `reason`，运行期依赖的必须显式登记并安排迁移。
- [ ] 合并/替代时用 `supersedes`（新仓 → 旧仓）并在证据里写明取代范围。
- [ ] 重跑生成器与门户索引（若在 `GROUPS` 内）。

---

## 6. 机器可校验口径

### 6.1 `relations/relations.yaml` 结构

| 顶层键 | 内容 |
|---|---|
| `version` / `owner` | 数据版本与账户 |
| `layers` | 层注册表：`name` + `rule`（判定标准） |
| `lines` | 产线注册表：`name` + `note` |
| `relation_types` | 关系类型注册表：`stored_in / subject / object / provider / acyclic / description` |
| `naming` | `charset / max_length / prefixes / suffixes / forbidden` |
| `exceptions` | 命名例外：`repo / rule / reason / migration` |
| `chains` | 产业链：`id / name / kind(industry\|foundation) / trunk / note` |
| `repos` | 逐仓条目（见下） |

逐仓字段：`id`、`line`、`layer`、`role`、`status`（`verified`/`unverified`）、`archived`（布尔）、`relation_type`（该仓主体边的类型集合，工具校验其与实际边一致）、`evidence`（仓级证据，非空列表）、`upstream` / `downstream`（以本仓为主体的边）。

边字段：`repo`（对侧仓）、`type`、`status`、`evidence`、可选 `archived_upstream: true` + `reason`。

> 文件只使用 YAML 块式子集（缩进映射/序列、双引号标量、`[]` 空列表），由 `tools/repo_graph.py` 的零依赖解析器读取；不引入 PyYAML 依赖。

### 6.2 工具与命令

```bash
python3 tools/repo_graph.py                 # 校验并重新生成 RELATIONS.md / relations.json / relations/relations.mmd
python3 tools/repo_graph.py --check         # 校验 + 核对已提交生成物与生成结果一致（CI 用）
python3 tools/repo_graph.py --validate-only # 只校验，不写文件
python3 -m unittest discover -s tests -v    # 关系校验 / 生成一致性 / 命名规则测试
```

退出码：`0` 通过；`1` 校验失败；`2` `--check` 发现生成物漂移（重跑生成器后提交）。

### 6.3 与现有工具的边界

- `tools/build_index.py`（首页「全仓索引」）**不改**；本规范不触碰 `README.md` 的索引区块与计数锚点。
- `tools/repo_graph.py` 只读 `build_index.py` 的 `GROUPS` 做覆盖比对（R010 警告），不调用其网络逻辑。
- 三份生成物与 `README.md` 相互独立：门户索引是「有哪些仓」，关系图是「仓之间是什么关系」。
- 生成物一致性由两条门禁各管一段：`ci.yml` 跑 `python tools/repo_graph.py --check`（关系三件套，push/PR 必过）；上游的 `verify-generated.yml` 在定时/手动触发时重跑 `build_index.py` 并要求 `git diff` 为空（首页索引取自 GitHub 实时状态）。

---

## 7. 已知问题与未核验项（诚实清单）

1. **门户索引漂移（已由上游修复，保留为回归提醒）**：本规范起草时 GitHub 有 97 个公开仓，而 `tools/build_index.py` 的 `GROUPS` 与 `README.md` 索引只有 93 个（缺 `conformance-kit`、`delivery-os`、`drug-line`、`fyp109-map`），`build_index.py` 会因「未分组」直接 `SystemExit`。上游提交 `cd4df79`（2026-12-15）已重建索引并把 4 个新仓补进 `GROUPS`，R010 现无警告。**回归风险**：新增仓若未同步 `GROUPS`，R010 会再次告警，`build_index.py` 也会拒绝运行。**2026-12-16 复核**：`GROUPS` 已含 `scholar-ip-kit` 但 `relations.yaml` 未登记该仓，R010 再次告警 1 条；本次不扩范围补登记，另立任务处理。
2. **门户分组与产线是两个维度**：`drug-line` 在门户索引里被归入「千界花园 · 研究线」分组，本规范按产线把它的 `line` 记为 `drug`、`layer` 记为 `vertical`；两者不冲突，但评审时不要把分组当产线。
3. **三个空仓**：`conformance-kit`、`delivery-os`、`fyp109-map` 无提交、无 README、无代码（`git/trees` 返回 HTTP 409）。仅凭仓库描述登记，`status: unverified`，**零关系边**——不编关系。
4. **README 声称但仓库树没有的路径**：`garden-templates` 的 `templates/<领域>/` 与 `patents/`、`petro-ptx-modeling` 的 `templates/`。依赖它们的边（`garden-device-briefs → garden-templates`、`petro-ptx-modeling → petro-templates` 等）记 `unverified`。
5. **索引生成口径**：`garden-index` 并不读 `garden-registry`（其 `tools/build_index.py` 直接收割 GitHub API，按 `garden` 前缀 + `qianjie-garden` 主题收编）；只有 `petro-index` 读 `../petro-registry/data/repos.csv`。此前「两个索引都从 registry 派生」的说法不成立，已按代码证据登记。
6. **双向/冲突声明 9 处**按 §2.5 处理为 `crosswalk` + `unverified`；其中 `bloombloomgarden ↔ TOE-SYLVA` 一处同时保留已核验的单向流向边（见 §2.5 注与决策记录）。
7. **归档谱系豁免 18 条**（§2.4），其中 `bloombloomgarden → FLORA` 是**运行期依赖已归档仓**的已知例外，迁移到活跃仓前必须保持登记。
8. **未核验的仓级 status 37 个**：按保守口径，只要含一条 `unverified` 边即整仓 `unverified`；其中 3 个是空仓。
9. **`ai-revit-refactored`** 缺 Windows + Revit 实机：相关验证一律 `NOT_VERIFIED`，本规范不声称其通过。
10. **关系图不是依赖清单**：`consumes` 表示产物/口径复用，不等于运行期 import；`evidence-schema/UPSTREAM.md` 亦自述「不是依赖清单，也不表示认可上游的科学主张」。
11. **PFE 是 TOE-SYLVA 的历史复制分叉，不是桥**：`PFE → TOE-SYLVA` 由 `consumes` 改登记为 `fork_of`（187 个共享提交恰为 PFE 最旧的 187 条历史，另加 65 个自有提交；`PFE∩bloombloomgarden=0`）。原 `consumes` 证据引用的门户 README 行号已漂移（L237 → L252），且 `sylva-release/` 实为历史副本，故不再按运行期消费登记。概念迁移方向为 bloom→PFE（`PFE → bloombloomgarden` `consumes`，已核验）。
12. **TOE→bloom 的运行期依赖契约已漂移**：bloom 在 TOE 检出目录内执行 `git pull` / `rev-parse` / `lake`（`depends_on`，已核验）；但 bloom 现为 Kimi-only，TOE 侧仍按 `provider=zhipu` + `ZHIPU_API_KEY` 调用。两端均为只读对象，本次只登记不改代码。
13. **bloom 回写 TOE 的 Lean 补丁链已断**：`research/formalization/` 下 13 份 JSON 与 `REACTION_NETWORK_LEAN_AUDIT_2026-11-08.md` 登记的 `source.commit=06cb70e503f60bd0c4a5bcadd4e9a0e837fcd01b` 在公开 TOE-SYLVA / PFE / bloom 的全 ref 均不存在；三处 `originalSha256` 与公开 TOE-SYLVA main 不符（其中两处在 CRLF 口径下与更早的公开修订一致，第三处在公开历史中无法复现）。bloom 侧 6 个 patch/proof 文件的登记哈希等于仓库内 LF 文件的 CRLF 口径哈希（Windows 生成 + `.gitattributes` 的 `* text=auto` 归一），**不计入断链**。
