# 决策记录：TOE-PFE-BLOOM 关系判定（2026-12-16）

- 状态：已采纳（同步写入 `relations/relations.yaml` 与 `docs/REPO-RELATIONS-SPEC.md` v1.1）
- 范围：**只改 `yimeng2026` 的关系图与文档**；`PFE`、`TOE-SYLVA` 为归档/只读对象，本次未改动其任何内容
- 结论摘要：
  1. **PFE 是 TOE-SYLVA 的历史复制分叉，不是桥**（187 个共享提交、65 个自有提交、与 bloom 0 交集；概念迁移方向是 bloom→PFE）。
  2. **TOE→bloom 是运行期依赖，且契约已漂移**（旧 Zhipu key vs 现在的 Kimi-only）。
  3. **bloom 回写 TOE 的 Lean 补丁链已断**（源提交在公开 TOE 不存在、三处 sha256 不符）。

---

## 1. 证据与复核命令

工作区内的三份检出均为 depth=1 浅克隆，无法比对历史；因此在 `/tmp/an` 做**只读**的 blobless 克隆（不改任何工作区、不写任何仓库）：

```bash
for r in PFE TOE-SYLVA bloombloomgarden; do
  git clone --filter=blob:none --no-checkout https://github.com/yimeng2026/$r.git /tmp/an/$r
done
git -C /tmp/an/PFE            rev-list --all | sort > /tmp/an/pfe.txt
git -C /tmp/an/TOE-SYLVA      rev-list --all | sort > /tmp/an/toe.txt
git -C /tmp/an/bloombloomgarden rev-list --all | sort > /tmp/an/bloom.txt
comm -12 /tmp/an/pfe.txt /tmp/an/toe.txt  | wc -l    # PFE∩TOE
comm -23 /tmp/an/pfe.txt /tmp/an/toe.txt  | wc -l    # PFE 自有
comm -12 /tmp/an/pfe.txt /tmp/an/bloom.txt | wc -l   # PFE∩bloom
comm -12 /tmp/an/toe.txt /tmp/an/bloom.txt | wc -l   # TOE∩bloom
```

实际输出（2026-12-16）：

```
PFE --all=252 origin/main=252
TOE-SYLVA --all=984 origin/main=892
bloombloomgarden --all=406 origin/main=385
PFE∩TOE=187
PFE自有=65
PFE∩bloom=0
TOE∩bloom=0
```

`origin/main` 单分支口径结果相同（187 / 65 / 0）。分叉边界：

```bash
git -C /tmp/an/PFE rev-list --reverse origin/main | head -187 | grep -cFf /tmp/an/toe.txt
# 187   → 共享段恰为 PFE 最旧的 187 条历史（2026-06-03 至 2026-06-29）
git -C /tmp/an/PFE log -1 --format='%H %ad %s' --date=short fe3b03596b607cf3e2037b60f34a03021b0c69f1
# fe3b03596b607cf3e2037b60f34a03021b0c69f1 2026-06-30 sync(SYLVA): ... from TOE-SYLVA@e6c1075
git -C /tmp/an/PFE rev-parse fe3b03596b607cf3e2037b60f34a03021b0c69f1^
# f1c0b0fc3dafb4da65b5a28f7dfdf82c4cf21d30（2026-06-29，存在于 TOE-SYLVA）
```

PFE 的 65 条自有提交中 41 条标题为 `sync from TOE-SYLVA@…` / 同步，即一次性复制后单向取数，没有反向回写。

### 1.1 补丁回写链：源提交不存在

```bash
for r in TOE-SYLVA PFE bloombloomgarden; do
  git -C /tmp/an/$r cat-file -e 06cb70e503f60bd0c4a5bcadd4e9a0e837fcd01b^{commit}
  echo "$r cat-file EXIT=$?"
done
# TOE-SYLVA cat-file EXIT=128
# PFE cat-file EXIT=128
# bloombloomgarden cat-file EXIT=128
```

`bloom/research/formalization/` 下 13 份 JSON（11 个 `*-lean-audit.json`、`reaction-lake-self-check.json`、`reaction-lean-history-diff.json`）与 `REACTION_NETWORK_LEAN_AUDIT_2026-11-08.md` 登记的源提交都是 `06cb70e503f60bd0c4a5bcadd4e9a0e837fcd01b`，`repository` 记为 `TOE-SYLVA-pull` / 本地 `D:\kimi-workspace\TOE-SYLVA-pull`，即一个**未公开的本地检出**。公开 TOE 中也没有以 `06cb70e` 开头的提交。

### 1.2 补丁回写链：三处 sha256 不符

公开 TOE-SYLVA `origin/main`（`d85d1d68`，2026-12-15）实际值：

```bash
for p in BerryConnection.lean BerryCurvature.lean TOE_SYLVA_Solutions/BerryCurvature_GaugeInvariance.lean; do
  git -C /tmp/an/TOE-SYLVA show origin/main:sylva_formalization/SylvaFormalization/$p | sha256sum
done
```

| 原文件 | bloom 登记的 originalSha256 | 公开 TOE main 实际 | 备注 |
|---|---|---|---|
| `BerryConnection.lean` | `2e0066e9063e3639ba16ce6105aaf965685e54a7a7c12f6ebef55ae6c5fc0ee8` | `b0b4d2dc04b1c56bf9a254c063d09347f7299ba42f6e6ea88b9b21988e584617` | CRLF 口径下与公开修订 `0e2c830b`（2026-08-10）一致 |
| `BerryCurvature.lean` | `de9bcbd15cecc346b2a9135b8b44cb21cc3db4422775506d08928b94a8f5958d` | `b63c02e5a3c1b25fb68e67bdc40491414a2151e8cc77d6feed2194a313eeadf7` | CRLF 口径下与公开修订 `45bfc774`（2026-06-27）一致 |
| `TOE_SYLVA_Solutions/BerryCurvature_GaugeInvariance.lean` | `902c7e400e061bbac6d9c2955b463ba6adca4b3e12bd98e3b117524432df62c8` | `e6d689600c121899bb7a5d77019c485494cb7e878ff80af92bf090236158984a` | 公开 TOE 全部 3 个修订（含 CRLF 口径）均无此哈希 |

**不计入断链的部分（避免误报）**：bloom 侧 6 个 patch/proof 文件（5 个 `.patch` + `BerryCurvatureGaugeInvariance3D.lean`）的登记哈希，等于仓库内 LF 文件转成 CRLF 后的 sha256（审计在 Windows 生成，仓库 `.gitattributes` 为 `* text=auto` 归一为 LF），属行尾口径差异，不是内容不符。

bloom 自身也写明未回写：`research/formalization/BERRY_CURVATURE_LEAN_AUDIT_2026-11-08.md` L28「外部源文件 SHA-256 保持 `de9bcbd1…`，没有回写外部项目」；`berry-curvature-lean-audit.json` 的 `validation.externalSourceModified=false`。仓库内无任何向 TOE 推送的代码（`grep -rn "git push"` 仅命中无关脚本）。

### 1.3 契约漂移：旧 Zhipu key vs 现在的 Kimi-only

| 侧 | 证据 |
|---|---|
| bloom 现为 Kimi-only | `bloombloomgarden/.env.example` L1「Kimi-native headless Garden configuration template」、L5 `KIMI_API_KEY`；`README.md` L30「填写 `KIMI_API_KEY`…」；`src/lib/research-llm.ts` L1、L35-L38、L69（默认走 `kimiChat`，`zhipu` 仅在显式指定且池中存在时启用）；`启动说明.md` L43「`.env` 中 GLM/Zhipu key 已失效可忽略」 |
| TOE 侧仍按 Zhipu 契约 | `TOE-SYLVA/framework/paper_screen/run_pipeline.py` L212 `def sse_chat(..., model="glm-5.1", provider="zhipu")`、L258 `attempts = [("glm-5.1", "zhipu")]`、L603 `load_env_key("ZHIPU_API_KEY") or load_env_key("GLM51_API_KEY_1")`；`TOE-SYLVA/papers/辐射压力_公理化研究/02_千界花园评议记录.md` L9 记录 Zhipu key 全部 401 |

### 1.4 运行期依赖（TOE→bloom 供给方向）

bloom 在 TOE 检出目录内执行 git/lake，缺配置即抛错：

- `src/app/api/research/sync/route.ts` L16-L31：只接受 `TOE-SYLVA` / `PFE`，对 `TOE_SYLVA_PATH`（缺省 `../TOE-SYLVA`）执行 `git pull --stat`、`rev-parse HEAD`。
- `scripts/lean-evidence.mjs` L27-L38：必须设 `TOE_SYLVA_LEAN_PROJECT` / `TOE_SYLVA_PATH`，在 TOE 树内跑 `git rev-parse`、`lake --version`，并对选定 `.lean` 取 sha256。
- `scripts/lean-self-check.mjs` L170-L172、L203-L207：读 `TOE_SYLVA_PATH`、要求该目录含 `lakefile`。
- `src/app/api/research/sylva-sync/route.ts` L19-L21：未配置 `TOE_SYLVA_PATH` 即抛错。

### 1.5 概念迁移方向 bloom→PFE

- `PFE/docs/qianjie-garden-pattern.md` L1、L10：千界花园架构模式「已学习并固化」。
- `PFE/PFE_ROADMAP.md` L87-L93：`pfe_bridges/qianjie_bridge.py` 为千界花园 API 客户端。
- `PFE/docs/TOE_REPOSITORY_GOVERNANCE.md` L60：研究调度与多模型工作流由 `bloombloomgarden` 承载。
- PFE 自有提交 2026-07-02「v4.10: pfe-bridges 千界花园集成线完成」、2026-07-03「v4.13: 千界花园架构整合」。
- 与 bloom 共享提交 0 个 → 迁移发生在概念/模式层，不是代码血缘。

---

## 2. 登记结果（`relations/relations.yaml`）

| 主体 | 类型 | 客体 | 状态 | 说明 |
|---|---|---|---|---|
| `PFE` | `fork_of` | `TOE-SYLVA` | `verified` | **替换**原 `consumes`（原证据引用的门户 README 行号已漂移 L237→L252，且 `sylva-release/` 实为历史副本，不再按运行期消费登记） |
| `PFE` | `consumes` | `bloombloomgarden` | `verified` | 概念/模式迁移 bloom→PFE；共享提交 0 |
| `bloombloomgarden` | `depends_on` | `TOE-SYLVA` | `verified` | 运行期依赖；证据写明契约漂移 |
| `bloombloomgarden` | `crosswalk` | `TOE-SYLVA` | `unverified` | 补丁回写链已断 + TOE 侧反向调用声明，按 §2.5 记为双向声明 |

仓级 `status` 未变（`PFE`、`bloombloomgarden`、`TOE-SYLVA` 仍为 `unverified`）。统计：边 265 → 268，verified 214 → 216，unverified 51 → 52，关系类型 8 → 9。

> 口径修订（2026-12-16）：初版曾登记 `bloombloomgarden ↔ PFE` 的 `crosswalk` + `unverified`（bloom sync 路由的 PFE 分支与 PFE「回传结果」声明）。复核后按「只保留已核验方向」的口径删除该边，`PFE → bloombloomgarden` 的 `consumes` 保持不变；相关代码证据留在本记录 §1.5 与 §6，不进图谱。

### 2.1 为什么补丁链与反向调用不登记为流向边

`bloom depends_on TOE-SYLVA` 的流向是 TOE→bloom；若再把「bloom 回写 TOE」或「TOE 调用 bloom」登记为流向边，同一对仓会出现方向相反的两条流向边，构成二元环（R003/R004 直接报错）。按 §2.5 的双向声明口径，反向声明登记为 `crosswalk` + `unverified`，并把两条原文都写进 `evidence`；已核验的单向流向边保留。

---

## 3. 新增关系类型 `fork_of`

现有 8 类没有「历史复制分叉」：用 `consumes` 会把一次性复制写成持续消费（正是「桥」的误读），用 `mirror` 会把带 65 条自有提交的仓写成 generate-don't-author 镜像。因此新增：

```yaml
  fork_of:
    stored_in: upstream
    subject: "分叉仓"
    object: "源仓"
    provider: object
    acyclic: true
    description: "A 是 B 的历史复制分叉：共享提交历史并叠加自有提交，内容自 B 复制而来；不表示运行期桥接"
```

工具无需改动（校验按注册表通用处理）：流向为源仓 → 分叉仓，进入 R004 成环判定；`provider: object` 使归档源仓仍受 R005 约束。`tests/test_repo_graph.py` 的关系类型数断言同步 8 → 9。

---

## 4. 边界与未改动

- 未改动 `PFE`、`TOE-SYLVA`、`bloombloomgarden` 任何文件；全部比对在 `/tmp/an` 的只读克隆上完成。
- 未改 `README.md`、`index.json`、`tools/build_index.py`（门户索引由脚本生成，手改会被 CI 拦下）。
- 未新增仓、未改仓名、未动命名例外与产业链主干。

---

## 5. 复核与回滚

复核：

```bash
python3 tools/repo_graph.py                 # 重新生成 RELATIONS.md / relations.json / relations/relations.mmd
python3 tools/repo_graph.py --check         # 校验 + 生成物一致性（CI 用）
python3 -m unittest discover -s tests -v
python3 tools/build_index.py --offline      # 门户索引快照一致性
```

回滚（单次提交内）：

```bash
git revert <本次提交>        # 或恢复 relations.yaml / docs/ 后重跑 python3 tools/repo_graph.py
```

回滚只影响 `yimeng2026`；三份生成物必须与 `relations.yaml` 同批回滚，否则 `--check` 会报漂移（退出码 2）。

---

## 6. 未核验项（诚实清单）

1. **共享/自有提交数随时钟漂移**：187 / 65 / 0 是 2026-12-16 的快照；PFE 已归档、TOE 仍在推送，TOE 侧新增提交不会改变交集，但复核时需重新取数。
2. **源提交 `06cb70e…` 不可复现**：它属于未公开的本地检出，无法判断该检出与公开 TOE 的差异范围；只能判定「公开链路上不可验证」。
3. **两处 originalSha256 可在更早公开修订的 CRLF 口径下复现**（`0e2c830b`、`45bfc774`），说明 bloom 审计基线大致对应 2026-06/08 的公开 TOE；但登记的提交号本身不在公开历史中，链路仍判为断裂。
4. **bloom 的 PFE 同步分支是否被实际调用**未核验（`src/app/api/research/sync/route.ts` L16-L31 存在 `PFE_PATH` 分支，但无运行证据）。按 2026-12-16 口径**不登记为边**，图谱只保留 `PFE → bloombloomgarden` 的已核验方向；此处留档，避免后续把它误当作已核验关系。
5. **契约漂移未修复**：两端分属归档仓与运行中枢纽，本次只登记不改动；如需对齐，另立任务。
6. 顺带发现（未修）：`tools/build_index.py` 的 `GROUPS` 含 `scholar-ip-kit`，但 `relations.yaml` 未登记该仓，R010 告警 1 条；不在本次范围，已记入规范 §7。

---

## 7. 演化方向执行登记（2026-12-16 第二轮）

论文 7.3 四条演化方向逐条拆解为动作清单，**区分为"本轮直接做"（全在 yimeng2026 仓内，不碰归档仓，不碰 bloom 活跃仓）、"待拍板"（涉及归档/活跃仓的不可逆操作）、"禁止执行"**。

### 7.1 四条演化方向原文与动作映射

#### 7.3.1 PFE 归档不再演进

| 动作 | 仓 | 改什么 | 风险 | 判定 |
|---|---|---|---|---|
| relations.yaml PFE 主条目补 `note:` 字段 | yimeng2026 | `note: "fork_of TOE-SYLVA（187 共享 + 65 自有，分叉边界 2026-06-30）；历史快照，不再同步"` | P2 | **本轮已做** |
| fork_of 边 evidence 末尾补 `last_verified: 2026-12-16` | yimeng2026 | 现有 evidence 追加尾注 | P3 | **本轮已做** |
| PFE README 加政策说明 | PFE（归档仓） | README 追加 | P1 归档仓禁动 | **待拍板** |
| 从 TOE 清理 PFE 独有代码 | TOE | 删文件/删目录 | P0 不可逆 | **禁止** |

#### 7.3.2 bloom 契约对齐

| 动作 | 仓 | 改什么 | 风险 | 判定 |
|---|---|---|---|---|
| bloom 侧 `src/lib/research-llm.ts` / `.env.example` / `启动说明.md` 加注释"TOE 侧默认 Zhipu 未对齐" | bloom（活跃） | 3 处代码注释 | P1 活跃仓 | **待拍板** |
| TOE 侧 `framework/paper_screen/run_pipeline.py` L212 加注释"bloom 已 Kimi-only" | TOE（归档仓） | 归档仓代码注释 | P2 归档仓 | **待拍板** |
| 改 bloom/TOE 运行时 provider 默认值 | bloom + TOE | 运行时行为 | P0 不可逆 | **禁止** |

#### 7.3.3 季度巡检脚本

| 动作 | 仓 | 改什么 | 风险 | 判定 |
|---|---|---|---|---|
| 新建 `tools/quarterly_toe_pfe_bloom_check.py`（blobless clone + sparse-checkout bloom/research/formalization） | yimeng2026 | 新增只读巡检脚本 | P2 | **本轮已做** |
| 新建 `.github/workflows/quarterly-check.yml`（每周五 UTC 23:00 Cron，commit 快照到 `artifacts/toe_pfe_bloom_snapshot_YYYY-MM-DD.json`，commit message 含 `[skip ci]`） | yimeng2026 | 新增 Cron 工作流 | P2 | **本轮已做** |

#### 7.3.4 清理 bloom 审计中不存在的提交引用

**本巡检实取**：bloom `research/formalization/` 下 **14 份文件、18 处**仍引用 `06cb70e503f60bd0c4a5bcadd4e9a0e837fcd01b`（三仓均不存在）。具体分布：

| 文件 | 引用数 |
|---|---|
| `reaction-lean-history-diff.json` | 2 |
| `reaction-network-lean-audit.json` | 1 |
| `reaction-lake-self-check.json` | 4 |
| 其他 11 份 `*-lean-audit.json` | 各 1 |
| `REACTION_NETWORK_LEAN_AUDIT_2026-11-08.md` | 1 |

改法为**逐文件替换**：`06cb70e…` → `"local-only-not-public"`（保留字段结构，不改 schema），`TOE-SYLVA-pull` → 公开 `TOE-SYLVA` + 旁注"见本决策记录 §1.1"。**涉及仓 bloom 活跃仓的 14 个文件**，属批量修改但字段值替换可完全回滚。判定：**待拍板**。

### 7.2 本轮已做变更（全在 yimeng2026）

- `relations/relations.yaml`：PFE 主条目补 `note:`，fork_of 边 evidence 补 `last_verified` 尾注
- `tools/quarterly_toe_pfe_bloom_check.py`：新建，blobless clone 三仓 + sparse-checkout bloom research/formalization，输出 JSON 快照
- `.github/workflows/quarterly-check.yml`：新建每周五 Cron 工作流，commit 快照（`[skip ci]`）
- `artifacts/toe_pfe_bloom_snapshot_2026-12-16.json`：首次快照，含 187/65/0 交集、fork 边界、bloom 18 处失踪提交引用、TOE 三处基线哈希
- 本文件追加 §7 演化方向执行登记

本轮**未触碰**：PFE / TOE-SYLVA / bloombloomgarden 任何工作区文件；未触碰 bloom 的 `src/lib/research-llm.ts` 等业务代码。

### 7.3 待拍板清单（需用户显式确认）

1. **7.3.1** 是否允许在 PFE（归档仓）README 追加"fork_of TOE-SYLVA，历史快照，不再同步"的政策说明？
2. **7.3.2** 是否允许在 bloom（活跃仓）三处代码文件加"TOE 侧契约未对齐"的注释？
3. **7.3.2** 是否允许在 TOE（归档仓）`run_pipeline.py` L212 加"bloom 已 Kimi-only"的注释？
4. **7.3.4** 是否允许对 bloom（活跃仓）`research/formalization/` 下 14 个文件执行批量字段值替换（18 处 `06cb70e…` → `local-only-not-public`）？替换完全回滚（git revert 单文件或批量），但属于活跃仓改动。

### 7.4 禁止执行（不可逆）

- 从 TOE-SYLVA 清理 PFE 独有代码（删文件/删目录）
- 改 bloom 或 TOE 的运行时 provider 默认值（Zhipu ↔ Kimi）
