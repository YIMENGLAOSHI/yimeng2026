# -*- coding: utf-8 -*-
"""组织级仓库关系图：校验 + 生成（零依赖，仅标准库）。

事实源：relations/relations.yaml（手写）
生成物：RELATIONS.md、relations.json、relations/relations.mmd
规范：docs/REPO-RELATIONS-SPEC.md

用法：
  python3 tools/repo_graph.py                 # 校验并重新生成三份产物
  python3 tools/repo_graph.py --check         # 只校验，并核对已提交产物与生成结果一致
  python3 tools/repo_graph.py --validate-only # 只校验，不写文件
  python3 tools/repo_graph.py --quiet         # 只输出错误与警告

退出码：0 通过；1 校验失败；2 --check 发现生成物漂移。
"""
import argparse
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DEFAULT_RELATIONS = os.path.join("relations", "relations.yaml")
ARTIFACTS = ("RELATIONS.md", "relations.json", os.path.join("relations", "relations.mmd"))

# ---------------------------------------------------------------- YAML 子集解析
class YamlError(Exception):
    pass


_SCALAR_RE = re.compile(r'^(?:"((?:[^"\\]|\\.)*)"|\'((?:[^\']|\'\')*)\'|([^#\s][^#]*?))\s*(?:#.*)?$')


def _scalar(raw, lineno):
    raw = raw.strip()
    if raw == "":
        return ""
    if raw in ("true", "false"):
        return raw == "true"
    if raw == "null" or raw == "~":
        return None
    m = _SCALAR_RE.match(raw)
    if not m:
        raise YamlError("第 %d 行：无法解析标量 %r" % (lineno, raw))
    if m.group(1) is not None:
        return _unescape(m.group(1))
    if m.group(2) is not None:
        return m.group(2).replace("''", "'")
    val = m.group(3).strip()
    if re.fullmatch(r"-?\d+", val):
        return int(val)
    if re.fullmatch(r"-?\d+\.\d+", val):
        return float(val)
    return val


def _unescape(s):
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s):
            nxt = s[i + 1]
            out.append({"n": "\n", "t": "\t", '"': '"', "\\": "\\", "/": "/"}.get(nxt, nxt))
            i += 2
            continue
        out.append(c)
        i += 1
    return "".join(out)


def _flow_list(raw, lineno):
    inner = raw.strip()[1:-1].strip()
    if not inner:
        return []
    items = []
    buf = ""
    depth = 0
    in_str = None
    for ch in inner:
        if in_str:
            buf += ch
            if ch == in_str:
                in_str = None
            continue
        if ch in "\"'":
            in_str = ch
            buf += ch
            continue
        if ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
        if ch == "," and depth == 0:
            items.append(_scalar(buf, lineno))
            buf = ""
            continue
        buf += ch
    if buf.strip():
        items.append(_scalar(buf, lineno))
    return items


def _split_key(line, lineno):
    """切出 `key: value`；值可为空（后续为块）。"""
    in_str = None
    for i, ch in enumerate(line):
        if in_str:
            if ch == in_str:
                in_str = None
            continue
        if ch in "\"'":
            in_str = ch
            continue
        if ch == ":" and (i + 1 == len(line) or line[i + 1] in " \t"):
            return line[:i].strip(), line[i + 1:].strip()
    raise YamlError("第 %d 行：不是映射条目 %r" % (lineno, line))


def parse_yaml(text):
    """解析 YAML 块式子集：缩进映射、缩进序列、双引号/单引号/裸标量、[] 流式列表。"""
    lines = []
    for lineno, raw in enumerate(text.splitlines(), 1):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if "\t" in raw[:len(raw) - len(raw.lstrip())]:
            raise YamlError("第 %d 行：缩进不得使用制表符" % lineno)
        lines.append((lineno, len(raw) - len(raw.lstrip(" ")), raw.strip()))
    if not lines:
        return {}
    pos = [0]

    def parse_block(indent):
        lineno, ind, content = lines[pos[0]]
        if ind < indent:
            return None
        if content.startswith("- "):
            return parse_seq(ind)
        if content == "-":
            return parse_seq(ind)
        return parse_map(ind)

    def parse_map(indent):
        out = {}
        while pos[0] < len(lines):
            lineno, ind, content = lines[pos[0]]
            if ind < indent:
                break
            if ind > indent:
                raise YamlError("第 %d 行：缩进不一致" % lineno)
            if content.startswith("- "):
                break
            key, val = _split_key(content, lineno)
            key = _scalar(key, lineno) if not re.fullmatch(r"[A-Za-z0-9_.-]+", key) else key
            pos[0] += 1
            if val == "":
                if pos[0] < len(lines) and lines[pos[0]][1] > indent:
                    out[key] = parse_block(lines[pos[0]][1])
                elif (pos[0] < len(lines) and lines[pos[0]][1] == indent
                        and lines[pos[0]][2].startswith("- ")):
                    out[key] = parse_seq(indent)
                else:
                    out[key] = None
            elif val.startswith("["):
                out[key] = _flow_list(val, lineno)
            else:
                out[key] = _scalar(val, lineno)
        return out

    def parse_seq(indent):
        out = []
        while pos[0] < len(lines):
            lineno, ind, content = lines[pos[0]]
            if ind != indent or not (content.startswith("- ") or content == "-"):
                break
            rest = content[1:].strip()
            pos[0] += 1
            if rest == "":
                if pos[0] < len(lines) and lines[pos[0]][1] > indent:
                    out.append(parse_block(lines[pos[0]][1]))
                else:
                    out.append(None)
                continue
            if rest.startswith("["):
                out.append(_flow_list(rest, lineno))
                continue
            # `- key: value` 起始的映射：其键与后续同缩进键对齐
            try:
                key, val = _split_key(rest, lineno)
            except YamlError:
                out.append(_scalar(rest, lineno))
                continue
            item_indent = indent + (len(content) - len(content.lstrip("- ")))
            item = {}
            if val == "":
                if pos[0] < len(lines) and lines[pos[0]][1] > item_indent:
                    item[key] = parse_block(lines[pos[0]][1])
                else:
                    item[key] = None
            elif val.startswith("["):
                item[key] = _flow_list(val, lineno)
            else:
                item[key] = _scalar(val, lineno)
            while pos[0] < len(lines):
                n_lineno, n_ind, n_content = lines[pos[0]]
                if n_ind != item_indent or n_content.startswith("- "):
                    break
                k2, v2 = _split_key(n_content, n_lineno)
                pos[0] += 1
                if v2 == "":
                    if pos[0] < len(lines) and lines[pos[0]][1] > item_indent:
                        item[k2] = parse_block(lines[pos[0]][1])
                    else:
                        item[k2] = None
                elif v2.startswith("["):
                    item[k2] = _flow_list(v2, n_lineno)
                else:
                    item[k2] = _scalar(v2, n_lineno)
            out.append(item)
        return out

    first_indent = lines[0][1]
    data = parse_block(first_indent)
    if pos[0] != len(lines):
        raise YamlError("第 %d 行：存在未解析内容" % lines[pos[0]][0])
    return data


# ---------------------------------------------------------------- 数据模型
class Repo(object):
    __slots__ = ("id", "line", "layer", "role", "status", "archived",
                 "relation_type", "evidence", "upstream", "downstream")

    def __init__(self, raw):
        self.id = raw.get("id")
        self.line = raw.get("line")
        self.layer = raw.get("layer")
        self.role = raw.get("role")
        self.status = raw.get("status")
        self.archived = bool(raw.get("archived"))
        self.relation_type = raw.get("relation_type") or []
        self.evidence = raw.get("evidence") or []
        self.upstream = raw.get("upstream") or []
        self.downstream = raw.get("downstream") or []


def load_relations(path):
    with io.open(path, encoding="utf-8") as fh:
        data = parse_yaml(fh.read())
    if not isinstance(data, dict):
        raise YamlError("relations.yaml 顶层必须是映射")
    return data


def build_repos(data):
    return [Repo(r) for r in (data.get("repos") or [])]


def normalize_edges(repos):
    """把逐仓登记的边展开成 (subject, object, type, status, evidence, archived_upstream, reason)。"""
    edges = []
    for r in repos:
        for side, items in (("upstream", r.upstream), ("downstream", r.downstream)):
            for it in items:
                if not isinstance(it, dict):
                    continue
                edges.append({
                    "subject": r.id,
                    "object": it.get("repo"),
                    "type": it.get("type"),
                    "status": it.get("status"),
                    "evidence": it.get("evidence"),
                    "archived_upstream": bool(it.get("archived_upstream")),
                    "reason": it.get("reason"),
                    "side": side,
                })
    return edges


def provision_side(rtype, rt_meta):
    """供给方所在的一侧（用于「归档仓被当上游」检查）；无供给语义返回 None。"""
    provider = (rt_meta or {}).get("provider", "none")
    return provider if provider in ("subject", "object") else None


def flow_direction(rtype, rt_meta):
    """返回 ('subject'|'object'|None)：流向的起点侧；crosswalk 无流向。"""
    side = provision_side(rtype, rt_meta)
    if side:
        return side
    if rtype in ("supersedes", "archived_into"):
        return "subject"
    return None


def flow_pair(edge, rt_meta):
    """把边映射成 (from, to)；无流向返回 None。"""
    side = flow_direction(edge["type"], rt_meta)
    if side is None:
        return None
    if edge["type"] in ("supersedes", "archived_into"):
        return (edge["subject"], edge["object"])
    if side == "subject":
        return (edge["subject"], edge["object"])
    return (edge["object"], edge["subject"])


# ---------------------------------------------------------------- 命名检查
def _seg_match(name, token):
    return name == token or name.endswith("-" + token)


def naming_violations(repo_id, naming):
    """返回 [(rule, detail)]。"""
    out = []
    charset = naming.get("charset") or "^[a-z0-9]+(-[a-z0-9]+)*$"
    maxlen = int(naming.get("max_length") or 40)
    if not re.fullmatch(charset, repo_id):
        out.append(("charset", "不符合字符集 %s" % charset))
    if len(repo_id) > maxlen:
        out.append(("max_length", "长度 %d > %d" % (len(repo_id), maxlen)))
    prefixes = naming.get("prefixes") or []
    if prefixes and not any(re.search(p.get("pattern", "^$"), repo_id) for p in prefixes):
        out.append(("prefix", "未命中任何注册前缀（%s）" % "/".join(
            p.get("pattern", "").strip("^").rstrip("-") for p in prefixes)))
    for f in naming.get("forbidden") or []:
        pat = f.get("pattern") or ""
        if re.search(pat, repo_id):
            out.append(("forbidden", "命中禁止模式 %s：%s" % (pat, f.get("reason", ""))))
    return out


def suffix_layer_violations(repo_id, layer, naming):
    out = []
    for s in naming.get("suffixes") or []:
        name = s.get("name") or ""
        if not name or not repo_id.endswith(name):
            continue
        allowed = s.get("layers") or []
        if layer not in allowed:
            out.append(("suffix_layer", "后缀 %s 要求 layer ∈ %s，实际 %s" % (
                name, "/".join(allowed), layer)))
    return out


# ---------------------------------------------------------------- 校验
class Report(object):
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.infos = []

    def err(self, rule, msg):
        self.errors.append((rule, msg))

    def warn(self, rule, msg):
        self.warnings.append((rule, msg))

    def info(self, rule, msg):
        self.infos.append((rule, msg))


def validate(data, index_names=None):
    rep = Report()
    rt_meta = data.get("relation_types") or {}
    layers = data.get("layers") or {}
    lines = data.get("lines") or {}
    naming = data.get("naming") or {}
    repos = build_repos(data)
    by_id = {}
    for r in repos:
        if not r.id or not isinstance(r.id, str):
            rep.err("R001", "repos 条目缺少字符串 id：%r" % (r,))
            continue
        if r.id in by_id:
            rep.err("R001", "仓库 id 重复：%s" % r.id)
        by_id[r.id] = r

    # R001 结构
    for r in repos:
        if r.id is None:
            continue
        for field in ("line", "layer", "role", "status"):
            val = getattr(r, field)
            if not isinstance(val, str) or not val.strip():
                rep.err("R001", "%s：字段 %s 缺失或非字符串" % (r.id, field))
        if r.status not in ("verified", "unverified"):
            rep.err("R001", "%s：status 必须是 verified/unverified，实际 %r" % (r.id, r.status))
        if layers and r.layer not in layers:
            rep.err("R001", "%s：layer %r 未在 layers 注册表登记" % (r.id, r.layer))
        if lines and r.line not in lines:
            rep.err("R001", "%s：line %r 未在 lines 注册表登记" % (r.id, r.line))
        if not isinstance(r.evidence, list) or not r.evidence:
            rep.err("R001", "%s：evidence 必须是非空列表" % r.id)
        elif any(not isinstance(e, str) or not e.strip() for e in r.evidence):
            rep.err("R001", "%s：evidence 存在空项或非字符串" % r.id)
        if not isinstance(r.relation_type, list):
            rep.err("R001", "%s：relation_type 必须是列表" % r.id)
        for side in ("upstream", "downstream"):
            items = getattr(r, side)
            if not isinstance(items, list):
                rep.err("R001", "%s：%s 必须是列表" % (r.id, side))
                continue
            for it in items:
                if not isinstance(it, dict):
                    rep.err("R001", "%s：%s 条目必须是映射" % (r.id, side))
                    continue
                for f in ("repo", "type", "status", "evidence"):
                    if not isinstance(it.get(f), str) or not it.get(f).strip():
                        rep.err("R001", "%s：%s 条目缺少字段 %s" % (r.id, side, f))
                if it.get("status") not in ("verified", "unverified"):
                    rep.err("R001", "%s → %s：status 必须是 verified/unverified" % (
                        r.id, it.get("repo")))

    # R002 悬空引用 + R003 重复/反向 + 存储位置
    edges = normalize_edges(repos)
    seen = {}
    for e in edges:
        subj, obj, typ = e["subject"], e["object"], e["type"]
        if obj not in by_id:
            rep.err("R002", "%s → %s：悬空引用（%s 未登记）" % (subj, obj, obj))
        if typ not in rt_meta:
            rep.err("R001", "%s → %s：未注册的关系类型 %r" % (subj, obj, typ))
            continue
        want_side = rt_meta[typ].get("stored_in")
        if want_side and e["side"] != want_side:
            rep.err("R001", "%s → %s：%s 必须登记在 %s 列表，实际在 %s" % (
                subj, obj, typ, want_side, e["side"]))
        key = (subj, obj, typ)
        if key in seen:
            rep.err("R003", "%s → %s：%s 重复登记" % (subj, obj, typ))
        seen[key] = e
        if e["status"] == "verified" and not (e["evidence"] or "").strip():
            rep.err("R008", "%s → %s：status=verified 但 evidence 为空" % (subj, obj))

    flow_types = [t for t, m in rt_meta.items() if m.get("acyclic")]
    for e in edges:
        if e["type"] not in flow_types:
            continue
        rev = [x for x in edges
               if x["subject"] == e["object"] and x["object"] == e["subject"]
               and x["type"] in flow_types]
        for x in rev:
            rep.err("R003", "%s ↔ %s：流向相反的两条边（%s / %s）构成二元环" % (
                e["subject"], e["object"], e["type"], x["type"]))

    # R004 成环
    adj = {}
    for e in edges:
        if e["type"] not in flow_types:
            continue
        pair = flow_pair(e, rt_meta.get(e["type"]))
        if not pair or pair[0] not in by_id or pair[1] not in by_id:
            continue
        adj.setdefault(pair[0], []).append((pair[1], e))
    color = {}
    stack = []

    def dfs(node):
        color[node] = 1
        stack.append(node)
        for nxt, e in adj.get(node, []):
            if color.get(nxt, 0) == 0:
                dfs(nxt)
            elif color.get(nxt) == 1:
                cyc = stack[stack.index(nxt):] + [nxt]
                rep.err("R004", "非法成环：%s（首条边 %s --%s--> %s）" % (
                    " → ".join(cyc), e["subject"], e["type"], e["object"]))
        stack.pop()
        color[node] = 2

    for node in sorted(by_id):
        if color.get(node, 0) == 0:
            dfs(node)

    # R005 归档仓被当上游
    for e in edges:
        meta = rt_meta.get(e["type"]) or {}
        provider = provision_side(e["type"], meta)
        if provider is None:
            continue
        prov_repo = e["subject"] if provider == "subject" else e["object"]
        target = by_id.get(prov_repo)
        if not target or not target.archived:
            continue
        if e["archived_upstream"]:
            if e["type"] not in ("depends_on", "consumes", "mirror"):
                rep.err("R005", "%s → %s：archived_upstream 豁免只允许 depends_on/consumes/mirror" % (
                    e["subject"], e["object"]))
            if not (e["reason"] or "").strip():
                rep.err("R005", "%s → %s：archived_upstream 豁免必须写 reason" % (
                    e["subject"], e["object"]))
        else:
            rep.err("R005", "%s → %s：归档仓 %s 被当作上游供给方（%s）；"
                             "如属谱系引用请登记 archived_upstream + reason，"
                             "或改用 crosswalk/archived_into" % (
                                 e["subject"], e["object"], prov_repo, e["type"]))

    # R006 归档标注
    archived_into = {}
    for e in edges:
        if e["type"] != "archived_into":
            continue
        subj = by_id.get(e["subject"])
        obj = by_id.get(e["object"])
        if subj and not subj.archived:
            rep.err("R006", "%s：archived_into 的主体必须是归档仓" % e["subject"])
        if obj and obj.archived:
            rep.err("R006", "%s → %s：archived_into 的承接方不得是归档仓" % (
                e["subject"], e["object"]))
        archived_into.setdefault(e["subject"], []).append(e["object"])
    for rid, r in sorted(by_id.items()):
        if r.archived and rid not in archived_into:
            rep.err("R006", "%s：归档仓缺少 archived_into 边（承接方未登记）" % rid)
        if rid in archived_into and len(archived_into[rid]) > 1:
            rep.err("R006", "%s：archived_into 承接方必须唯一，实际 %s" % (
                rid, sorted(archived_into[rid])))
        if not r.archived and rid in archived_into:
            rep.err("R006", "%s：活跃仓不得登记 archived_into" % rid)

    # R007 命名
    exceptions = data.get("exceptions") or []
    registered = {}
    for ex in exceptions:
        if not isinstance(ex, dict):
            rep.err("R001", "exceptions 条目必须是映射")
            continue
        key = (ex.get("repo"), ex.get("rule"))
        if key in registered:
            rep.err("R001", "exceptions 重复登记：%s / %s" % key)
        registered[key] = ex
        if key[0] not in by_id:
            rep.err("R002", "exceptions 引用未登记仓库：%s" % key[0])
        for f in ("reason", "migration"):
            if not isinstance(ex.get(f), str) or not ex.get(f).strip():
                rep.err("R001", "exceptions %s/%s 缺少 %s" % (key[0], key[1], f))
    actual = set()
    for rid, r in sorted(by_id.items()):
        viols = naming_violations(rid, naming) + suffix_layer_violations(rid, r.layer, naming)
        for rule, detail in viols:
            actual.add((rid, rule))
            if (rid, rule) not in registered:
                rep.err("R007", "%s：命名不合规（%s）但未登记例外" % (rid, detail))
    for key in sorted(registered):
        if key not in actual:
            rep.err("R007", "%s/%s：例外已失效（当前无对应违规），请删除" % key)

    # R008 状态与 relation_type 一致
    for r in repos:
        if r.id is None:
            continue
        mine = sorted({e["type"] for e in edges if e["subject"] == r.id and e["type"]})
        declared = sorted(r.relation_type) if isinstance(r.relation_type, list) else []
        if mine != declared:
            rep.err("R008", "%s：relation_type 与登记的边不一致（登记 %s，实际 %s）" % (
                r.id, declared, mine))
        if r.status == "verified":
            bad = [e for e in edges if e["subject"] == r.id and e["status"] != "verified"]
            if bad:
                rep.err("R008", "%s：status=verified 但存在 %d 条 unverified 边" % (r.id, len(bad)))
            if not r.evidence:
                rep.err("R008", "%s：status=verified 但没有仓级 evidence" % r.id)

    # R009 产业链主干
    for c in data.get("chains") or []:
        if not isinstance(c, dict):
            rep.err("R001", "chains 条目必须是映射")
            continue
        cid = c.get("id")
        trunk = c.get("trunk") or []
        if not isinstance(trunk, list) or not trunk:
            rep.err("R009", "chain %s：trunk 必须是非空列表" % cid)
            continue
        if c.get("kind") not in ("industry", "foundation"):
            rep.err("R009", "chain %s：kind 必须是 industry/foundation" % cid)
        for node in trunk:
            if node not in by_id:
                rep.err("R002", "chain %s：trunk 引用未登记仓库 %s" % (cid, node))
        for a, b in zip(trunk, trunk[1:]):
            ok = False
            for e in edges:
                if e["type"] not in flow_types:
                    continue
                pair = flow_pair(e, rt_meta.get(e["type"]))
                if pair == (a, b):
                    ok = True
                    break
            if not ok:
                rep.err("R009", "chain %s：主干 %s → %s 之间没有流向边" % (cid, a, b))

    # R010 与门户索引的覆盖差异（警告）
    if index_names is not None:
        missing = sorted(set(index_names) - set(by_id))
        extra = sorted(set(by_id) - set(index_names))
        if missing:
            rep.warn("R010", "门户索引 GROUPS 中的 %d 个仓未登记关系：%s" % (len(missing), missing))
        if extra:
            rep.warn("R010", "已登记关系但不在门户索引 GROUPS 的 %d 个仓：%s" % (len(extra), extra))

    # W001 双向关系提醒（镜像 + 反向引擎依赖）
    for e in edges:
        if e["type"] != "mirror":
            continue
        rev = [x for x in edges if x["subject"] == e["object"] and x["object"] == e["subject"]
               and x["type"] in ("depends_on", "consumes")]
        for x in rev:
            rep.warn("W001", "%s 与 %s 互为镜像与引擎依赖（mirror + %s），"
                               "数据与引擎方向相反，属已知双向关系" % (
                                   e["subject"], e["object"], x["type"]))

    return rep, repos, edges


# ---------------------------------------------------------------- 生成
def _node_id(name):
    return re.sub(r"[^0-9A-Za-z_]", "_", name)


def build_stats(repos, edges, data):
    rt_meta = data.get("relation_types") or {}
    by_type = {}
    for e in edges:
        by_type[e["type"]] = by_type.get(e["type"], 0) + 1
    exc = data.get("exceptions") or []
    return {
        "repos": len(repos),
        "archived_repos": sum(1 for r in repos if r.archived),
        "active_repos": sum(1 for r in repos if not r.archived),
        "edges": len(edges),
        "verified_edges": sum(1 for e in edges if e["status"] == "verified"),
        "unverified_edges": sum(1 for e in edges if e["status"] == "unverified"),
        "verified_repos": sum(1 for r in repos if r.status == "verified"),
        "unverified_repos": sum(1 for r in repos if r.status == "unverified"),
        "archived_upstream_exemptions": sum(1 for e in edges if e["archived_upstream"]),
        "naming_exceptions": len(exc),
        "naming_exception_repos": len({ex.get("repo") for ex in exc}),
        "edges_by_type": dict(sorted(by_type.items())),
        "chains": len(data.get("chains") or []),
        "industry_chains": sum(1 for c in (data.get("chains") or [])
                               if c.get("kind") == "industry"),
    }


def build_derived(repos, edges, data):
    """为每个仓派生 上游(谁供给它) / 下游(它供给谁) 视图。

    crosswalk 为对称关系：在两端的上游与下游表中各出现一次。
    """
    rt_meta = data.get("relation_types") or {}
    up = {r.id: [] for r in repos}
    down = {r.id: [] for r in repos}
    for e in edges:
        pair = flow_pair(e, rt_meta.get(e["type"]))
        if pair is None:
            for a, b in ((e["subject"], e["object"]), (e["object"], e["subject"])):
                if a in up and b in up:
                    up[a].append(dict(e, peer=b))
                    down[a].append(dict(e, peer=b))
            continue
        src, dst = pair
        if src in down and dst in up:
            down[src].append(dict(e, peer=dst))
            up[dst].append(dict(e, peer=src))
    return up, down


def render_json(data, repos, edges):
    rt_meta = data.get("relation_types") or {}
    up, down = build_derived(repos, edges, data)
    out = {
        "version": data.get("version"),
        "owner": data.get("owner"),
        "generated_by": "tools/repo_graph.py",
        "source": DEFAULT_RELATIONS.replace(os.sep, "/"),
        "stats": build_stats(repos, edges, data),
        "layers": data.get("layers") or {},
        "lines": data.get("lines") or {},
        "relation_types": rt_meta,
        "chains": data.get("chains") or [],
        "naming": data.get("naming") or {},
        "exceptions": data.get("exceptions") or [],
        "repos": [],
        "edges": [],
    }
    for r in sorted(repos, key=lambda x: x.id.lower()):
        out["repos"].append({
            "id": r.id,
            "line": r.line,
            "layer": r.layer,
            "role": r.role,
            "status": r.status,
            "archived": r.archived,
            "relation_type": sorted(r.relation_type),
            "evidence": r.evidence,
            "registered": {
                "upstream": [{"repo": it.get("repo"), "type": it.get("type"),
                              "status": it.get("status"), "evidence": it.get("evidence"),
                              "archived_upstream": bool(it.get("archived_upstream")),
                              "reason": it.get("reason")} for it in r.upstream],
                "downstream": [{"repo": it.get("repo"), "type": it.get("type"),
                                "status": it.get("status"), "evidence": it.get("evidence"),
                                "archived_upstream": bool(it.get("archived_upstream")),
                                "reason": it.get("reason")} for it in r.downstream],
            },
            "upstream": [{"repo": e["peer"], "type": e["type"], "status": e["status"],
                          "evidence": e["evidence"]} for e in
                         sorted(up[r.id], key=lambda e: (e["type"], (e.get("peer") or "").lower()))],
            "downstream": [{"repo": e["peer"], "type": e["type"], "status": e["status"],
                            "evidence": e["evidence"]} for e in
                           sorted(down[r.id], key=lambda e: (e["type"], (e.get("peer") or "").lower()))],
        })
    for e in sorted(edges, key=lambda e: (e["subject"].lower(), e["type"],
                                          (e["object"] or "").lower())):
        pair = flow_pair(e, rt_meta.get(e["type"]))
        out["edges"].append({
            "subject": e["subject"],
            "object": e["object"],
            "type": e["type"],
            "status": e["status"],
            "archived_upstream": e["archived_upstream"],
            "reason": e["reason"],
            "evidence": e["evidence"],
            "flow": None if pair is None else "%s->%s" % pair,
        })
    return json.dumps(out, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def render_mermaid(data, repos, edges):
    rt_meta = data.get("relation_types") or {}
    layers = data.get("layers") or {}
    order = ["foundation", "vertical", "tooling", "portal", "template"]
    order += [k for k in layers if k not in order]
    lines = ["%% 由 tools/repo_graph.py 生成，禁止手改", "graph LR"]
    for layer in order:
        members = [r for r in sorted(repos, key=lambda x: x.id.lower()) if r.layer == layer]
        if not members:
            continue
        title = (layers.get(layer) or {}).get("name", layer)
        lines.append('  subgraph %s["%s"]' % (_node_id("L_" + layer), title))
        for r in members:
            label = r.id + ("（归档）" if r.archived else "")
            lines.append('    %s["%s"]' % (_node_id(r.id), label))
        lines.append("  end")
    for e in sorted(edges, key=lambda e: (e["subject"].lower(), e["type"],
                                          (e["object"] or "").lower())):
        meta = rt_meta.get(e["type"]) or {}
        arrow = "-->" if meta.get("acyclic") else "-.->"
        label = e["type"] + ("" if e["status"] == "verified" else "?")
        lines.append("  %s %s|%s| %s" % (_node_id(e["subject"]), arrow, label,
                                          _node_id(e["object"])))
    return "\n".join(lines) + "\n"


def render_markdown(data, repos, edges, mermaid):
    rt_meta = data.get("relation_types") or {}
    layers = data.get("layers") or {}
    lines_reg = data.get("lines") or {}
    stats = build_stats(repos, edges, data)
    up, down = build_derived(repos, edges, data)
    by_id = {r.id: r for r in repos}
    out = []
    w = out.append
    w("# 仓库关系登记（自动生成）")
    w("")
    w("> 由 `python3 tools/repo_graph.py` 生成；事实源 `relations/relations.yaml`，规范 `docs/REPO-RELATIONS-SPEC.md`。")
    w("> 本文件与 `relations.json`、`relations/relations.mmd` 均为生成物，禁止手改；改动请改 `relations/relations.yaml` 后重跑生成器。")
    w("")
    w("## 汇总")
    w("")
    w("| 项 | 数值 |")
    w("|---|---|")
    w("| 登记仓库 | %d（%d 活跃 / %d 归档） |" % (stats["repos"], stats["active_repos"],
                                                stats["archived_repos"]))
    w("| 关系（边） | %d（verified %d / unverified %d） |" % (
        stats["edges"], stats["verified_edges"], stats["unverified_edges"]))
    w("| unverified 仓库 | %d |" % stats["unverified_repos"])
    w("| 归档谱系豁免（archived_upstream） | %d |" % stats["archived_upstream_exemptions"])
    w("| 命名例外 | %d 条（涉及 %d 个仓） |" % (stats["naming_exceptions"],
                                             stats["naming_exception_repos"]))
    w("| 产业链 | %d 条产业链 + %d 条地基线 |" % (
        stats["industry_chains"], stats["chains"] - stats["industry_chains"]))
    w("")
    w("## 分层分布")
    w("")
    w("| 层 | 仓数 | 判定 |")
    w("|---|---|---|")
    for layer in ("foundation", "vertical", "tooling", "portal", "template"):
        if layer not in layers:
            continue
        n = sum(1 for r in repos if r.layer == layer)
        w("| `%s` %s | %d | %s |" % (layer, layers[layer].get("name", ""), n,
                                     layers[layer].get("rule", "")))
    w("")
    w("## 产线分布")
    w("")
    w("| 产线 | 仓数 | 说明 |")
    w("|---|---|---|")
    for line_id in sorted(lines_reg):
        n = sum(1 for r in repos if r.line == line_id)
        w("| `%s` | %d | %s |" % (line_id, n, lines_reg[line_id].get("name", "")))
    w("")
    w("## 产业链主干路径")
    w("")
    for c in data.get("chains") or []:
        kind = "产业链" if c.get("kind") == "industry" else "地基线"
        w("### %s（%s，`%s`）" % (c.get("name"), kind, c.get("id")))
        w("")
        w("`%s`" % "` → `".join(c.get("trunk") or []))
        w("")
        w("- %s" % c.get("note", ""))
        w("")
    w("## 关系类型统计")
    w("")
    w("| 类型 | 条数 | 登记位置 | 供给方 | 允许成环 | 定义 |")
    w("|---|---|---|---|---|---|")
    for name in sorted(rt_meta):
        meta = rt_meta[name]
        w("| `%s` | %d | %s | %s | %s | %s |" % (
            name, stats["edges_by_type"].get(name, 0), meta.get("stored_in"),
            meta.get("provider"), "是" if not meta.get("acyclic") else "否",
            meta.get("description", "")))
    w("")
    w("## 命名例外（grandfathering，不要求批量改名）")
    w("")
    w("| 仓 | 规则 | 原因 | 迁移建议 |")
    w("|---|---|---|---|")
    for ex in data.get("exceptions") or []:
        w("| `%s` | `%s` | %s | %s |" % (ex.get("repo"), ex.get("rule"),
                                        ex.get("reason"), ex.get("migration")))
    w("")
    w("## 逐仓关系")
    w("")
    w("> 「上游」= 谁向本仓供给产物/口径/依赖；「下游」= 本仓向谁供给。表中每条边在两端各出现一次。")
    w("")
    for r in sorted(repos, key=lambda x: x.id.lower()):
        w("### %s" % r.id)
        w("")
        w("- 产线 `%s` ｜ 层 `%s` ｜ 状态 `%s`%s" % (
            r.line, r.layer, r.status, " ｜ 🔒 归档" if r.archived else ""))
        w("- 定位：%s" % r.role)
        w("- 登记的关系类型：%s" % ("、".join("`%s`" % t for t in sorted(r.relation_type))
                                  or "（无）"))
        for title, key in (("上游", up), ("下游", down)):
            items = sorted(key[r.id], key=lambda e: (e["type"], (e.get("peer") or "").lower()))
            w("")
            w("**%s**（%d）" % (title, len(items)))
            w("")
            if not items:
                w("（无）")
                continue
            w("| 对方仓 | 关系 | 状态 | 证据 |")
            w("|---|---|---|---|")
            for e in items:
                peer = e.get("peer") or e["object"]
                note = e["evidence"] or ""
                if e.get("archived_upstream"):
                    note = "（归档谱系豁免：%s）%s" % (e.get("reason") or "", note)
                w("| `%s` | `%s` | %s | %s |" % (peer, e["type"], e["status"],
                                                 note.replace("|", "\\|")))
        w("")
        w("**仓级证据**")
        w("")
        for ev in r.evidence:
            w("- %s" % ev)
        w("")
    w("## Mermaid 关系图")
    w("")
    w("```mermaid")
    w(mermaid.rstrip("\n"))
    w("```")
    w("")
    return "\n".join(out)


def generate(data, repos, edges):
    mermaid = render_mermaid(data, repos, edges)
    return {
        "RELATIONS.md": render_markdown(data, repos, edges, mermaid),
        "relations.json": render_json(data, repos, edges),
        os.path.join("relations", "relations.mmd"): mermaid,
    }


def load_index_names():
    """读取 tools/build_index.py 的 GROUPS（不触发网络）。"""
    path = os.path.join(HERE, "build_index.py")
    if not os.path.exists(path):
        return None
    with io.open(path, encoding="utf-8") as fh:
        src = fh.read()
    block = re.search(r"GROUPS\s*=\s*\[(.*?)\n\]", src, re.S)
    if not block:
        return None
    names = []
    for m in re.finditer(r'"([A-Za-z0-9_.\-]+)"', block.group(1)):
        names.append(m.group(1))
    return names or None


def main(argv=None):
    ap = argparse.ArgumentParser(description="仓库关系图校验与生成")
    ap.add_argument("--relations", default=os.path.join(ROOT, DEFAULT_RELATIONS))
    ap.add_argument("--out", default=ROOT)
    ap.add_argument("--check", action="store_true",
                    help="校验并核对已提交生成物与生成结果一致")
    ap.add_argument("--validate-only", action="store_true", help="只校验，不写文件")
    ap.add_argument("--quiet", action="store_true", help="只输出错误与警告")
    ap.add_argument("--no-index-check", action="store_true",
                    help="跳过与 tools/build_index.py GROUPS 的覆盖比对")
    a = ap.parse_args(argv)

    try:
        data = load_relations(a.relations)
    except (IOError, OSError) as exc:
        sys.stderr.write("无法读取 %s：%s\n" % (a.relations, exc))
        return 1
    except YamlError as exc:
        sys.stderr.write("YAML 解析失败：%s\n" % exc)
        return 1

    index_names = None if a.no_index_check else load_index_names()
    rep, repos, edges = validate(data, index_names=index_names)
    stats = build_stats(repos, edges, data)

    for rule, msg in rep.errors:
        sys.stderr.write("ERROR %s %s\n" % (rule, msg))
    for rule, msg in rep.warnings:
        sys.stderr.write("WARN  %s %s\n" % (rule, msg))
    if not a.quiet:
        for rule, msg in rep.infos:
            sys.stdout.write("INFO  %s %s\n" % (rule, msg))
        sys.stdout.write(json.dumps(stats, ensure_ascii=False, sort_keys=True) + "\n")

    if rep.errors:
        sys.stderr.write("校验失败：%d 个错误\n" % len(rep.errors))
        return 1

    artifacts = generate(data, repos, edges)
    if a.check:
        drift = []
        for rel, content in sorted(artifacts.items()):
            path = os.path.join(a.out, rel)
            if not os.path.exists(path):
                drift.append("%s 缺失" % rel)
                continue
            with io.open(path, encoding="utf-8") as fh:
                if fh.read() != content:
                    drift.append("%s 与生成结果不一致" % rel)
        if drift:
            for d in drift:
                sys.stderr.write("DRIFT %s\n" % d)
            sys.stderr.write("生成物漂移：请重跑 python3 tools/repo_graph.py 后提交\n")
            return 2
        if not a.quiet:
            sys.stdout.write("生成物一致：%s\n" % "、".join(sorted(artifacts)))
        return 0

    if a.validate_only:
        return 0

    for rel, content in sorted(artifacts.items()):
        path = os.path.join(a.out, rel)
        d = os.path.dirname(path)
        if d and not os.path.isdir(d):
            os.makedirs(d)
        with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content)
        if not a.quiet:
            sys.stdout.write("已写入 %s\n" % rel)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
