# -*- coding: utf-8 -*-
"""yimeng2026 首页索引构建器。

拉取 owner 名下全部公开仓库，重写 README.md 的「全仓索引」表与页首/页尾计数；
其余说明文字保持原样。分组与组内顺序由 GROUPS 固定，保证重复运行结果稳定。
用法：python tools/build_index.py [--owner yimeng2026] [--out .]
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
        "scale-origination-killtest",
    ]),
    ("审计工具族", [
        "sylva-ctia", "sylva-sfra", "sylva-vea", "sylva-sva",
        "flora-vcell-audit", "ria-instruments", "garden-imaging-audit",
        "materials-ria-audit", "ria-lint",
    ]),
    ("工程枢纽与生态", [
        "bloombloomgarden", "garden-ecosystem", "garden-widgets",
        "observer-method-gardener", "ai-revit-refactored",
        "garden-openbim-adapter", "product-forge",
    ]),
    ("千界花园 · 研究线", [
        "garden-stage-gate", "garden-enclosure", "garden-vo2", "garden-memristor",
        "garden-nv-char", "garden-survey", "garden-entropy-protocol",
        "garden-benchmark", "garden-null-registry", "garden-gatekeeper",
        "garden-archive-decision", "garden-matfalsify", "garden-claimcheck",
        "garden-qsafe-edge", "garden-sindy-null", "garden-medfalsify",
        "garden-forecast-null", "garden-leakcheck", "garden-baserate",
        "garden-fcf", "garden-opt-baseline", "garden-contamination",
        "garden-sim2real", "garden-meta-audit", "garden-pipeline",
        "garden-cases", "garden-xai-falsify", "garden-feasibility",
        "garden-opendata-test", "garden-audit-live", "garden-device-briefs",
        "garden-cea", "garden-simulator", "frontier-breakthrough", "bloom-scores",
        "drug-line",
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
        "urban-rural-cluster-sim", "conformance-kit", "delivery-os", "fyp109-map",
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--owner", default="yimeng2026")
    ap.add_argument("--out", default=".")
    ap.add_argument("--token", default=os.environ.get("GITHUB_TOKEN")
                    or os.environ.get("GH_TOKEN") or "")
    a = ap.parse_args()

    repos = {r["name"]: r for r in fetch_repos(a.owner, a.token)}
    names = [n for _, g in GROUPS for n in g]
    if len(names) != len(set(names)):
        raise SystemExit("GROUPS 存在重复仓名")
    missing = [n for n in names if n not in repos]
    extra = sorted(set(repos) - set(names))
    if missing or extra:
        raise SystemExit("分组映射与实际仓库不一致：未取到 %s；未分组 %s。请更新 GROUPS。"
                         % (missing, extra))

    total = len(repos)
    archived = sum(1 for r in repos.values() if r.get("archived"))
    active = total - archived

    path = os.path.join(a.out, "README.md")
    text = open(path, encoding="utf-8").read()

    counts = [
        (r"\*\*\d+ 个公开仓库 · \d+ 活跃 · \d+ 归档 · ",
         "**%d 个公开仓库 · %d 活跃 · %d 归档 · " % (total, active, archived)),
        (r"\[全仓索引·\d+\]\(#repos\)", "[全仓索引·%d](#repos)" % total),
        (r"\| 一共有多少仓 \| \*\*\d+ 个公开仓\*\*，\d+ 活跃 / \d+ 归档；",
         "| 一共有多少仓 | **%d 个公开仓**，%d 活跃 / %d 归档；" % (total, active, archived)),
        (r"\| 哪个是活的 \| 全部 \d+ 个活跃仓近 30 天内均有推送；\d+ 个归档仓",
         "| 哪个是活的 | 全部 %d 个活跃仓近 30 天内均有推送；%d 个归档仓"
         % (active, archived)),
        (r"\*\*%s\*\* · \d+ 个公开仓（\d+ 活跃 / \d+ 归档）" % re.escape(a.owner),
         "**%s** · %d 个公开仓（%d 活跃 / %d 归档）" % (a.owner, total, active, archived)),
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
    text = head + render_index(GROUPS, repos, a.owner) + marker + tail

    open(path, "w", encoding="utf-8", newline="\n").write(text)
    print(json.dumps({"repos": total, "active": active, "archived": archived,
                      "groups": {t: len(g) for t, g in GROUPS}}, ensure_ascii=False))


if __name__ == "__main__":
    main()
