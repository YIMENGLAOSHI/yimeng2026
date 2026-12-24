#!/usr/bin/env python3
"""lint_account.py — 全账号 README 巡检（只读，不改任何东西）。

存在意义：账号改过一次名（yimeng2026 → YIMENGLAOSHI），当时 100 个仓的 README
都带着旧名链接，靠一次性人工批量改了一遍。人工改过的东西没有守护就会复发，
所以把「旧名不该再出现」变成可自动执行的检查，而不是靠记得。

检查项（都只依赖公开信息，无需额外权限）：
  1. 旧账号名硬编码：`github.com/yimeng2026`（归档仓跳过——它们是冻结的历史记录）
  2. 状态头易腐快照：`最近推送 <日期> · N 次提交`（提交数必然立刻过期）

用法：
  python tools/lint_account.py [--owner YIMENGLAOSHI] [--token ...]
退出码 0 = 全绿；1 = 发现问题（CI 据此变红）。
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

API = "https://api.github.com"
RAW = "https://raw.githubusercontent.com"
OLD_OWNER = "yimeng2026"
SNAPSHOT_RE = re.compile(r"最近推送\s*\d{4}-\d{2}-\d{2}\s*·\s*\d+\s*次提交")


def _get_json(url, token=None, retries=4):
    headers = {"User-Agent": "account-readme-lint"}
    if token:
        headers["Authorization"] = "Bearer " + token
    last = None
    for _ in range(retries):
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


def _get_text(url, retries=3):
    for _ in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "account-readme-lint"})
            with urllib.request.urlopen(req, timeout=45) as r:
                return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(2)
        except Exception:
            time.sleep(2)
    return None


def _readme_text_via_api(full_name, path, token):
    """raw.githubusercontent 偶尔限流/抖动，用 API contents 兜底（带 token，稳定得多）。

    只走 raw 的话，抓取失败会被当成"没查到问题"，巡检于是**假绿**——
    没查成比查出问题更危险，因为它看起来是好的。
    """
    d = _get_json("%s/repos/%s/contents/%s" % (API, full_name, path), token)
    if not d or "content" not in d:
        return None
    import base64
    try:
        return base64.b64decode(d["content"]).decode("utf-8", "replace")
    except Exception:
        return None


def list_public_repos(owner, token):
    out, page = [], 1
    while True:
        batch = _get_json("%s/users/%s/repos?per_page=100&page=%d" % (API, owner, page), token)
        if not batch:
            break
        out += batch
        if len(batch) < 100:
            break
        page += 1
    if not out:
        raise SystemExit("取不到 %s 的公开仓库——登录名可能又改过，或 API 不可达" % owner)
    return out


def find_readme(repo, token):
    d = _get_json("%s/repos/%s/readme" % (API, repo["full_name"]), token)
    return d.get("path") if d else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--owner", default=os.environ.get("GITHUB_REPOSITORY_OWNER") or "YIMENGLAOSHI")
    ap.add_argument("--token", default=os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or "")
    a = ap.parse_args()

    repos = list_public_repos(a.owner, a.token)
    active = [r for r in repos if not r["archived"]]
    skipped = len(repos) - len(active)
    print("巡检 %d 个公开仓（活跃 %d，归档 %d 跳过）" % (len(repos), len(active), skipped))

    old_name, rot, no_readme, unreadable = [], [], [], []
    for i, r in enumerate(active, 1):
        path = find_readme(r, a.token)
        if not path:
            no_readme.append(r["name"])
            continue
        text = _get_text("%s/%s/%s/%s" % (RAW, r["full_name"], r["default_branch"], path))
        if text is None:
            text = _readme_text_via_api(r["full_name"], path, a.token)
        if text is None:
            unreadable.append(r["name"])
            continue
        if "github.com/" + OLD_OWNER in text:
            hits = [l.strip()[:120] for l in text.splitlines() if "github.com/" + OLD_OWNER in l]
            old_name.append((r["name"], hits[:3]))
        bad = [l.strip()[:120] for l in text.splitlines() if SNAPSHOT_RE.search(l)]
        if bad:
            rot.append((r["name"], bad[:2]))
        if i % 25 == 0:
            print("  ...%d/%d" % (i, len(active)))

    print()
    print("残留旧账号名链接: %d 个仓" % len(old_name))
    for name, hits in old_name[:20]:
        print("  %-30s %s" % (name, hits[0] if hits else ""))
    print("易腐快照（N 次提交）: %d 个仓" % len(rot))
    for name, hits in rot[:10]:
        print("  %-30s %s" % (name, hits[0] if hits else ""))
    print("无 README: %d 个仓 %s" % (len(no_readme), no_readme[:10]))
    print("读取失败: %d 个仓 %s" % (len(unreadable), unreadable[:10]))

    failed = bool(old_name or rot or unreadable)
    if failed:
        print()
        print("FAIL。")
        if old_name:
            print("  旧名链接：github.com/%s/* → github.com/%s/*" % (OLD_OWNER, a.owner))
        if rot:
            print("  易腐快照：把「N 次提交」换成 commits 链接，提交数写进 README 必然过期。")
        if unreadable:
            print("  有 %d 个仓的 README 没读到，等于**没查**，不能算绿：%s"
                  % (len(unreadable), unreadable))
        sys.exit(1)
    print()
    print("OK: %d 个活跃仓全部读到，无残留旧名、无易腐快照。" % len(active))


if __name__ == "__main__":
    main()
