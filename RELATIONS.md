# 仓库关系登记（自动生成）

> 由 `python3 tools/repo_graph.py` 生成；事实源 `relations/relations.yaml`，规范 `docs/REPO-RELATIONS-SPEC.md`。
> 本文件与 `relations.json`、`relations/relations.mmd` 均为生成物，禁止手改；改动请改 `relations/relations.yaml` 后重跑生成器。

## 汇总

| 项 | 数值 |
|---|---|
| 登记仓库 | 131（117 活跃 / 14 归档） |
| 关系（边） | 319（verified 285 / unverified 34） |
| unverified 仓库 | 48 |
| 归档谱系豁免（archived_upstream） | 18 |
| 命名例外 | 56 条（涉及 51 个仓） |
| 产业链 | 5 条产业链 + 1 条地基线 |

## 分层分布

| 层 | 仓数 | 判定 |
|---|---|---|
| `foundation` 地基/基础设施 | 14 | 被多条产线共同依赖、自身不产出业务结论：形式化地基、跨仓证据规范、公共契约层、运行时枢纽 |
| `vertical` 垂直产线 | 49 | 产出具体领域的研究/工程结论或交付物（材料、能源、建筑、音乐、药品等） |
| `tooling` 工具与审计 | 49 | 可复用工具、审计器、检查器、模拟器；判定与生成分离，结论可被独立重算 |
| `portal` 门户与治理 | 11 | 目录、注册表、映射表、状态机、评分与案例等治理件；只放目录/状态/锚点 |
| `template` 模板与索引 | 8 | 可 fork 的模板包、流水线底座与自动生成目录；表体由脚本生成，不放实验结果 |

## 产线分布

| 产线 | 仓数 | 说明 |
|---|---|---|
| `ai` | 3 | AI 产物工具 |
| `audit` | 10 | 审计工具族 |
| `building` | 3 | 建筑/BIM 线 |
| `commons` | 1 | 跨线公共品 |
| `drug` | 5 | 药品线 |
| `forge` | 1 | 产品交付平台 |
| `frontier` | 1 | 前沿共生计划 |
| `fyp` | 1 | 五年规划专题 |
| `garden` | 46 | 千界花园 |
| `music` | 2 | 音乐线 |
| `node` | 2 | SID 金标准节点 |
| `ops` | 27 | 交付与标准 |
| `petro` | 16 | P 系能源化工 |
| `portal` | 2 | 组织门户 |
| `sylva` | 10 | 形式化地基线 |
| `urban` | 1 | 城乡仿真 |

## 产业链主干路径

### 材料/器件线（产业链，`materials`）

`garden-memristor` → `garden-benchmark` → `garden-gatekeeper` → `garden-meta-audit`

- 器件研究（忆阻器）→ 仿真-实测基准集 → 五维验收 → 元审计；同线另有 VO₂/封装/NV 表征/材料证伪等分支

### 能源化工线（P 系）（产业链，`energy`）

`petro-templates` → `petro-co2-utilization` → `petro-saf`

- 模板骨架 → CO₂ 利用平台 → 可持续航空燃料；petro-ptx-modeling 为并行的系统级核算汇点

### 建筑/BIM 线（产业链，`building`）

`ai-revit-refactored` → `garden-openbim-adapter`

- Revit 语义层 → BIM-IR 一核多后端（T1 后端消费前者 IR）；判定五态口径来自跨线公共品 evidence-schema

### 音乐线（产业链，`music`）

`score-universal-ir` → `bloom-scores`

- 乐谱 IR 引擎 → 十四套件乐谱工程源；seam-audit / ai-capsule 为同源泛化分支

### 药品线（产业链，`drug`）

`drug-line`

- 药品线目前仅 drug-line 一仓；跨线供给：ria-lint（判据引擎，已核验）、evidence-schema（口径待对齐）

### 形式化地基线（非产业链）（地基线，`foundation`）

`TOE-SYLVA` → `ria-instruments` → `evidence-schema`

- 形式化地基 → 审计复算脚本 → 跨仓证据规范；PFE/FLORA 与四个拆分仓已归档

## 关系类型统计

| 类型 | 条数 | 登记位置 | 供给方 | 允许成环 | 定义 |
|---|---|---|---|---|---|
| `archived_into` | 14 | downstream | none | 否 | A 已归档，其内容并入或冷存进 B；承接方必须活跃且唯一 |
| `consumes` | 206 | upstream | object | 否 | A 读取或复用 B 的产物、数据、模板、口径（不含运行期 import） |
| `crosswalk` | 73 | upstream | none | 是 | A 与 B 之间存在跨线映射或同构/姊妹关系（对称，不进入成环判定） |
| `depends_on` | 7 | upstream | object | 否 | A 的运行/复算/构建需要 B（代码、引擎、运行环境） |
| `fork_of` | 1 | upstream | object | 否 | A 是 B 的历史复制分叉：共享提交历史并叠加自有提交，内容自 B 复制而来；不表示运行期桥接 |
| `mirror` | 2 | upstream | object | 是 | A 是 B 的派生镜像/只读快照（generate-don't-author） |
| `produces` | 15 | downstream | subject | 否 | A 的脚本/流程产出 B 的表体、条目或上游原料口径 |
| `publishes` | 1 | downstream | subject | 否 | A 把 B 的内容对外发布/暴露（站点、跳转、在线入口） |
| `supersedes` | 0 | upstream | none | 否 | A 取代 B（B 为被替代的旧版本） |

## 命名例外（grandfathering，不要求批量改名）

| 仓 | 规则 | 原因 | 迁移建议 |
|---|---|---|---|
| `research-os` | `prefix` | 跨线方法层底座仓，非单一产线；使用 research- 作为方法层前缀 | 保持不变；后续方法层仓沿用 research- 前缀 |
| `flow-topological-storage` | `prefix` | research-os 第一个项目仓，描述性全名，无产线前缀 | 保持不变；后续项目仓优先使用产线前缀 |
| `axiom-debt-dashboard` | `prefix` | research-os S9 涌现的方法层审计仓，描述性全名 | 保持不变；后续 S9 涌现仓沿用描述性全名 + exceptions 登记 |
| `claim-proof-graph` | `prefix` | research-os S9 涌现的方法层工具仓，描述性全名 | 保持不变 |
| `degeneracy-phase-study` | `prefix` | research-os S9 涌现的研究仓，描述性全名 | 保持不变 |
| `eda-coverage-audit` | `prefix` | garden-feasibility scouting 执行仓，领域描述性全名（-audit/-bench/-sim 后缀族） | 保持不变；执行仓统一走 exceptions 登记 |
| `evtol-cost-audit` | `prefix` | garden-feasibility scouting 执行仓，领域描述性全名（-audit/-bench/-sim 后缀族） | 保持不变；执行仓统一走 exceptions 登记 |
| `hop-damping-sweep` | `prefix` | garden-feasibility scouting 执行仓，领域描述性全名（-audit/-bench/-sim 后缀族） | 保持不变；执行仓统一走 exceptions 登记 |
| `hoptether` | `prefix` | garden-feasibility scouting 执行仓，领域描述性全名（-audit/-bench/-sim 后缀族） | 保持不变；执行仓统一走 exceptions 登记 |
| `hopto-audit` | `prefix` | garden-feasibility scouting 执行仓，领域描述性全名（-audit/-bench/-sim 后缀族） | 保持不变；执行仓统一走 exceptions 登记 |
| `humanoid-joint-bench` | `prefix` | garden-feasibility scouting 执行仓，领域描述性全名（-audit/-bench/-sim 后缀族） | 保持不变；执行仓统一走 exceptions 登记 |
| `hydrogen-lcoh` | `prefix` | garden-feasibility scouting 执行仓，领域描述性全名（-audit/-bench/-sim 后缀族） | 保持不变；执行仓统一走 exceptions 登记 |
| `leo-constellation-audit` | `prefix` | garden-feasibility scouting 执行仓，领域描述性全名（-audit/-bench/-sim 后缀族） | 保持不变；执行仓统一走 exceptions 登记 |
| `medimaging-audit` | `prefix` | garden-feasibility scouting 执行仓，领域描述性全名（-audit/-bench/-sim 后缀族） | 保持不变；执行仓统一走 exceptions 登记 |
| `CDSI` | `prefix` | 既存研究平台仓，缩写名（Constraint-Driven Self-Organizing Intelligence）；大写字符集例外 | 保持不变；统一走 exceptions 登记 |
| `CDSI` | `charset` | 既存研究平台仓，缩写名含大写（Constraint-Driven Self-Organizing Intelligence） | 保持不变；统一走 exceptions 登记 |
| `ctdna-modeling` | `prefix` | 医学研究仓，领域描述性全名（-modeling 后缀） | 保持不变；统一走 exceptions 登记 |
| `genome-evolution-platform` | `prefix` | 医学研究仓，领域描述性全名（-platform 后缀） | 保持不变；统一走 exceptions 登记 |
| `heng` | `prefix` | 既存研究编译器仓（Heng），单短词根名 | 保持不变；统一走 exceptions 登记 |
| `njmu-literature` | `prefix` | 文献研究仓，机构缩写 + 领域名 | 保持不变；统一走 exceptions 登记 |
| `other-med-literature` | `prefix` | 文献研究仓，领域描述性全名（-literature 后缀） | 保持不变；统一走 exceptions 登记 |
| `proof-kernel-m0` | `prefix` | M0 形式化内核仓，描述性全名（-m0 为里程碑后缀） | 保持不变；统一走 exceptions 登记 |
| `scholar-ip-kit` | `prefix` | 既存横向基础设施仓，描述性全名（-kit 后缀族） | 保持不变；统一走 exceptions 登记 |
| `minilidar-supply-audit` | `prefix` | garden-feasibility scouting 执行仓，领域描述性全名（-audit/-bench/-sim 后缀族） | 保持不变；执行仓统一走 exceptions 登记 |
| `semi-equip-audit` | `prefix` | garden-feasibility scouting 执行仓，领域描述性全名（-audit/-bench/-sim 后缀族） | 保持不变；执行仓统一走 exceptions 登记 |
| `solid-state-audit` | `prefix` | garden-feasibility scouting 执行仓，领域描述性全名（-audit/-bench/-sim 后缀族） | 保持不变；执行仓统一走 exceptions 登记 |
| `surgical-robot-audit` | `prefix` | garden-feasibility scouting 执行仓，领域描述性全名（-audit/-bench/-sim 后缀族） | 保持不变；执行仓统一走 exceptions 登记 |
| `cave-slam-bench` | `prefix` | garden-feasibility 地下簇执行仓，领域描述性全名 | 保持不变；执行仓统一走 exceptions 登记 |
| `cavegs-audit` | `prefix` | garden-feasibility 地下簇执行仓，领域描述性全名 | 保持不变；执行仓统一走 exceptions 登记 |
| `caveofdr-sim` | `prefix` | garden-feasibility 地下簇执行仓，领域描述性全名 | 保持不变；执行仓统一走 exceptions 登记 |
| `cavewire` | `prefix` | garden-feasibility 地下簇执行仓，领域描述性全名 | 保持不变；执行仓统一走 exceptions 登记 |
| `TOE-SYLVA` | `charset` | 地基线品牌仓，2026-11 前建立，全大写 + 无连字符前缀 | 保持不变；新仓一律小写 kebab-case，不得再用全大写品牌名 |
| `TOE-SYLVA` | `prefix` | 品牌名无产线前缀 | 保持不变；后续拆出的仓使用 sylva- 前缀 |
| `PFE` | `charset` | 地基线品牌仓，全大写 | 保持不变；不得在新仓复用 |
| `PFE` | `prefix` | 品牌名无产线前缀 | 保持不变；不得在新仓复用 |
| `FLORA` | `charset` | 地基线品牌仓，全大写 | 保持不变；不得在新仓复用（flora- 前缀亦视为冻结） |
| `FLORA` | `prefix` | 品牌名无产线前缀 | 保持不变；不得在新仓复用 |
| `yimeng2026` | `prefix` | 组织门户仓，名称即账户名 | 保持不变 |
| `yimeng2026.github.io` | `charset` | GitHub Pages 保留仓名（含点号） | 保持不变 |
| `yimeng2026.github.io` | `prefix` | Pages 保留仓名 | 保持不变 |
| `bloombloomgarden` | `prefix` | 工程枢纽品牌名（无连字符前缀） | 保持不变；枢纽的卫星仓一律用 garden- 前缀 |
| `evidence-schema` | `prefix` | 跨线公共品（证据格式单一事实源），无产线前缀 | 保持不变；若未来按域拆分，使用 <域>-evidence-schema 形式并登记前缀 |
| `onefact` | `prefix` | 跨线工具产品，无产线前缀 | 保持不变；同族新工具建议 ai- 前缀 |
| `product-forge` | `prefix` | 产品交付平台（monorepo），无产线前缀 | 保持不变；新增 vertical 走仓内目录，不新开仓 |
| `seam-audit` | `prefix` | 跨线工具产品，无产线前缀 | 保持不变；同族新工具建议 ai- 前缀 |
| `score-universal-ir` | `prefix` | 音乐线引擎，无产线前缀（bloom- 前缀已注册） | 保持不变；若拆分新仓，使用 bloom- 前缀 |
| `urban-rural-cluster-sim` | `prefix` | 城乡仿真单仓线，未注册前缀 | 保持不变；若该线扩张，注册 urban- 前缀后再开新仓 |
| `materials-ria-audit` | `prefix` | RIA 审计线，materials- 前缀未注册 | 保持不变；若材料审计扩张，注册 materials- 前缀 |
| `flora-vcell-audit` | `prefix` | FLORA 升级臂；flora- 前缀因 FLORA 归档而冻结 | 保持不变；后续虚拟细胞审计新仓改用 ria- 前缀 |
| `toe-verification` | `prefix` | TOE-SYLVA 拆分仓；toe- 前缀因品牌归档而冻结 | 保持不变；后续同类工具使用 sylva- 前缀 |
| `observer-method-gardener` | `prefix` | 已归档方法卡包，无产线前缀 | 保持不变（只读）；不作为新仓命名参考 |
| `frontier-breakthrough` | `prefix` | 已归档项目目录仓，无产线前缀 | 保持不变（只读）；不作为新仓命名参考 |
| `scale-origination-killtest` | `prefix` | 地基线 pilot，无产线前缀 | 保持不变；后续 pilot 使用 sylva- 前缀 |
| `conformance-kit` | `prefix` | 新建跨线标准仓，无产线前缀 | 建议迁移：若定位为跨线公共品可保留，否则补产线前缀（如 <域>-conformance-kit）；改名需另立任务 |
| `delivery-os` | `prefix` | 新建交付骨架仓，无产线前缀 | 建议迁移：补产线前缀或登记为跨线公共品；改名需另立任务 |
| `garden-opendata-test` | `forbidden` | N2 公开数据零模型实测：-test 在此表示「实测」而非临时测试仓 | 保持不变；后续新仓若表达「实测」请用 -measured/-holdout 等词，避免与禁止模式混淆 |

## 逐仓关系

> 「上游」= 谁向本仓供给产物/口径/依赖；「下游」= 本仓向谁供给。表中每条边在两端各出现一次。

### ai-capsule

- 产线 `ai` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：AI 产物复现胶囊：把生成配方、事实源、判据锚点与产物哈希封成可验证可重放交付件
- 登记的关系类型：`consumes`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `score-universal-ir` | `consumes` | verified | ai-capsule/README.md L129：从 score-universal-ir（55 声部交响乐自动生成与出版）里抽象出来 |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `onefact` | `depends_on` | verified | onefact/README.md L30、L198：snapshot 复用 ai-capsule 内核；L205：PYTHONPATH=/path/to/ai-capsule python -m capsule.cli replay；L228：胶囊功能需 ai-capsule 内核 |
| `seam-audit` | `depends_on` | verified | seam-audit/README.md L98：再把审计封进 ai-capsule（可选依赖）；seam-audit/requirements-dev.txt：capsule_bridge 对 ai-capsule 的依赖是惰性可选的 |

**仓级证据**

- ai-capsule/README.md L129：从 score-universal-ir 里抽象出来
- ai-capsule/README.md L21：零外部依赖，Python 3.10+

### ai-compute-audit

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：16 AI 算力：四项边界声明 + PUE 检查器（执行线，garden-feasibility 16）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | ai-compute-audit/README.md：来源 garden-feasibility scouting garden-feasibility 16 |
| `research-os` | `consumes` | verified | ai-compute-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- ai-compute-audit/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 16 execution 字段登记

### ai-lean-math

- 产线 `ai` ｜ 层 `tooling` ｜ 状态 `unverified`
- 定位：AI 数学与 Lean 4 生态盘点 + 接口缺口猜想
- 登记的关系类型：（无）

**上游**（0）

（无）

**下游**（0）

（无）

**仓级证据**

- GitHub 仓库描述（2026-12-23 索引快照）

### ai-revit-refactored

- 产线 `building` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：AI Revit：C# Revit Add-in + MCP bridge + Blender-free 语义层与 MEP 碰撞（net48 / net8.0-windows）
- 登记的关系类型：（无）

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `product-forge` | `crosswalk` | verified | product-forge/README.md L14：设计思路借鉴了 ai-revit-refactored 的「单一几何真相」和「证据门禁」，代码为独立实现 |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-openbim-adapter` | `consumes` | verified | ai-revit-refactored/README.md L145：关联项目「garden-openbim-adapter \| Revit 侧对接的 IR/IFC 多后端层（T1 后端消费本仓 IR）」；garden-openbim-adapter/README.md L28：ai-revit-refactored 为「Revit 侧既有实现（T1 后端对接对象）」 |
| `product-forge` | `crosswalk` | verified | product-forge/README.md L14：设计思路借鉴了 ai-revit-refactored 的「单一几何真相」和「证据门禁」，代码为独立实现 |

**仓级证据**

- ai-revit-refactored/README.md L145：关联项目「garden-openbim-adapter（T1 后端消费本仓 IR）」
- 团队约定：缺 Windows + Revit 实机时一律记 NOT_VERIFIED

### axiom-debt-dashboard

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：S9 涌现 #19：公理债务台账 + 仪表盘生成器，检验 C-002 占位公理可清偿
- 登记的关系类型：`consumes`

**上游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `research-os` | `consumes` | verified | axiom-debt-dashboard/README.md：来源猜想 C-002；S9 涌现项目 |
| `TOE-SYLVA` | `consumes` | verified | axiom-debt-dashboard/README.md：上游 DEVELOPMENT_DIRECTIONS.md §1.4/§2.1 分类学与 478/149 数字 |
| `claim-proof-graph` | `crosswalk` | verified | claim-proof-graph/docs/RESULTS.md：清偿动作可产生 PROOF 节点对接 |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `claim-proof-graph` | `crosswalk` | verified | claim-proof-graph/docs/RESULTS.md：清偿动作可产生 PROOF 节点对接 |

**仓级证据**

- axiom-debt-dashboard/README.md：C-002 样本级检验口径与一键复现
- axiom-debt-dashboard/docs/RESULTS.md：30 条样本 15 条可清偿 >=5，SUPPORTED（样本级）

### bloom-scores

- 产线 `music` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：十四套件乐谱工程源（MIDI + 总谱 PDF + 制作报告；母带另存 Zenodo）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-widgets` | `consumes` | verified | （归档谱系豁免：展示层先例引用，非运行期依赖）garden-crosswalk/docs/跨线映射表.md「新线条目」：bloom-scores…widgets 展示层 |
| `score-universal-ir` | `produces` | verified | score-universal-ir/README.md L35：bloom-scores（十四套件工程源，本仓 compositions/*.py 的产出仓）；bloom-scores/README.md L61：本库套件由 score-universal-ir 的 compositions/*.py 生成，report.json 即该 IR 校验器的构建报告 |

**下游**（0）

（无）

**仓级证据**

- bloom-scores/README.md L61：本库套件由 score-universal-ir 的 compositions/*.py 生成
- bloom-scores/README.md L55-L57：关联项目表

### bloombloomgarden

- 产线 `garden` ｜ 层 `foundation` ｜ 状态 `unverified`
- 定位：工程枢纽：Kimi 驱动的无界面研究工程控制系统（Next 16 + Express + Prisma）
- 登记的关系类型：`consumes`、`crosswalk`、`depends_on`

**上游**（4）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `FLORA` | `consumes` | verified | （归档谱系豁免：运行期依赖已归档仓：部署时需挂载 FLORA engine/，属已知例外，迁移到活跃仓前保持登记）bloombloomgarden/docs/FLORA-INTEGRATION.md「本 PR 已自动完成」「部署」：从 github.com/yimeng2026/FLORA 引入闭环；把 FLORA engine/ 挂到 BIO_SERVICE_URL |
| `evidence-schema` | `crosswalk` | verified | bloombloomgarden/README.md L21：「证据记录格式见 yimeng2026/evidence-schema」——口径指向，与 evidence-schema 登记的上游格式谱系方向相反；Agent 2026-12-16 实取：bloombloomgarden README 关联项目表含 evidence-schema，evidence-schema README L6/L14/L100 反向登记 bloom 为七业务仓之一；双向声明成立 |
| `TOE-SYLVA` | `crosswalk` | verified | bloombloomgarden/src/app/api/research/sync/route.ts L16-L31：对 TOE-SYLVA 检出执行 git pull 与 rev-parse（TOE_SYLVA_PATH）；scripts/lean-evidence.mjs L27-L38、lean-self-check.mjs L170-L172、L203-L207：在 TOE 树内跑 git rev-parse 与 lake --version；TOE-SYLVA README L92 反向登记证据记录格式见 evidence-schema（bloom 为其消费方之一）——两仓间存在运行期桥接与格式谱系对称声明，crosswalk 成立；原登记中 Lean 补丁回写链已断属历史分支，不影响 crosswalk 语义 |
| `TOE-SYLVA` | `depends_on` | verified | bloombloomgarden/src/app/api/research/sync/route.ts L16-L31：对 TOE-SYLVA 检出执行 git pull 与 rev-parse（TOE_SYLVA_PATH，缺省 ../TOE-SYLVA）；scripts/lean-evidence.mjs L27-L38：必须设 TOE_SYLVA_LEAN_PROJECT 与 TOE_SYLVA_PATH，运行时在 TOE 树内跑 git rev-parse 与 lake --version 并对选定 .lean 取 sha256；scripts/lean-self-check.mjs L170-L172、L203-L207：读 TOE_SYLVA_PATH 且要求该目录含 lakefile；src/app/api/research/sylva-sync/route.ts L19-L21：未配置 TOE_SYLVA_PATH 即抛错。契约已漂移：bloom 现为 Kimi-only（.env.example L1、L5；README.md L30；src/lib/research-llm.ts L1、L35-L38、L69），TOE 侧仍按 Zhipu key 调用（TOE-SYLVA/framework/paper_screen/run_pipeline.py L212、L258、L603） |

**下游**（4）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `consumes` | verified | evidence-schema/UPSTREAM.md L12：固定提交 49c1551fd758，实际读取范围与采用边界逐行登记；docs/06-format-mapping.md 对应格式行（law package + ProtocolEvidence，低保真映射） |
| `PFE` | `consumes` | verified | PFE/docs/qianjie-garden-pattern.md L1、L10：千界花园架构模式「已学习并固化」；PFE/PFE_ROADMAP.md L87-L93：qianjie_bridge.py 为千界花园 API 客户端；PFE/docs/TOE_REPOSITORY_GOVERNANCE.md L60：研究调度与多模型工作流由 bloombloomgarden 承载；PFE 自有提交 2026-07-02「v4.10: pfe-bridges 千界花园集成线完成」与 2026-07-03「v4.13: 千界花园架构整合」；与 bloom 共享提交 0 个，迁移发生在概念与模式层，方向 bloom→PFE |
| `evidence-schema` | `crosswalk` | verified | bloombloomgarden/README.md L21：「证据记录格式见 yimeng2026/evidence-schema」——口径指向，与 evidence-schema 登记的上游格式谱系方向相反；Agent 2026-12-16 实取：bloombloomgarden README 关联项目表含 evidence-schema，evidence-schema README L6/L14/L100 反向登记 bloom 为七业务仓之一；双向声明成立 |
| `TOE-SYLVA` | `crosswalk` | verified | bloombloomgarden/src/app/api/research/sync/route.ts L16-L31：对 TOE-SYLVA 检出执行 git pull 与 rev-parse（TOE_SYLVA_PATH）；scripts/lean-evidence.mjs L27-L38、lean-self-check.mjs L170-L172、L203-L207：在 TOE 树内跑 git rev-parse 与 lake --version；TOE-SYLVA README L92 反向登记证据记录格式见 evidence-schema（bloom 为其消费方之一）——两仓间存在运行期桥接与格式谱系对称声明，crosswalk 成立；原登记中 Lean 补丁回写链已断属历史分支，不影响 crosswalk 语义 |

**仓级证据**

- bloombloomgarden/README.md L21：证据记录格式见 evidence-schema
- yimeng2026/README.md L57：枢纽地位，卫星仓互不依赖、不反向控制枢纽
- bloombloomgarden/src/app/api/research/sync/route.ts L16-L31：sync 接口只接受 TOE-SYLVA/PFE 两个仓，并在其检出目录内执行 git pull 与 rev-parse

### cave-slam-bench

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：03 地下 SLAM 基准：断点分割 CSM，J1 否定（执行线，garden-feasibility 03）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | cave-slam-bench/README.md：来源 garden-feasibility scouting garden-feasibility 03 |
| `research-os` | `consumes` | verified | cave-slam-bench/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- cave-slam-bench/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 03 execution 字段登记

### cavegs-audit

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：04 3DGS 几何审计器：Chamfer/p95/内点率（执行线，garden-feasibility 04）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | cavegs-audit/README.md：来源 garden-feasibility scouting garden-feasibility 04 |
| `research-os` | `consumes` | verified | cavegs-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- cavegs-audit/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 04 execution 字段登记

### caveofdr-sim

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：02 OFDR 形状传感全链仿真（执行线，garden-feasibility 02）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | caveofdr-sim/README.md：来源 garden-feasibility scouting garden-feasibility 02 |
| `research-os` | `consumes` | verified | caveofdr-sim/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- caveofdr-sim/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 02 execution 字段登记

### cavewire

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：06 系留绳四约束：50m 可行 200m 全灭（执行线，garden-feasibility 06）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | cavewire/README.md：来源 garden-feasibility scouting garden-feasibility 06 |
| `research-os` | `consumes` | verified | cavewire/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- cavewire/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 06 execution 字段登记

### CDSI

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `unverified`
- 定位：柔性索网物理智能研究平台（Constraint-Driven Self-Organizing Intelligence）
- 登记的关系类型：（无）

**上游**（0）

（无）

**下游**（0）

（无）

**仓级证据**

- GitHub 仓库描述（2026-12-23 索引快照）

### claim-proof-graph

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：S9 涌现 #20：主张—证明双向可追图谱 schema + 覆盖率校验器，检验 C-003
- 登记的关系类型：`consumes`、`crosswalk`

**上游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `research-os` | `consumes` | verified | claim-proof-graph/README.md：来源猜想 C-003；S9 涌现项目 |
| `TOE-SYLVA` | `consumes` | verified | claim-proof-graph/README.md：上游 papers↔Lean 血缘图谱方向 |
| `axiom-debt-dashboard` | `crosswalk` | verified | claim-proof-graph/docs/RESULTS.md：清偿动作可产生 PROOF 节点对接 |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `axiom-debt-dashboard` | `crosswalk` | verified | claim-proof-graph/docs/RESULTS.md：清偿动作可产生 PROOF 节点对接 |

**仓级证据**

- claim-proof-graph/README.md：图模型 schema v0.1 与 C-003 预注册阈值
- claim-proof-graph/docs/RESULTS.md：15 主张覆盖率 0.8667 样本级 SUPPORTED

### conformance-kit

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `unverified`
- 定位：Standards as code：跨域 conformance kits 与 evidence receipts（空仓，仅仓库描述）
- 登记的关系类型：（无）

**上游**（0）

（无）

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `research-os` | `consumes` | verified | research-os/METHOD.md §0：标准即代码、NOT_VERIFIED 回执模式沿用 |

**仓级证据**

- GitHub 仓库描述（2026-12-15 实取）：Standards as code: cross-domain conformance kits and evidence receipts
- GitHub API：仓库为空（git/trees 返回 HTTP 409，无提交、无 README、无代码）

### ctdna-modeling

- 产线 `drug` ｜ 层 `vertical` ｜ 状态 `unverified`
- 定位：纵向 ctDNA 定量可解释性审计：可复现论文包、FIM/SBC 诊断与证据分级
- 登记的关系类型：（无）

**上游**（0）

（无）

**下游**（0）

（无）

**仓级证据**

- GitHub 仓库描述（2026-12-23 索引快照）

### degeneracy-phase-study

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：S9 涌现 #21：容量-丢失率相图普适性交叉扫参，C-010 加固与 C-011 涌现
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `flow-topological-storage` | `consumes` | verified | degeneracy-phase-study/README.md：复用 C-9 atlas 方法与 C-009 健康度门禁 |
| `research-os` | `consumes` | verified | degeneracy-phase-study/README.md：来源 C-1b 相变与 C-010；S9 涌现项目 |

**下游**（0）

（无）

**仓级证据**

- degeneracy-phase-study/README.md：H-U1/U2/U3 预注册与 networkx atlas 方法
- degeneracy-phase-study/docs/RESULTS.md：H-U1/U3 SUPPORTED、H-U2 REFUTED（码本边界差 0.164）

### delivery-os

- 产线 `ops` ｜ 层 `template` ｜ 状态 `unverified`
- 定位：Delivery OS：pilot charters、acceptance receipts 与 handover templates（空仓，仅仓库描述）
- 登记的关系类型：（无）

**上游**（0）

（无）

**下游**（0）

（无）

**仓级证据**

- GitHub 仓库描述（2026-12-15 实取）：Delivery OS: pilot charters, acceptance receipts and handover templates
- GitHub API：仓库为空（git/trees 返回 HTTP 409，无提交、无 README、无代码）

### drug-line

- 产线 `drug` ｜ 层 `vertical` ｜ 状态 `unverified`
- 定位：药品线第一块可执行骨架：预注册→数据快照→零模型/朴素基线→证据分级 + RIA 主张审计层
- 登记的关系类型：`crosswalk`、`depends_on`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `crosswalk` | unverified | drug-line/README.md「方法论」第 4 条：本仓暂用下表（后续与 evidence-schema 对齐）——对齐意向，尚未核验字段对应 |
| `ria-lint` | `depends_on` | verified | drug-line/README.md「目录」：env/requirements-dev.txt 测试与审计依赖（含 ria-lint==0.6.0）；「RIA 主张审计层」：用 ria-lint==0.6.0 对结构化主张记录跑 11 条确定性判据；tools/ria_check.py 断言 ria-lint 版本与 anchors_sha256/criteria_sha256 |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `crosswalk` | unverified | drug-line/README.md「方法论」第 4 条：本仓暂用下表（后续与 evidence-schema 对齐）——对齐意向，尚未核验字段对应 |

**仓级证据**

- drug-line/README.md「方法论」「RIA 主张审计层」「验证状态」
- drug-line 仓库树（2026-12-15 实取）：prereg/、data/snapshots/、eval/、claims/、tools/ria_check.py

### eda-coverage-audit

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：17 国产 EDA 覆盖率分级（执行线，garden-feasibility 17）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | eda-coverage-audit/README.md：来源 garden-feasibility scouting garden-feasibility 17 |
| `research-os` | `consumes` | verified | eda-coverage-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- eda-coverage-audit/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 17 execution 字段登记

### evidence-schema

- 产线 `commons` ｜ 层 `foundation` ｜ 状态 `unverified`
- 定位：跨仓证据格式单一事实源：五级量表、SHA-256 快照、UPSTREAM 登记、八要素策略块、六维分评 + 零依赖校验器
- 登记的关系类型：`consumes`、`crosswalk`、`depends_on`、`mirror`

**上游**（25）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `bloombloomgarden` | `consumes` | verified | evidence-schema/UPSTREAM.md L12：固定提交 49c1551fd758，实际读取范围与采用边界逐行登记；docs/06-format-mapping.md 对应格式行（law package + ProtocolEvidence，低保真映射） |
| `frontier-breakthrough` | `consumes` | verified | （归档谱系豁免：格式谱系：只采用分级术语做映射，不复制项目数据与研究报告（UPSTREAM.md L8））evidence-schema/UPSTREAM.md L8：固定提交 c1b466efef8e，实际读取范围与采用边界逐行登记；docs/06-format-mapping.md 对应格式行（evidenceTier / evidenceClass 术语映射） |
| `garden-ecosystem` | `consumes` | verified | （归档谱系豁免：格式谱系：只采用五级枚举名与语义，不复制代码、不继承 mock 回执（UPSTREAM.md L7））evidence-schema/UPSTREAM.md L7：固定提交 80aa4389c6f9，实际读取范围与采用边界逐行登记；docs/06-format-mapping.md 对应格式行（五级科学证据量表） |
| `garden-fcf` | `consumes` | verified | evidence-schema/README.md L323：关联项目「garden-fcf \| FCF schema 来源」 |
| `garden-widgets` | `consumes` | verified | （归档谱系豁免：格式谱系：只采用快照字段名，不复制快照数据、不沿用未声明规范化算法的哈希（UPSTREAM.md L10））evidence-schema/UPSTREAM.md L10：固定提交 a90b162f9ac3，实际读取范围与采用边界逐行登记；docs/06-format-mapping.md 对应格式行（SHA-256 快照字段） |
| `observer-method-gardener` | `consumes` | verified | （归档谱系豁免：格式谱系：只采用六维名称与结构，不复制审计结论（UPSTREAM.md L9））evidence-schema/UPSTREAM.md L9：固定提交 08c9c83007cb，实际读取范围与采用边界逐行登记；docs/06-format-mapping.md 对应格式行（六维分评） |
| `PFE` | `consumes` | verified | （归档谱系豁免：格式谱系：只采用八要素字段名与注释块语法，不复制 Lean 证明与策略文本（UPSTREAM.md L11））evidence-schema/UPSTREAM.md L11：固定提交 eea60642e75a，实际读取范围与采用边界逐行登记；docs/06-format-mapping.md 对应格式行（八要素策略块） |
| `TOE-SYLVA` | `consumes` | verified | evidence-schema/UPSTREAM.md L13：固定提交 423836ba6f0c，实际读取范围与采用边界逐行登记；docs/06-format-mapping.md 对应格式行（证明状态 / 公理登记 / 模块健康度，低保真映射） |
| `bloombloomgarden` | `crosswalk` | verified | bloombloomgarden/README.md L21：「证据记录格式见 yimeng2026/evidence-schema」——口径指向，与 evidence-schema 登记的上游格式谱系方向相反；Agent 2026-12-16 实取：bloombloomgarden README 关联项目表含 evidence-schema，evidence-schema README L6/L14/L100 反向登记 bloom 为七业务仓之一；双向声明成立 |
| `drug-line` | `crosswalk` | unverified | drug-line/README.md「方法论」第 4 条：本仓暂用下表（后续与 evidence-schema 对齐）——对齐意向，尚未核验字段对应 |
| `frontier-breakthrough` | `crosswalk` | verified | frontier-breakthrough/README.md L164：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L8：固定提交 c1b466efef8e 逐行登记 frontier-breakthrough 为格式谱系上游；docs/06-format-mapping.md 对应格式行（evidenceTier / evidenceClass 术语映射）——evidence-schema 已 verified consumes frontier-breakthrough，反向仓 README 提格式指向，双向声明成立 |
| `garden-ecosystem` | `crosswalk` | verified | garden-ecosystem/README.md L143：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L7：固定提交 80aa4389c6f9 登记 garden-ecosystem 为五级科学证据谱系上游；docs/06-format-mapping.md 对应格式行（五级科学证据量表）——evidence-schema 已 verified consumes，双向声明成立 |
| `garden-index` | `crosswalk` | verified | evidence-schema/README.md L324：关联项目「garden-index \| 目录交叉核对」 |
| `garden-stage-gate` | `crosswalk` | unverified | garden-stage-gate/docs/复用矩阵.md：yimeng2026/evidence-schema（provenance 四元组、generate-don't-author、写后回读断言）——采纳方式标注为「待定（直接依赖/fork模板/只读参考）」；Agent 2026-12-16 实取：无直接 import evidence-schema；与 evidence-schema consumes garden-fcf、garden-fcf consumes garden-stage-gate 构成三元环，crosswalk 方向待定 |
| `garden-widgets` | `crosswalk` | verified | garden-widgets/README.md L121：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L10：固定提交 a90b162f9ac3 登记 garden-widgets 为 SHA-256 快照字段上游；docs/06-format-mapping.md 对应格式行——evidence-schema 已 verified consumes，双向声明成立 |
| `node-chwirut-holdout` | `crosswalk` | unverified | node-chwirut-holdout/README.md L58：node-registry-entry.json — 并入 evidence-schema registry 脊柱的条目（是否已并入未核验，按口径对齐登记） |
| `node-fatigue-surrogate` | `crosswalk` | unverified | node-fatigue-surrogate/README.md L33-L36：追加 registry 条目，字段对齐 evidence-schema: schemas/evidence-record，可直接并入 registry/incompleteness-breakpoints.json（是否已并入未核验，按口径对齐登记） |
| `observer-method-gardener` | `crosswalk` | verified | observer-method-gardener/README.md L113：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L9：固定提交 08c9c83007cb 登记 observer-method-gardener 为六维分评上游；docs/06-format-mapping.md 对应格式行——evidence-schema 已 verified consumes，双向声明成立 |
| `PFE` | `crosswalk` | verified | PFE/README.md L193：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L11：固定提交 eea60642e75a 登记 PFE 为八要素策略块上游；docs/06-format-mapping.md 对应格式行——evidence-schema 已 verified consumes，双向声明成立 |
| `sylva-sva` | `crosswalk` | verified | evidence-schema/docs/27-31 为 SVA 现审案例（引用工具 sva_audit.py，sylva-sva 仓库树含同名脚本）；sylva-sva README L45 反向提 evidence-schema 格式指向——双向声明成立，crosswalk 成立 |
| `sylva-vea` | `crosswalk` | verified | evidence-schema/docs/23-26 为 VEA 现审案例（引用工具 vea_audit.py，sylva-vea 仓库树含同名脚本）；sylva-vea README L42 反向提 evidence-schema 格式指向——双向声明成立，crosswalk 成立 |
| `TOE-SYLVA` | `crosswalk` | verified | TOE-SYLVA/README.md L92：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L13：固定提交 423836ba6f0c 登记 TOE-SYLVA 为证明状态/公理登记/模块健康度上游；docs/06-format-mapping.md 对应格式行——evidence-schema 已 verified consumes，双向声明成立 |
| `ria-lint` | `depends_on` | verified | evidence-schema/README.md L286-L290：10 条通用判据已委托给 ria-lint（单一事实源），运行前 pip install "ria-lint==0.5.0" |
| `materials-ria-audit` | `mirror` | verified | evidence-schema/README.md L296-L304：registry/anchors.json 为派生镜像，由 tools/sync_anchors.py 从 materials-ria-audit 同步，绝不手改 verified |
| `ria-instruments` | `produces` | verified | ria-instruments/README.md L87：关联项目「evidence-schema \| 复算脚本服务对象」；仓库描述：产出 evidence-schema 中每个已发布数字的生成器 |

**下游**（29）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `flora-vcell-audit` | `consumes` | verified | flora-vcell-audit/README.md L32：关联项目「evidence-schema \| 预注册判据 docs/32-vcia-g1-killtest」 |
| `garden-baserate` | `consumes` | verified | garden-baserate/docs/复用矩阵.md：文档 SID-F8 与 VEA 案例（evidence-schema docs/23-24） |
| `garden-claimcheck` | `consumes` | verified | garden-claimcheck/README.md L72：关联项目「evidence-schema \| 引文完整性对齐」；docs/复用矩阵.md：evidence-schema docs/13（引文完整性方法） |
| `garden-device-briefs` | `consumes` | verified | garden-device-briefs/docs/复用矩阵.md：判定口径——evidence-schema 五态；README L73：判定/审计口径沿用 evidence-schema 五态 |
| `garden-forecast-null` | `consumes` | verified | garden-forecast-null/docs/复用矩阵.md：文档 VEA/SVA 案例（evidence-schema docs/23-30） |
| `garden-imaging-audit` | `consumes` | verified | garden-imaging-audit/README.md L46：关联项目「evidence-schema \| 证据格式单一映射源」；docs/复用矩阵.md：证据格式、预注册判据模式（docs/32） |
| `garden-medfalsify` | `consumes` | verified | garden-medfalsify/docs/复用矩阵.md：medaudit/MCIA 线的主张↔证据配对纪律（evidence-schema docs/14-21） |
| `garden-openbim-adapter` | `consumes` | verified | garden-openbim-adapter/README.md L30：关联项目「evidence-schema \| 判定五态口径」 |
| `materials-ria-audit` | `consumes` | verified | materials-ria-audit/README.md L6：继承自 evidence-schema 的 8 条判据（ANCHOR / HEADLINE / BENCHLEAK / ENDPOINT / LICENSE / COUNTERFACTUAL / REGSTATUS / MODELTRANSPARENCY），新增 2 条面向材料 |
| `petro-templates` | `consumes` | verified | petro-templates/templates/energy-chemicals/example.evidence.json 显式引用 $schema: github.com/yimeng2026/evidence-schema/schemas/evidence-record.schema.json；required 字段（schemaVersion=1.0.0、levelClaim.permits/forbids、scope、attestation、sources、limitations、nextAction、history）全部对齐 evidence-schema evidence-record.schema.json（Agent 2026-12-16 实取核验） |
| `research-os` | `consumes` | verified | research-os/METHOD.md §0：证据格式单一事实源、生成表体不手改、不可自动升级硬边界沿用 |
| `sylva-ctia` | `consumes` | verified | sylva-ctia/README.md L96：关联项目「evidence-schema \| 证据格式」 |
| `sylva-sva` | `consumes` | verified | sylva-sva/README.md L45：关联项目「evidence-schema \| 证据格式」 |
| `sylva-vea` | `consumes` | verified | sylva-vea/README.md L42：关联项目「evidence-schema \| 证据格式」 |
| `urban-rural-cluster-sim` | `consumes` | verified | urban-rural-cluster-sim/README.md L58：关联项目「evidence-schema \| 阈值标定与证据格式（prox 150→50、逐年 access 分位）」 |
| `bloombloomgarden` | `crosswalk` | verified | bloombloomgarden/README.md L21：「证据记录格式见 yimeng2026/evidence-schema」——口径指向，与 evidence-schema 登记的上游格式谱系方向相反；Agent 2026-12-16 实取：bloombloomgarden README 关联项目表含 evidence-schema，evidence-schema README L6/L14/L100 反向登记 bloom 为七业务仓之一；双向声明成立 |
| `drug-line` | `crosswalk` | unverified | drug-line/README.md「方法论」第 4 条：本仓暂用下表（后续与 evidence-schema 对齐）——对齐意向，尚未核验字段对应 |
| `frontier-breakthrough` | `crosswalk` | verified | frontier-breakthrough/README.md L164：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L8：固定提交 c1b466efef8e 逐行登记 frontier-breakthrough 为格式谱系上游；docs/06-format-mapping.md 对应格式行（evidenceTier / evidenceClass 术语映射）——evidence-schema 已 verified consumes frontier-breakthrough，反向仓 README 提格式指向，双向声明成立 |
| `garden-ecosystem` | `crosswalk` | verified | garden-ecosystem/README.md L143：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L7：固定提交 80aa4389c6f9 登记 garden-ecosystem 为五级科学证据谱系上游；docs/06-format-mapping.md 对应格式行（五级科学证据量表）——evidence-schema 已 verified consumes，双向声明成立 |
| `garden-index` | `crosswalk` | verified | evidence-schema/README.md L324：关联项目「garden-index \| 目录交叉核对」 |
| `garden-stage-gate` | `crosswalk` | unverified | garden-stage-gate/docs/复用矩阵.md：yimeng2026/evidence-schema（provenance 四元组、generate-don't-author、写后回读断言）——采纳方式标注为「待定（直接依赖/fork模板/只读参考）」；Agent 2026-12-16 实取：无直接 import evidence-schema；与 evidence-schema consumes garden-fcf、garden-fcf consumes garden-stage-gate 构成三元环，crosswalk 方向待定 |
| `garden-widgets` | `crosswalk` | verified | garden-widgets/README.md L121：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L10：固定提交 a90b162f9ac3 登记 garden-widgets 为 SHA-256 快照字段上游；docs/06-format-mapping.md 对应格式行——evidence-schema 已 verified consumes，双向声明成立 |
| `node-chwirut-holdout` | `crosswalk` | unverified | node-chwirut-holdout/README.md L58：node-registry-entry.json — 并入 evidence-schema registry 脊柱的条目（是否已并入未核验，按口径对齐登记） |
| `node-fatigue-surrogate` | `crosswalk` | unverified | node-fatigue-surrogate/README.md L33-L36：追加 registry 条目，字段对齐 evidence-schema: schemas/evidence-record，可直接并入 registry/incompleteness-breakpoints.json（是否已并入未核验，按口径对齐登记） |
| `observer-method-gardener` | `crosswalk` | verified | observer-method-gardener/README.md L113：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L9：固定提交 08c9c83007cb 登记 observer-method-gardener 为六维分评上游；docs/06-format-mapping.md 对应格式行——evidence-schema 已 verified consumes，双向声明成立 |
| `PFE` | `crosswalk` | verified | PFE/README.md L193：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L11：固定提交 eea60642e75a 登记 PFE 为八要素策略块上游；docs/06-format-mapping.md 对应格式行——evidence-schema 已 verified consumes，双向声明成立 |
| `sylva-sva` | `crosswalk` | verified | evidence-schema/docs/27-31 为 SVA 现审案例（引用工具 sva_audit.py，sylva-sva 仓库树含同名脚本）；sylva-sva README L45 反向提 evidence-schema 格式指向——双向声明成立，crosswalk 成立 |
| `sylva-vea` | `crosswalk` | verified | evidence-schema/docs/23-26 为 VEA 现审案例（引用工具 vea_audit.py，sylva-vea 仓库树含同名脚本）；sylva-vea README L42 反向提 evidence-schema 格式指向——双向声明成立，crosswalk 成立 |
| `TOE-SYLVA` | `crosswalk` | verified | TOE-SYLVA/README.md L92：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L13：固定提交 423836ba6f0c 登记 TOE-SYLVA 为证明状态/公理登记/模块健康度上游；docs/06-format-mapping.md 对应格式行——evidence-schema 已 verified consumes，双向声明成立 |

**仓级证据**

- evidence-schema/README.md L14：把 7 个业务仓的证据格式收敛成一套可机器校验的规范
- evidence-schema/UPSTREAM.md L7-L13：7 个上游仓的固定提交与读取范围
- evidence-schema/docs/06-format-mapping.md L19-L25：七套格式映射总览

### evtol-cost-audit

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：14 eVTOL payload-range + opex（执行线，garden-feasibility 14）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | evtol-cost-audit/README.md：来源 garden-feasibility scouting garden-feasibility 14 |
| `research-os` | `consumes` | verified | evtol-cost-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- evtol-cost-audit/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 14 execution 字段登记

### FLORA

- 产线 `sylva` ｜ 层 `foundation` ｜ 状态 `unverified` ｜ 🔒 归档
- 定位：语言先验引导的生物分子采样（可证伪科研程序 + 契约层）；已归档只读
- 登记的关系类型：`archived_into`、`consumes`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `TOE-SYLVA` | `consumes` | verified | FLORA/README.md L90：TOE-SYLVA 在 FLORA 里不是「另一个模型」，而是契约层的可审计地基（把 L1 schema 的硬不变量写死） |

**下游**（8）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-registry` | `archived_into` | unverified | FLORA/README.md L6：内容保留作历史追溯；最新有效版本见 garden-registry（指针声明，未核验内容承接） |
| `bloombloomgarden` | `consumes` | verified | （归档谱系豁免：运行期依赖已归档仓：部署时需挂载 FLORA engine/，属已知例外，迁移到活跃仓前保持登记）bloombloomgarden/docs/FLORA-INTEGRATION.md「本 PR 已自动完成」「部署」：从 github.com/yimeng2026/FLORA 引入闭环；把 FLORA engine/ 挂到 BIO_SERVICE_URL |
| `flora-vcell-audit` | `consumes` | verified | （归档谱系豁免：谱系声明：自称 FLORA 的升级臂，未核验具体消费路径）flora-vcell-audit/README.md L1：VCIA - Virtual-Cell Integrity Audit (FLORA upgrade arm) |
| `garden-cea` | `consumes` | verified | （归档谱系豁免：模式谱系：FLORA 模式的领域迁移，非运行期依赖）garden-cea/docs/复用矩阵.md：FLORA 模式（J1） |
| `garden-matfalsify` | `consumes` | verified | （归档谱系豁免：模式谱系：FLORA 模式的领域推广，非运行期依赖）garden-matfalsify/docs/复用矩阵.md：FLORA 模式（假设—对照—证伪）；README L1：I1 材料假设证伪流水线（FLORA 模式的材料推广） |
| `garden-medfalsify` | `consumes` | verified | （归档谱系豁免：模式谱系：FLORA 模式的领域推广，非运行期依赖）garden-medfalsify/docs/复用矩阵.md：FLORA 模式；README L1：J1 医学主张证伪协议（FLORA 模式的医学推广） |
| `garden-null-registry` | `consumes` | verified | （归档谱系豁免：模式谱系 + 首条种子条目来源，非运行期依赖）garden-null-registry/README.md L8：把 FLORA 的「假设—匹配随机零模型—判 null 锁死」做成跨领域公开登记系统；docs/复用矩阵.md：FLORA kill_when_no_gain 模式（首条种子条目来源） |
| `garden-stage-gate` | `consumes` | unverified | （归档谱系豁免：方法谱系候选：复用矩阵登记为待定采纳，非运行期依赖）garden-stage-gate/docs/复用矩阵.md：FLORA（kill_when_no_gain / 多种子判 null / RestraintAdapter.audit()）——采纳方式「待定」；Agent 2026-12-16 实取：hash_on_acquisition.py 全 stdlib 无 import，无对 FLORA 的运行期/构建期代码依赖 |

**仓级证据**

- FLORA/README.md L5-L12：归档声明 + 命名与定位
- GitHub 仓库描述（2026-12-15 实取）

### flora-vcell-audit

- 产线 `audit` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：VCIA：虚拟细胞模型第三方可证伪审计（FLORA upgrade arm）
- 登记的关系类型：`consumes`、`crosswalk`、`produces`

**上游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `consumes` | verified | flora-vcell-audit/README.md L32：关联项目「evidence-schema \| 预注册判据 docs/32-vcia-g1-killtest」 |
| `FLORA` | `consumes` | verified | （归档谱系豁免：谱系声明：自称 FLORA 的升级臂，未核验具体消费路径）flora-vcell-audit/README.md L1：VCIA - Virtual-Cell Integrity Audit (FLORA upgrade arm) |
| `garden-audit-live` | `crosswalk` | verified | flora-vcell-audit/README.md L33：关联项目「garden-audit-live \| 文献主张审计姊妹线」（姊妹线声明，无方向） |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-audit-live` | `crosswalk` | verified | flora-vcell-audit/README.md L33：关联项目「garden-audit-live \| 文献主张审计姊妹线」（姊妹线声明，无方向） |
| `garden-null-registry` | `produces` | verified | flora-vcell-audit/README.md L31：关联项目「garden-null-registry \| NR-2026-vcia-g1-null 登记」 |

**仓级证据**

- flora-vcell-audit/README.md L1：VCIA - Virtual-Cell Integrity Audit (FLORA upgrade arm)
- flora-vcell-audit/README.md L31-L33：关联项目表

### flow-topological-storage

- 产线 `ops` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：research-os 第一个项目：流动拓扑存储的谱指纹码本与抗抽取验证
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `research-os` | `consumes` | verified | flow-topological-storage/README.md：'research-os 流水线的第一个项目'；立项书按 S0–S9 与四门评审写成 |
| `TOE-SYLVA` | `consumes` | verified | flow-topological-storage/docs/TOE推导与猜想.md：机制链取自 framework/03、26 与张量网络综述；关系标记 STRUCTURAL_ANALOGY，137 不用 |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `degeneracy-phase-study` | `consumes` | verified | degeneracy-phase-study/README.md：复用 C-9 atlas 方法与 C-009 健康度门禁 |

**仓级证据**

- flow-topological-storage/README.md：以全局不变量编码、可流动、抗抽取为定位；C-1/C-1b 零硬件实验可复跑
- 回写 garden-feasibility：scouting/cases/18 与 news/18 已登记（文字证据，不登记为图边以避免与 research-os consumes garden-feasibility 成环）
- flow-topological-storage/docs/立项说明书.md：四门评审 GO、S5–S6 已执行、C-2 外协待办

### frontier-breakthrough

- 产线 `frontier` ｜ 层 `vertical` ｜ 状态 `unverified` ｜ 🔒 归档
- 定位：前沿共生计划：全球 AI for Science 项目目录、证据分级与可复现验证；已归档只读
- 登记的关系类型：`archived_into`、`crosswalk`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `crosswalk` | verified | frontier-breakthrough/README.md L164：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L8：固定提交 c1b466efef8e 逐行登记 frontier-breakthrough 为格式谱系上游；docs/06-format-mapping.md 对应格式行（evidenceTier / evidenceClass 术语映射）——evidence-schema 已 verified consumes frontier-breakthrough，反向仓 README 提格式指向，双向声明成立 |

**下游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-registry` | `archived_into` | unverified | frontier-breakthrough/README.md L6：内容保留作历史追溯；最新有效版本见 garden-registry（指针声明存在，但 garden-registry/docs/运营登记.md 34 仓状态表仅覆盖 garden-* 系列仓，未收录 frontier-breakthrough——承接范围不匹配，保留待后续核验） |
| `evidence-schema` | `consumes` | verified | （归档谱系豁免：格式谱系：只采用分级术语做映射，不复制项目数据与研究报告（UPSTREAM.md L8））evidence-schema/UPSTREAM.md L8：固定提交 c1b466efef8e，实际读取范围与采用边界逐行登记；docs/06-format-mapping.md 对应格式行（evidenceTier / evidenceClass 术语映射） |
| `evidence-schema` | `crosswalk` | verified | frontier-breakthrough/README.md L164：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L8：固定提交 c1b466efef8e 逐行登记 frontier-breakthrough 为格式谱系上游；docs/06-format-mapping.md 对应格式行（evidenceTier / evidenceClass 术语映射）——evidence-schema 已 verified consumes frontier-breakthrough，反向仓 README 提格式指向，双向声明成立 |

**仓级证据**

- frontier-breakthrough/README.md L5-L9：归档声明 + 工作方式
- frontier-breakthrough/README.md L164：证据记录格式见 evidence-schema

### fyp109-map

- 产线 `fyp` ｜ 层 `vertical` ｜ 状态 `unverified`
- 定位：「十五五」109 项工程：来源可核验的任务地图与能力缺口（空仓，仅仓库描述）
- 登记的关系类型：（无）

**上游**（0）

（无）

**下游**（0）

（无）

**仓级证据**

- GitHub 仓库描述（2026-12-15 实取）：15th Five-Year Plan 109 projects: source-verified mission map and capability gaps
- GitHub API：仓库为空（git/trees 返回 HTTP 409，无提交、无 README、无代码）

### garden-adapter-core

- 产线 `garden` ｜ 层 `foundation` ｜ 状态 `unverified`
- 定位：AI 意图到物理世界可验证中间件（单一事实源契约）
- 登记的关系类型：（无）

**上游**（0）

（无）

**下游**（0）

（无）

**仓级证据**

- GitHub 仓库描述（2026-12-23 索引快照）

### garden-archive-decision

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：H11 冷归档介质成本-可靠性决策模型
- 登记的关系类型：（无）

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-enclosure` | `crosswalk` | verified | garden-enclosure/README.md L59「garden-archive-decision \| 选型上游」与 garden-archive-decision/README.md L61「garden-enclosure \| HAMR 采购验证工作包」——双向 README 关联项目表互提对方，crosswalk 成立 |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-qsafe-edge` | `consumes` | verified | garden-qsafe-edge/README.md L62：关联项目「garden-archive-decision \| 决策模式共享」；docs/复用矩阵.md：H11 决策模型模式（来源分级/置信区间） |
| `garden-enclosure` | `crosswalk` | verified | garden-enclosure/README.md L59「garden-archive-decision \| 选型上游」与 garden-archive-decision/README.md L61「garden-enclosure \| HAMR 采购验证工作包」——双向 README 关联项目表互提对方，crosswalk 成立 |

**仓级证据**

- garden-archive-decision/README.md L61：关联项目表
- garden-archive-decision/docs/复用矩阵.md

### garden-audit-live

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：N3 公开文献主张审计试点
- 登记的关系类型：`consumes`

**上游**（7）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-baserate` | `consumes` | verified | garden-audit-live/README.md L73：关联项目「garden-baserate \| J4 协议」；docs/复用矩阵.md：J1/J4 协议 |
| `garden-benchmark` | `consumes` | verified | garden-audit-live/README.md L70：关联项目「garden-benchmark \| H2 schema」；docs/复用矩阵.md：H2 schema |
| `garden-medfalsify` | `consumes` | verified | garden-audit-live/README.md L72：关联项目「garden-medfalsify \| J1 协议」；docs/复用矩阵.md：J1/J4 协议 |
| `garden-meta-audit` | `consumes` | verified | garden-audit-live/README.md L74：关联项目「garden-meta-audit \| K4 审计」；docs/复用矩阵.md：K4 审计 |
| `garden-null-registry` | `consumes` | verified | garden-audit-live/README.md L71：关联项目「garden-null-registry \| H9 登记」；docs/复用矩阵.md：H9 登记 |
| `garden-stage-gate` | `consumes` | verified | garden-audit-live/README.md L69：关联项目「garden-stage-gate \| G0 模板」；docs/复用矩阵.md：G0 模板 |
| `flora-vcell-audit` | `crosswalk` | verified | flora-vcell-audit/README.md L33：关联项目「garden-audit-live \| 文献主张审计姊妹线」（姊妹线声明，无方向） |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `flora-vcell-audit` | `crosswalk` | verified | flora-vcell-audit/README.md L33：关联项目「garden-audit-live \| 文献主张审计姊妹线」（姊妹线声明，无方向） |

**仓级证据**

- garden-audit-live/README.md L69-L74：关联项目表
- garden-audit-live/docs/复用矩阵.md

### garden-baserate

- 产线 `garden` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：J4 基率平原检查器（SID-F8 机械化）
- 登记的关系类型：`consumes`

**上游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `consumes` | verified | garden-baserate/docs/复用矩阵.md：文档 SID-F8 与 VEA 案例（evidence-schema docs/23-24） |
| `garden-stage-gate` | `consumes` | verified | garden-baserate/docs/复用矩阵.md：G0 五态判定 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：J4 基率 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |

**下游**（7）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-audit-live` | `consumes` | verified | garden-audit-live/README.md L73：关联项目「garden-baserate \| J4 协议」；docs/复用矩阵.md：J1/J4 协议 |
| `garden-feasibility` | `consumes` | verified | garden-feasibility/docs/复用矩阵.md：J1/J4 协议（复用对象编号→仓库映射取自 garden-index） |
| `garden-forecast-null` | `consumes` | verified | garden-forecast-null/README.md L52：关联项目「garden-baserate \| 基率披露强制」；garden-crosswalk/docs/跨线映射表.md 三：基率披露 J4 → J1, J2 |
| `garden-imaging-audit` | `consumes` | verified | garden-imaging-audit/README.md L45：关联项目「garden-baserate \| 基率平原检查（SID-F8）」；docs/复用矩阵.md：基率平原（SID-F8） |
| `garden-medfalsify` | `consumes` | verified | garden-medfalsify/README.md L49：关联项目「garden-baserate \| 基率披露强制」；garden-crosswalk/docs/跨线映射表.md 三：基率披露 J4 → J1, J2 |
| `garden-opendata-test` | `consumes` | verified | garden-opendata-test/docs/复用矩阵.md：J1/J4 协议 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：J4 基率 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |

**仓级证据**

- garden-baserate/README.md L58-L59：关联项目表
- garden-baserate/docs/复用矩阵.md

### garden-benchmark

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：H2 忆阻器仿真-实测对齐公开基准集
- 登记的关系类型：`consumes`

**上游**（7）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-memristor` | `consumes` | verified | garden-benchmark/README.md L59：关联项目「garden-memristor \| 实测分布来源」；garden-simulator/data/graph.json：G3 → H2（type=data） |
| `garden-sim2real` | `consumes` | verified | garden-crosswalk/docs/跨线映射表.md「方法同构分组」：仿真-实测组 H2 benchmark / K3 sim2real——「H2 消费 K3 的输出」 |
| `garden-stage-gate` | `consumes` | verified | garden-benchmark/docs/复用矩阵.md：G0 数据纪律 |
| `garden-survey` | `consumes` | verified | garden-benchmark/docs/复用矩阵.md：G5 复用矩阵（否决项来源） |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：H2 基准 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-fcf` | `crosswalk` | unverified | garden-fcf/docs/复用矩阵.md：H2 measurement schema（同风格）——仅「同风格」引用，方向未核验；与 garden-benchmark consumes garden-sim2real 等边共存时按 crosswalk 处理 |
| `garden-memristor` | `crosswalk` | verified | garden-memristor/README.md L55「garden-benchmark \| 仿真参数注入」与 garden-benchmark/README.md L59「garden-memristor \| 实测分布来源」——双向 README 关联项目表互提对方，crosswalk 成立 |

**下游**（9）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-audit-live` | `consumes` | verified | garden-audit-live/README.md L70：关联项目「garden-benchmark \| H2 schema」；docs/复用矩阵.md：H2 schema |
| `garden-contamination` | `consumes` | verified | garden-contamination/README.md L50：关联项目「garden-benchmark \| 评测集来源」 |
| `garden-device-briefs` | `consumes` | unverified | garden-crosswalk/docs/跨线映射表.md「新线条目」：garden-device-briefs…benchmark 对齐协议——未核验具体消费路径 |
| `garden-feasibility` | `consumes` | verified | garden-feasibility/docs/复用矩阵.md：H2 schema（复用对象编号→仓库映射取自 garden-index） |
| `garden-gatekeeper` | `consumes` | verified | garden-stage-gate/docs/跨仓数据契约.md C3：仿真结果 → 验收（H2 / K3 → H10）；garden-crosswalk/docs/跨线映射表.md 二：C3 仿真→验收 H2, K3 → H10；garden-benchmark/README.md L60：关联项目「验收检查」 |
| `garden-opendata-test` | `consumes` | verified | garden-opendata-test/docs/复用矩阵.md：H2 schema |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：H2 基准 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-fcf` | `crosswalk` | unverified | garden-fcf/docs/复用矩阵.md：H2 measurement schema（同风格）——仅「同风格」引用，方向未核验；与 garden-benchmark consumes garden-sim2real 等边共存时按 crosswalk 处理 |
| `garden-memristor` | `crosswalk` | verified | garden-memristor/README.md L55「garden-benchmark \| 仿真参数注入」与 garden-benchmark/README.md L59「garden-memristor \| 实测分布来源」——双向 README 关联项目表互提对方，crosswalk 成立 |

**仓级证据**

- garden-benchmark/README.md L59-L60：关联项目表
- garden-benchmark/docs/复用矩阵.md

### garden-cases

- 产线 `garden` ｜ 层 `portal` ｜ 状态 `verified`
- 定位：M2 真实错误案例库：假绿/口径混用/仪器 bug/过度更正/引述失真的经过、根因与修复
- 登记的关系类型：（无）

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：M2 17 个真实错误案例「唯一贡献」行 |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-meta-audit` | `consumes` | verified | garden-cases/README.md L68：关联项目「garden-meta-audit \| 元审计历史案例」；garden-index/docs/dependency-graph.md L94：CASES -.-> K4 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：M2 17 个真实错误案例「唯一贡献」行 |

**仓级证据**

- garden-cases/README.md L68-L69：关联项目表
- GitHub 仓库描述（2026-12-15 实取）

### garden-cea

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：CEA 受控环境连续流生物制造迁移研究（平台总论 + 6 领域迁移）
- 登记的关系类型：`consumes`、`crosswalk`

**上游**（8）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `FLORA` | `consumes` | verified | （归档谱系豁免：模式谱系：FLORA 模式的领域迁移，非运行期依赖）garden-cea/docs/复用矩阵.md：FLORA 模式（J1） |
| `garden-claimcheck` | `consumes` | verified | garden-cea/README.md L73：关联项目「garden-claimcheck \| 引文-主张核对」；garden-crosswalk/docs/跨线映射表.md「新线条目」 |
| `garden-feasibility` | `consumes` | verified | garden-cea/README.md L71：关联项目「garden-feasibility \| 可行性评分方法可复用于本线各迁移方案」；garden-feasibility/README.md L81：garden-cea 为「本仓评分方法的使用方」 |
| `garden-forecast-null` | `consumes` | verified | garden-cea/README.md L72：关联项目「garden-forecast-null \| 产能/成本预测主张须过零模型」；garden-forecast-null/README.md L53：garden-cea 为应用域；garden-crosswalk/docs/跨线映射表.md「新线条目」 |
| `garden-null-registry` | `consumes` | verified | garden-cea/docs/复用矩阵.md：H9 登记 |
| `garden-stage-gate` | `consumes` | verified | garden-cea/docs/复用矩阵.md：G0 数据纪律 |
| `garden-medfalsify` | `crosswalk` | unverified | garden-crosswalk/docs/跨线映射表.md「新线条目」：garden-cea…medfalsify 可审计其生物主张——能力声明；与 garden-cea consumes garden-feasibility、garden-feasibility consumes garden-medfalsify 构成三元环，按双向/待定声明处理 |
| `urban-rural-cluster-sim` | `crosswalk` | verified | garden-registry/docs/真实链接图.md L144：garden-cea ↔ urban-rural-cluster-sim（园区耦合）；urban-rural-cluster-sim/README.md L62：产业园区迁移与城乡模式耦合 |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-medfalsify` | `crosswalk` | unverified | garden-crosswalk/docs/跨线映射表.md「新线条目」：garden-cea…medfalsify 可审计其生物主张——能力声明；与 garden-cea consumes garden-feasibility、garden-feasibility consumes garden-medfalsify 构成三元环，按双向/待定声明处理 |
| `urban-rural-cluster-sim` | `crosswalk` | verified | garden-registry/docs/真实链接图.md L144：garden-cea ↔ urban-rural-cluster-sim（园区耦合）；urban-rural-cluster-sim/README.md L62：产业园区迁移与城乡模式耦合 |

**仓级证据**

- garden-cea/README.md L71-L74：关联项目表
- garden-cea/docs/复用矩阵.md

### garden-claimcheck

- 产线 `garden` ｜ 层 `tooling` ｜ 状态 `unverified`
- 定位：I2 引文-主张完整性核对器
- 登记的关系类型：`consumes`、`crosswalk`

**上游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `consumes` | verified | garden-claimcheck/README.md L72：关联项目「evidence-schema \| 引文完整性对齐」；docs/复用矩阵.md：evidence-schema docs/13（引文完整性方法） |
| `garden-stage-gate` | `consumes` | verified | garden-claimcheck/docs/复用矩阵.md：G0 五态判定 |
| `garden-fcf` | `crosswalk` | unverified | garden-claimcheck/README.md L71「garden-fcf \| claimcheck 字段内嵌」与 garden-fcf/docs/复用矩阵.md「I2 claimcheck 字段」——双向声明，方向未核验 |

**下游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-cea` | `consumes` | verified | garden-cea/README.md L73：关联项目「garden-claimcheck \| 引文-主张核对」；garden-crosswalk/docs/跨线映射表.md「新线条目」 |
| `garden-device-briefs` | `consumes` | verified | garden-device-briefs/README.md L64：关联项目「garden-claimcheck \| 引文-主张核对适用」 |
| `garden-fcf` | `crosswalk` | unverified | garden-claimcheck/README.md L71「garden-fcf \| claimcheck 字段内嵌」与 garden-fcf/docs/复用矩阵.md「I2 claimcheck 字段」——双向声明，方向未核验 |

**仓级证据**

- garden-claimcheck/README.md L71-L72：关联项目表
- garden-claimcheck/docs/复用矩阵.md

### garden-contamination

- 产线 `garden` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：K2 LLM 评测污染检查器
- 登记的关系类型：`consumes`

**上游**（7）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-benchmark` | `consumes` | verified | garden-contamination/README.md L50：关联项目「garden-benchmark \| 评测集来源」 |
| `garden-fcf` | `consumes` | verified | garden-contamination/docs/复用矩阵.md：J5 FCF schema |
| `garden-gatekeeper` | `consumes` | verified | garden-contamination/docs/复用矩阵.md：H10 五维表 |
| `garden-leakcheck` | `consumes` | verified | garden-crosswalk/docs/跨线映射表.md 三：数据泄露判定 J3 → J2, K2；garden-contamination/README.md L49：关联项目「garden-leakcheck \| 泄露检查同族」 |
| `garden-null-registry` | `consumes` | verified | garden-contamination/docs/复用矩阵.md：H9 登记 |
| `garden-stage-gate` | `consumes` | verified | garden-contamination/docs/复用矩阵.md：G0 模板 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：K2 污染 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：K2 污染 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |

**仓级证据**

- garden-contamination/README.md L49-L50：关联项目表
- garden-contamination/docs/复用矩阵.md

### garden-crosswalk

- 产线 `garden` ｜ 层 `portal` ｜ 状态 `verified`
- 定位：跨线映射表：数据/判据/失效模式/契约在 27 条线之间的对应关系
- 登记的关系类型：`crosswalk`

**上游**（17）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-baserate` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：J4 基率 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-benchmark` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：H2 基准 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-cases` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：M2 17 个真实错误案例「唯一贡献」行 |
| `garden-contamination` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：K2 污染 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-enclosure` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：G1 合成热源解耦迭代「唯一贡献」行 |
| `garden-fcf` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：J5 FCF 统一格式「唯一贡献」行 |
| `garden-feasibility` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：N1 可行性评分「唯一贡献」行 |
| `garden-gatekeeper` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：H10 门禁 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-leakcheck` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：J3 泄露 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-medfalsify` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：J1 医学 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-memristor` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：G3 忆阻器 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-meta-audit` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：K4 元审计 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-null-registry` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：H9 null 登记库「唯一贡献」行 |
| `garden-nv-char` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：G4 NV 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-stage-gate` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：G0 预注册锁定机制「唯一贡献」行 |
| `garden-vo2` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：G2 VO₂ 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/README.md「关联」：garden-crosswalk（母法）；docs/跨线映射表.md 四：与 garden-crosswalk 同构，可被集成测试验证 |

**下游**（17）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-baserate` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：J4 基率 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-benchmark` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：H2 基准 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-cases` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：M2 17 个真实错误案例「唯一贡献」行 |
| `garden-contamination` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：K2 污染 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-enclosure` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：G1 合成热源解耦迭代「唯一贡献」行 |
| `garden-fcf` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：J5 FCF 统一格式「唯一贡献」行 |
| `garden-feasibility` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：N1 可行性评分「唯一贡献」行 |
| `garden-gatekeeper` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：H10 门禁 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-leakcheck` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：J3 泄露 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-medfalsify` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：J1 医学 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-memristor` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：G3 忆阻器 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-meta-audit` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：K4 元审计 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-null-registry` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：H9 null 登记库「唯一贡献」行 |
| `garden-nv-char` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：G4 NV 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-stage-gate` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：G0 预注册锁定机制「唯一贡献」行 |
| `garden-vo2` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：G2 VO₂ 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/README.md「关联」：garden-crosswalk（母法）；docs/跨线映射表.md 四：与 garden-crosswalk 同构，可被集成测试验证 |

**仓级证据**

- garden-crosswalk/docs/跨线映射表.md：失效模式映射 / 数据流映射 / 判据互操作映射 / 分工矩阵

### garden-demo

- 产线 `garden` ｜ 层 `portal` ｜ 状态 `verified`
- 定位：P3 端到端演示：一条完整主张从提出→预注册→实验→判 null→登记→元审计
- 登记的关系类型：`consumes`、`depends_on`

**上游**（4）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-fcf` | `consumes` | verified | garden-demo/docs/端到端演示.md L71：全链路验证需 garden-fcf 校验器通过 |
| `garden-meta-audit` | `consumes` | verified | garden-demo/docs/端到端演示.md L51：garden-meta-audit → 检查 G3 ledger → 发现 EXP-01 行 verdict=未通过 |
| `garden-null-registry` | `consumes` | verified | garden-demo/docs/端到端演示.md L31：第 4 步：登记 null（C2 契约 → garden-null-registry） |
| `garden-stage-gate` | `depends_on` | verified | garden-demo/README.md L14：依赖——C1-C5 契约见 garden-stage-gate |

**下游**（0）

（无）

**仓级证据**

- garden-demo/README.md L8-L14：场景与「依赖：C1-C5 契约见 garden-stage-gate」
- garden-demo/docs/端到端演示.md L31、L51、L71

### garden-device-briefs

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `unverified`
- 定位：P1-P6 自供能器件专利交底书（公开模板，账号不持权）
- 登记的关系类型：`consumes`

**上游**（5）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `consumes` | verified | garden-device-briefs/docs/复用矩阵.md：判定口径——evidence-schema 五态；README L73：判定/审计口径沿用 evidence-schema 五态 |
| `garden-benchmark` | `consumes` | unverified | garden-crosswalk/docs/跨线映射表.md「新线条目」：garden-device-briefs…benchmark 对齐协议——未核验具体消费路径 |
| `garden-claimcheck` | `consumes` | verified | garden-device-briefs/README.md L64：关联项目「garden-claimcheck \| 引文-主张核对适用」 |
| `garden-templates` | `consumes` | unverified | garden-device-briefs/README.md L63：关联项目「garden-templates \| 专利/领域模板来源」；docs/复用矩阵.md：模板来源 garden-templates patents/——但 garden-templates 仓库树（2026-12-15 实取）无 patents/ 与 templates/ 目录，路径未核验 |
| `PFE` | `consumes` | unverified | （归档谱系豁免：判据谱系引用（性能目标须过 PFE 口径），非运行期依赖）garden-crosswalk/docs/跨线映射表.md「新线条目」：garden-device-briefs…PFE 拟合判据——未核验具体消费路径 |

**下游**（0）

（无）

**仓级证据**

- garden-device-briefs/README.md L63-L65：关联项目表
- garden-device-briefs/docs/复用矩阵.md

### garden-ecosystem

- 产线 `garden` ｜ 层 `tooling` ｜ 状态 `unverified` ｜ 🔒 归档
- 定位：离线优先的可审计可靠性/世界状态/证据/评测适配器（独立于 bloombloomgarden）；已归档只读
- 登记的关系类型：`archived_into`、`crosswalk`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `crosswalk` | verified | garden-ecosystem/README.md L143：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L7：固定提交 80aa4389c6f9 登记 garden-ecosystem 为五级科学证据谱系上游；docs/06-format-mapping.md 对应格式行（五级科学证据量表）——evidence-schema 已 verified consumes，双向声明成立 |

**下游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-registry` | `archived_into` | verified | garden-ecosystem/README.md L6：内容保留作历史追溯；最新有效版本见 garden-registry（指针声明）；garden-registry/docs/运营登记.md 34 仓状态表含 garden-ecosystem（行末：生态 \| complete）——承接方已实际登记该仓 |
| `evidence-schema` | `consumes` | verified | （归档谱系豁免：格式谱系：只采用五级枚举名与语义，不复制代码、不继承 mock 回执（UPSTREAM.md L7））evidence-schema/UPSTREAM.md L7：固定提交 80aa4389c6f9，实际读取范围与采用边界逐行登记；docs/06-format-mapping.md 对应格式行（五级科学证据量表） |
| `evidence-schema` | `crosswalk` | verified | garden-ecosystem/README.md L143：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L7：固定提交 80aa4389c6f9 登记 garden-ecosystem 为五级科学证据谱系上游；docs/06-format-mapping.md 对应格式行（五级科学证据量表）——evidence-schema 已 verified consumes，双向声明成立 |

**仓级证据**

- garden-ecosystem/README.md L5-L9：归档声明 +「独立于 bloombloomgarden 的 Python 标准库项目」
- garden-ecosystem/README.md L143：证据记录格式见 evidence-schema

### garden-enclosure

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `unverified`
- 定位：G1 复合封装便携存储样机：合成热源法迭代热结构 + 分级跌落 + 数据哈希校验
- 登记的关系类型：`consumes`、`crosswalk`

**上游**（4）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-forecast-null` | `consumes` | verified | garden-enclosure/README.md L58：关联项目「garden-forecast-null \| 预测基线」 |
| `garden-stage-gate` | `consumes` | verified | garden-enclosure/README.md L57：关联项目「garden-stage-gate \| 预注册模板来源」 |
| `garden-archive-decision` | `crosswalk` | verified | garden-enclosure/README.md L59「garden-archive-decision \| 选型上游」与 garden-archive-decision/README.md L61「garden-enclosure \| HAMR 采购验证工作包」——双向 README 关联项目表互提对方，crosswalk 成立 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：G1 合成热源解耦迭代「唯一贡献」行 |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-archive-decision` | `crosswalk` | verified | garden-enclosure/README.md L59「garden-archive-decision \| 选型上游」与 garden-archive-decision/README.md L61「garden-enclosure \| HAMR 采购验证工作包」——双向 README 关联项目表互提对方，crosswalk 成立 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：G1 合成热源解耦迭代「唯一贡献」行 |

**仓级证据**

- garden-enclosure/README.md L57-L59：关联项目表
- garden-enclosure/docs/复用矩阵.md

### garden-entropy-protocol

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：H1 忆阻器熵源/PUF 评估协议与判据（外协执行）
- 登记的关系类型：`crosswalk`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-vo2` | `crosswalk` | verified | garden-entropy-protocol/README.md L52：关联项目「garden-vo2 \| 莫特材料同族」（同族声明，无方向） |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-qsafe-edge` | `consumes` | verified | garden-qsafe-edge/README.md L61：关联项目「garden-entropy-protocol \| QRNG 上游判据」；docs/复用矩阵.md：H1 熵源协议（QRNG 上游判据） |
| `garden-vo2` | `crosswalk` | verified | garden-entropy-protocol/README.md L52：关联项目「garden-vo2 \| 莫特材料同族」（同族声明，无方向） |

**仓级证据**

- garden-entropy-protocol/README.md L52-L53：关联项目表
- garden-entropy-protocol/docs/复用矩阵.md

### garden-evidence-chain

- 产线 `garden` ｜ 层 `portal` ｜ 状态 `verified` ｜ 🔒 归档
- 定位：已合并至 garden-registry 的证据链仓（三仓 Jaccard=1.00 同构）；已归档只读
- 登记的关系类型：`archived_into`

**上游**（0）

（无）

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-registry` | `archived_into` | verified | 仓库描述：已合并至 garden-registry（三仓 Jaccard=1.00 同构，数据分析 2026-12-11）；garden-registry/README.md L33：garden-evidence-chain（已归档） |

**仓级证据**

- GitHub 仓库描述（2026-12-15 实取）：已合并至 garden-registry（三仓 Jaccard=1.00 同构，数据分析 2026-12-11）
- garden-registry/README.md L33：garden-evidence-chain（已归档）

### garden-fcf

- 产线 `garden` ｜ 层 `foundation` ｜ 状态 `unverified`
- 定位：J5 可证伪声明格式（FCF）统一 schema
- 登记的关系类型：`consumes`、`crosswalk`

**上游**（5）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-stage-gate` | `consumes` | verified | garden-fcf/README.md L55：关联项目「garden-stage-gate \| 预注册格式来源」；garden-fcf/docs/复用矩阵.md：G0 预注册模板 |
| `garden-benchmark` | `crosswalk` | unverified | garden-fcf/docs/复用矩阵.md：H2 measurement schema（同风格）——仅「同风格」引用，方向未核验；与 garden-benchmark consumes garden-sim2real 等边共存时按 crosswalk 处理 |
| `garden-claimcheck` | `crosswalk` | unverified | garden-claimcheck/README.md L71「garden-fcf \| claimcheck 字段内嵌」与 garden-fcf/docs/复用矩阵.md「I2 claimcheck 字段」——双向声明，方向未核验 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：J5 FCF 统一格式「唯一贡献」行 |
| `garden-survey` | `crosswalk` | unverified | garden-survey/README.md L65：关联项目「garden-fcf \| FCF schema」——方向未核验 |

**下游**（13）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `consumes` | verified | evidence-schema/README.md L323：关联项目「garden-fcf \| FCF schema 来源」 |
| `garden-contamination` | `consumes` | verified | garden-contamination/docs/复用矩阵.md：J5 FCF schema |
| `garden-demo` | `consumes` | verified | garden-demo/docs/端到端演示.md L71：全链路验证需 garden-fcf 校验器通过 |
| `garden-gatekeeper` | `consumes` | verified | garden-gatekeeper/README.md L53：关联项目「garden-fcf \| FCF schema」；garden-fcf/README.md L54：garden-gatekeeper 为「验收格式消费方」；garden-crosswalk/docs/跨线映射表.md 三：FCF 声明 G0,H2 → H9,H10 |
| `garden-meta-audit` | `consumes` | verified | garden-meta-audit/README.md L53：关联项目「garden-fcf \| FCF 迁移状态」；docs/复用矩阵.md：J5 FCF schema |
| `garden-null-registry` | `consumes` | verified | garden-null-registry/README.md L64：关联项目「garden-fcf \| FCF schema」；garden-fcf/README.md L53：garden-null-registry 为「登记格式消费方」；garden-crosswalk/docs/跨线映射表.md 三：FCF 声明 G0,H2 → H9,H10 |
| `garden-opt-baseline` | `consumes` | verified | garden-opt-baseline/docs/复用矩阵.md：J5 FCF schema |
| `garden-pipeline` | `consumes` | verified | garden-pipeline/tools/m_pipeline.py L13：fcf_schema 指向 raw.githubusercontent.com/yimeng2026/garden-fcf/main/schema/falsifiable-claim-v1.schema.json；README L51：关联项目「FCF 校验」 |
| `garden-sim2real` | `consumes` | verified | garden-sim2real/docs/复用矩阵.md：J5 FCF schema |
| `garden-benchmark` | `crosswalk` | unverified | garden-fcf/docs/复用矩阵.md：H2 measurement schema（同风格）——仅「同风格」引用，方向未核验；与 garden-benchmark consumes garden-sim2real 等边共存时按 crosswalk 处理 |
| `garden-claimcheck` | `crosswalk` | unverified | garden-claimcheck/README.md L71「garden-fcf \| claimcheck 字段内嵌」与 garden-fcf/docs/复用矩阵.md「I2 claimcheck 字段」——双向声明，方向未核验 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：J5 FCF 统一格式「唯一贡献」行 |
| `garden-survey` | `crosswalk` | unverified | garden-survey/README.md L65：关联项目「garden-fcf \| FCF schema」——方向未核验 |

**仓级证据**

- garden-fcf/README.md L53-L55：关联项目表
- garden-fcf/docs/复用矩阵.md

### garden-feasibility

- 产线 `garden` ｜ 层 `portal` ｜ 状态 `verified`
- 定位：N1 24 条线可行性评分矩阵（含新线评估）
- 登记的关系类型：`consumes`

**上游**（7）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-baserate` | `consumes` | verified | garden-feasibility/docs/复用矩阵.md：J1/J4 协议（复用对象编号→仓库映射取自 garden-index） |
| `garden-benchmark` | `consumes` | verified | garden-feasibility/docs/复用矩阵.md：H2 schema（复用对象编号→仓库映射取自 garden-index） |
| `garden-medfalsify` | `consumes` | verified | garden-feasibility/docs/复用矩阵.md：J1/J4 协议（复用对象编号→仓库映射取自 garden-index） |
| `garden-meta-audit` | `consumes` | verified | garden-feasibility/docs/复用矩阵.md：K4 审计（复用对象编号→仓库映射取自 garden-index） |
| `garden-null-registry` | `consumes` | verified | garden-feasibility/docs/复用矩阵.md：H9 登记（复用对象编号→仓库映射取自 garden-index） |
| `garden-stage-gate` | `consumes` | verified | garden-feasibility/docs/复用矩阵.md：G0 模板（复用对象编号→仓库映射取自 garden-index） |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：N1 可行性评分「唯一贡献」行 |

**下游**（21）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `ai-compute-audit` | `consumes` | verified | ai-compute-audit/README.md：来源 garden-feasibility scouting garden-feasibility 16 |
| `cave-slam-bench` | `consumes` | verified | cave-slam-bench/README.md：来源 garden-feasibility scouting garden-feasibility 03 |
| `cavegs-audit` | `consumes` | verified | cavegs-audit/README.md：来源 garden-feasibility scouting garden-feasibility 04 |
| `caveofdr-sim` | `consumes` | verified | caveofdr-sim/README.md：来源 garden-feasibility scouting garden-feasibility 02 |
| `cavewire` | `consumes` | verified | cavewire/README.md：来源 garden-feasibility scouting garden-feasibility 06 |
| `eda-coverage-audit` | `consumes` | verified | eda-coverage-audit/README.md：来源 garden-feasibility scouting garden-feasibility 17 |
| `evtol-cost-audit` | `consumes` | verified | evtol-cost-audit/README.md：来源 garden-feasibility scouting garden-feasibility 14 |
| `garden-cea` | `consumes` | verified | garden-cea/README.md L71：关联项目「garden-feasibility \| 可行性评分方法可复用于本线各迁移方案」；garden-feasibility/README.md L81：garden-cea 为「本仓评分方法的使用方」 |
| `hop-damping-sweep` | `consumes` | verified | hop-damping-sweep/README.md：来源 garden-feasibility scouting garden-feasibility 07 |
| `hoptether` | `consumes` | verified | hoptether/README.md：来源 garden-feasibility scouting garden-feasibility 01 |
| `hopto-audit` | `consumes` | verified | hopto-audit/README.md：来源 garden-feasibility scouting garden-feasibility 00 |
| `humanoid-joint-bench` | `consumes` | verified | humanoid-joint-bench/README.md：来源 garden-feasibility scouting garden-feasibility 09 |
| `hydrogen-lcoh` | `consumes` | verified | hydrogen-lcoh/README.md：来源 garden-feasibility scouting garden-feasibility 11 |
| `leo-constellation-audit` | `consumes` | verified | leo-constellation-audit/README.md：来源 garden-feasibility scouting garden-feasibility 15 |
| `medimaging-audit` | `consumes` | verified | medimaging-audit/README.md：来源 garden-feasibility scouting garden-feasibility 13 |
| `minilidar-supply-audit` | `consumes` | verified | minilidar-supply-audit/README.md：来源 garden-feasibility scouting garden-feasibility 05 |
| `research-os` | `consumes` | verified | research-os/METHOD.md §0 与 garden-feasibility/scouting/METHOD.md：E0–E4、G1–G4、R1–R4、三门评审、S1–S6 沿用 |
| `semi-equip-audit` | `consumes` | verified | semi-equip-audit/README.md：来源 garden-feasibility scouting garden-feasibility 08 |
| `solid-state-audit` | `consumes` | verified | solid-state-audit/README.md：来源 garden-feasibility scouting garden-feasibility 10 |
| `surgical-robot-audit` | `consumes` | verified | surgical-robot-audit/README.md：来源 garden-feasibility scouting garden-feasibility 12 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：N1 可行性评分「唯一贡献」行 |

**仓级证据**

- garden-feasibility/README.md L81-L83：关联项目表（新线评估记分）
- garden-feasibility/docs/复用矩阵.md

### garden-forecast-null

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：J2 预测类主张零模型协议
- 登记的关系类型：`consumes`

**上游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `consumes` | verified | garden-forecast-null/docs/复用矩阵.md：文档 VEA/SVA 案例（evidence-schema docs/23-30） |
| `garden-baserate` | `consumes` | verified | garden-forecast-null/README.md L52：关联项目「garden-baserate \| 基率披露强制」；garden-crosswalk/docs/跨线映射表.md 三：基率披露 J4 → J1, J2 |
| `garden-leakcheck` | `consumes` | verified | garden-forecast-null/README.md L51：关联项目「garden-leakcheck \| 泄露检查前置门」；garden-crosswalk/docs/跨线映射表.md 三：数据泄露判定 J3 → J2, K2 |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-cea` | `consumes` | verified | garden-cea/README.md L72：关联项目「garden-forecast-null \| 产能/成本预测主张须过零模型」；garden-forecast-null/README.md L53：garden-cea 为应用域；garden-crosswalk/docs/跨线映射表.md「新线条目」 |
| `garden-enclosure` | `consumes` | verified | garden-enclosure/README.md L58：关联项目「garden-forecast-null \| 预测基线」 |

**仓级证据**

- garden-forecast-null/README.md L51-L53：关联项目表
- garden-forecast-null/docs/复用矩阵.md

### garden-freecad-adapter

- 产线 `building` ｜ 层 `tooling` ｜ 状态 `unverified`
- 定位：FreeCAD-MCP 表面（MIT 上游 vendored）归入 garden adapter 族
- 登记的关系类型：（无）

**上游**（0）

（无）

**下游**（0）

（无）

**仓级证据**

- GitHub 仓库描述（2026-12-23 索引快照）

### garden-gatekeeper

- 产线 `garden` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：H10 代理模型五维验收自动化器
- 登记的关系类型：`consumes`

**上游**（12）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-benchmark` | `consumes` | verified | garden-stage-gate/docs/跨仓数据契约.md C3：仿真结果 → 验收（H2 / K3 → H10）；garden-crosswalk/docs/跨线映射表.md 二：C3 仿真→验收 H2, K3 → H10；garden-benchmark/README.md L60：关联项目「验收检查」 |
| `garden-fcf` | `consumes` | verified | garden-gatekeeper/README.md L53：关联项目「garden-fcf \| FCF schema」；garden-fcf/README.md L54：garden-gatekeeper 为「验收格式消费方」；garden-crosswalk/docs/跨线映射表.md 三：FCF 声明 G0,H2 → H9,H10 |
| `garden-sim2real` | `consumes` | verified | garden-stage-gate/docs/跨仓数据契约.md C3：仿真结果 → 验收（H2 / K3 → H10）；garden-crosswalk/docs/跨线映射表.md 二：C3 仿真→验收 H2, K3 → H10 |
| `garden-stage-gate` | `consumes` | verified | garden-gatekeeper/docs/复用矩阵.md：G0 五态判定；garden-stage-gate/README.md L57：关联项目「garden-gatekeeper \| 五维验收消费方」 |
| `garden-vo2` | `consumes` | verified | garden-gatekeeper/README.md L54：关联项目「garden-vo2 \| 验收对象」 |
| `PFE` | `consumes` | verified | （归档谱系豁免：方法谱系：五维表出处引用，非运行期依赖）garden-gatekeeper/docs/复用矩阵.md：PFE 五维表（原始出处，已归档仓） |
| `ria-instruments` | `consumes` | verified | garden-gatekeeper/docs/复用矩阵.md：ria-instruments 的 lib.py 回归自测模式（把已知失效模式写成断言） |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：H10 门禁 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-leakcheck` | `crosswalk` | unverified | garden-leakcheck/README.md L51「garden-gatekeeper \| 五维验收前置门」（本仓为验收前置门 → 流向 gatekeeper）与 docs/复用矩阵.md「gatekeeper 的对抗自测模式」（复用 gatekeeper → 反向）——同一仓内双向声明，按 crosswalk 处理 |
| `garden-opt-baseline` | `crosswalk` | unverified | garden-opt-baseline/docs/复用矩阵.md：H10 五维表——与 C3 契约方向（H2/K3 → H10）及 garden-sim2real consumes garden-opt-baseline 冲突，按双向声明处理 |
| `garden-pipeline` | `crosswalk` | unverified | garden-pipeline/README.md L53：关联项目「garden-gatekeeper \| 验收检查输出」——方向未核验（pipeline 未 import gatekeeper） |
| `garden-sim2real` | `crosswalk` | unverified | garden-sim2real/docs/复用矩阵.md：K3↔H10 适用域深化（复用 H10 五维表）——与 C3 契约方向（H2/K3 → H10）相反，按双向声明处理 |

**下游**（8）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-contamination` | `consumes` | verified | garden-contamination/docs/复用矩阵.md：H10 五维表 |
| `garden-meta-audit` | `consumes` | verified | garden-meta-audit/docs/复用矩阵.md：H10 五维表 |
| `garden-xai-falsify` | `consumes` | verified | garden-xai-falsify/README.md L47：关联项目「garden-gatekeeper \| 验收检查模式」 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：H10 门禁 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-leakcheck` | `crosswalk` | unverified | garden-leakcheck/README.md L51「garden-gatekeeper \| 五维验收前置门」（本仓为验收前置门 → 流向 gatekeeper）与 docs/复用矩阵.md「gatekeeper 的对抗自测模式」（复用 gatekeeper → 反向）——同一仓内双向声明，按 crosswalk 处理 |
| `garden-opt-baseline` | `crosswalk` | unverified | garden-opt-baseline/docs/复用矩阵.md：H10 五维表——与 C3 契约方向（H2/K3 → H10）及 garden-sim2real consumes garden-opt-baseline 冲突，按双向声明处理 |
| `garden-pipeline` | `crosswalk` | unverified | garden-pipeline/README.md L53：关联项目「garden-gatekeeper \| 验收检查输出」——方向未核验（pipeline 未 import gatekeeper） |
| `garden-sim2real` | `crosswalk` | unverified | garden-sim2real/docs/复用矩阵.md：K3↔H10 适用域深化（复用 H10 五维表）——与 C3 契约方向（H2/K3 → H10）相反，按双向声明处理 |

**仓级证据**

- garden-gatekeeper/README.md L53-L54：关联项目表
- garden-gatekeeper/docs/复用矩阵.md

### garden-imaging-audit

- 产线 `audit` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：J6 医学影像 AI 主张可证伪审计协议
- 登记的关系类型：`consumes`

**上游**（5）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `consumes` | verified | garden-imaging-audit/README.md L46：关联项目「evidence-schema \| 证据格式单一映射源」；docs/复用矩阵.md：证据格式、预注册判据模式（docs/32） |
| `garden-baserate` | `consumes` | verified | garden-imaging-audit/README.md L45：关联项目「garden-baserate \| 基率平原检查（SID-F8）」；docs/复用矩阵.md：基率平原（SID-F8） |
| `garden-leakcheck` | `consumes` | verified | garden-imaging-audit/README.md L44：关联项目「garden-leakcheck \| 数据泄露检查器（影像切片泄露同源）」；docs/复用矩阵.md：泄露检查思路 |
| `garden-medfalsify` | `consumes` | verified | garden-imaging-audit/README.md L42：关联项目「garden-medfalsify \| 母协议（J1 FLORA 模式的医学推广）」；docs/复用矩阵.md：复用 FLORA 模式、检索器骨架、预注册模板 |
| `garden-null-registry` | `consumes` | verified | garden-imaging-audit/README.md L43：关联项目「garden-null-registry \| null/负结果登记出口」；docs/复用矩阵.md：null-record-v1 schema |

**下游**（0）

（无）

**仓级证据**

- garden-imaging-audit/README.md L42-L46：关联项目表
- garden-imaging-audit/docs/复用矩阵.md：来源仓逐行复用表

### garden-index

- 产线 `garden` ｜ 层 `template` ｜ 状态 `verified`
- 定位：千界花园全花园目录（自动生成）：garden* 与 qianjie-garden 主题仓的入口表
- 登记的关系类型：（无）

**上游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `crosswalk` | verified | evidence-schema/README.md L324：关联项目「garden-index \| 目录交叉核对」 |
| `petro-index` | `crosswalk` | verified | petro-index/gen_index.py L1：从 repos.csv 生成 P 系目录（确定性，仿 garden-index）；README「关联」：garden-index（母法） |
| `yimeng2026` | `crosswalk` | verified | yimeng2026/README.md L88 与 garden-index/README.md：门户「全仓索引」与花园「全花园目录」为两套同源目录（均由 GitHub API 生成，收录口径不同） |

**下游**（4）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-meta-audit` | `consumes` | verified | garden-meta-audit/README.md L52：关联项目「garden-index \| 目录交叉核对」；garden-index/docs/dependency-graph.md L88：K4 -.-> IDX |
| `evidence-schema` | `crosswalk` | verified | evidence-schema/README.md L324：关联项目「garden-index \| 目录交叉核对」 |
| `petro-index` | `crosswalk` | verified | petro-index/gen_index.py L1：从 repos.csv 生成 P 系目录（确定性，仿 garden-index）；README「关联」：garden-index（母法） |
| `yimeng2026` | `crosswalk` | verified | yimeng2026/README.md L88 与 garden-index/README.md：门户「全仓索引」与花园「全花园目录」为两套同源目录（均由 GitHub API 生成，收录口径不同） |

**仓级证据**

- garden-index/tools/build_index.py L62-L73：按 garden 前缀 + qianjie-garden 主题收割并生成 INDEX.md
- garden-index/docs/dependency-graph.md：生态依赖图

### garden-leakcheck

- 产线 `garden` ｜ 层 `tooling` ｜ 状态 `unverified`
- 定位：J3 数据泄露检查器
- 登记的关系类型：`consumes`、`crosswalk`

**上游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-stage-gate` | `consumes` | verified | garden-leakcheck/docs/复用矩阵.md：G0 五态判定 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：J3 泄露 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-gatekeeper` | `crosswalk` | unverified | garden-leakcheck/README.md L51「garden-gatekeeper \| 五维验收前置门」（本仓为验收前置门 → 流向 gatekeeper）与 docs/复用矩阵.md「gatekeeper 的对抗自测模式」（复用 gatekeeper → 反向）——同一仓内双向声明，按 crosswalk 处理 |

**下游**（6）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-contamination` | `consumes` | verified | garden-crosswalk/docs/跨线映射表.md 三：数据泄露判定 J3 → J2, K2；garden-contamination/README.md L49：关联项目「garden-leakcheck \| 泄露检查同族」 |
| `garden-forecast-null` | `consumes` | verified | garden-forecast-null/README.md L51：关联项目「garden-leakcheck \| 泄露检查前置门」；garden-crosswalk/docs/跨线映射表.md 三：数据泄露判定 J3 → J2, K2 |
| `garden-imaging-audit` | `consumes` | verified | garden-imaging-audit/README.md L44：关联项目「garden-leakcheck \| 数据泄露检查器（影像切片泄露同源）」；docs/复用矩阵.md：泄露检查思路 |
| `garden-sindy-null` | `consumes` | verified | garden-sindy-null/README.md L49：关联项目「garden-leakcheck \| 数据可信前置门」 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：J3 泄露 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-gatekeeper` | `crosswalk` | unverified | garden-leakcheck/README.md L51「garden-gatekeeper \| 五维验收前置门」（本仓为验收前置门 → 流向 gatekeeper）与 docs/复用矩阵.md「gatekeeper 的对抗自测模式」（复用 gatekeeper → 反向）——同一仓内双向声明，按 crosswalk 处理 |

**仓级证据**

- garden-leakcheck/README.md L51-L52：关联项目表
- garden-leakcheck/docs/复用矩阵.md

### garden-matfalsify

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：I1 材料假设证伪流水线（FLORA 模式的材料推广）
- 登记的关系类型：`consumes`

**上游**（5）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `FLORA` | `consumes` | verified | （归档谱系豁免：模式谱系：FLORA 模式的领域推广，非运行期依赖）garden-matfalsify/docs/复用矩阵.md：FLORA 模式（假设—对照—证伪）；README L1：I1 材料假设证伪流水线（FLORA 模式的材料推广） |
| `garden-memristor` | `consumes` | verified | garden-matfalsify/README.md L52：关联项目「garden-memristor \| 统计方法学」 |
| `garden-stage-gate` | `consumes` | verified | garden-matfalsify/docs/复用矩阵.md：G0 数据纪律 |
| `garden-survey` | `consumes` | verified | garden-matfalsify/docs/复用矩阵.md：G5 否决项（参数可注入性） |
| `garden-vo2` | `crosswalk` | unverified | garden-vo2/README.md L67：关联项目「garden-matfalsify \| 材料假设零模型」——方向未核验 |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-null-registry` | `consumes` | verified | garden-null-registry/README.md L65：关联项目「garden-matfalsify \| null 来源」；garden-matfalsify/README.md L51：null 结果输出 |
| `garden-vo2` | `crosswalk` | unverified | garden-vo2/README.md L67：关联项目「garden-matfalsify \| 材料假设零模型」——方向未核验 |

**仓级证据**

- garden-matfalsify/README.md L51-L52：关联项目表
- garden-matfalsify/docs/复用矩阵.md

### garden-medfalsify

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `unverified`
- 定位：J1 医学主张证伪协议（FLORA 模式的医学推广）
- 登记的关系类型：`consumes`、`crosswalk`

**上游**（6）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `consumes` | verified | garden-medfalsify/docs/复用矩阵.md：medaudit/MCIA 线的主张↔证据配对纪律（evidence-schema docs/14-21） |
| `FLORA` | `consumes` | verified | （归档谱系豁免：模式谱系：FLORA 模式的领域推广，非运行期依赖）garden-medfalsify/docs/复用矩阵.md：FLORA 模式；README L1：J1 医学主张证伪协议（FLORA 模式的医学推广） |
| `garden-baserate` | `consumes` | verified | garden-medfalsify/README.md L49：关联项目「garden-baserate \| 基率披露强制」；garden-crosswalk/docs/跨线映射表.md 三：基率披露 J4 → J1, J2 |
| `garden-stage-gate` | `consumes` | verified | garden-medfalsify/docs/复用矩阵.md：G0 数据纪律 |
| `garden-cea` | `crosswalk` | unverified | garden-crosswalk/docs/跨线映射表.md「新线条目」：garden-cea…medfalsify 可审计其生物主张——能力声明；与 garden-cea consumes garden-feasibility、garden-feasibility consumes garden-medfalsify 构成三元环，按双向/待定声明处理 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：J1 医学 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |

**下游**（6）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-audit-live` | `consumes` | verified | garden-audit-live/README.md L72：关联项目「garden-medfalsify \| J1 协议」；docs/复用矩阵.md：J1/J4 协议 |
| `garden-feasibility` | `consumes` | verified | garden-feasibility/docs/复用矩阵.md：J1/J4 协议（复用对象编号→仓库映射取自 garden-index） |
| `garden-imaging-audit` | `consumes` | verified | garden-imaging-audit/README.md L42：关联项目「garden-medfalsify \| 母协议（J1 FLORA 模式的医学推广）」；docs/复用矩阵.md：复用 FLORA 模式、检索器骨架、预注册模板 |
| `garden-opendata-test` | `consumes` | verified | garden-opendata-test/docs/复用矩阵.md：J1/J4 协议 |
| `garden-cea` | `crosswalk` | unverified | garden-crosswalk/docs/跨线映射表.md「新线条目」：garden-cea…medfalsify 可审计其生物主张——能力声明；与 garden-cea consumes garden-feasibility、garden-feasibility consumes garden-medfalsify 构成三元环，按双向/待定声明处理 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：J1 医学 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |

**仓级证据**

- garden-medfalsify/README.md L48-L49：关联项目表
- garden-medfalsify/docs/复用矩阵.md

### garden-memristor

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `unverified`
- 定位：G3 氧化物忆阻器模拟突触：形成窗口→状态数→保持/读干扰→STDP 判据→阵列串扰
- 登记的关系类型：`crosswalk`

**上游**（4）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-benchmark` | `crosswalk` | verified | garden-memristor/README.md L55「garden-benchmark \| 仿真参数注入」与 garden-benchmark/README.md L59「garden-memristor \| 实测分布来源」——双向 README 关联项目表互提对方，crosswalk 成立 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：G3 忆阻器 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-nv-char` | `crosswalk` | verified | garden-memristor/README.md L56「garden-nv-char \| 表征服务」与 garden-nv-char/README.md L55「garden-memristor \| 表征对象」——双向 README 关联项目表互提对方，crosswalk 成立 |
| `garden-vo2` | `crosswalk` | verified | garden-vo2/README.md L65：关联项目「garden-memristor \| 统计方法学共享」（共享声明，无方向） |

**下游**（8）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-benchmark` | `consumes` | verified | garden-benchmark/README.md L59：关联项目「garden-memristor \| 实测分布来源」；garden-simulator/data/graph.json：G3 → H2（type=data） |
| `garden-matfalsify` | `consumes` | verified | garden-matfalsify/README.md L52：关联项目「garden-memristor \| 统计方法学」 |
| `garden-opt-baseline` | `consumes` | verified | garden-opt-baseline/README.md L50：关联项目「garden-memristor \| RL 主张对象」；garden-memristor/README.md L57：garden-opt-baseline 为「预算对齐对照」 |
| `garden-xai-falsify` | `consumes` | verified | garden-xai-falsify/README.md L48：关联项目「garden-memristor \| 器件解释对象」 |
| `garden-benchmark` | `crosswalk` | verified | garden-memristor/README.md L55「garden-benchmark \| 仿真参数注入」与 garden-benchmark/README.md L59「garden-memristor \| 实测分布来源」——双向 README 关联项目表互提对方，crosswalk 成立 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：G3 忆阻器 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-nv-char` | `crosswalk` | verified | garden-memristor/README.md L56「garden-nv-char \| 表征服务」与 garden-nv-char/README.md L55「garden-memristor \| 表征对象」——双向 README 关联项目表互提对方，crosswalk 成立 |
| `garden-vo2` | `crosswalk` | verified | garden-vo2/README.md L65：关联项目「garden-memristor \| 统计方法学共享」（共享声明，无方向） |

**仓级证据**

- garden-memristor/README.md L55-L57：关联项目表
- garden-memristor/docs/复用矩阵.md

### garden-meta-audit

- 产线 `garden` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：K4 元审计调度器（审计其自我审计）
- 登记的关系类型：`consumes`

**上游**（9）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-cases` | `consumes` | verified | garden-cases/README.md L68：关联项目「garden-meta-audit \| 元审计历史案例」；garden-index/docs/dependency-graph.md L94：CASES -.-> K4 |
| `garden-fcf` | `consumes` | verified | garden-meta-audit/README.md L53：关联项目「garden-fcf \| FCF 迁移状态」；docs/复用矩阵.md：J5 FCF schema |
| `garden-gatekeeper` | `consumes` | verified | garden-meta-audit/docs/复用矩阵.md：H10 五维表 |
| `garden-index` | `consumes` | verified | garden-meta-audit/README.md L52：关联项目「garden-index \| 目录交叉核对」；garden-index/docs/dependency-graph.md L88：K4 -.-> IDX |
| `garden-null-registry` | `consumes` | verified | garden-meta-audit/README.md L54：关联项目「garden-null-registry \| 台账一致性」；docs/复用矩阵.md：H9 登记 |
| `garden-stage-gate` | `consumes` | verified | garden-meta-audit/docs/复用矩阵.md：K4↔G0 纪律核查、G0 模板；garden-index/docs/dependency-graph.md L85：K4 -.-> G0（审计关系） |
| `sylva-compile-baseline` | `consumes` | verified | sylva-compile-baseline/README.md L137：关联项目「garden-meta-audit \| CI 审计对象」；garden-index/docs/dependency-graph.md L93：SCB -.-> K4 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：K4 元审计 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `ria-instruments` | `produces` | verified | ria-instruments/README.md L88：关联项目「garden-meta-audit \| 复算脚本服务对象」；garden-index/docs/dependency-graph.md L92：RI -.-> K4（审计关系） |

**下游**（5）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-audit-live` | `consumes` | verified | garden-audit-live/README.md L74：关联项目「garden-meta-audit \| K4 审计」；docs/复用矩阵.md：K4 审计 |
| `garden-demo` | `consumes` | verified | garden-demo/docs/端到端演示.md L51：garden-meta-audit → 检查 G3 ledger → 发现 EXP-01 行 verdict=未通过 |
| `garden-feasibility` | `consumes` | verified | garden-feasibility/docs/复用矩阵.md：K4 审计（复用对象编号→仓库映射取自 garden-index） |
| `garden-opendata-test` | `consumes` | verified | garden-opendata-test/docs/复用矩阵.md：K4 审计 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：K4 元审计 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |

**仓级证据**

- garden-meta-audit/README.md L52-L54：关联项目表
- garden-meta-audit/docs/复用矩阵.md

### garden-null-registry

- 产线 `garden` ｜ 层 `portal` ｜ 状态 `verified`
- 定位：H9 负结果与零模型公开登记库（null 条目 append-only）
- 登记的关系类型：`consumes`

**上游**（7）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `FLORA` | `consumes` | verified | （归档谱系豁免：模式谱系 + 首条种子条目来源，非运行期依赖）garden-null-registry/README.md L8：把 FLORA 的「假设—匹配随机零模型—判 null 锁死」做成跨领域公开登记系统；docs/复用矩阵.md：FLORA kill_when_no_gain 模式（首条种子条目来源） |
| `garden-fcf` | `consumes` | verified | garden-null-registry/README.md L64：关联项目「garden-fcf \| FCF schema」；garden-fcf/README.md L53：garden-null-registry 为「登记格式消费方」；garden-crosswalk/docs/跨线映射表.md 三：FCF 声明 G0,H2 → H9,H10 |
| `garden-matfalsify` | `consumes` | verified | garden-null-registry/README.md L65：关联项目「garden-matfalsify \| null 来源」；garden-matfalsify/README.md L51：null 结果输出 |
| `garden-sindy-null` | `consumes` | verified | garden-null-registry/README.md L66：关联项目「garden-sindy-null \| null 来源」；garden-sindy-null/README.md L48：null 结果输出 |
| `garden-stage-gate` | `consumes` | verified | garden-null-registry/README.md L63：关联项目「garden-stage-gate \| 预注册纪律」；docs/复用矩阵.md：G0 数据纪律（五态判定、哈希、研究阶段枚举） |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：H9 null 登记库「唯一贡献」行 |
| `flora-vcell-audit` | `produces` | verified | flora-vcell-audit/README.md L31：关联项目「garden-null-registry \| NR-2026-vcia-g1-null 登记」 |

**下游**（13）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-audit-live` | `consumes` | verified | garden-audit-live/README.md L71：关联项目「garden-null-registry \| H9 登记」；docs/复用矩阵.md：H9 登记 |
| `garden-cea` | `consumes` | verified | garden-cea/docs/复用矩阵.md：H9 登记 |
| `garden-contamination` | `consumes` | verified | garden-contamination/docs/复用矩阵.md：H9 登记 |
| `garden-demo` | `consumes` | verified | garden-demo/docs/端到端演示.md L31：第 4 步：登记 null（C2 契约 → garden-null-registry） |
| `garden-feasibility` | `consumes` | verified | garden-feasibility/docs/复用矩阵.md：H9 登记（复用对象编号→仓库映射取自 garden-index） |
| `garden-imaging-audit` | `consumes` | verified | garden-imaging-audit/README.md L43：关联项目「garden-null-registry \| null/负结果登记出口」；docs/复用矩阵.md：null-record-v1 schema |
| `garden-meta-audit` | `consumes` | verified | garden-meta-audit/README.md L54：关联项目「garden-null-registry \| 台账一致性」；docs/复用矩阵.md：H9 登记 |
| `garden-opendata-test` | `consumes` | verified | garden-opendata-test/docs/复用矩阵.md：H9 登记 |
| `garden-opt-baseline` | `consumes` | verified | garden-opt-baseline/docs/复用矩阵.md：H9 登记 |
| `garden-pipeline` | `consumes` | verified | garden-pipeline/tools/m_pipeline.py L14：null_registry 指向 github.com/yimeng2026/garden-null-registry；L69：判 null 时输出 H9 登记提示 |
| `garden-sim2real` | `consumes` | verified | garden-sim2real/docs/复用矩阵.md：H9 登记 |
| `urban-rural-cluster-sim` | `consumes` | verified | urban-rural-cluster-sim/README.md L61：关联项目「garden-null-registry \| 距离-收缩 null 登记（§近城）」 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：H9 null 登记库「唯一贡献」行 |

**仓级证据**

- garden-null-registry/README.md L8：把 FLORA 的判 null 模式做成跨领域公开登记系统
- garden-null-registry/README.md L63-L66：关联项目表

### garden-nv-char

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：G4 NV 量子辅助表征（服务线）：校准线→正向模型→伪影分离→不可测清单
- 登记的关系类型：（无）

**上游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：G4 NV 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-memristor` | `crosswalk` | verified | garden-memristor/README.md L56「garden-nv-char \| 表征服务」与 garden-nv-char/README.md L55「garden-memristor \| 表征对象」——双向 README 关联项目表互提对方，crosswalk 成立 |
| `garden-vo2` | `crosswalk` | verified | garden-vo2/README.md L66「garden-nv-char \| 表征服务」与 garden-nv-char/README.md L54「garden-vo2 \| 表征对象」——双向 README 关联项目表互提对方，crosswalk 成立 |

**下游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：G4 NV 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-memristor` | `crosswalk` | verified | garden-memristor/README.md L56「garden-nv-char \| 表征服务」与 garden-nv-char/README.md L55「garden-memristor \| 表征对象」——双向 README 关联项目表互提对方，crosswalk 成立 |
| `garden-vo2` | `crosswalk` | verified | garden-vo2/README.md L66「garden-nv-char \| 表征服务」与 garden-nv-char/README.md L54「garden-vo2 \| 表征对象」——双向 README 关联项目表互提对方，crosswalk 成立 |

**仓级证据**

- garden-nv-char/README.md L54-L55：关联项目表
- garden-nv-char/docs/复用矩阵.md

### garden-openbim-adapter

- 产线 `building` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：BIM-IR：一语义核 + 分层后端（IFC T0 / Revit API T1 / Speckle T2）+ 往返一致审计协议
- 登记的关系类型：`consumes`、`crosswalk`

**上游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `ai-revit-refactored` | `consumes` | verified | ai-revit-refactored/README.md L145：关联项目「garden-openbim-adapter \| Revit 侧对接的 IR/IFC 多后端层（T1 后端消费本仓 IR）」；garden-openbim-adapter/README.md L28：ai-revit-refactored 为「Revit 侧既有实现（T1 后端对接对象）」 |
| `evidence-schema` | `consumes` | verified | garden-openbim-adapter/README.md L30：关联项目「evidence-schema \| 判定五态口径」 |
| `score-universal-ir` | `crosswalk` | verified | garden-openbim-adapter/README.md L29：关联项目「score-universal-ir \| 规则即数据双向无损编解码的同构先例」；score-universal-ir/README.md L1147：同构先例应用 |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `score-universal-ir` | `crosswalk` | verified | garden-openbim-adapter/README.md L29：关联项目「score-universal-ir \| 规则即数据双向无损编解码的同构先例」；score-universal-ir/README.md L1147：同构先例应用 |

**仓级证据**

- garden-openbim-adapter/README.md L28-L31：关联项目表
- garden-registry/docs/真实链接图.md L151：回链 ai-revit-refactored 与 score-universal-ir（同构先例）

### garden-opendata-test

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：N2 公开数据零模型实测
- 登记的关系类型：`consumes`

**上游**（6）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-baserate` | `consumes` | verified | garden-opendata-test/docs/复用矩阵.md：J1/J4 协议 |
| `garden-benchmark` | `consumes` | verified | garden-opendata-test/docs/复用矩阵.md：H2 schema |
| `garden-medfalsify` | `consumes` | verified | garden-opendata-test/docs/复用矩阵.md：J1/J4 协议 |
| `garden-meta-audit` | `consumes` | verified | garden-opendata-test/docs/复用矩阵.md：K4 审计 |
| `garden-null-registry` | `consumes` | verified | garden-opendata-test/docs/复用矩阵.md：H9 登记 |
| `garden-stage-gate` | `consumes` | verified | garden-opendata-test/docs/复用矩阵.md：G0 模板 |

**下游**（0）

（无）

**仓级证据**

- garden-opendata-test/docs/复用矩阵.md：G0 模板 / H2 schema / H9 登记 / J1/J4 协议 / K4 审计
- GitHub 仓库描述（2026-12-15 实取）

### garden-opt-baseline

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `unverified`
- 定位：K1 优化/RL 主张的预算对齐对照协议
- 登记的关系类型：`consumes`、`crosswalk`

**上游**（5）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-fcf` | `consumes` | verified | garden-opt-baseline/docs/复用矩阵.md：J5 FCF schema |
| `garden-memristor` | `consumes` | verified | garden-opt-baseline/README.md L50：关联项目「garden-memristor \| RL 主张对象」；garden-memristor/README.md L57：garden-opt-baseline 为「预算对齐对照」 |
| `garden-null-registry` | `consumes` | verified | garden-opt-baseline/docs/复用矩阵.md：H9 登记 |
| `garden-stage-gate` | `consumes` | verified | garden-opt-baseline/docs/复用矩阵.md：G0 模板 |
| `garden-gatekeeper` | `crosswalk` | unverified | garden-opt-baseline/docs/复用矩阵.md：H10 五维表——与 C3 契约方向（H2/K3 → H10）及 garden-sim2real consumes garden-opt-baseline 冲突，按双向声明处理 |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-sim2real` | `consumes` | verified | garden-sim2real/README.md L50：关联项目「garden-opt-baseline \| 预算对齐上游」；garden-opt-baseline/README.md L49：garden-sim2real 为「差距量化下游」 |
| `garden-gatekeeper` | `crosswalk` | unverified | garden-opt-baseline/docs/复用矩阵.md：H10 五维表——与 C3 契约方向（H2/K3 → H10）及 garden-sim2real consumes garden-opt-baseline 冲突，按双向声明处理 |

**仓级证据**

- garden-opt-baseline/README.md L49-L50：关联项目表
- garden-opt-baseline/docs/复用矩阵.md

### garden-pipeline

- 产线 `garden` ｜ 层 `template` ｜ 状态 `unverified`
- 定位：M1 单命令证据流水线底座：预注册→实验→零模型→五态→null 登记→元审计
- 登记的关系类型：`consumes`、`crosswalk`

**上游**（4）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-fcf` | `consumes` | verified | garden-pipeline/tools/m_pipeline.py L13：fcf_schema 指向 raw.githubusercontent.com/yimeng2026/garden-fcf/main/schema/falsifiable-claim-v1.schema.json；README L51：关联项目「FCF 校验」 |
| `garden-null-registry` | `consumes` | verified | garden-pipeline/tools/m_pipeline.py L14：null_registry 指向 github.com/yimeng2026/garden-null-registry；L69：判 null 时输出 H9 登记提示 |
| `garden-stage-gate` | `consumes` | verified | garden-pipeline/tools/integration_test.py L1：跨仓集成测试，验证数据契约 C1-C5 的格式互操作性（契约定义见 garden-stage-gate/docs/跨仓数据契约.md） |
| `garden-gatekeeper` | `crosswalk` | unverified | garden-pipeline/README.md L53：关联项目「garden-gatekeeper \| 验收检查输出」——方向未核验（pipeline 未 import gatekeeper） |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-gatekeeper` | `crosswalk` | unverified | garden-pipeline/README.md L53：关联项目「garden-gatekeeper \| 验收检查输出」——方向未核验（pipeline 未 import gatekeeper） |

**仓级证据**

- garden-pipeline/README.md L51-L53：关联项目表
- garden-pipeline/tools/m_pipeline.py L13-L14：FCF schema / null_registry 指针
- garden-pipeline/tools/integration_test.py L1：验证数据契约 C1-C5 的格式互操作性

### garden-qsafe-edge

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：I3 量子安全边缘部署决策模型
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-archive-decision` | `consumes` | verified | garden-qsafe-edge/README.md L62：关联项目「garden-archive-decision \| 决策模式共享」；docs/复用矩阵.md：H11 决策模型模式（来源分级/置信区间） |
| `garden-entropy-protocol` | `consumes` | verified | garden-qsafe-edge/README.md L61：关联项目「garden-entropy-protocol \| QRNG 上游判据」；docs/复用矩阵.md：H1 熵源协议（QRNG 上游判据） |

**下游**（0）

（无）

**仓级证据**

- garden-qsafe-edge/README.md L61-L62：关联项目表
- garden-qsafe-edge/docs/复用矩阵.md

### garden-registry

- 产线 `garden` ｜ 层 `portal` ｜ 状态 `verified`
- 定位：花园运营登记：34 仓四态状态机、依赖需求、可开工判定（运营层真实数据源）
- 登记的关系类型：`crosswalk`

**上游**（16）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `FLORA` | `archived_into` | unverified | FLORA/README.md L6：内容保留作历史追溯；最新有效版本见 garden-registry（指针声明，未核验内容承接） |
| `frontier-breakthrough` | `archived_into` | unverified | frontier-breakthrough/README.md L6：内容保留作历史追溯；最新有效版本见 garden-registry（指针声明存在，但 garden-registry/docs/运营登记.md 34 仓状态表仅覆盖 garden-* 系列仓，未收录 frontier-breakthrough——承接范围不匹配，保留待后续核验） |
| `garden-ecosystem` | `archived_into` | verified | garden-ecosystem/README.md L6：内容保留作历史追溯；最新有效版本见 garden-registry（指针声明）；garden-registry/docs/运营登记.md 34 仓状态表含 garden-ecosystem（行末：生态 \| complete）——承接方已实际登记该仓 |
| `garden-evidence-chain` | `archived_into` | verified | 仓库描述：已合并至 garden-registry（三仓 Jaccard=1.00 同构，数据分析 2026-12-11）；garden-registry/README.md L33：garden-evidence-chain（已归档） |
| `garden-self-audit` | `archived_into` | verified | 仓库描述：已合并至 garden-registry（三仓 Jaccard=1.00 同构，数据分析 2026-12-11）；garden-registry/README.md L32：garden-self-audit（已归档） |
| `garden-widgets` | `archived_into` | unverified | garden-widgets/README.md L6：内容保留作历史追溯；最新有效版本见 garden-registry（指针声明存在，但 garden-registry 34 仓运营登记表仅覆盖活跃 garden-* 研究线仓，未收录 garden-widgets——承接范围不匹配，保留待后续核验） |
| `node-chwirut-holdout` | `archived_into` | unverified | node-chwirut-holdout/README.md L6：内容保留作历史追溯；最新有效版本见 garden-registry（指针声明，未核验内容承接） |
| `node-fatigue-surrogate` | `archived_into` | unverified | node-fatigue-surrogate/README.md L6：内容保留作历史追溯；最新有效版本见 garden-registry（指针声明，未核验内容承接） |
| `observer-method-gardener` | `archived_into` | unverified | observer-method-gardener/README.md L6：内容保留作历史追溯；最新有效版本见 garden-registry（指针声明，未核验内容承接） |
| `PFE` | `archived_into` | unverified | PFE/README.md L6：内容保留作历史追溯；最新有效版本见 garden-registry（指针声明，未核验内容承接） |
| `sylva-proven-corpus` | `archived_into` | unverified | sylva-proven-corpus/README.md L3：「最新有效版本见 garden-registry」（正确承接方）；原登记 TOE-SYLVA 为方向错误——本仓是 TOE-SYLVA 拆分的外置冷存（README L9-11：主仓瘦身 PR 后本仓为权威归档），非归档回 TOE-SYLVA；修正方向：garden-registry。承接范围待定（garden-registry 运营登记表未收录地基线仓） |
| `toe-verification` | `archived_into` | unverified | toe-verification/README.md L3：「最新有效版本见 garden-registry」（正确承接方）；原登记 TOE-SYLVA 为方向错误——本仓是 TOE-SYLVA 拆分的工具集（README L8：scripts/verification/sagemath_verification/audit/data），非归档回 TOE-SYLVA；修正方向：garden-registry。承接范围待定（garden-registry 运营登记表未收录地基线仓） |
| `petro-registry` | `crosswalk` | verified | petro-registry/README.md「一句话」「关联」：复用 garden-registry 列口径；关联 garden-registry（母法）；petro-registry/data/repos.csv 与 garden-registry/data/repos.csv 共用 out_links/in_links 等列口径（两仓均无代码，无运行期读取） |
| `TOE-SYLVA` | `crosswalk` | verified | garden-registry/README.md L82：TOE-SYLVA 旗舰 Zenodo DOI 登记行；garden-registry/evidence/anchors.json：commits 段登记 yimeng2026/TOE-SYLVA @ dfc8b037… 与 zenodo DOI 锚点 |
| `urban-rural-cluster-sim` | `crosswalk` | verified | urban-rural-cluster-sim/README.md L60：关联项目「garden-registry \| 运营登记与开工判定」（登记口径对齐，无产物消费） |
| `yimeng2026` | `crosswalk` | verified | yimeng2026/README.md L89、L238：门户登记 garden-registry 为运营登记入口；归档仓以 garden-registry 为最新有效版本指针 |

**下游**（5）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-simulator` | `consumes` | verified | garden-simulator/README.md L68：关联项目「garden-registry \| 运营登记」；garden-simulator/data/graph.json 节点 state（complete/open/waiting_data/waiting_external）与 garden-registry/docs/运营登记.md 四态状态表一致 |
| `petro-registry` | `crosswalk` | verified | petro-registry/README.md「一句话」「关联」：复用 garden-registry 列口径；关联 garden-registry（母法）；petro-registry/data/repos.csv 与 garden-registry/data/repos.csv 共用 out_links/in_links 等列口径（两仓均无代码，无运行期读取） |
| `TOE-SYLVA` | `crosswalk` | verified | garden-registry/README.md L82：TOE-SYLVA 旗舰 Zenodo DOI 登记行；garden-registry/evidence/anchors.json：commits 段登记 yimeng2026/TOE-SYLVA @ dfc8b037… 与 zenodo DOI 锚点 |
| `urban-rural-cluster-sim` | `crosswalk` | verified | urban-rural-cluster-sim/README.md L60：关联项目「garden-registry \| 运营登记与开工判定」（登记口径对齐，无产物消费） |
| `yimeng2026` | `crosswalk` | verified | yimeng2026/README.md L89、L238：门户登记 garden-registry 为运营登记入口；归档仓以 garden-registry 为最新有效版本指针 |

**仓级证据**

- garden-registry/docs/运营登记.md：34 仓状态表与汇总
- garden-registry/data/repos.csv、docs/真实链接图.md

### garden-self-audit

- 产线 `garden` ｜ 层 `tooling` ｜ 状态 `verified` ｜ 🔒 归档
- 定位：已合并至 garden-registry 的自我审计仓（三仓 Jaccard=1.00 同构）；已归档只读
- 登记的关系类型：`archived_into`

**上游**（0）

（无）

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-registry` | `archived_into` | verified | 仓库描述：已合并至 garden-registry（三仓 Jaccard=1.00 同构，数据分析 2026-12-11）；garden-registry/README.md L32：garden-self-audit（已归档） |

**仓级证据**

- GitHub 仓库描述（2026-12-15 实取）：已合并至 garden-registry（三仓 Jaccard=1.00 同构，数据分析 2026-12-11）
- garden-registry/README.md L32：garden-self-audit（已归档）

### garden-sim2real

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `unverified`
- 定位：K3 仿真器保真度与 sim-to-real 差距量化协议
- 登记的关系类型：`consumes`、`crosswalk`

**上游**（5）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-fcf` | `consumes` | verified | garden-sim2real/docs/复用矩阵.md：J5 FCF schema |
| `garden-null-registry` | `consumes` | verified | garden-sim2real/docs/复用矩阵.md：H9 登记 |
| `garden-opt-baseline` | `consumes` | verified | garden-sim2real/README.md L50：关联项目「garden-opt-baseline \| 预算对齐上游」；garden-opt-baseline/README.md L49：garden-sim2real 为「差距量化下游」 |
| `garden-stage-gate` | `consumes` | verified | garden-sim2real/docs/复用矩阵.md：G0 模板 |
| `garden-gatekeeper` | `crosswalk` | unverified | garden-sim2real/docs/复用矩阵.md：K3↔H10 适用域深化（复用 H10 五维表）——与 C3 契约方向（H2/K3 → H10）相反，按双向声明处理 |

**下游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-benchmark` | `consumes` | verified | garden-crosswalk/docs/跨线映射表.md「方法同构分组」：仿真-实测组 H2 benchmark / K3 sim2real——「H2 消费 K3 的输出」 |
| `garden-gatekeeper` | `consumes` | verified | garden-stage-gate/docs/跨仓数据契约.md C3：仿真结果 → 验收（H2 / K3 → H10）；garden-crosswalk/docs/跨线映射表.md 二：C3 仿真→验收 H2, K3 → H10 |
| `garden-gatekeeper` | `crosswalk` | unverified | garden-sim2real/docs/复用矩阵.md：K3↔H10 适用域深化（复用 H10 五维表）——与 C3 契约方向（H2/K3 → H10）相反，按双向声明处理 |

**仓级证据**

- garden-sim2real/README.md L49-L50：关联项目表
- garden-sim2real/docs/复用矩阵.md

### garden-simulator

- 产线 `garden` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：工程相互作用模拟器：把花园各线当节点，用依赖/契约/冗余/失效传播规则推导涌现结论
- 登记的关系类型：`consumes`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-registry` | `consumes` | verified | garden-simulator/README.md L68：关联项目「garden-registry \| 运营登记」；garden-simulator/data/graph.json 节点 state（complete/open/waiting_data/waiting_external）与 garden-registry/docs/运营登记.md 四态状态表一致 |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `urban-rural-cluster-sim` | `consumes` | verified | urban-rural-cluster-sim/README.md L59：关联项目「garden-simulator \| 模型/仿真引擎来源」；garden-simulator/README.md L69：urban-rural-cluster-sim 为「首个应用模型」 |

**仓级证据**

- garden-simulator/README.md L68-L70：关联项目表
- garden-simulator/data/graph.json：节点状态与 prereq/data/acceptance/sink/schema/audit 边

### garden-sindy-null

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：I6 符号回归（SINDy）代理数据零模型对照协议
- 登记的关系类型：`consumes`

**上游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-leakcheck` | `consumes` | verified | garden-sindy-null/README.md L49：关联项目「garden-leakcheck \| 数据可信前置门」 |
| `garden-stage-gate` | `consumes` | verified | garden-sindy-null/docs/复用矩阵.md：G0 数据纪律 |
| `garden-widgets` | `consumes` | verified | （归档谱系豁免：先例引用：跨域证据先例，非运行期依赖）garden-sindy-null/docs/复用矩阵.md：garden-widgets 的 PySINDy 跨域证据先例 |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-null-registry` | `consumes` | verified | garden-null-registry/README.md L66：关联项目「garden-sindy-null \| null 来源」；garden-sindy-null/README.md L48：null 结果输出 |

**仓级证据**

- garden-sindy-null/README.md L48-L49：关联项目表
- garden-sindy-null/docs/复用矩阵.md

### garden-stage-gate

- 产线 `garden` ｜ 层 `foundation` ｜ 状态 `unverified`
- 定位：G0 阶段门与数据纪律平台：预注册、阶段门评审、五态判定、append-only 台账，全部花园研究线的公共契约层
- 登记的关系类型：`consumes`、`crosswalk`

**上游**（5）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `FLORA` | `consumes` | unverified | （归档谱系豁免：方法谱系候选：复用矩阵登记为待定采纳，非运行期依赖）garden-stage-gate/docs/复用矩阵.md：FLORA（kill_when_no_gain / 多种子判 null / RestraintAdapter.audit()）——采纳方式「待定」；Agent 2026-12-16 实取：hash_on_acquisition.py 全 stdlib 无 import，无对 FLORA 的运行期/构建期代码依赖 |
| `PFE` | `consumes` | unverified | （归档谱系豁免：方法谱系候选：复用矩阵登记为待定采纳，非运行期依赖）garden-stage-gate/docs/复用矩阵.md：PFE（五维验收表、五态证据记录）——采纳方式「待定」；Agent 2026-12-16 实取：hash_on_acquisition.py 全 stdlib 无 import，无对 PFE 的运行期/构建期代码依赖 |
| `ria-instruments` | `consumes` | unverified | garden-stage-gate/docs/复用矩阵.md：yimeng2026/ria-instruments（lib.py 回归自测模式）——采纳方式标注为「待定（直接依赖/fork模板/只读参考）」；Agent 2026-12-16 实取：hash_on_acquisition.py 全 stdlib 无 import，无对 ria-instruments 的运行期代码依赖 |
| `evidence-schema` | `crosswalk` | unverified | garden-stage-gate/docs/复用矩阵.md：yimeng2026/evidence-schema（provenance 四元组、generate-don't-author、写后回读断言）——采纳方式标注为「待定（直接依赖/fork模板/只读参考）」；Agent 2026-12-16 实取：无直接 import evidence-schema；与 evidence-schema consumes garden-fcf、garden-fcf consumes garden-stage-gate 构成三元环，crosswalk 方向待定 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：G0 预注册锁定机制「唯一贡献」行 |

**下游**（25）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-audit-live` | `consumes` | verified | garden-audit-live/README.md L69：关联项目「garden-stage-gate \| G0 模板」；docs/复用矩阵.md：G0 模板 |
| `garden-baserate` | `consumes` | verified | garden-baserate/docs/复用矩阵.md：G0 五态判定 |
| `garden-benchmark` | `consumes` | verified | garden-benchmark/docs/复用矩阵.md：G0 数据纪律 |
| `garden-cea` | `consumes` | verified | garden-cea/docs/复用矩阵.md：G0 数据纪律 |
| `garden-claimcheck` | `consumes` | verified | garden-claimcheck/docs/复用矩阵.md：G0 五态判定 |
| `garden-contamination` | `consumes` | verified | garden-contamination/docs/复用矩阵.md：G0 模板 |
| `garden-enclosure` | `consumes` | verified | garden-enclosure/README.md L57：关联项目「garden-stage-gate \| 预注册模板来源」 |
| `garden-fcf` | `consumes` | verified | garden-fcf/README.md L55：关联项目「garden-stage-gate \| 预注册格式来源」；garden-fcf/docs/复用矩阵.md：G0 预注册模板 |
| `garden-feasibility` | `consumes` | verified | garden-feasibility/docs/复用矩阵.md：G0 模板（复用对象编号→仓库映射取自 garden-index） |
| `garden-gatekeeper` | `consumes` | verified | garden-gatekeeper/docs/复用矩阵.md：G0 五态判定；garden-stage-gate/README.md L57：关联项目「garden-gatekeeper \| 五维验收消费方」 |
| `garden-leakcheck` | `consumes` | verified | garden-leakcheck/docs/复用矩阵.md：G0 五态判定 |
| `garden-matfalsify` | `consumes` | verified | garden-matfalsify/docs/复用矩阵.md：G0 数据纪律 |
| `garden-medfalsify` | `consumes` | verified | garden-medfalsify/docs/复用矩阵.md：G0 数据纪律 |
| `garden-meta-audit` | `consumes` | verified | garden-meta-audit/docs/复用矩阵.md：K4↔G0 纪律核查、G0 模板；garden-index/docs/dependency-graph.md L85：K4 -.-> G0（审计关系） |
| `garden-null-registry` | `consumes` | verified | garden-null-registry/README.md L63：关联项目「garden-stage-gate \| 预注册纪律」；docs/复用矩阵.md：G0 数据纪律（五态判定、哈希、研究阶段枚举） |
| `garden-opendata-test` | `consumes` | verified | garden-opendata-test/docs/复用矩阵.md：G0 模板 |
| `garden-opt-baseline` | `consumes` | verified | garden-opt-baseline/docs/复用矩阵.md：G0 模板 |
| `garden-pipeline` | `consumes` | verified | garden-pipeline/tools/integration_test.py L1：跨仓集成测试，验证数据契约 C1-C5 的格式互操作性（契约定义见 garden-stage-gate/docs/跨仓数据契约.md） |
| `garden-sim2real` | `consumes` | verified | garden-sim2real/docs/复用矩阵.md：G0 模板 |
| `garden-sindy-null` | `consumes` | verified | garden-sindy-null/docs/复用矩阵.md：G0 数据纪律 |
| `garden-templates` | `consumes` | verified | garden-templates/docs/领域模板说明.md：每个领域模板包含「数据纪律（继承 G0）」 |
| `research-os` | `consumes` | verified | research-os/METHOD.md §0：预注册、阶段门、五态判定、append-only 台账沿用 |
| `evidence-schema` | `crosswalk` | unverified | garden-stage-gate/docs/复用矩阵.md：yimeng2026/evidence-schema（provenance 四元组、generate-don't-author、写后回读断言）——采纳方式标注为「待定（直接依赖/fork模板/只读参考）」；Agent 2026-12-16 实取：无直接 import evidence-schema；与 evidence-schema consumes garden-fcf、garden-fcf consumes garden-stage-gate 构成三元环，crosswalk 方向待定 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 四、分工矩阵：G0 预注册锁定机制「唯一贡献」行 |
| `garden-demo` | `depends_on` | verified | garden-demo/README.md L14：依赖——C1-C5 契约见 garden-stage-gate |

**仓级证据**

- garden-stage-gate/README.md L55-L58：关联项目表
- garden-stage-gate/docs/跨仓数据契约.md：C1-C5 契约定义

### garden-survey

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `unverified`
- 定位：G5 前沿与开源复用调研：复用矩阵唯一权威源、GitHub 采纳清单、20 篇前沿论文跟踪
- 登记的关系类型：`consumes`、`crosswalk`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-widgets` | `consumes` | verified | （归档谱系豁免：先例引用：跨域证据先例，非运行期依赖）garden-survey/docs/复用矩阵.md：PubChem/RDKit（garden-widgets 已有跨域证据先例） |
| `garden-fcf` | `crosswalk` | unverified | garden-survey/README.md L65：关联项目「garden-fcf \| FCF schema」——方向未核验 |

**下游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-benchmark` | `consumes` | verified | garden-benchmark/docs/复用矩阵.md：G5 复用矩阵（否决项来源） |
| `garden-matfalsify` | `consumes` | verified | garden-matfalsify/docs/复用矩阵.md：G5 否决项（参数可注入性） |
| `garden-fcf` | `crosswalk` | unverified | garden-survey/README.md L65：关联项目「garden-fcf \| FCF schema」——方向未核验 |

**仓级证据**

- garden-survey/docs/复用矩阵.md「归口说明」：本文件为唯一权威源，G0–G4 各仓为其本线视图
- garden-survey/README.md L65-L66：关联项目表

### garden-templates

- 产线 `garden` ｜ 层 `template` ｜ 状态 `verified`
- 定位：领域模板包：材料/器件/AI/审计四大领域可 fork 全套模板（当前仅 docs，模板目录未落盘）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-stage-gate` | `consumes` | verified | garden-templates/docs/领域模板说明.md：每个领域模板包含「数据纪律（继承 G0）」 |
| `petro-templates` | `crosswalk` | unverified | petro-templates/README.md「关联」：母法 garden-templates；「一句话」：garden 第 5 领域「能源与化工」——但 garden-templates 仓库树（2026-12-15 实取）无 templates/ 目录，母法内容未核验 |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-device-briefs` | `consumes` | unverified | garden-device-briefs/README.md L63：关联项目「garden-templates \| 专利/领域模板来源」；docs/复用矩阵.md：模板来源 garden-templates patents/——但 garden-templates 仓库树（2026-12-15 实取）无 patents/ 与 templates/ 目录，路径未核验 |
| `petro-templates` | `crosswalk` | unverified | petro-templates/README.md「关联」：母法 garden-templates；「一句话」：garden 第 5 领域「能源与化工」——但 garden-templates 仓库树（2026-12-15 实取）无 templates/ 目录，母法内容未核验 |

**仓级证据**

- garden-templates/docs/领域模板说明.md：四个领域模板包与「数据纪律（继承 G0）」
- garden-templates 仓库树（2026-12-15 实取）无 templates/ 与 patents/ 目录

### garden-vo2

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `unverified`
- 定位：G2 VO₂ 动态开关：电触发 vs 热触发三项判别
- 登记的关系类型：`crosswalk`

**上游**（5）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：G2 VO₂ 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-entropy-protocol` | `crosswalk` | verified | garden-entropy-protocol/README.md L52：关联项目「garden-vo2 \| 莫特材料同族」（同族声明，无方向） |
| `garden-matfalsify` | `crosswalk` | unverified | garden-vo2/README.md L67：关联项目「garden-matfalsify \| 材料假设零模型」——方向未核验 |
| `garden-memristor` | `crosswalk` | verified | garden-vo2/README.md L65：关联项目「garden-memristor \| 统计方法学共享」（共享声明，无方向） |
| `garden-nv-char` | `crosswalk` | verified | garden-vo2/README.md L66「garden-nv-char \| 表征服务」与 garden-nv-char/README.md L54「garden-vo2 \| 表征对象」——双向 README 关联项目表互提对方，crosswalk 成立 |

**下游**（6）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-gatekeeper` | `consumes` | verified | garden-gatekeeper/README.md L54：关联项目「garden-vo2 \| 验收对象」 |
| `garden-crosswalk` | `crosswalk` | verified | garden-crosswalk/docs/跨线映射表.md 一、失效模式映射：G2 VO₂ 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `garden-entropy-protocol` | `crosswalk` | verified | garden-entropy-protocol/README.md L52：关联项目「garden-vo2 \| 莫特材料同族」（同族声明，无方向） |
| `garden-matfalsify` | `crosswalk` | unverified | garden-vo2/README.md L67：关联项目「garden-matfalsify \| 材料假设零模型」——方向未核验 |
| `garden-memristor` | `crosswalk` | verified | garden-vo2/README.md L65：关联项目「garden-memristor \| 统计方法学共享」（共享声明，无方向） |
| `garden-nv-char` | `crosswalk` | verified | garden-vo2/README.md L66「garden-nv-char \| 表征服务」与 garden-nv-char/README.md L54「garden-vo2 \| 表征对象」——双向 README 关联项目表互提对方，crosswalk 成立 |

**仓级证据**

- garden-vo2/README.md L65-L67：关联项目表
- garden-vo2/docs/复用矩阵.md

### garden-widgets

- 产线 `garden` ｜ 层 `tooling` ｜ 状态 `unverified` ｜ 🔒 归档
- 定位：可审计研究组件与静态证据快照（law package schema 持有方）；已归档只读
- 登记的关系类型：`archived_into`、`crosswalk`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `crosswalk` | verified | garden-widgets/README.md L121：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L10：固定提交 a90b162f9ac3 登记 garden-widgets 为 SHA-256 快照字段上游；docs/06-format-mapping.md 对应格式行——evidence-schema 已 verified consumes，双向声明成立 |

**下游**（6）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-registry` | `archived_into` | unverified | garden-widgets/README.md L6：内容保留作历史追溯；最新有效版本见 garden-registry（指针声明存在，但 garden-registry 34 仓运营登记表仅覆盖活跃 garden-* 研究线仓，未收录 garden-widgets——承接范围不匹配，保留待后续核验） |
| `bloom-scores` | `consumes` | verified | （归档谱系豁免：展示层先例引用，非运行期依赖）garden-crosswalk/docs/跨线映射表.md「新线条目」：bloom-scores…widgets 展示层 |
| `evidence-schema` | `consumes` | verified | （归档谱系豁免：格式谱系：只采用快照字段名，不复制快照数据、不沿用未声明规范化算法的哈希（UPSTREAM.md L10））evidence-schema/UPSTREAM.md L10：固定提交 a90b162f9ac3，实际读取范围与采用边界逐行登记；docs/06-format-mapping.md 对应格式行（SHA-256 快照字段） |
| `garden-sindy-null` | `consumes` | verified | （归档谱系豁免：先例引用：跨域证据先例，非运行期依赖）garden-sindy-null/docs/复用矩阵.md：garden-widgets 的 PySINDy 跨域证据先例 |
| `garden-survey` | `consumes` | verified | （归档谱系豁免：先例引用：跨域证据先例，非运行期依赖）garden-survey/docs/复用矩阵.md：PubChem/RDKit（garden-widgets 已有跨域证据先例） |
| `evidence-schema` | `crosswalk` | verified | garden-widgets/README.md L121：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L10：固定提交 a90b162f9ac3 登记 garden-widgets 为 SHA-256 快照字段上游；docs/06-format-mapping.md 对应格式行——evidence-schema 已 verified consumes，双向声明成立 |

**仓级证据**

- garden-widgets/README.md L5-L9：归档声明 + 组件/快照定位
- garden-widgets/README.md L121：证据记录格式见 evidence-schema

### garden-xai-falsify

- 产线 `garden` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：M3 SHAP/LIME 等解释方法的忠实性检验
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-gatekeeper` | `consumes` | verified | garden-xai-falsify/README.md L47：关联项目「garden-gatekeeper \| 验收检查模式」 |
| `garden-memristor` | `consumes` | verified | garden-xai-falsify/README.md L48：关联项目「garden-memristor \| 器件解释对象」 |

**下游**（0）

（无）

**仓级证据**

- garden-xai-falsify/README.md L47-L48：关联项目表
- garden-xai-falsify/docs/复用矩阵.md

### genome-evolution-platform

- 产线 `drug` ｜ 层 `vertical` ｜ 状态 `unverified`
- 定位：跨物种基因组演化研究平台，桥接 ctdna-modeling 聚合结论
- 登记的关系类型：（无）

**上游**（0）

（无）

**下游**（0）

（无）

**仓级证据**

- GitHub 仓库描述（2026-12-23 索引快照）

### heng

- 产线 `ops` ｜ 层 `template` ｜ 状态 `unverified`
- 定位：Heng 研究编译器 v0.1：证据中心研究单元 → 规范化产物
- 登记的关系类型：（无）

**上游**（0）

（无）

**下游**（0）

（无）

**仓级证据**

- GitHub 仓库描述（2026-12-23 索引快照）

### hop-damping-sweep

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：07 跳跃 slack 减振扫参（执行线，garden-feasibility 07）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | hop-damping-sweep/README.md：来源 garden-feasibility scouting garden-feasibility 07 |
| `research-os` | `consumes` | verified | hop-damping-sweep/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- hop-damping-sweep/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 07 execution 字段登记

### hoptether

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：01 系留跳跃：摆振仿真 360 格点 + 外协五件套（执行线，garden-feasibility 01）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | hoptether/README.md：来源 garden-feasibility scouting garden-feasibility 01 |
| `research-os` | `consumes` | verified | hoptether/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- hoptether/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 01 execution 字段登记

### hopto-audit

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：00 HopTo 场景外推审计（执行线，garden-feasibility 00）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | hopto-audit/README.md：来源 garden-feasibility scouting garden-feasibility 00 |
| `research-os` | `consumes` | verified | hopto-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- hopto-audit/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 00 execution 字段登记

### humanoid-joint-bench

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：09 人形关节力矩密度口径审计（执行线，garden-feasibility 09）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | humanoid-joint-bench/README.md：来源 garden-feasibility scouting garden-feasibility 09 |
| `research-os` | `consumes` | verified | humanoid-joint-bench/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- humanoid-joint-bench/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 09 execution 字段登记

### hydrogen-lcoh

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：11 绿氢 LCOH 统一模型（执行线，garden-feasibility 11）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | hydrogen-lcoh/README.md：来源 garden-feasibility scouting garden-feasibility 11 |
| `research-os` | `consumes` | verified | hydrogen-lcoh/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- hydrogen-lcoh/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 11 execution 字段登记

### leo-constellation-audit

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：15 低轨星座核数对账（执行线，garden-feasibility 15）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | leo-constellation-audit/README.md：来源 garden-feasibility scouting garden-feasibility 15 |
| `research-os` | `consumes` | verified | leo-constellation-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- leo-constellation-audit/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 15 execution 字段登记

### materials-ria-audit

- 产线 `audit` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：RIA 材料科学主张与 GitHub 仓审计；L0 已验证锚点图谱权威源（registry/anchors.json、criteria.json）
- 登记的关系类型：`consumes`、`depends_on`

**上游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `consumes` | verified | materials-ria-audit/README.md L6：继承自 evidence-schema 的 8 条判据（ANCHOR / HEADLINE / BENCHLEAK / ENDPOINT / LICENSE / COUNTERFACTUAL / REGSTATUS / MODELTRANSPARENCY），新增 2 条面向材料 |
| `TOE-SYLVA` | `consumes` | verified | materials-ria-audit/README.md L3：把 TOE-SYLVA 形式化审计中提炼的「替身对象/前提偷渡」教训外推到材料榜单与超导主张；L10：RIA-J-SHADOWDEF 判据案例 TOE-SYLVA riemannZeta |
| `ria-lint` | `depends_on` | verified | materials-ria-audit/README.md L24、L32、L71：pip install "ria-lint==0.5.0"；claims_check.py 判据逻辑已委托给 ria-lint（本仓保留材料案例夹具/权威图谱/criteria 维护） |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `mirror` | verified | evidence-schema/README.md L296-L304：registry/anchors.json 为派生镜像，由 tools/sync_anchors.py 从 materials-ria-audit 同步，绝不手改 verified |
| `ria-lint` | `mirror` | verified | ria-lint/scripts/sync_anchor.py L21-L24：RAW = materials-ria-audit/main/registry/anchors.json 与 criteria.json；L38 mirror_of；L46「派生镜像，勿手改。权威源 materials-ria-audit」 |

**仓级证据**

- materials-ria-audit/README.md L3-L10：定位与判据继承
- materials-ria-audit/README.md L47-L56：L0 锚点图谱与对外接口

### medimaging-audit

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：13 能谱 CT 测量链基准（执行线，garden-feasibility 13）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | medimaging-audit/README.md：来源 garden-feasibility scouting garden-feasibility 13 |
| `research-os` | `consumes` | verified | medimaging-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- medimaging-audit/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 13 execution 字段登记

### minilidar-supply-audit

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：05 微小型雷达供应链三硬约束（执行线，garden-feasibility 05）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | minilidar-supply-audit/README.md：来源 garden-feasibility scouting garden-feasibility 05 |
| `research-os` | `consumes` | verified | minilidar-supply-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- minilidar-supply-audit/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 05 execution 字段登记

### njmu-literature

- 产线 `drug` ｜ 层 `vertical` ｜ 状态 `unverified`
- 定位：南京医科大学及康达学院文献研究：师资名册、论文元数据与开放获取索引
- 登记的关系类型：（无）

**上游**（0）

（无）

**下游**（0）

（无）

**仓级证据**

- GitHub 仓库描述（2026-12-23 索引快照）

### node-chwirut-holdout

- 产线 `node` ｜ 层 `vertical` ｜ 状态 `unverified` ｜ 🔒 归档
- 定位：SID 生态 L2 真数据金标准节点：NIST Chwirut2 留出协议独立复现；已归档只读
- 登记的关系类型：`archived_into`、`crosswalk`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `crosswalk` | unverified | node-chwirut-holdout/README.md L58：node-registry-entry.json — 并入 evidence-schema registry 脊柱的条目（是否已并入未核验，按口径对齐登记） |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-registry` | `archived_into` | unverified | node-chwirut-holdout/README.md L6：内容保留作历史追溯；最新有效版本见 garden-registry（指针声明，未核验内容承接） |
| `evidence-schema` | `crosswalk` | unverified | node-chwirut-holdout/README.md L58：node-registry-entry.json — 并入 evidence-schema registry 脊柱的条目（是否已并入未核验，按口径对齐登记） |

**仓级证据**

- node-chwirut-holdout/README.md L5-L9：归档声明 + 金标准节点定位
- node-chwirut-holdout/README.md L58：node-registry-entry.json 并入 evidence-schema registry 脊柱

### node-fatigue-surrogate

- 产线 `node` ｜ 层 `vertical` ｜ 状态 `unverified` ｜ 🔒 归档
- 定位：SID v2 首个 L2 工程域金标准节点：结构疲劳寿命 surrogate 可复算验证；已归档只读
- 登记的关系类型：`archived_into`、`crosswalk`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `crosswalk` | unverified | node-fatigue-surrogate/README.md L33-L36：追加 registry 条目，字段对齐 evidence-schema: schemas/evidence-record，可直接并入 registry/incompleteness-breakpoints.json（是否已并入未核验，按口径对齐登记） |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-registry` | `archived_into` | unverified | node-fatigue-surrogate/README.md L6：内容保留作历史追溯；最新有效版本见 garden-registry（指针声明，未核验内容承接） |
| `evidence-schema` | `crosswalk` | unverified | node-fatigue-surrogate/README.md L33-L36：追加 registry 条目，字段对齐 evidence-schema: schemas/evidence-record，可直接并入 registry/incompleteness-breakpoints.json（是否已并入未核验，按口径对齐登记） |

**仓级证据**

- node-fatigue-surrogate/README.md L5-L9：归档声明 + 金标准节点定位
- node-fatigue-surrogate/README.md L33-L36：追加 registry 条目并入 evidence-schema 脊柱

### observer-method-gardener

- 产线 `garden` ｜ 层 `tooling` ｜ 状态 `unverified` ｜ 🔒 归档
- 定位：开放方法卡包（49 张方法卡）与证据边界测试；已归档只读
- 登记的关系类型：`archived_into`、`crosswalk`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `crosswalk` | verified | observer-method-gardener/README.md L113：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L9：固定提交 08c9c83007cb 登记 observer-method-gardener 为六维分评上游；docs/06-format-mapping.md 对应格式行——evidence-schema 已 verified consumes，双向声明成立 |

**下游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-registry` | `archived_into` | unverified | observer-method-gardener/README.md L6：内容保留作历史追溯；最新有效版本见 garden-registry（指针声明，未核验内容承接） |
| `evidence-schema` | `consumes` | verified | （归档谱系豁免：格式谱系：只采用六维名称与结构，不复制审计结论（UPSTREAM.md L9））evidence-schema/UPSTREAM.md L9：固定提交 08c9c83007cb，实际读取范围与采用边界逐行登记；docs/06-format-mapping.md 对应格式行（六维分评） |
| `evidence-schema` | `crosswalk` | verified | observer-method-gardener/README.md L113：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L9：固定提交 08c9c83007cb 登记 observer-method-gardener 为六维分评上游；docs/06-format-mapping.md 对应格式行——evidence-schema 已 verified consumes，双向声明成立 |

**仓级证据**

- observer-method-gardener/README.md L5-L9：归档声明 + 方法卡包定位
- observer-method-gardener/README.md L113：证据记录格式见 evidence-schema

### onefact

- 产线 `ai` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：API 契约单一事实源：同源编译 SDK/测试/changelog，semver 门禁，可复现胶囊
- 登记的关系类型：`depends_on`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `ai-capsule` | `depends_on` | verified | onefact/README.md L30、L198：snapshot 复用 ai-capsule 内核；L205：PYTHONPATH=/path/to/ai-capsule python -m capsule.cli replay；L228：胶囊功能需 ai-capsule 内核 |

**下游**（0）

（无）

**仓级证据**

- onefact/README.md L30、L198、L205、L228：snapshot 复用 ai-capsule 内核；胶囊功能需 ai-capsule
- onefact/action.yml：CI 入口

### other-med-literature

- 产线 `drug` ｜ 层 `vertical` ｜ 状态 `unverified`
- 定位：全国其他医学院校文献研究：师资名册、论文元数据、开放获取索引与批判
- 登记的关系类型：（无）

**上游**（0）

（无）

**下游**（0）

（无）

**仓级证据**

- GitHub 仓库描述（2026-12-23 索引快照）

### petro-bio-platform

- 产线 `petro` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：糖/呋喃/油脂平台分子 PLA/PHA/FDCA/HMF 基准
- 登记的关系类型：`consumes`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-templates` | `consumes` | verified | petro-bio-platform 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |

**下游**（0）

（无）

**仓级证据**

- petro-registry/data/repos.csv：tier/kind/axis/purpose/state 登记行
- petro-crosswalk/docs/跨线映射表.md：失效模式映射列或数据流映射行

### petro-co2-utilization

- 产线 `petro` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：CO2→甲醇/C2+ 醇/烯烃 开放数据 + 统一测试标准 + TEA
- 登记的关系类型：`consumes`、`produces`

**上游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-templates` | `consumes` | verified | petro-co2-utilization 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：co2-util 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-plastic-recycling` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P3：plastic-recy → co2-util（碳流守恒闭合） |

**下游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：co2-util 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-ptx-modeling` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P1：green-h2-nh3,co2-util,mda → saf,ptx（统一 C1 口径） |
| `petro-saf` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P1：green-h2-nh3,co2-util,mda → saf,ptx（统一 C1 口径） |

**仓级证据**

- petro-registry/data/repos.csv：tier/kind/axis/purpose/state 登记行
- petro-crosswalk/docs/跨线映射表.md：失效模式映射列或数据流映射行

### petro-crosswalk

- 产线 `petro` ｜ 层 `portal` ｜ 状态 `unverified`
- 定位：P 系跨线连接层：六轴×多平台×产品映射 + SID-F* 失效模式表
- 登记的关系类型：`crosswalk`

**上游**（14）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-crosswalk` | `crosswalk` | verified | petro-crosswalk/README.md「关联」：garden-crosswalk（母法）；docs/跨线映射表.md 四：与 garden-crosswalk 同构，可被集成测试验证 |
| `petro-co2-utilization` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：co2-util 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-dac-cu` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：dac-cu 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-geothermal` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射：geothermal 出现在来源→去向行 |
| `petro-green-h2-nh3` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射：green-h2-nh3 出现在来源→去向行 |
| `petro-lignin-aromatics` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：lignin-arom 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-mda` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：mda 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-mes-photosynthesis` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：mes-photo 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-metal-fuel` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：metal-fuel 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-plastic-recycling` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：plastic-recy 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-ptx-modeling` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：ptx-model 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-registry` | `crosswalk` | verified | petro-crosswalk/README.md「关联」：petro-registry；petro-registry/data/repos.csv 第 3 行收录 petro-crosswalk（name=petro-crosswalk, tier=0, infra, active）——双向登记成立，crosswalk 成立 |
| `petro-saf` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射：saf 出现在来源→去向行 |
| `petro-templates` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 三、分工矩阵：petro-templates「能源化工域证据/失效模板｜全 P 系骨架源」 |

**下游**（14）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-crosswalk` | `crosswalk` | verified | petro-crosswalk/README.md「关联」：garden-crosswalk（母法）；docs/跨线映射表.md 四：与 garden-crosswalk 同构，可被集成测试验证 |
| `petro-co2-utilization` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：co2-util 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-dac-cu` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：dac-cu 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-geothermal` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射：geothermal 出现在来源→去向行 |
| `petro-green-h2-nh3` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射：green-h2-nh3 出现在来源→去向行 |
| `petro-lignin-aromatics` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：lignin-arom 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-mda` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：mda 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-mes-photosynthesis` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：mes-photo 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-metal-fuel` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：metal-fuel 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-plastic-recycling` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：plastic-recy 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-ptx-modeling` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：ptx-model 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-registry` | `crosswalk` | verified | petro-crosswalk/README.md「关联」：petro-registry；petro-registry/data/repos.csv 第 3 行收录 petro-crosswalk（name=petro-crosswalk, tier=0, infra, active）——双向登记成立，crosswalk 成立 |
| `petro-saf` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射：saf 出现在来源→去向行 |
| `petro-templates` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 三、分工矩阵：petro-templates「能源化工域证据/失效模板｜全 P 系骨架源」 |

**仓级证据**

- petro-crosswalk/docs/跨线映射表.md：失效模式映射 / 数据流映射 P1-P5 / 分工矩阵
- petro-crosswalk/README.md「关联」：garden-crosswalk（母法）· petro-registry

### petro-dac-cu

- 产线 `petro` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：DAC→燃料/化学品（DACCU）真实产业链 + 成本模型
- 登记的关系类型：`consumes`、`produces`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-templates` | `consumes` | verified | petro-dac-cu 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：dac-cu 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：dac-cu 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-ptx-modeling` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P5：dac-cu,mes-photo → ptx-model（锁定难减排） |

**仓级证据**

- petro-registry/data/repos.csv：tier/kind/axis/purpose/state 登记行
- petro-crosswalk/docs/跨线映射表.md：失效模式映射列或数据流映射行

### petro-geothermal

- 产线 `petro` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：地热梯级利用/EGS 工程基准 + 选址判据
- 登记的关系类型：`consumes`、`produces`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-templates` | `consumes` | verified | petro-geothermal 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射：geothermal 出现在来源→去向行 |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射：geothermal 出现在来源→去向行 |
| `petro-ptx-modeling` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P4：geothermal,metal-fuel → ptx-model（无碳供能核算） |

**仓级证据**

- petro-registry/data/repos.csv：tier/kind/axis/purpose/state 登记行
- petro-crosswalk/docs/跨线映射表.md：失效模式映射列或数据流映射行

### petro-green-h2-nh3

- 产线 `petro` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：绿氢/绿氨 产业基准 + 可复用核算（复用为主）
- 登记的关系类型：`consumes`、`produces`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-templates` | `consumes` | verified | petro-green-h2-nh3 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射：green-h2-nh3 出现在来源→去向行 |

**下游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射：green-h2-nh3 出现在来源→去向行 |
| `petro-ptx-modeling` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P1：green-h2-nh3,co2-util,mda → saf,ptx（统一 C1 口径） |
| `petro-saf` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P1：green-h2-nh3,co2-util,mda → saf,ptx（统一 C1 口径） |

**仓级证据**

- petro-registry/data/repos.csv：tier/kind/axis/purpose/state 登记行
- petro-crosswalk/docs/跨线映射表.md：失效模式映射列或数据流映射行

### petro-index

- 产线 `petro` ｜ 层 `template` ｜ 状态 `verified`
- 定位：P 系全线索目录（从 petro-registry/data/repos.csv 自动生成）
- 登记的关系类型：`consumes`、`crosswalk`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-registry` | `consumes` | verified | petro-index/gen_index.py L3：SRC = os.path.join(os.path.dirname(__file__), "..", "petro-registry", "data", "repos.csv")；README「一句话」：从 petro-registry/repos.csv 自动生成 |
| `garden-index` | `crosswalk` | verified | petro-index/gen_index.py L1：从 repos.csv 生成 P 系目录（确定性，仿 garden-index）；README「关联」：garden-index（母法） |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-index` | `crosswalk` | verified | petro-index/gen_index.py L1：从 repos.csv 生成 P 系目录（确定性，仿 garden-index）；README「关联」：garden-index（母法） |

**仓级证据**

- petro-index/gen_index.py L3：SRC = ../petro-registry/data/repos.csv
- petro-index/README.md「一句话」「关联」

### petro-lignin-aromatics

- 产线 `petro` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：木质素→BTX/酚/PTA 解聚催化剂 + 单体分离基准 + TEA（产业空白）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-templates` | `consumes` | verified | petro-lignin-aromatics 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：lignin-arom 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：lignin-arom 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |

**仓级证据**

- petro-registry/data/repos.csv：tier/kind/axis/purpose/state 登记行
- petro-crosswalk/docs/跨线映射表.md：失效模式映射列或数据流映射行

### petro-mda

- 产线 `petro` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：甲烷无氧芳构化 催化剂连续再生 + 动力学/寿命数据集
- 登记的关系类型：`consumes`、`produces`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-templates` | `consumes` | verified | petro-mda 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：mda 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |

**下游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：mda 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-ptx-modeling` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P1：green-h2-nh3,co2-util,mda → saf,ptx（统一 C1 口径） |
| `petro-saf` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P1：green-h2-nh3,co2-util,mda → saf,ptx（统一 C1 口径） |

**仓级证据**

- petro-registry/data/repos.csv：tier/kind/axis/purpose/state 登记行
- petro-crosswalk/docs/跨线映射表.md：失效模式映射列或数据流映射行

### petro-mes-photosynthesis

- 产线 `petro` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：微生物电合成/人工光合 放大工程 + 电子-碳速率基准
- 登记的关系类型：`consumes`、`produces`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-templates` | `consumes` | verified | petro-mes-photosynthesis 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：mes-photo 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：mes-photo 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-ptx-modeling` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P5：dac-cu,mes-photo → ptx-model（锁定难减排） |

**仓级证据**

- petro-registry/data/repos.csv：tier/kind/axis/purpose/state 登记行
- petro-crosswalk/docs/跨线映射表.md：失效模式映射列或数据流映射行

### petro-metal-fuel

- 产线 `petro` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：金属燃料（铁/铝）闭环还原低碳工艺 + LCA/TEA
- 登记的关系类型：`consumes`、`produces`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-templates` | `consumes` | verified | petro-metal-fuel 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：metal-fuel 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：metal-fuel 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-ptx-modeling` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P4：geothermal,metal-fuel → ptx-model（无碳供能核算） |

**仓级证据**

- petro-registry/data/repos.csv：tier/kind/axis/purpose/state 登记行
- petro-crosswalk/docs/跨线映射表.md：失效模式映射列或数据流映射行

### petro-plastic-recycling

- 产线 `petro` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：废塑料热解油集中提质 + 质量规格 + LCA
- 登记的关系类型：`consumes`、`produces`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-templates` | `consumes` | verified | petro-plastic-recycling 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：plastic-recy 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：plastic-recy 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-co2-utilization` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P3：plastic-recy → co2-util（碳流守恒闭合） |

**仓级证据**

- petro-registry/data/repos.csv：tier/kind/axis/purpose/state 登记行
- petro-crosswalk/docs/跨线映射表.md：失效模式映射列或数据流映射行

### petro-ptx-modeling

- 产线 `petro` ｜ 层 `vertical` ｜ 状态 `unverified`
- 定位：Power-to-X 系统级建模 + 平准成本锚 + 可证伪判据（含可复算脚手架）
- 登记的关系类型：`consumes`

**上游**（9）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-templates` | `consumes` | unverified | petro-ptx-modeling/README.md「目录说明」声称有 templates/（能源化工域模板）——Agent 2026-12-16 实取 GitHub contents API：根目录仅含 .github/LICENSE/README.md/SECURITY.md/data/docs/evidence/tools，无 templates/ 目录；lcox.py 纯 stdlib 无外部仓 import；fork/模板关系未建立 |
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：ptx-model 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |
| `petro-co2-utilization` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P1：green-h2-nh3,co2-util,mda → saf,ptx（统一 C1 口径） |
| `petro-dac-cu` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P5：dac-cu,mes-photo → ptx-model（锁定难减排） |
| `petro-geothermal` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P4：geothermal,metal-fuel → ptx-model（无碳供能核算） |
| `petro-green-h2-nh3` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P1：green-h2-nh3,co2-util,mda → saf,ptx（统一 C1 口径） |
| `petro-mda` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P1：green-h2-nh3,co2-util,mda → saf,ptx（统一 C1 口径） |
| `petro-mes-photosynthesis` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P5：dac-cu,mes-photo → ptx-model（锁定难减排） |
| `petro-metal-fuel` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P4：geothermal,metal-fuel → ptx-model（无碳供能核算） |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 一、失效模式映射：ptx-model 列逐行登记 SID-F1/F2/F3/F6/F7/F8 表现 |

**仓级证据**

- petro-registry/data/repos.csv：tier/kind/axis/purpose/state 登记行
- petro-crosswalk/docs/跨线映射表.md：失效模式映射列或数据流映射行

### petro-registry

- 产线 `petro` ｜ 层 `portal` ｜ 状态 `verified`
- 定位：P 系运营层：16 仓状态机 + 可开工判定（复用 garden-registry 列口径）
- 登记的关系类型：`crosswalk`

**上游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-registry` | `crosswalk` | verified | petro-registry/README.md「一句话」「关联」：复用 garden-registry 列口径；关联 garden-registry（母法）；petro-registry/data/repos.csv 与 garden-registry/data/repos.csv 共用 out_links/in_links 等列口径（两仓均无代码，无运行期读取） |
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/README.md「关联」：petro-registry；petro-registry/data/repos.csv 第 3 行收录 petro-crosswalk（name=petro-crosswalk, tier=0, infra, active）——双向登记成立，crosswalk 成立 |
| `petro-templates` | `crosswalk` | verified | petro-templates/README.md「关联」：登记 petro-registry；petro-registry/data/repos.csv 第 1 行收录 petro-templates（name=petro-templates, tier=0, infra, active）——双向登记成立，crosswalk 成立 |

**下游**（4）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-index` | `consumes` | verified | petro-index/gen_index.py L3：SRC = os.path.join(os.path.dirname(__file__), "..", "petro-registry", "data", "repos.csv")；README「一句话」：从 petro-registry/repos.csv 自动生成 |
| `garden-registry` | `crosswalk` | verified | petro-registry/README.md「一句话」「关联」：复用 garden-registry 列口径；关联 garden-registry（母法）；petro-registry/data/repos.csv 与 garden-registry/data/repos.csv 共用 out_links/in_links 等列口径（两仓均无代码，无运行期读取） |
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/README.md「关联」：petro-registry；petro-registry/data/repos.csv 第 3 行收录 petro-crosswalk（name=petro-crosswalk, tier=0, infra, active）——双向登记成立，crosswalk 成立 |
| `petro-templates` | `crosswalk` | verified | petro-templates/README.md「关联」：登记 petro-registry；petro-registry/data/repos.csv 第 1 行收录 petro-templates（name=petro-templates, tier=0, infra, active）——双向登记成立，crosswalk 成立 |

**仓级证据**

- petro-registry/README.md「一句话」「关联」：复用 garden-registry 列口径；关联 garden-registry（母法）· petro-index
- petro-registry/data/repos.csv：name,tier,kind,axis,purpose,state,…,out_links,in_links

### petro-saf

- 产线 `petro` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：可持续航空燃料多路线 LCA/TEA 对比
- 登记的关系类型：`consumes`

**上游**（5）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-templates` | `consumes` | verified | petro-saf 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射：saf 出现在来源→去向行 |
| `petro-co2-utilization` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P1：green-h2-nh3,co2-util,mda → saf,ptx（统一 C1 口径） |
| `petro-green-h2-nh3` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P1：green-h2-nh3,co2-util,mda → saf,ptx（统一 C1 口径） |
| `petro-mda` | `produces` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射 P1：green-h2-nh3,co2-util,mda → saf,ptx（统一 C1 口径） |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 二、数据流映射：saf 出现在来源→去向行 |

**仓级证据**

- petro-registry/data/repos.csv：tier/kind/axis/purpose/state 登记行
- petro-crosswalk/docs/跨线映射表.md：失效模式映射列或数据流映射行

### petro-templates

- 产线 `petro` ｜ 层 `template` ｜ 状态 `unverified`
- 定位：P 系能源与化工域可 fork 全套模板（五级证据 + SID-F* 失效码）
- 登记的关系类型：`consumes`、`crosswalk`

**上游**（4）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `consumes` | verified | petro-templates/templates/energy-chemicals/example.evidence.json 显式引用 $schema: github.com/yimeng2026/evidence-schema/schemas/evidence-record.schema.json；required 字段（schemaVersion=1.0.0、levelClaim.permits/forbids、scope、attestation、sources、limitations、nextAction、history）全部对齐 evidence-schema evidence-record.schema.json（Agent 2026-12-16 实取核验） |
| `garden-templates` | `crosswalk` | unverified | petro-templates/README.md「关联」：母法 garden-templates；「一句话」：garden 第 5 领域「能源与化工」——但 garden-templates 仓库树（2026-12-15 实取）无 templates/ 目录，母法内容未核验 |
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 三、分工矩阵：petro-templates「能源化工域证据/失效模板｜全 P 系骨架源」 |
| `petro-registry` | `crosswalk` | verified | petro-templates/README.md「关联」：登记 petro-registry；petro-registry/data/repos.csv 第 1 行收录 petro-templates（name=petro-templates, tier=0, infra, active）——双向登记成立，crosswalk 成立 |

**下游**（15）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `petro-bio-platform` | `consumes` | verified | petro-bio-platform 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-co2-utilization` | `consumes` | verified | petro-co2-utilization 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-dac-cu` | `consumes` | verified | petro-dac-cu 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-geothermal` | `consumes` | verified | petro-geothermal 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-green-h2-nh3` | `consumes` | verified | petro-green-h2-nh3 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-lignin-aromatics` | `consumes` | verified | petro-lignin-aromatics 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-mda` | `consumes` | verified | petro-mda 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-mes-photosynthesis` | `consumes` | verified | petro-mes-photosynthesis 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-metal-fuel` | `consumes` | verified | petro-metal-fuel 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-plastic-recycling` | `consumes` | verified | petro-plastic-recycling 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `petro-ptx-modeling` | `consumes` | unverified | petro-ptx-modeling/README.md「目录说明」声称有 templates/（能源化工域模板）——Agent 2026-12-16 实取 GitHub contents API：根目录仅含 .github/LICENSE/README.md/SECURITY.md/data/docs/evidence/tools，无 templates/ 目录；lcox.py 纯 stdlib 无外部仓 import；fork/模板关系未建立 |
| `petro-saf` | `consumes` | verified | petro-saf 仓库树含 templates/ 五件套；templates/预注册模板.md 与 petro-templates/templates/energy-chemicals/预注册模板.md 逐字节一致（sha256 53fe8249ce07a8ddc6322bf83e891bff4ac7a7cd42a519349b8d741b9ab61a05，2026-12-15 实取） |
| `garden-templates` | `crosswalk` | unverified | petro-templates/README.md「关联」：母法 garden-templates；「一句话」：garden 第 5 领域「能源与化工」——但 garden-templates 仓库树（2026-12-15 实取）无 templates/ 目录，母法内容未核验 |
| `petro-crosswalk` | `crosswalk` | verified | petro-crosswalk/docs/跨线映射表.md 三、分工矩阵：petro-templates「能源化工域证据/失效模板｜全 P 系骨架源」 |
| `petro-registry` | `crosswalk` | verified | petro-templates/README.md「关联」：登记 petro-registry；petro-registry/data/repos.csv 第 1 行收录 petro-templates（name=petro-templates, tier=0, infra, active）——双向登记成立，crosswalk 成立 |

**仓级证据**

- petro-templates/README.md「内容」「关联」：五件套 + 母法 garden-templates / 证据 evidence-schema / 登记 petro-registry
- petro-templates 仓库树：templates/energy-chemicals/ 六文件

### PFE

- 产线 `sylva` ｜ 层 `foundation` ｜ 状态 `unverified` ｜ 🔒 归档
- 定位：精密拟合工程（代理模型工程方法论），TOE-SYLVA 的历史复制分叉（非桥接）；已归档只读
- 登记的关系类型：`archived_into`、`consumes`、`crosswalk`、`fork_of`

**上游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `bloombloomgarden` | `consumes` | verified | PFE/docs/qianjie-garden-pattern.md L1、L10：千界花园架构模式「已学习并固化」；PFE/PFE_ROADMAP.md L87-L93：qianjie_bridge.py 为千界花园 API 客户端；PFE/docs/TOE_REPOSITORY_GOVERNANCE.md L60：研究调度与多模型工作流由 bloombloomgarden 承载；PFE 自有提交 2026-07-02「v4.10: pfe-bridges 千界花园集成线完成」与 2026-07-03「v4.13: 千界花园架构整合」；与 bloom 共享提交 0 个，迁移发生在概念与模式层，方向 bloom→PFE |
| `evidence-schema` | `crosswalk` | verified | PFE/README.md L193：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L11：固定提交 eea60642e75a 登记 PFE 为八要素策略块上游；docs/06-format-mapping.md 对应格式行——evidence-schema 已 verified consumes，双向声明成立 |
| `TOE-SYLVA` | `fork_of` | verified | git rev-list 比对（2026-12-16 实取）：PFE 与 TOE-SYLVA 共享 187 个提交（2026-06-03 至 2026-06-29，恰为 PFE 最旧的 187 条历史），自有 65 个提交自 fe3b035（2026-06-30，父提交 f1c0b0fc 为共享提交）起，其中 41 条标题为 sync from TOE-SYLVA@…；PFE∩bloombloomgarden=0，PFE 未在 TOE 与 bloom 之间转发提交或产物，故为历史复制分叉而非桥接；last_verified: 2026-12-16（季度巡检脚本 tools/quarterly_toe_pfe_bloom_check.py 定期复核） |

**下游**（6）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-registry` | `archived_into` | unverified | PFE/README.md L6：内容保留作历史追溯；最新有效版本见 garden-registry（指针声明，未核验内容承接） |
| `evidence-schema` | `consumes` | verified | （归档谱系豁免：格式谱系：只采用八要素字段名与注释块语法，不复制 Lean 证明与策略文本（UPSTREAM.md L11））evidence-schema/UPSTREAM.md L11：固定提交 eea60642e75a，实际读取范围与采用边界逐行登记；docs/06-format-mapping.md 对应格式行（八要素策略块） |
| `garden-device-briefs` | `consumes` | unverified | （归档谱系豁免：判据谱系引用（性能目标须过 PFE 口径），非运行期依赖）garden-crosswalk/docs/跨线映射表.md「新线条目」：garden-device-briefs…PFE 拟合判据——未核验具体消费路径 |
| `garden-gatekeeper` | `consumes` | verified | （归档谱系豁免：方法谱系：五维表出处引用，非运行期依赖）garden-gatekeeper/docs/复用矩阵.md：PFE 五维表（原始出处，已归档仓） |
| `garden-stage-gate` | `consumes` | unverified | （归档谱系豁免：方法谱系候选：复用矩阵登记为待定采纳，非运行期依赖）garden-stage-gate/docs/复用矩阵.md：PFE（五维验收表、五态证据记录）——采纳方式「待定」；Agent 2026-12-16 实取：hash_on_acquisition.py 全 stdlib 无 import，无对 PFE 的运行期/构建期代码依赖 |
| `evidence-schema` | `crosswalk` | verified | PFE/README.md L193：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L11：固定提交 eea60642e75a 登记 PFE 为八要素策略块上游；docs/06-format-mapping.md 对应格式行——evidence-schema 已 verified consumes，双向声明成立 |

**仓级证据**

- PFE/README.md L5-L11：归档声明 + 与 TOE-SYLVA 的关系
- GitHub 仓库描述（2026-12-15 实取）
- git 提交集合比对（2026-12-16 实取，git clone --filter=blob:none）：PFE 252 = 与 TOE-SYLVA 共享 187 + 自有 65；PFE∩bloombloomgarden=0；TOE-SYLVA∩bloombloomgarden=0
- PFE/README.md L35：sylva-release/ 为「TOE-SYLVA 发布引用（只读；历史副本待收敛）」；L161：sylva-release/ 不直接修改

### product-forge

- 产线 `forge` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：AI 产物→可验证可交付产品的通用平台（monorepo：core + 17 个行业 vertical）
- 登记的关系类型：`crosswalk`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `ai-revit-refactored` | `crosswalk` | verified | product-forge/README.md L14：设计思路借鉴了 ai-revit-refactored 的「单一几何真相」和「证据门禁」，代码为独立实现 |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `ai-revit-refactored` | `crosswalk` | verified | product-forge/README.md L14：设计思路借鉴了 ai-revit-refactored 的「单一几何真相」和「证据门禁」，代码为独立实现 |

**仓级证据**

- product-forge/README.md L12-L14：17 个行业垂直 +「设计思路借鉴 ai-revit-refactored，代码为独立实现」
- product-forge/pyproject.toml：forge CLI 入口

### proof-kernel-m0

- 产线 `sylva` ｜ 层 `tooling` ｜ 状态 `unverified`
- 定位：M0 证明内核：certificate → prescreen → Lean kernel verdict → 负对照
- 登记的关系类型：（无）

**上游**（0）

（无）

**下游**（0）

（无）

**仓级证据**

- GitHub 仓库描述（2026-12-23 索引快照）

### research-os

- 产线 `ops` ｜ 层 `template` ｜ 状态 `verified`
- 定位：科研+产品流水线底座：S0–S9、猜想登记册、模板与 append-only 台账
- 登记的关系类型：`consumes`

**上游**（6）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `conformance-kit` | `consumes` | verified | research-os/METHOD.md §0：标准即代码、NOT_VERIFIED 回执模式沿用 |
| `evidence-schema` | `consumes` | verified | research-os/METHOD.md §0：证据格式单一事实源、生成表体不手改、不可自动升级硬边界沿用 |
| `garden-feasibility` | `consumes` | verified | research-os/METHOD.md §0 与 garden-feasibility/scouting/METHOD.md：E0–E4、G1–G4、R1–R4、三门评审、S1–S6 沿用 |
| `garden-stage-gate` | `consumes` | verified | research-os/METHOD.md §0：预注册、阶段门、五态判定、append-only 台账沿用 |
| `TOE-SYLVA` | `consumes` | verified | research-os/TOE-MAPPING.md：因果网络→拉普拉斯谱→拓扑不变量机制链与自身局限清单 |
| `yimeng2026` | `consumes` | verified | research-os/METHOD.md §0：门户索引与关系规范沿用；新仓须在 relations.yaml 登记 |

**下游**（22）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `ai-compute-audit` | `consumes` | verified | ai-compute-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |
| `axiom-debt-dashboard` | `consumes` | verified | axiom-debt-dashboard/README.md：来源猜想 C-002；S9 涌现项目 |
| `cave-slam-bench` | `consumes` | verified | cave-slam-bench/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |
| `cavegs-audit` | `consumes` | verified | cavegs-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |
| `caveofdr-sim` | `consumes` | verified | caveofdr-sim/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |
| `cavewire` | `consumes` | verified | cavewire/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |
| `claim-proof-graph` | `consumes` | verified | claim-proof-graph/README.md：来源猜想 C-003；S9 涌现项目 |
| `degeneracy-phase-study` | `consumes` | verified | degeneracy-phase-study/README.md：来源 C-1b 相变与 C-010；S9 涌现项目 |
| `eda-coverage-audit` | `consumes` | verified | eda-coverage-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |
| `evtol-cost-audit` | `consumes` | verified | evtol-cost-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |
| `flow-topological-storage` | `consumes` | verified | flow-topological-storage/README.md：'research-os 流水线的第一个项目'；立项书按 S0–S9 与四门评审写成 |
| `hop-damping-sweep` | `consumes` | verified | hop-damping-sweep/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |
| `hoptether` | `consumes` | verified | hoptether/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |
| `hopto-audit` | `consumes` | verified | hopto-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |
| `humanoid-joint-bench` | `consumes` | verified | humanoid-joint-bench/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |
| `hydrogen-lcoh` | `consumes` | verified | hydrogen-lcoh/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |
| `leo-constellation-audit` | `consumes` | verified | leo-constellation-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |
| `medimaging-audit` | `consumes` | verified | medimaging-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |
| `minilidar-supply-audit` | `consumes` | verified | minilidar-supply-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |
| `semi-equip-audit` | `consumes` | verified | semi-equip-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |
| `solid-state-audit` | `consumes` | verified | solid-state-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |
| `surgical-robot-audit` | `consumes` | verified | surgical-robot-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**仓级证据**

- research-os/README.md：定位为把挖理论→找局限→造猜想→做实验→立项目→出产品→回流固化成可复用流程
- research-os/METHOD.md §0：从 garden-stage-gate、garden-feasibility/scouting、scholar-ip-kit、evidence-schema、conformance-kit、yimeng2026、TOE-SYLVA 抽取机制

### ria-instruments

- 产线 `audit` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：RIA 审计复算脚本：产出已发布数字的生成器（generate-don't-author）
- 登记的关系类型：`consumes`、`produces`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `TOE-SYLVA` | `consumes` | verified | ria-instruments/README.md L40：被审对象 yimeng2026/TOE-SYLVA @ dfc8b037475d0487c2966b3afd03f0c473cb9f10；ria-instruments/instruments/toe_sylva_markers.py |

**下游**（4）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-gatekeeper` | `consumes` | verified | garden-gatekeeper/docs/复用矩阵.md：ria-instruments 的 lib.py 回归自测模式（把已知失效模式写成断言） |
| `garden-stage-gate` | `consumes` | unverified | garden-stage-gate/docs/复用矩阵.md：yimeng2026/ria-instruments（lib.py 回归自测模式）——采纳方式标注为「待定（直接依赖/fork模板/只读参考）」；Agent 2026-12-16 实取：hash_on_acquisition.py 全 stdlib 无 import，无对 ria-instruments 的运行期代码依赖 |
| `evidence-schema` | `produces` | verified | ria-instruments/README.md L87：关联项目「evidence-schema \| 复算脚本服务对象」；仓库描述：产出 evidence-schema 中每个已发布数字的生成器 |
| `garden-meta-audit` | `produces` | verified | ria-instruments/README.md L88：关联项目「garden-meta-audit \| 复算脚本服务对象」；garden-index/docs/dependency-graph.md L92：RI -.-> K4（审计关系） |

**仓级证据**

- ria-instruments/README.md L40：被审对象 TOE-SYLVA @ dfc8b037…
- ria-instruments/README.md L87-L88：关联项目「复算脚本服务对象」

### ria-lint

- 产线 `audit` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：L0 锚点图谱的只读 pip 查询工具 + 判据 lint（CLI + Python API）
- 登记的关系类型：`mirror`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `materials-ria-audit` | `mirror` | verified | ria-lint/scripts/sync_anchor.py L21-L24：RAW = materials-ria-audit/main/registry/anchors.json 与 criteria.json；L38 mirror_of；L46「派生镜像，勿手改。权威源 materials-ria-audit」 |

**下游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `drug-line` | `depends_on` | verified | drug-line/README.md「目录」：env/requirements-dev.txt 测试与审计依赖（含 ria-lint==0.6.0）；「RIA 主张审计层」：用 ria-lint==0.6.0 对结构化主张记录跑 11 条确定性判据；tools/ria_check.py 断言 ria-lint 版本与 anchors_sha256/criteria_sha256 |
| `evidence-schema` | `depends_on` | verified | evidence-schema/README.md L286-L290：10 条通用判据已委托给 ria-lint（单一事实源），运行前 pip install "ria-lint==0.5.0" |
| `materials-ria-audit` | `depends_on` | verified | materials-ria-audit/README.md L24、L32、L71：pip install "ria-lint==0.5.0"；claims_check.py 判据逻辑已委托给 ria-lint（本仓保留材料案例夹具/权威图谱/criteria 维护） |

**仓级证据**

- ria-lint/README.md L10：Authoritative graph = materials-ria-audit/registry/anchors.json
- ria-lint/scripts/sync_anchor.py L21-L24、L38、L46：派生镜像与「勿手改」声明

### scale-origination-killtest

- 产线 `sylva` ｜ 层 `foundation` ｜ 状态 `verified`
- 定位：窄可证伪 pilot：把 TOE-SYLVA framework/09 的 M_W「涌现推导」判成拟合
- 登记的关系类型：`consumes`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `TOE-SYLVA` | `consumes` | verified | scale-origination-killtest/README.md L73：关联项目「framework/09 窄可证伪 pilot」；仓库描述：把 TOE-SYLVA framework/09 的 M_W「涌现推导」判成拟合 |

**下游**（0）

（无）

**仓级证据**

- scale-origination-killtest/README.md L73：关联项目「framework/09 窄可证伪 pilot」
- GitHub 仓库描述（2026-12-15 实取）

### scholar-ip-kit

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `unverified`
- 定位：学者知识产权工具包（横向基础设施）
- 登记的关系类型：（无）

**上游**（0）

（无）

**下游**（0）

（无）

**仓级证据**

- GitHub 仓库描述（2026-12-23 索引快照）

### score-universal-ir

- 产线 `music` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：通用乐谱 IR：规则即数据的双向无损编解码 + 跨语料库 AI 桥接（音乐线引擎）
- 登记的关系类型：`produces`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-openbim-adapter` | `crosswalk` | verified | garden-openbim-adapter/README.md L29：关联项目「score-universal-ir \| 规则即数据双向无损编解码的同构先例」；score-universal-ir/README.md L1147：同构先例应用 |

**下游**（4）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `ai-capsule` | `consumes` | verified | ai-capsule/README.md L129：从 score-universal-ir（55 声部交响乐自动生成与出版）里抽象出来 |
| `seam-audit` | `consumes` | verified | seam-audit/README.md L9-L14：源自 Score Universal IR 的气口工程并泛化到一切分块产物；L33：默认参数与 ScoreIR 对齐（gap_min=4 / jump_max=0.60）；L144：单元测试覆盖「参数对齐 ScoreIR」；score-universal-ir/README.md L35：seam-audit 把本仓 phrase_continuation 判据泛化 |
| `garden-openbim-adapter` | `crosswalk` | verified | garden-openbim-adapter/README.md L29：关联项目「score-universal-ir \| 规则即数据双向无损编解码的同构先例」；score-universal-ir/README.md L1147：同构先例应用 |
| `bloom-scores` | `produces` | verified | score-universal-ir/README.md L35：bloom-scores（十四套件工程源，本仓 compositions/*.py 的产出仓）；bloom-scores/README.md L61：本库套件由 score-universal-ir 的 compositions/*.py 生成，report.json 即该 IR 校验器的构建报告 |

**仓级证据**

- score-universal-ir/README.md L35：配套仓库 bloom-scores（本仓 compositions/*.py 的产出仓）· seam-audit
- score-universal-ir/README.md L1147：garden-openbim-adapter 同构先例应用

### seam-audit

- 产线 `audit` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：通用接缝审计器：把「分块生成再拼接」的接缝变成可数判据
- 登记的关系类型：`consumes`、`depends_on`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `score-universal-ir` | `consumes` | verified | seam-audit/README.md L9-L14：源自 Score Universal IR 的气口工程并泛化到一切分块产物；L33：默认参数与 ScoreIR 对齐（gap_min=4 / jump_max=0.60）；L144：单元测试覆盖「参数对齐 ScoreIR」；score-universal-ir/README.md L35：seam-audit 把本仓 phrase_continuation 判据泛化 |
| `ai-capsule` | `depends_on` | verified | seam-audit/README.md L98：再把审计封进 ai-capsule（可选依赖）；seam-audit/requirements-dev.txt：capsule_bridge 对 ai-capsule 的依赖是惰性可选的 |

**下游**（0）

（无）

**仓级证据**

- seam-audit/README.md L9-L14：源自 Score Universal IR 的气口工程并泛化
- seam-audit/README.md L98：可选依赖 ai-capsule

### semi-equip-audit

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：08 半导体设备 R0-R4 可复现性阶梯（执行线，garden-feasibility 08）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | semi-equip-audit/README.md：来源 garden-feasibility scouting garden-feasibility 08 |
| `research-os` | `consumes` | verified | semi-equip-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- semi-equip-audit/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 08 execution 字段登记

### solid-state-audit

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：10 固态电池：GB/T 43568-2026 判定器（执行线，garden-feasibility 10）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | solid-state-audit/README.md：来源 garden-feasibility scouting garden-feasibility 10 |
| `research-os` | `consumes` | verified | solid-state-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- solid-state-audit/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 10 execution 字段登记

### surgical-robot-audit

- 产线 `ops` ｜ 层 `tooling` ｜ 状态 `verified`
- 定位：12 手术机器人 DL Meta + 台账审计（执行线，garden-feasibility 12）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-feasibility` | `consumes` | verified | surgical-robot-audit/README.md：来源 garden-feasibility scouting garden-feasibility 12 |
| `research-os` | `consumes` | verified | surgical-robot-audit/README.md：沿用 research-os 预注册/阶段门/失败发布纪律 |

**下游**（0）

（无）

**仓级证据**

- surgical-robot-audit/README.md：判据冻结 + 负对照 + 外协五件套 + 零依赖复现
- garden-feasibility/scouting/registry.yaml：garden-feasibility 12 execution 字段登记

### sylva-cnf-theory

- 产线 `sylva` ｜ 层 `foundation` ｜ 状态 `verified` ｜ 🔒 归档
- 定位：从 TOE-SYLVA/framework/ 拆出的 CNF/质空论思辨 corpus（启发层，非已证）；已归档只读
- 登记的关系类型：`archived_into`

**上游**（0）

（无）

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `TOE-SYLVA` | `archived_into` | verified | sylva-cnf-theory/README.md L9-L11：从 TOE-SYLVA/framework/ 拆出；TOE-SYLVA 仓库树（2026-12-15 实取）仍含 framework/；yimeng2026/README.md L35：拆分冷存 |

**仓级证据**

- sylva-cnf-theory/README.md L5-L11：归档声明 +「从 TOE-SYLVA/framework/ 拆出」
- TOE-SYLVA 仓库树（2026-12-15 实取）仍含 framework/

### sylva-compile-baseline

- 产线 `sylva` ｜ 层 `foundation` ｜ 状态 `verified`
- 定位：TOE-SYLVA Lean 语料的机器可验证编译基线（依赖墙 / 空文件普查）
- 登记的关系类型：`consumes`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `TOE-SYLVA` | `consumes` | verified | sylva-compile-baseline/README.md：Machine-verifiable compile baseline for the TOE-SYLVA Lean corpus；TOE-SYLVA/README.md L172：关联项目「可编译基线」 |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-meta-audit` | `consumes` | verified | sylva-compile-baseline/README.md L137：关联项目「garden-meta-audit \| CI 审计对象」；garden-index/docs/dependency-graph.md L93：SCB -.-> K4 |

**仓级证据**

- sylva-compile-baseline/README.md：Machine-verifiable compile baseline for the TOE-SYLVA Lean corpus
- TOE-SYLVA/README.md L172：关联项目「可编译基线」

### sylva-ctia

- 产线 `audit` ｜ 层 `tooling` ｜ 状态 `unverified`
- 定位：CTIA：临床试验完整性可证伪审计（混杂控制 / 基率意识）
- 登记的关系类型：`consumes`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `consumes` | verified | sylva-ctia/README.md L96：关联项目「evidence-schema \| 证据格式」 |
| `TOE-SYLVA` | `consumes` | unverified | sylva-ctia/README.md L95：关联项目「TOE-SYLVA 母工程」——仅品牌谱系声明；Agent 2026-12-16 实取：requirements.txt 仅 numpy>=1.24，ensemble.py 全仓无 TOE-SYLVA import 或 .lean 路径，无运行期/构建期代码依赖 |

**下游**（0）

（无）

**仓级证据**

- sylva-ctia/README.md L95-L96：关联项目「TOE-SYLVA 母工程」「evidence-schema 证据格式」
- GitHub 仓库描述（2026-12-15 实取）

### sylva-papers

- 产线 `sylva` ｜ 层 `foundation` ｜ 状态 `verified` ｜ 🔒 归档
- 定位：从 TOE-SYLVA 拆出的论文/投稿/审计 corpus 与 papers↔Lean 血缘登记；已归档只读
- 登记的关系类型：`archived_into`

**上游**（0）

（无）

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `TOE-SYLVA` | `archived_into` | verified | sylva-papers/README.md L9-L11：从 TOE-SYLVA 拆出的论文/投稿/审计 corpus；TOE-SYLVA 仓库树（2026-12-15 实取）仍含 papers/、sylva_papers/、academic/；yimeng2026/README.md L35：拆分冷存 |

**仓级证据**

- sylva-papers/README.md L5-L11：归档声明 +「从 TOE-SYLVA 拆出的论文/投稿/审计 corpus」
- TOE-SYLVA 仓库树（2026-12-15 实取）仍含 papers/、sylva_papers/、academic/

### sylva-proven-corpus

- 产线 `sylva` ｜ 层 `foundation` ｜ 状态 `unverified` ｜ 🔒 归档
- 定位：TOE-SYLVA 拆出的 28.8 万 SYLVA_Proven* 批量平凡定理语料 + 生成器；已归档只读
- 登记的关系类型：`archived_into`

**上游**（0）

（无）

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-registry` | `archived_into` | unverified | sylva-proven-corpus/README.md L3：「最新有效版本见 garden-registry」（正确承接方）；原登记 TOE-SYLVA 为方向错误——本仓是 TOE-SYLVA 拆分的外置冷存（README L9-11：主仓瘦身 PR 后本仓为权威归档），非归档回 TOE-SYLVA；修正方向：garden-registry。承接范围待定（garden-registry 运营登记表未收录地基线仓） |

**仓级证据**

- sylva-proven-corpus/README.md L5-L14：归档声明 +「抽取源：TOE-SYLVA @ e643b86」
- TOE-SYLVA 仓库树（2026-12-15 实取，26609 条目未截断）不含 SYLVA_Proven* 文件

### sylva-sfra

- 产线 `audit` ｜ 层 `tooling` ｜ 状态 `unverified`
- 定位：SFRA：统计取证可靠性审计（GRIM / statcheck 类判定器）
- 登记的关系类型：`consumes`

**上游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `TOE-SYLVA` | `consumes` | unverified | sylva-sfra/README.md L43：关联项目「TOE-SYLVA 母工程」——仅品牌谱系声明；Agent 2026-12-16 实取：requirements.txt 仅 numpy>=1.24，全仓无代码引用 TOE-SYLVA |

**下游**（0）

（无）

**仓级证据**

- sylva-sfra/README.md L43：关联项目「TOE-SYLVA 母工程」
- GitHub 仓库描述（2026-12-15 实取）

### sylva-sva

- 产线 `audit` ｜ 层 `tooling` ｜ 状态 `unverified`
- 定位：SVA：剪接变异预测器第三方可证伪审计（基率 / 阈值 ascertainment）
- 登记的关系类型：`consumes`

**上游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `consumes` | verified | sylva-sva/README.md L45：关联项目「evidence-schema \| 证据格式」 |
| `TOE-SYLVA` | `consumes` | unverified | sylva-sva/README.md L44：关联项目「TOE-SYLVA 母工程」——仅品牌谱系声明；Agent 2026-12-16 实取：requirements.txt 纯 stdlib+numpy；sva_audit.py 全文 grep TOE-SYLVA/toe.sylva/lean → 零命中 |
| `evidence-schema` | `crosswalk` | verified | evidence-schema/docs/27-31 为 SVA 现审案例（引用工具 sva_audit.py，sylva-sva 仓库树含同名脚本）；sylva-sva README L45 反向提 evidence-schema 格式指向——双向声明成立，crosswalk 成立 |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `crosswalk` | verified | evidence-schema/docs/27-31 为 SVA 现审案例（引用工具 sva_audit.py，sylva-sva 仓库树含同名脚本）；sylva-sva README L45 反向提 evidence-schema 格式指向——双向声明成立，crosswalk 成立 |

**仓级证据**

- sylva-sva/README.md L44-L45：关联项目「TOE-SYLVA 母工程」「evidence-schema 证据格式」
- sylva-sva 仓库树含 sva_audit.py（2026-12-15 实取）

### sylva-vea

- 产线 `audit` ｜ 层 `tooling` ｜ 状态 `unverified`
- 定位：VEA：变异效应预测器第三方可证伪审计（ProteinGym 等）
- 登记的关系类型：`consumes`

**上游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `consumes` | verified | sylva-vea/README.md L42：关联项目「evidence-schema \| 证据格式」 |
| `TOE-SYLVA` | `consumes` | unverified | sylva-vea/README.md L41：关联项目「TOE-SYLVA 母工程」——仅品牌谱系声明；Agent 2026-12-16 实取：requirements.txt 仅 numpy>=1.24, pandas>=2.0，无 TOE-SYLVA import |
| `evidence-schema` | `crosswalk` | verified | evidence-schema/docs/23-26 为 VEA 现审案例（引用工具 vea_audit.py，sylva-vea 仓库树含同名脚本）；sylva-vea README L42 反向提 evidence-schema 格式指向——双向声明成立，crosswalk 成立 |

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `crosswalk` | verified | evidence-schema/docs/23-26 为 VEA 现审案例（引用工具 vea_audit.py，sylva-vea 仓库树含同名脚本）；sylva-vea README L42 反向提 evidence-schema 格式指向——双向声明成立，crosswalk 成立 |

**仓级证据**

- sylva-vea/README.md L41-L42：关联项目「TOE-SYLVA 母工程」「evidence-schema 证据格式」
- sylva-vea 仓库树含 vea_audit.py（2026-12-15 实取）

### TOE-SYLVA

- 产线 `sylva` ｜ 层 `foundation` ｜ 状态 `unverified`
- 定位：形式化地基：Lean 4 + 固定 mathlib 的可审查数学物理与形式化研究工程（禁 sorry / 禁 axiom 的硬规则落在此仓）
- 登记的关系类型：`crosswalk`

**上游**（5）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `sylva-cnf-theory` | `archived_into` | verified | sylva-cnf-theory/README.md L9-L11：从 TOE-SYLVA/framework/ 拆出；TOE-SYLVA 仓库树（2026-12-15 实取）仍含 framework/；yimeng2026/README.md L35：拆分冷存 |
| `sylva-papers` | `archived_into` | verified | sylva-papers/README.md L9-L11：从 TOE-SYLVA 拆出的论文/投稿/审计 corpus；TOE-SYLVA 仓库树（2026-12-15 实取）仍含 papers/、sylva_papers/、academic/；yimeng2026/README.md L35：拆分冷存 |
| `bloombloomgarden` | `crosswalk` | verified | bloombloomgarden/src/app/api/research/sync/route.ts L16-L31：对 TOE-SYLVA 检出执行 git pull 与 rev-parse（TOE_SYLVA_PATH）；scripts/lean-evidence.mjs L27-L38、lean-self-check.mjs L170-L172、L203-L207：在 TOE 树内跑 git rev-parse 与 lake --version；TOE-SYLVA README L92 反向登记证据记录格式见 evidence-schema（bloom 为其消费方之一）——两仓间存在运行期桥接与格式谱系对称声明，crosswalk 成立；原登记中 Lean 补丁回写链已断属历史分支，不影响 crosswalk 语义 |
| `evidence-schema` | `crosswalk` | verified | TOE-SYLVA/README.md L92：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L13：固定提交 423836ba6f0c 登记 TOE-SYLVA 为证明状态/公理登记/模块健康度上游；docs/06-format-mapping.md 对应格式行——evidence-schema 已 verified consumes，双向声明成立 |
| `garden-registry` | `crosswalk` | verified | garden-registry/README.md L82：TOE-SYLVA 旗舰 Zenodo DOI 登记行；garden-registry/evidence/anchors.json：commits 段登记 yimeng2026/TOE-SYLVA @ dfc8b037… 与 zenodo DOI 锚点 |

**下游**（19）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `axiom-debt-dashboard` | `consumes` | verified | axiom-debt-dashboard/README.md：上游 DEVELOPMENT_DIRECTIONS.md §1.4/§2.1 分类学与 478/149 数字 |
| `claim-proof-graph` | `consumes` | verified | claim-proof-graph/README.md：上游 papers↔Lean 血缘图谱方向 |
| `evidence-schema` | `consumes` | verified | evidence-schema/UPSTREAM.md L13：固定提交 423836ba6f0c，实际读取范围与采用边界逐行登记；docs/06-format-mapping.md 对应格式行（证明状态 / 公理登记 / 模块健康度，低保真映射） |
| `FLORA` | `consumes` | verified | FLORA/README.md L90：TOE-SYLVA 在 FLORA 里不是「另一个模型」，而是契约层的可审计地基（把 L1 schema 的硬不变量写死） |
| `flow-topological-storage` | `consumes` | verified | flow-topological-storage/docs/TOE推导与猜想.md：机制链取自 framework/03、26 与张量网络综述；关系标记 STRUCTURAL_ANALOGY，137 不用 |
| `materials-ria-audit` | `consumes` | verified | materials-ria-audit/README.md L3：把 TOE-SYLVA 形式化审计中提炼的「替身对象/前提偷渡」教训外推到材料榜单与超导主张；L10：RIA-J-SHADOWDEF 判据案例 TOE-SYLVA riemannZeta |
| `research-os` | `consumes` | verified | research-os/TOE-MAPPING.md：因果网络→拉普拉斯谱→拓扑不变量机制链与自身局限清单 |
| `ria-instruments` | `consumes` | verified | ria-instruments/README.md L40：被审对象 yimeng2026/TOE-SYLVA @ dfc8b037475d0487c2966b3afd03f0c473cb9f10；ria-instruments/instruments/toe_sylva_markers.py |
| `scale-origination-killtest` | `consumes` | verified | scale-origination-killtest/README.md L73：关联项目「framework/09 窄可证伪 pilot」；仓库描述：把 TOE-SYLVA framework/09 的 M_W「涌现推导」判成拟合 |
| `sylva-compile-baseline` | `consumes` | verified | sylva-compile-baseline/README.md：Machine-verifiable compile baseline for the TOE-SYLVA Lean corpus；TOE-SYLVA/README.md L172：关联项目「可编译基线」 |
| `sylva-ctia` | `consumes` | unverified | sylva-ctia/README.md L95：关联项目「TOE-SYLVA 母工程」——仅品牌谱系声明；Agent 2026-12-16 实取：requirements.txt 仅 numpy>=1.24，ensemble.py 全仓无 TOE-SYLVA import 或 .lean 路径，无运行期/构建期代码依赖 |
| `sylva-sfra` | `consumes` | unverified | sylva-sfra/README.md L43：关联项目「TOE-SYLVA 母工程」——仅品牌谱系声明；Agent 2026-12-16 实取：requirements.txt 仅 numpy>=1.24，全仓无代码引用 TOE-SYLVA |
| `sylva-sva` | `consumes` | unverified | sylva-sva/README.md L44：关联项目「TOE-SYLVA 母工程」——仅品牌谱系声明；Agent 2026-12-16 实取：requirements.txt 纯 stdlib+numpy；sva_audit.py 全文 grep TOE-SYLVA/toe.sylva/lean → 零命中 |
| `sylva-vea` | `consumes` | unverified | sylva-vea/README.md L41：关联项目「TOE-SYLVA 母工程」——仅品牌谱系声明；Agent 2026-12-16 实取：requirements.txt 仅 numpy>=1.24, pandas>=2.0，无 TOE-SYLVA import |
| `bloombloomgarden` | `crosswalk` | verified | bloombloomgarden/src/app/api/research/sync/route.ts L16-L31：对 TOE-SYLVA 检出执行 git pull 与 rev-parse（TOE_SYLVA_PATH）；scripts/lean-evidence.mjs L27-L38、lean-self-check.mjs L170-L172、L203-L207：在 TOE 树内跑 git rev-parse 与 lake --version；TOE-SYLVA README L92 反向登记证据记录格式见 evidence-schema（bloom 为其消费方之一）——两仓间存在运行期桥接与格式谱系对称声明，crosswalk 成立；原登记中 Lean 补丁回写链已断属历史分支，不影响 crosswalk 语义 |
| `evidence-schema` | `crosswalk` | verified | TOE-SYLVA/README.md L92：「证据记录格式见 yimeng2026/evidence-schema」——口径指向；evidence-schema/UPSTREAM.md L13：固定提交 423836ba6f0c 登记 TOE-SYLVA 为证明状态/公理登记/模块健康度上游；docs/06-format-mapping.md 对应格式行——evidence-schema 已 verified consumes，双向声明成立 |
| `garden-registry` | `crosswalk` | verified | garden-registry/README.md L82：TOE-SYLVA 旗舰 Zenodo DOI 登记行；garden-registry/evidence/anchors.json：commits 段登记 yimeng2026/TOE-SYLVA @ dfc8b037… 与 zenodo DOI 锚点 |
| `bloombloomgarden` | `depends_on` | verified | bloombloomgarden/src/app/api/research/sync/route.ts L16-L31：对 TOE-SYLVA 检出执行 git pull 与 rev-parse（TOE_SYLVA_PATH，缺省 ../TOE-SYLVA）；scripts/lean-evidence.mjs L27-L38：必须设 TOE_SYLVA_LEAN_PROJECT 与 TOE_SYLVA_PATH，运行时在 TOE 树内跑 git rev-parse 与 lake --version 并对选定 .lean 取 sha256；scripts/lean-self-check.mjs L170-L172、L203-L207：读 TOE_SYLVA_PATH 且要求该目录含 lakefile；src/app/api/research/sylva-sync/route.ts L19-L21：未配置 TOE_SYLVA_PATH 即抛错。契约已漂移：bloom 现为 Kimi-only（.env.example L1、L5；README.md L30；src/lib/research-llm.ts L1、L35-L38、L69），TOE 侧仍按 Zhipu key 调用（TOE-SYLVA/framework/paper_screen/run_pipeline.py L212、L258、L603） |
| `PFE` | `fork_of` | verified | git rev-list 比对（2026-12-16 实取）：PFE 与 TOE-SYLVA 共享 187 个提交（2026-06-03 至 2026-06-29，恰为 PFE 最旧的 187 条历史），自有 65 个提交自 fe3b035（2026-06-30，父提交 f1c0b0fc 为共享提交）起，其中 41 条标题为 sync from TOE-SYLVA@…；PFE∩bloombloomgarden=0，PFE 未在 TOE 与 bloom 之间转发提交或产物，故为历史复制分叉而非桥接；last_verified: 2026-12-16（季度巡检脚本 tools/quarterly_toe_pfe_bloom_check.py 定期复核） |

**仓级证据**

- TOE-SYLVA/README.md L1-L16：自述定位与「关联项目」表
- yimeng2026/README.md L56：L0 形式源头（工程仓不可改写）

### toe-verification

- 产线 `sylva` ｜ 层 `foundation` ｜ 状态 `unverified` ｜ 🔒 归档
- 定位：TOE-SYLVA 拆出的验证工具集（证明率仪表盘 / 血缘校验 / 诚实审计 / 数值验证）；已归档只读
- 登记的关系类型：`archived_into`

**上游**（0）

（无）

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-registry` | `archived_into` | unverified | toe-verification/README.md L3：「最新有效版本见 garden-registry」（正确承接方）；原登记 TOE-SYLVA 为方向错误——本仓是 TOE-SYLVA 拆分的工具集（README L8：scripts/verification/sagemath_verification/audit/data），非归档回 TOE-SYLVA；修正方向：garden-registry。承接范围待定（garden-registry 运营登记表未收录地基线仓） |

**仓级证据**

- toe-verification/README.md L5-L9：归档声明 +「TOE-SYLVA 拆分出的工具集」
- yimeng2026/README.md L35：拆分冷存

### urban-rural-cluster-sim

- 产线 `urban` ｜ 层 `vertical` ｜ 状态 `verified`
- 定位：城乡发展模式层级组合与城市群动态仿真：模型 + 全网实证验证与阈值修正
- 登记的关系类型：`consumes`、`crosswalk`

**上游**（6）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `evidence-schema` | `consumes` | verified | urban-rural-cluster-sim/README.md L58：关联项目「evidence-schema \| 阈值标定与证据格式（prox 150→50、逐年 access 分位）」 |
| `garden-null-registry` | `consumes` | verified | urban-rural-cluster-sim/README.md L61：关联项目「garden-null-registry \| 距离-收缩 null 登记（§近城）」 |
| `garden-simulator` | `consumes` | verified | urban-rural-cluster-sim/README.md L59：关联项目「garden-simulator \| 模型/仿真引擎来源」；garden-simulator/README.md L69：urban-rural-cluster-sim 为「首个应用模型」 |
| `garden-cea` | `crosswalk` | verified | garden-registry/docs/真实链接图.md L144：garden-cea ↔ urban-rural-cluster-sim（园区耦合）；urban-rural-cluster-sim/README.md L62：产业园区迁移与城乡模式耦合 |
| `garden-registry` | `crosswalk` | verified | urban-rural-cluster-sim/README.md L60：关联项目「garden-registry \| 运营登记与开工判定」（登记口径对齐，无产物消费） |
| `yimeng2026.github.io` | `publishes` | verified | yimeng2026.github.io/README.md L6-L7：index.html 将访问重定向到 urban-rural-cluster-sim；仓库描述：Redirect to urban-rural-cluster-sim |

**下游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-cea` | `crosswalk` | verified | garden-registry/docs/真实链接图.md L144：garden-cea ↔ urban-rural-cluster-sim（园区耦合）；urban-rural-cluster-sim/README.md L62：产业园区迁移与城乡模式耦合 |
| `garden-registry` | `crosswalk` | verified | urban-rural-cluster-sim/README.md L60：关联项目「garden-registry \| 运营登记与开工判定」（登记口径对齐，无产物消费） |

**仓级证据**

- urban-rural-cluster-sim/README.md L58-L62：关联项目表
- GitHub 仓库描述（2026-12-15 实取）

### yimeng2026

- 产线 `portal` ｜ 层 `portal` ｜ 状态 `verified`
- 定位：组织门户：四条线导航、全景地图、全仓索引（由 tools/build_index.py 生成）与在线入口
- 登记的关系类型：`crosswalk`

**上游**（2）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `garden-index` | `crosswalk` | verified | yimeng2026/README.md L88 与 garden-index/README.md：门户「全仓索引」与花园「全花园目录」为两套同源目录（均由 GitHub API 生成，收录口径不同） |
| `garden-registry` | `crosswalk` | verified | yimeng2026/README.md L89、L238：门户登记 garden-registry 为运营登记入口；归档仓以 garden-registry 为最新有效版本指针 |

**下游**（3）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `research-os` | `consumes` | verified | research-os/METHOD.md §0：门户索引与关系规范沿用；新仓须在 relations.yaml 登记 |
| `garden-index` | `crosswalk` | verified | yimeng2026/README.md L88 与 garden-index/README.md：门户「全仓索引」与花园「全花园目录」为两套同源目录（均由 GitHub API 生成，收录口径不同） |
| `garden-registry` | `crosswalk` | verified | yimeng2026/README.md L89、L238：门户登记 garden-registry 为运营登记入口；归档仓以 garden-registry 为最新有效版本指针 |

**仓级证据**

- yimeng2026/README.md L22-L25、L56-L58：30 秒导航与层级/枢纽说明
- yimeng2026/tools/build_index.py：按 GROUPS 固定分组重写「全仓索引」表

### yimeng2026.github.io

- 产线 `portal` ｜ 层 `portal` ｜ 状态 `verified`
- 定位：GitHub Pages 跳转站：index.html 重定向到 urban-rural-cluster-sim（不含独立内容）
- 登记的关系类型：`publishes`

**上游**（0）

（无）

**下游**（1）

| 对方仓 | 关系 | 状态 | 证据 |
|---|---|---|---|
| `urban-rural-cluster-sim` | `publishes` | verified | yimeng2026.github.io/README.md L6-L7：index.html 将访问重定向到 urban-rural-cluster-sim；仓库描述：Redirect to urban-rural-cluster-sim |

**仓级证据**

- yimeng2026.github.io/README.md L6-L7：index.html 将访问重定向到 urban-rural-cluster-sim
- GitHub 仓库描述（2026-12-15 实取）：Redirect to urban-rural-cluster-sim

## Mermaid 关系图

```mermaid
%% 由 tools/repo_graph.py 生成，禁止手改
graph LR
  subgraph L_foundation["地基/基础设施"]
    bloombloomgarden["bloombloomgarden"]
    evidence_schema["evidence-schema"]
    FLORA["FLORA（归档）"]
    garden_adapter_core["garden-adapter-core"]
    garden_fcf["garden-fcf"]
    garden_stage_gate["garden-stage-gate"]
    PFE["PFE（归档）"]
    scale_origination_killtest["scale-origination-killtest"]
    sylva_cnf_theory["sylva-cnf-theory（归档）"]
    sylva_compile_baseline["sylva-compile-baseline"]
    sylva_papers["sylva-papers（归档）"]
    sylva_proven_corpus["sylva-proven-corpus（归档）"]
    TOE_SYLVA["TOE-SYLVA"]
    toe_verification["toe-verification（归档）"]
  end
  subgraph L_vertical["垂直产线"]
    ai_revit_refactored["ai-revit-refactored"]
    bloom_scores["bloom-scores"]
    CDSI["CDSI"]
    ctdna_modeling["ctdna-modeling"]
    drug_line["drug-line"]
    flow_topological_storage["flow-topological-storage"]
    frontier_breakthrough["frontier-breakthrough（归档）"]
    fyp109_map["fyp109-map"]
    garden_archive_decision["garden-archive-decision"]
    garden_audit_live["garden-audit-live"]
    garden_benchmark["garden-benchmark"]
    garden_cea["garden-cea"]
    garden_device_briefs["garden-device-briefs"]
    garden_enclosure["garden-enclosure"]
    garden_entropy_protocol["garden-entropy-protocol"]
    garden_forecast_null["garden-forecast-null"]
    garden_matfalsify["garden-matfalsify"]
    garden_medfalsify["garden-medfalsify"]
    garden_memristor["garden-memristor"]
    garden_nv_char["garden-nv-char"]
    garden_openbim_adapter["garden-openbim-adapter"]
    garden_opendata_test["garden-opendata-test"]
    garden_opt_baseline["garden-opt-baseline"]
    garden_qsafe_edge["garden-qsafe-edge"]
    garden_sim2real["garden-sim2real"]
    garden_sindy_null["garden-sindy-null"]
    garden_survey["garden-survey"]
    garden_vo2["garden-vo2"]
    garden_xai_falsify["garden-xai-falsify"]
    genome_evolution_platform["genome-evolution-platform"]
    njmu_literature["njmu-literature"]
    node_chwirut_holdout["node-chwirut-holdout（归档）"]
    node_fatigue_surrogate["node-fatigue-surrogate（归档）"]
    other_med_literature["other-med-literature"]
    petro_bio_platform["petro-bio-platform"]
    petro_co2_utilization["petro-co2-utilization"]
    petro_dac_cu["petro-dac-cu"]
    petro_geothermal["petro-geothermal"]
    petro_green_h2_nh3["petro-green-h2-nh3"]
    petro_lignin_aromatics["petro-lignin-aromatics"]
    petro_mda["petro-mda"]
    petro_mes_photosynthesis["petro-mes-photosynthesis"]
    petro_metal_fuel["petro-metal-fuel"]
    petro_plastic_recycling["petro-plastic-recycling"]
    petro_ptx_modeling["petro-ptx-modeling"]
    petro_saf["petro-saf"]
    product_forge["product-forge"]
    score_universal_ir["score-universal-ir"]
    urban_rural_cluster_sim["urban-rural-cluster-sim"]
  end
  subgraph L_tooling["工具与审计"]
    ai_capsule["ai-capsule"]
    ai_compute_audit["ai-compute-audit"]
    ai_lean_math["ai-lean-math"]
    axiom_debt_dashboard["axiom-debt-dashboard"]
    cave_slam_bench["cave-slam-bench"]
    cavegs_audit["cavegs-audit"]
    caveofdr_sim["caveofdr-sim"]
    cavewire["cavewire"]
    claim_proof_graph["claim-proof-graph"]
    conformance_kit["conformance-kit"]
    degeneracy_phase_study["degeneracy-phase-study"]
    eda_coverage_audit["eda-coverage-audit"]
    evtol_cost_audit["evtol-cost-audit"]
    flora_vcell_audit["flora-vcell-audit"]
    garden_baserate["garden-baserate"]
    garden_claimcheck["garden-claimcheck"]
    garden_contamination["garden-contamination"]
    garden_ecosystem["garden-ecosystem（归档）"]
    garden_freecad_adapter["garden-freecad-adapter"]
    garden_gatekeeper["garden-gatekeeper"]
    garden_imaging_audit["garden-imaging-audit"]
    garden_leakcheck["garden-leakcheck"]
    garden_meta_audit["garden-meta-audit"]
    garden_self_audit["garden-self-audit（归档）"]
    garden_simulator["garden-simulator"]
    garden_widgets["garden-widgets（归档）"]
    hop_damping_sweep["hop-damping-sweep"]
    hoptether["hoptether"]
    hopto_audit["hopto-audit"]
    humanoid_joint_bench["humanoid-joint-bench"]
    hydrogen_lcoh["hydrogen-lcoh"]
    leo_constellation_audit["leo-constellation-audit"]
    materials_ria_audit["materials-ria-audit"]
    medimaging_audit["medimaging-audit"]
    minilidar_supply_audit["minilidar-supply-audit"]
    observer_method_gardener["observer-method-gardener（归档）"]
    onefact["onefact"]
    proof_kernel_m0["proof-kernel-m0"]
    ria_instruments["ria-instruments"]
    ria_lint["ria-lint"]
    scholar_ip_kit["scholar-ip-kit"]
    seam_audit["seam-audit"]
    semi_equip_audit["semi-equip-audit"]
    solid_state_audit["solid-state-audit"]
    surgical_robot_audit["surgical-robot-audit"]
    sylva_ctia["sylva-ctia"]
    sylva_sfra["sylva-sfra"]
    sylva_sva["sylva-sva"]
    sylva_vea["sylva-vea"]
  end
  subgraph L_portal["门户与治理"]
    garden_cases["garden-cases"]
    garden_crosswalk["garden-crosswalk"]
    garden_demo["garden-demo"]
    garden_evidence_chain["garden-evidence-chain（归档）"]
    garden_feasibility["garden-feasibility"]
    garden_null_registry["garden-null-registry"]
    garden_registry["garden-registry"]
    petro_crosswalk["petro-crosswalk"]
    petro_registry["petro-registry"]
    yimeng2026["yimeng2026"]
    yimeng2026_github_io["yimeng2026.github.io"]
  end
  subgraph L_template["模板与索引"]
    delivery_os["delivery-os"]
    garden_index["garden-index"]
    garden_pipeline["garden-pipeline"]
    garden_templates["garden-templates"]
    heng["heng"]
    petro_index["petro-index"]
    petro_templates["petro-templates"]
    research_os["research-os"]
  end
  ai_capsule -->|consumes| score_universal_ir
  ai_compute_audit -->|consumes| garden_feasibility
  ai_compute_audit -->|consumes| research_os
  axiom_debt_dashboard -->|consumes| research_os
  axiom_debt_dashboard -->|consumes| TOE_SYLVA
  bloom_scores -->|consumes| garden_widgets
  bloombloomgarden -->|consumes| FLORA
  bloombloomgarden -.->|crosswalk| evidence_schema
  bloombloomgarden -.->|crosswalk| TOE_SYLVA
  bloombloomgarden -->|depends_on| TOE_SYLVA
  cave_slam_bench -->|consumes| garden_feasibility
  cave_slam_bench -->|consumes| research_os
  cavegs_audit -->|consumes| garden_feasibility
  cavegs_audit -->|consumes| research_os
  caveofdr_sim -->|consumes| garden_feasibility
  caveofdr_sim -->|consumes| research_os
  cavewire -->|consumes| garden_feasibility
  cavewire -->|consumes| research_os
  claim_proof_graph -->|consumes| research_os
  claim_proof_graph -->|consumes| TOE_SYLVA
  claim_proof_graph -.->|crosswalk| axiom_debt_dashboard
  degeneracy_phase_study -->|consumes| flow_topological_storage
  degeneracy_phase_study -->|consumes| research_os
  drug_line -.->|crosswalk?| evidence_schema
  drug_line -->|depends_on| ria_lint
  eda_coverage_audit -->|consumes| garden_feasibility
  eda_coverage_audit -->|consumes| research_os
  evidence_schema -->|consumes| bloombloomgarden
  evidence_schema -->|consumes| frontier_breakthrough
  evidence_schema -->|consumes| garden_ecosystem
  evidence_schema -->|consumes| garden_fcf
  evidence_schema -->|consumes| garden_widgets
  evidence_schema -->|consumes| observer_method_gardener
  evidence_schema -->|consumes| PFE
  evidence_schema -->|consumes| TOE_SYLVA
  evidence_schema -.->|crosswalk| garden_index
  evidence_schema -.->|crosswalk| sylva_sva
  evidence_schema -.->|crosswalk| sylva_vea
  evidence_schema -->|depends_on| ria_lint
  evidence_schema -.->|mirror| materials_ria_audit
  evtol_cost_audit -->|consumes| garden_feasibility
  evtol_cost_audit -->|consumes| research_os
  FLORA -->|archived_into?| garden_registry
  FLORA -->|consumes| TOE_SYLVA
  flora_vcell_audit -->|consumes| evidence_schema
  flora_vcell_audit -->|consumes| FLORA
  flora_vcell_audit -.->|crosswalk| garden_audit_live
  flora_vcell_audit -->|produces| garden_null_registry
  flow_topological_storage -->|consumes| research_os
  flow_topological_storage -->|consumes| TOE_SYLVA
  frontier_breakthrough -->|archived_into?| garden_registry
  frontier_breakthrough -.->|crosswalk| evidence_schema
  garden_audit_live -->|consumes| garden_baserate
  garden_audit_live -->|consumes| garden_benchmark
  garden_audit_live -->|consumes| garden_medfalsify
  garden_audit_live -->|consumes| garden_meta_audit
  garden_audit_live -->|consumes| garden_null_registry
  garden_audit_live -->|consumes| garden_stage_gate
  garden_baserate -->|consumes| evidence_schema
  garden_baserate -->|consumes| garden_stage_gate
  garden_benchmark -->|consumes| garden_memristor
  garden_benchmark -->|consumes| garden_sim2real
  garden_benchmark -->|consumes| garden_stage_gate
  garden_benchmark -->|consumes| garden_survey
  garden_cea -->|consumes| FLORA
  garden_cea -->|consumes| garden_claimcheck
  garden_cea -->|consumes| garden_feasibility
  garden_cea -->|consumes| garden_forecast_null
  garden_cea -->|consumes| garden_null_registry
  garden_cea -->|consumes| garden_stage_gate
  garden_cea -.->|crosswalk| urban_rural_cluster_sim
  garden_claimcheck -->|consumes| evidence_schema
  garden_claimcheck -->|consumes| garden_stage_gate
  garden_claimcheck -.->|crosswalk?| garden_fcf
  garden_contamination -->|consumes| garden_benchmark
  garden_contamination -->|consumes| garden_fcf
  garden_contamination -->|consumes| garden_gatekeeper
  garden_contamination -->|consumes| garden_leakcheck
  garden_contamination -->|consumes| garden_null_registry
  garden_contamination -->|consumes| garden_stage_gate
  garden_crosswalk -.->|crosswalk| garden_baserate
  garden_crosswalk -.->|crosswalk| garden_benchmark
  garden_crosswalk -.->|crosswalk| garden_cases
  garden_crosswalk -.->|crosswalk| garden_contamination
  garden_crosswalk -.->|crosswalk| garden_enclosure
  garden_crosswalk -.->|crosswalk| garden_fcf
  garden_crosswalk -.->|crosswalk| garden_feasibility
  garden_crosswalk -.->|crosswalk| garden_gatekeeper
  garden_crosswalk -.->|crosswalk| garden_leakcheck
  garden_crosswalk -.->|crosswalk| garden_medfalsify
  garden_crosswalk -.->|crosswalk| garden_memristor
  garden_crosswalk -.->|crosswalk| garden_meta_audit
  garden_crosswalk -.->|crosswalk| garden_null_registry
  garden_crosswalk -.->|crosswalk| garden_nv_char
  garden_crosswalk -.->|crosswalk| garden_stage_gate
  garden_crosswalk -.->|crosswalk| garden_vo2
  garden_demo -->|consumes| garden_fcf
  garden_demo -->|consumes| garden_meta_audit
  garden_demo -->|consumes| garden_null_registry
  garden_demo -->|depends_on| garden_stage_gate
  garden_device_briefs -->|consumes| evidence_schema
  garden_device_briefs -->|consumes?| garden_benchmark
  garden_device_briefs -->|consumes| garden_claimcheck
  garden_device_briefs -->|consumes?| garden_templates
  garden_device_briefs -->|consumes?| PFE
  garden_ecosystem -->|archived_into| garden_registry
  garden_ecosystem -.->|crosswalk| evidence_schema
  garden_enclosure -->|consumes| garden_forecast_null
  garden_enclosure -->|consumes| garden_stage_gate
  garden_enclosure -.->|crosswalk| garden_archive_decision
  garden_entropy_protocol -.->|crosswalk| garden_vo2
  garden_evidence_chain -->|archived_into| garden_registry
  garden_fcf -->|consumes| garden_stage_gate
  garden_fcf -.->|crosswalk?| garden_benchmark
  garden_feasibility -->|consumes| garden_baserate
  garden_feasibility -->|consumes| garden_benchmark
  garden_feasibility -->|consumes| garden_medfalsify
  garden_feasibility -->|consumes| garden_meta_audit
  garden_feasibility -->|consumes| garden_null_registry
  garden_feasibility -->|consumes| garden_stage_gate
  garden_forecast_null -->|consumes| evidence_schema
  garden_forecast_null -->|consumes| garden_baserate
  garden_forecast_null -->|consumes| garden_leakcheck
  garden_gatekeeper -->|consumes| garden_benchmark
  garden_gatekeeper -->|consumes| garden_fcf
  garden_gatekeeper -->|consumes| garden_sim2real
  garden_gatekeeper -->|consumes| garden_stage_gate
  garden_gatekeeper -->|consumes| garden_vo2
  garden_gatekeeper -->|consumes| PFE
  garden_gatekeeper -->|consumes| ria_instruments
  garden_imaging_audit -->|consumes| evidence_schema
  garden_imaging_audit -->|consumes| garden_baserate
  garden_imaging_audit -->|consumes| garden_leakcheck
  garden_imaging_audit -->|consumes| garden_medfalsify
  garden_imaging_audit -->|consumes| garden_null_registry
  garden_leakcheck -->|consumes| garden_stage_gate
  garden_leakcheck -.->|crosswalk?| garden_gatekeeper
  garden_matfalsify -->|consumes| FLORA
  garden_matfalsify -->|consumes| garden_memristor
  garden_matfalsify -->|consumes| garden_stage_gate
  garden_matfalsify -->|consumes| garden_survey
  garden_medfalsify -->|consumes| evidence_schema
  garden_medfalsify -->|consumes| FLORA
  garden_medfalsify -->|consumes| garden_baserate
  garden_medfalsify -->|consumes| garden_stage_gate
  garden_medfalsify -.->|crosswalk?| garden_cea
  garden_memristor -.->|crosswalk| garden_benchmark
  garden_memristor -.->|crosswalk| garden_nv_char
  garden_meta_audit -->|consumes| garden_cases
  garden_meta_audit -->|consumes| garden_fcf
  garden_meta_audit -->|consumes| garden_gatekeeper
  garden_meta_audit -->|consumes| garden_index
  garden_meta_audit -->|consumes| garden_null_registry
  garden_meta_audit -->|consumes| garden_stage_gate
  garden_meta_audit -->|consumes| sylva_compile_baseline
  garden_null_registry -->|consumes| FLORA
  garden_null_registry -->|consumes| garden_fcf
  garden_null_registry -->|consumes| garden_matfalsify
  garden_null_registry -->|consumes| garden_sindy_null
  garden_null_registry -->|consumes| garden_stage_gate
  garden_openbim_adapter -->|consumes| ai_revit_refactored
  garden_openbim_adapter -->|consumes| evidence_schema
  garden_openbim_adapter -.->|crosswalk| score_universal_ir
  garden_opendata_test -->|consumes| garden_baserate
  garden_opendata_test -->|consumes| garden_benchmark
  garden_opendata_test -->|consumes| garden_medfalsify
  garden_opendata_test -->|consumes| garden_meta_audit
  garden_opendata_test -->|consumes| garden_null_registry
  garden_opendata_test -->|consumes| garden_stage_gate
  garden_opt_baseline -->|consumes| garden_fcf
  garden_opt_baseline -->|consumes| garden_memristor
  garden_opt_baseline -->|consumes| garden_null_registry
  garden_opt_baseline -->|consumes| garden_stage_gate
  garden_opt_baseline -.->|crosswalk?| garden_gatekeeper
  garden_pipeline -->|consumes| garden_fcf
  garden_pipeline -->|consumes| garden_null_registry
  garden_pipeline -->|consumes| garden_stage_gate
  garden_pipeline -.->|crosswalk?| garden_gatekeeper
  garden_qsafe_edge -->|consumes| garden_archive_decision
  garden_qsafe_edge -->|consumes| garden_entropy_protocol
  garden_registry -.->|crosswalk| TOE_SYLVA
  garden_self_audit -->|archived_into| garden_registry
  garden_sim2real -->|consumes| garden_fcf
  garden_sim2real -->|consumes| garden_null_registry
  garden_sim2real -->|consumes| garden_opt_baseline
  garden_sim2real -->|consumes| garden_stage_gate
  garden_sim2real -.->|crosswalk?| garden_gatekeeper
  garden_simulator -->|consumes| garden_registry
  garden_sindy_null -->|consumes| garden_leakcheck
  garden_sindy_null -->|consumes| garden_stage_gate
  garden_sindy_null -->|consumes| garden_widgets
  garden_stage_gate -->|consumes?| FLORA
  garden_stage_gate -->|consumes?| PFE
  garden_stage_gate -->|consumes?| ria_instruments
  garden_stage_gate -.->|crosswalk?| evidence_schema
  garden_survey -->|consumes| garden_widgets
  garden_survey -.->|crosswalk?| garden_fcf
  garden_templates -->|consumes| garden_stage_gate
  garden_vo2 -.->|crosswalk?| garden_matfalsify
  garden_vo2 -.->|crosswalk| garden_memristor
  garden_vo2 -.->|crosswalk| garden_nv_char
  garden_widgets -->|archived_into?| garden_registry
  garden_widgets -.->|crosswalk| evidence_schema
  garden_xai_falsify -->|consumes| garden_gatekeeper
  garden_xai_falsify -->|consumes| garden_memristor
  hop_damping_sweep -->|consumes| garden_feasibility
  hop_damping_sweep -->|consumes| research_os
  hoptether -->|consumes| garden_feasibility
  hoptether -->|consumes| research_os
  hopto_audit -->|consumes| garden_feasibility
  hopto_audit -->|consumes| research_os
  humanoid_joint_bench -->|consumes| garden_feasibility
  humanoid_joint_bench -->|consumes| research_os
  hydrogen_lcoh -->|consumes| garden_feasibility
  hydrogen_lcoh -->|consumes| research_os
  leo_constellation_audit -->|consumes| garden_feasibility
  leo_constellation_audit -->|consumes| research_os
  materials_ria_audit -->|consumes| evidence_schema
  materials_ria_audit -->|consumes| TOE_SYLVA
  materials_ria_audit -->|depends_on| ria_lint
  medimaging_audit -->|consumes| garden_feasibility
  medimaging_audit -->|consumes| research_os
  minilidar_supply_audit -->|consumes| garden_feasibility
  minilidar_supply_audit -->|consumes| research_os
  node_chwirut_holdout -->|archived_into?| garden_registry
  node_chwirut_holdout -.->|crosswalk?| evidence_schema
  node_fatigue_surrogate -->|archived_into?| garden_registry
  node_fatigue_surrogate -.->|crosswalk?| evidence_schema
  observer_method_gardener -->|archived_into?| garden_registry
  observer_method_gardener -.->|crosswalk| evidence_schema
  onefact -->|depends_on| ai_capsule
  petro_bio_platform -->|consumes| petro_templates
  petro_co2_utilization -->|consumes| petro_templates
  petro_co2_utilization -->|produces| petro_ptx_modeling
  petro_co2_utilization -->|produces| petro_saf
  petro_crosswalk -.->|crosswalk| garden_crosswalk
  petro_crosswalk -.->|crosswalk| petro_co2_utilization
  petro_crosswalk -.->|crosswalk| petro_dac_cu
  petro_crosswalk -.->|crosswalk| petro_geothermal
  petro_crosswalk -.->|crosswalk| petro_green_h2_nh3
  petro_crosswalk -.->|crosswalk| petro_lignin_aromatics
  petro_crosswalk -.->|crosswalk| petro_mda
  petro_crosswalk -.->|crosswalk| petro_mes_photosynthesis
  petro_crosswalk -.->|crosswalk| petro_metal_fuel
  petro_crosswalk -.->|crosswalk| petro_plastic_recycling
  petro_crosswalk -.->|crosswalk| petro_ptx_modeling
  petro_crosswalk -.->|crosswalk| petro_registry
  petro_crosswalk -.->|crosswalk| petro_saf
  petro_crosswalk -.->|crosswalk| petro_templates
  petro_dac_cu -->|consumes| petro_templates
  petro_dac_cu -->|produces| petro_ptx_modeling
  petro_geothermal -->|consumes| petro_templates
  petro_geothermal -->|produces| petro_ptx_modeling
  petro_green_h2_nh3 -->|consumes| petro_templates
  petro_green_h2_nh3 -->|produces| petro_ptx_modeling
  petro_green_h2_nh3 -->|produces| petro_saf
  petro_index -->|consumes| petro_registry
  petro_index -.->|crosswalk| garden_index
  petro_lignin_aromatics -->|consumes| petro_templates
  petro_mda -->|consumes| petro_templates
  petro_mda -->|produces| petro_ptx_modeling
  petro_mda -->|produces| petro_saf
  petro_mes_photosynthesis -->|consumes| petro_templates
  petro_mes_photosynthesis -->|produces| petro_ptx_modeling
  petro_metal_fuel -->|consumes| petro_templates
  petro_metal_fuel -->|produces| petro_ptx_modeling
  petro_plastic_recycling -->|consumes| petro_templates
  petro_plastic_recycling -->|produces| petro_co2_utilization
  petro_ptx_modeling -->|consumes?| petro_templates
  petro_registry -.->|crosswalk| garden_registry
  petro_saf -->|consumes| petro_templates
  petro_templates -->|consumes| evidence_schema
  petro_templates -.->|crosswalk?| garden_templates
  petro_templates -.->|crosswalk| petro_registry
  PFE -->|archived_into?| garden_registry
  PFE -->|consumes| bloombloomgarden
  PFE -.->|crosswalk| evidence_schema
  PFE -->|fork_of| TOE_SYLVA
  product_forge -.->|crosswalk| ai_revit_refactored
  research_os -->|consumes| conformance_kit
  research_os -->|consumes| evidence_schema
  research_os -->|consumes| garden_feasibility
  research_os -->|consumes| garden_stage_gate
  research_os -->|consumes| TOE_SYLVA
  research_os -->|consumes| yimeng2026
  ria_instruments -->|consumes| TOE_SYLVA
  ria_instruments -->|produces| evidence_schema
  ria_instruments -->|produces| garden_meta_audit
  ria_lint -.->|mirror| materials_ria_audit
  scale_origination_killtest -->|consumes| TOE_SYLVA
  score_universal_ir -->|produces| bloom_scores
  seam_audit -->|consumes| score_universal_ir
  seam_audit -->|depends_on| ai_capsule
  semi_equip_audit -->|consumes| garden_feasibility
  semi_equip_audit -->|consumes| research_os
  solid_state_audit -->|consumes| garden_feasibility
  solid_state_audit -->|consumes| research_os
  surgical_robot_audit -->|consumes| garden_feasibility
  surgical_robot_audit -->|consumes| research_os
  sylva_cnf_theory -->|archived_into| TOE_SYLVA
  sylva_compile_baseline -->|consumes| TOE_SYLVA
  sylva_ctia -->|consumes| evidence_schema
  sylva_ctia -->|consumes?| TOE_SYLVA
  sylva_papers -->|archived_into| TOE_SYLVA
  sylva_proven_corpus -->|archived_into?| garden_registry
  sylva_sfra -->|consumes?| TOE_SYLVA
  sylva_sva -->|consumes| evidence_schema
  sylva_sva -->|consumes?| TOE_SYLVA
  sylva_vea -->|consumes| evidence_schema
  sylva_vea -->|consumes?| TOE_SYLVA
  TOE_SYLVA -.->|crosswalk| evidence_schema
  toe_verification -->|archived_into?| garden_registry
  urban_rural_cluster_sim -->|consumes| evidence_schema
  urban_rural_cluster_sim -->|consumes| garden_null_registry
  urban_rural_cluster_sim -->|consumes| garden_simulator
  urban_rural_cluster_sim -.->|crosswalk| garden_registry
  yimeng2026 -.->|crosswalk| garden_index
  yimeng2026 -.->|crosswalk| garden_registry
  yimeng2026_github_io -->|publishes| urban_rural_cluster_sim
```
