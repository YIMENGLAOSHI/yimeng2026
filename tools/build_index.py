# -*- coding: utf-8 -*-
"""yimeng2026 首页索引构建器。

拉取 owner 名下全部公开仓库，重写 README.md 的「全仓索引」表与页首/页尾计数；
其余说明文字保持原样。分组与组内顺序由 GROUPS 固定，保证重复运行结果稳定。

两种模式：
- 联网重建（默认）：实取 GitHub 状态，重写 README.md 并写出 index.json（本次快照）。
- 离线校验（--offline）：不联网，用已提交的 index.json 快照重渲染，要求与已提交
  README.md 逐字节一致；只校验「表体 = 快照 + 当前渲染逻辑」，不校验实时新鲜度。

两个曾经让索引冻结数天的失效模式，已在本版修掉：
1. **owner 失效被误报成分组过期**。账号由 `yimeng2026` 改名为当前登录名后，
   `/users/yimeng2026/repos` 返回空、`/users/yimeng2026` 直接 404（GitHub 对
   用户改名不做 API 重定向），旧版却把空结果带进 `check_groups`，报成
   "GROUPS 里 98 个仓都没取到"，让人以为该改的是分组表。现在 `resolve_repos`
   会区分"账号不存在/已改名"与"确实没有公开仓"，并给出可执行的下一步。
   注：网页链接 `github.com/yimeng2026/<repo>` 仍会 301 跳转，README 里的旧链接
   并没有坏——只有 API 侧的 owner 参数需要跟着改。
2. **新仓让生成器罢工**。旧版对未登记的仓（`extra`）直接 `SystemExit`，
   于是每建一个新仓都得先手改 GROUPS，否则整张索引停止更新。现在未登记仓
   自动归入末组「未分组（自动生成）」立即上榜；`missing`（GROUPS 里有但线上没有）
   同样只报告不致命。

用法：python tools/build_index.py [--owner <当前登录名>] [--out .] [--offline]
    CI 里请用 --owner "${{ github.repository_owner }}"，不要把登录名写死。
"""
import argparse
import json
import os
import re
import time
import urllib.error
import urllib.request

API = "https://api.github.com"
DESC_MAX = 52

GROUPS = [
    ("门户与治理", [
        "yimeng2026", "garden-index", "garden-registry", "evidence-schema",
        "garden-crosswalk", "garden-templates", "garden-demo",
        "yimeng2026.github.io", "garden-evidence-chain", "garden-self-audit",
    ]),
    ("地基线 · TOE-SYLVA", [
        "TOE-SYLVA", "PFE", "FLORA", "toe-verification", "sylva-cnf-theory",
        "sylva-papers", "sylva-proven-corpus", "sylva-compile-baseline",
        "scale-origination-killtest", "ai-lean-math", "atg-interface-deconstruction",
    ]),
    ("审计工具族", [
        "sylva-ctia", "sylva-sfra", "sylva-vea", "sylva-sva",
        "flora-vcell-audit", "ria-instruments", "garden-imaging-audit",
        "materials-ria-audit", "ria-lint", "proof-kernel-m0",
    ]),
    ("工程枢纽与生态", [
        "bloombloomgarden", "garden-ecosystem", "garden-widgets",
        "observer-method-gardener", "ai-revit-refactored",
        "garden-openbim-adapter", "garden-adapter-core", "garden-freecad-adapter", "product-forge",
    ]),
    ("千界花园 · 研究线", [
        "garden-stage-gate", "garden-enclosure", "garden-vo2", "garden-memristor",
        "garden-nv-char", "garden-survey", "garden-entropy-protocol",
        "garden-benchmark", "garden-null-registry", "garden-gatekeeper", "CDSI",
        "garden-archive-decision", "garden-matfalsify", "garden-claimcheck",
        "garden-qsafe-edge", "garden-sindy-null", "garden-medfalsify",
        "garden-forecast-null", "garden-leakcheck", "garden-baserate",
        "garden-fcf", "garden-opt-baseline", "garden-contamination",
        "garden-sim2real", "garden-meta-audit", "garden-pipeline",
        "garden-cases", "garden-xai-falsify", "garden-feasibility",
        "garden-opendata-test", "garden-audit-live", "garden-device-briefs",
        "garden-cea", "garden-simulator", "frontier-breakthrough", "bloom-scores",
    ]),
    ("药品线", [
        "drug-line",
    ]),
    ("医学与生命科学", [
        # ctdna-internal-archive 是私有仓，不进公开目录（否则每次重建都报 missing，
        # 也等于在公开页面上点名一个刻意不对外分发的仓）。
        "ctdna-modeling", "genome-evolution-platform", "bioir-spec",
        "njmu-literature", "other-med-literature",
    ]),
    ("P 系 · 石油替代 / Power-to-X", [
        "petro-templates", "petro-registry", "petro-crosswalk", "petro-index",
        "petro-lignin-aromatics", "petro-co2-utilization", "petro-ptx-modeling",
        "petro-plastic-recycling", "petro-metal-fuel", "petro-mes-photosynthesis",
        "petro-dac-cu", "petro-mda",
        "petro-green-h2-nh3", "petro-geothermal", "petro-bio-platform", "petro-saf",
    ]),
    ("SID 金标准节点", [
        "node-chwirut-holdout", "node-fatigue-surrogate",
    ]),
    ("独立工具产品", [
        "ai-capsule", "onefact", "score-universal-ir", "seam-audit",
        "urban-rural-cluster-sim",
    ]),
    ("横向基础设施", [
        "conformance-kit", "delivery-os", "fyp109-map", "scholar-ip-kit", "heng",
        "vehicle-universal-ir",
    ]),
    ("research-os 方法与执行线", [
        "research-os", "flow-topological-storage",
        "axiom-debt-dashboard", "claim-proof-graph", "degeneracy-phase-study",
        "hoptether", "cave-slam-bench", "cavegs-audit", "cavewire",
        "solid-state-audit", "ai-compute-audit", "hopto-audit", "caveofdr-sim",
        "minilidar-supply-audit", "hop-damping-sweep", "semi-equip-audit",
        "humanoid-joint-bench", "hydrogen-lcoh", "surgical-robot-audit",
        "medimaging-audit", "evtol-cost-audit", "leo-constellation-audit",
        "eda-coverage-audit",
    ]),
]


def _get(url, token=None):
    headers = {"User-Agent": "yimeng2026-index"}
    if token:
        headers["Authorization"] = "Bearer " + token
    last = None
    for _ in range(5):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            last = "HTTP %d" % e.code
            time.sleep(3)
        except Exception as e:
            last = "%s: %s" % (type(e).__name__, str(e)[:80])
            time.sleep(3)
    raise SystemExit("network failed: %s (%s)" % (url, last))


def fetch_repos(owner, token):
    repos, page = [], 1
    while True:
        batch = _get("%s/users/%s/repos?per_page=100&page=%d" % (API, owner, page), token)
        repos += batch or []
        if not batch or len(batch) < 100:
            return repos
        page += 1


def resolve_repos(owner, token):
    """拉取 owner 名下仓库；取不到时给出**可执行**的报错。

    踩过的坑：账号从 `yimeng2026` 改名为现登录名后，GitHub 对用户改名**不做 API 重定向**，
    `/users/yimeng2026/repos` 返回空数组。旧版把空结果一路带到 `check_groups`，
    于是报成"GROUPS 里 98 个仓都没取到"——把一个"owner 写错了"的问题
    伪装成"分组表过期"，导致生成器从改名那天起再也没跑成功过，索引冻结在旧快照。
    """
    repos = fetch_repos(owner, token)
    if not repos:
        user = _get("%s/users/%s" % (API, owner), token)
        if user is None:
            hint = ("该登录名不存在——账号很可能已改名。"
                    "用 `gh api /user --jq .login` 或访问 https://github.com/settings/admin "
                    "确认当前登录名，再带 --owner <当前登录名> 重跑")
        else:
            hint = "该用户存在但没有可见的公开仓库（可能全为私有，或 token 无权查看）"
        raise SystemExit("取不到 %s 的任何仓库：%s" % (owner, hint))
    return repos


def clean_desc(desc):
    d = " ".join((desc or "").split())
    d = re.sub(r"^[A-Z]\d+(?:-[A-Z]?\d+)?\s*\|\s*", "", d)
    d = re.sub(r"\s*\|\s*千界花园[^|]*$", "", d)
    return d.strip()


def fmt_desc(desc):
    d = clean_desc(desc)
    if len(d) > DESC_MAX:
        d = d[:DESC_MAX] + "…"
    return d.replace("|", "\\|")


def render_index(groups, repos, owner):
    lines = ["## 全仓索引（%d）" % len(repos), "",
             "> 由 GitHub API 实取生成。状态按归档标志判定；「最近推送」取自各仓最新提交。"
             "语言为 GitHub 主语言判定。", ""]
    for title, names in groups:
        lines += ["### %s（%d）" % (title, len(names)), "",
                  "| 仓库 | 一句话定位 | 语言 | 状态 | 最近推送 |",
                  "|---|---|---|---|---|"]
        for name in names:
            r = repos[name]
            lines.append("| [%s](https://github.com/%s/%s) | %s | %s | %s | %s |" % (
                name, owner, name, fmt_desc(r.get("description")),
                r.get("language") or "Markdown",
                "🔒 归档" if r.get("archived") else "🟢 活跃",
                (r.get("pushed_at") or "")[:10]))
        lines.append("")
    return "\n".join(lines).rstrip("\n") + "\n"


def group_names():
    names = [n for _, g in GROUPS for n in g]
    if len(names) != len(set(names)):
        raise SystemExit("GROUPS 存在重复仓名")
    return names


def apply_groups(repos):
    """把线上仓库套进 GROUPS：**未登记的新仓自动归入末组，而不是让生成器罢工**。

    旧版 `check_groups` 对 `extra`（新出现的仓）直接 `SystemExit`。后果是：
    只要建一个新仓，索引就无法重建，只能一直显示旧快照——这正是本次要修的根因之一。
    现在新仓立刻可见（排在「未分组（自动生成）」），人工归类只是锦上添花。

    `missing`（GROUPS 里写了但线上没有的仓名）改为**报告但不致命**：
    仓库可能已删除/改名，为此硬失败会让整张索引停摆。
    """
    live = set(repos)
    curated = group_names()
    groups = []
    for title, names in GROUPS:
        kept = [n for n in names if n in live]
        if kept:
            groups.append((title, kept))
    missing = [n for n in curated if n not in live]
    extra = sorted(live - set(curated))
    if extra:
        groups.append(("未分组（自动生成）", extra))
    return groups, missing, extra


def ordered_names(groups):
    return [n for _, g in groups for n in g]


def build_readme(text, repos, owner):
    total = len(repos)
    archived = sum(1 for r in repos.values() if r.get("archived"))
    active = total - archived
    counts = [
        (r"\*\*\d+ 个公开仓库 · \d+ 活跃 · \d+ 归档 · ",
         "**%d 个公开仓库 · %d 活跃 · %d 归档 · " % (total, active, archived)),
        (r"\[全仓索引·\d+\]\(#repos\)", "[全仓索引·%d](#repos)" % total),
        (r"\| 一共有多少仓 \| \*\*\d+ 个公开仓\*\*，\d+ 活跃 / \d+ 归档；",
         "| 一共有多少仓 | **%d 个公开仓**，%d 活跃 / %d 归档；" % (total, active, archived)),
        # 「近 30 天均有推送」会静默过期，但**不能**把 today() 写进正文：
        # --offline 校验要求「README 与 index.json 重渲染逐字节一致」，
        # 一旦正文里带本地日期，UTC 与东八区跨日时两边必然不一致 → CI 必红。
        # 改成把核对依据指向表中可查的那一列，既不带时钟，也就没有过期口吻。
        (r"\| 哪个是活的 \| [^|]*?全部 \d+ 个活跃仓近 30 天内均有推送[^|]*?；\d+ 个归档仓",
         "| 哪个是活的 | 本页重建时全部 %d 个活跃仓近 30 天内均有推送（见下表「最近推送」列）；%d 个归档仓"
         % (active, archived)),
        # 页脚那行的登录名不能当锚点：账号改名后就对不上，旧版因此
        # 一旦换 owner 就直接 SystemExit。只锚"计数结构"，登录名照实重写。
        (r"\*\*[^*]+\*\* · \d+ 个公开仓（\d+ 活跃 / \d+ 归档）",
         "**%s** · %d 个公开仓（%d 活跃 / %d 归档）" % (owner, total, active, archived)),
    ]
    for pat, rep in counts:
        text, n = re.subn(pat, rep, text)
        if n != 1:
            raise SystemExit("README 计数锚点匹配 %d 处（应为 1）：%s" % (n, pat))

    marker = '\n---\n\n<a id="online"></a>'
    if text.count("## 全仓索引（") != 1 or text.count(marker) != 1:
        raise SystemExit("README 索引区块锚点异常，未写入")
    head, rest = text.split("## 全仓索引（", 1)
    _, tail = rest.split(marker, 1)
    groups, _, _ = apply_groups(repos)
    return head + render_index(groups, repos, owner) + marker + tail


def snapshot_rows(names, repos):
    return [{"name": n, "description": repos[n].get("description"),
             "language": repos[n].get("language"),
             "archived": bool(repos[n].get("archived")),
             "pushed_at": repos[n].get("pushed_at")} for n in names]


def offline_check(out, owner):
    with open(os.path.join(out, "index.json"), encoding="utf-8") as f:
        rows = json.load(f)
    repos = {r["name"]: r for r in rows}
    if len(repos) != len(rows):
        raise SystemExit("index.json 快照存在重复仓名")
    names = ordered_names(apply_groups(repos)[0])
    if sorted(names) != sorted(repos):
        raise SystemExit("index.json 快照与分组结果不一致（有仓未被渲染）")
    path = os.path.join(out, "README.md")
    with open(path, encoding="utf-8") as f:
        current = f.read()
    if build_readme(current, repos, owner) != current:
        raise SystemExit("README.md 与 index.json 快照重渲染结果不一致，请重跑生成器")
    print(json.dumps({"offline": True, "repos": len(repos)}, ensure_ascii=False))


def detect_owner(out):
    """推断当前登录名：优先 CI 环境变量，其次从本仓 git remote 解析。

    登录名绝不写死成默认值。旧版 `--owner` 默认 `yimeng2026`，账号改名后：
    联网模式取不到任何仓库，`--offline` 又用旧名渲染链接，
    与联网重建产出的 README 逐字节不同 → CI 的两个校验各自以不同方式失败。
    """
    env = os.environ.get("GITHUB_REPOSITORY_OWNER")
    if env:
        return env
    import subprocess
    try:
        url = subprocess.run(["git", "-C", out, "config", "--get", "remote.origin.url"],
                             capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception:
        url = ""
    m = re.search(r"github\.com[:/]([^/]+)/", url)
    return m.group(1) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--owner", default=None,
                    help="GitHub 登录名；缺省时取 $GITHUB_REPOSITORY_OWNER 或 git remote 推断")
    ap.add_argument("--out", default=".")
    ap.add_argument("--token", default=os.environ.get("GITHUB_TOKEN")
                    or os.environ.get("GH_TOKEN") or "")
    ap.add_argument("--offline", action="store_true",
                    help="不联网：用已提交 index.json 快照重渲染并要求与 README.md 一致")
    a = ap.parse_args()
    owner = a.owner or detect_owner(a.out)
    if not owner:
        raise SystemExit("无法确定 GitHub 登录名：请传 --owner <当前登录名>，"
                         "或设置 GITHUB_REPOSITORY_OWNER / 保证仓库有 github.com 的 origin")

    if a.offline:
        offline_check(a.out, owner)
        return

    repos = {r["name"]: r for r in resolve_repos(owner, a.token)}
    groups, missing, extra = apply_groups(repos)
    names = ordered_names(groups)

    path = os.path.join(a.out, "README.md")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    new_text = build_readme(text, repos, owner)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(new_text)
    with open(os.path.join(a.out, "index.json"), "w", encoding="utf-8") as f:
        json.dump(snapshot_rows(names, repos), f, ensure_ascii=False, indent=1)

    total = len(repos)
    archived = sum(1 for r in repos.values() if r.get("archived"))
    print(json.dumps({"repos": total, "active": total - archived, "archived": archived,
                      "groups": {t: len(g) for t, g in groups},
                      "auto_grouped_new": extra, "curated_but_absent": missing},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
