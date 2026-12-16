#!/usr/bin/env python3
"""TOE-SYLVA / PFE / bloombloomgarden 提交集合 + 关键哈希季度巡检。

只读 blobless clone（--filter=blob:none --no-checkout），不修改任何被检仓库。
输出 JSON 快照到 artifacts/toe_pfe_bloom_snapshot_YYYY-MM-DD.json。

CI 跑法（退出码 0 表示巡检成功；输出是快照，不是测试通过/失败）：
    python tools/quarterly_toe_pfe_bloom_check.py
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

OWNER = os.environ.get("OWNER", "yimeng2026")
REPOS = ["PFE", "TOE-SYLVA", "bloombloomgarden"]

# bloom research/formalization 下引用不存在源提交的文件（2026-12-16 实取）
# 这些文件的 06cb70e... 引用应在另一个任务里批量清理，本巡检只计数
BLOOM_MISSING_REF_FILES = [
    "research/formalization/reaction-lean-history-diff.json",
    "research/formalization/reaction-network-lean-audit.json",
    "research/formalization/REACTION_NETWORK_LEAN_AUDIT_2026-11-08.md",
]
BLOOM_MISSING_REF_SHA = "06cb70e503f60bd0c4a5bcadd4e9a0e837fcd01b"

# 公开 TOE 源文件的基线哈希（2026-12-16 实取）
TOE_BASELINE_FILES = [
    "sylva_formalization/SylvaFormalization/BerryConnection.lean",
    "sylva_formalization/SylvaFormalization/BerryCurvature.lean",
    "sylva_formalization/SylvaFormalization/TOE_SYLVA_Solutions/BerryCurvature_GaugeInvariance.lean",
]


def run(cmd: list[str], cwd: str | None = None) -> subprocess.CompletedProcess:
    """Run a shell command; return CompletedProcess (captures stdout/stderr)."""
    return subprocess.run(
        cmd,
        cwd=cwd,
        capture_output=True,
        text=True,
        timeout=300,
    )


def blobless_clone(tmp_root: Path, repo: str) -> Path:
    """Blobless clone repo into tmp_root/repo; return path."""
    dest = tmp_root / repo
    if dest.exists():
        shutil.rmtree(dest)
    url = f"https://github.com/{OWNER}/{repo}.git"
    r = run(["git", "clone", "--filter=blob:none", "--no-checkout", "--quiet", url, str(dest)])
    if r.returncode != 0:
        raise RuntimeError(f"clone {repo} failed: {r.stderr.strip()}")
    return dest


def rev_list(repo_path: Path) -> set[str]:
    """Return set of all commit SHAs in repo (--all)."""
    r = run(["git", "rev-list", "--all"], cwd=str(repo_path))
    return {line.strip() for line in r.stdout.splitlines() if line.strip()}


def rev_list_main(repo_path: Path) -> set[str]:
    """Return set of commits reachable from origin/main."""
    r = run(["git", "rev-list", "origin/main"], cwd=str(repo_path))
    return {line.strip() for line in r.stdout.splitlines() if line.strip()}


def origin_main_hash(repo_path: Path) -> str:
    """Return HEAD sha of origin/main."""
    r = run(["git", "rev-parse", "origin/main"], cwd=str(repo_path))
    return r.stdout.strip()


def check_commit_exists(repo_path: Path, sha: str) -> bool:
    """Return True if sha exists in repo (any ref)."""
    r = run(["git", "cat-file", "-e", f"{sha}^{{commit}}"], cwd=str(repo_path))
    return r.returncode == 0


def checkout_bloom_formalization(bloom_path: Path) -> None:
    """Sparse-checkout bloom's research/formalization/ directory so we can grep file contents."""
    run(["git", "sparse-checkout", "init", "--cone"], cwd=str(bloom_path))
    run(["git", "sparse-checkout", "set", "research/formalization"], cwd=str(bloom_path))
    r = run(["git", "checkout", "origin/main"], cwd=str(bloom_path))
    if r.returncode != 0:
        raise RuntimeError(f"bloom sparse checkout failed: {r.stderr.strip()}")


def file_sha256_at_main(repo_path: Path, file_path: str) -> str | None:
    """Return sha256 of file at origin/main in repo_path, or None if missing."""
    r = run(["git", "show", f"origin/main:{file_path}"], cwd=str(repo_path))
    if r.returncode != 0:
        return None
    return hashlib.sha256(r.stdout.encode()).hexdigest()


def bloom_count_missing_refs(bloom_path: Path) -> dict[str, int]:
    """Return per-file count of occurrences of 06cb70e... in bloom's research/formalization/."""
    counts: dict[str, int] = {}
    formalization = bloom_path / "research" / "formalization"
    if not formalization.exists():
        return counts
    for fpath in sorted(formalization.iterdir()):
        if not fpath.is_file():
            continue
        try:
            content = fpath.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        n = content.count(BLOOM_MISSING_REF_SHA)
        if n > 0:
            counts[str(fpath.relative_to(bloom_path))] = n
    return counts


def main() -> int:
    date_str = dt.date.today().isoformat()
    snapshot: dict = {
        "date": date_str,
        "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "owner": OWNER,
    }

    with tempfile.TemporaryDirectory(prefix="toe-pfe-bloom-check-") as tmp:
        tmp_root = Path(tmp)

        # 1. Blobless clone + commit set
        commit_sets: dict[str, set[str]] = {}
        repo_info: dict[str, dict] = {}
        for repo in REPOS:
            path = blobless_clone(tmp_root, repo)
            all_commits = rev_list(path)
            main_commits = rev_list_main(path)
            main_hash = origin_main_hash(path)
            commit_sets[repo] = all_commits
            repo_info[repo] = {
                "total_commits_all": len(all_commits),
                "total_commits_main": len(main_commits),
                "origin_main": main_hash,
            }

        pfe = commit_sets["PFE"]
        toe = commit_sets["TOE-SYLVA"]
        bloom = commit_sets["bloombloomgarden"]

        inter = {
            "PFE∩TOE": len(pfe & toe),
            "PFE自有": len(pfe - toe),
            "PFE∩bloom": len(pfe & bloom),
            "TOE∩bloom": len(toe & bloom),
            "PFE自有且有sync标记": 0,  # 下面填
        }

        # 2. Fork boundary: PFE oldest 187 are all in TOE?
        pfe_path = tmp_root / "PFE"
        r = run(["git", "rev-list", "--reverse", "origin/main"], cwd=str(pfe_path))
        pfe_rev_reversed = [x.strip() for x in r.stdout.splitlines() if x.strip()]
        shared_count = 0
        for sha in pfe_rev_reversed:
            if sha in toe:
                shared_count += 1
            else:
                break
        inter["共享段恰为 PFE 最旧历史"] = (shared_count == inter["PFE∩TOE"])

        # PFE own commits with "sync from TOE-SYLVA@" message
        own_commits = pfe - toe
        r = run(["git", "log", "--format=%H %s", "--all"], cwd=str(pfe_path))
        sync_count = 0
        for line in r.stdout.splitlines():
            sha = line.split(" ", 1)[0]
            msg = line.split(" ", 1)[1] if " " in line else ""
            if sha in own_commits and ("sync from TOE-SYLVA@" in msg or "sync(SYLVA)" in msg):
                sync_count += 1
        inter["PFE自有且有sync标记"] = sync_count

        snapshot["commit_sets"] = {
            "repos": repo_info,
            "intersections": inter,
        }

        # 3. Fork boundary anchor: PFE fe3b035
        r = run(["git", "cat-file", "-e", "fe3b03596b607cf3e2037b60f34a03021b0c69f1^{commit}"], cwd=str(pfe_path))
        snapshot["fork_boundary"] = {
            "fe3b035_exists_in_pfe": r.returncode == 0,
            "fe3b035_parent_exists_in_toe": False,
            "fe3b035_parent_sha": None,
        }
        if r.returncode == 0:
            r2 = run(["git", "rev-parse", "fe3b03596b607cf3e2037b60f34a03021b0c69f1^"], cwd=str(pfe_path))
            parent = r2.stdout.strip()
            snapshot["fork_boundary"]["fe3b035_parent_sha"] = parent
            snapshot["fork_boundary"]["fe3b035_parent_exists_in_toe"] = parent in toe

        # 4. Bloom missing source commit
        bloom_path = tmp_root / "bloombloomgarden"
        checkout_bloom_formalization(bloom_path)
        bloom_missing = bloom_count_missing_refs(bloom_path)
        bloom_total_refs = sum(bloom_missing.values())
        snapshot["bloom_missing_source_commit"] = {
            "sha": BLOOM_MISSING_REF_SHA,
            "exists_in_toe": check_commit_exists(tmp_root / "TOE-SYLVA", BLOOM_MISSING_REF_SHA),
            "exists_in_pfe": check_commit_exists(tmp_root / "PFE", BLOOM_MISSING_REF_SHA),
            "exists_in_bloom": check_commit_exists(bloom_path, BLOOM_MISSING_REF_SHA),
            "files_with_refs": bloom_missing,
            "total_occurrences": bloom_total_refs,
            "expected_to_be_zero": bloom_total_refs == 0,  # 目标：0（清理后应消失）
        }

        # 5. TOE baseline file hashes
        toe_path = tmp_root / "TOE-SYLVA"
        baseline: dict[str, str | None] = {}
        for fpath in TOE_BASELINE_FILES:
            h = file_sha256_at_main(toe_path, fpath)
            baseline[fpath] = h
        snapshot["toe_baseline_hashes"] = baseline

    # 写入快照（CI 工作流会 commit 到仓库 artifacts/ 下）
    out_dir = Path("artifacts")
    out_dir.mkdir(exist_ok=True)
    out_path = out_dir / f"toe_pfe_bloom_snapshot_{date_str}.json"
    out_path.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
