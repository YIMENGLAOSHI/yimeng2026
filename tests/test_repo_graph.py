# -*- coding: utf-8 -*-
"""仓库关系图测试：关系校验、生成一致性、命名规则。

零依赖（标准库 unittest）。运行：python3 -m unittest discover -s tests -v
"""
import copy
import io
import json
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import repo_graph as rg  # noqa: E402


def load():
    return rg.load_relations(os.path.join(ROOT, "relations", "relations.yaml"))


def rules(report):
    return {r for r, _ in report.errors}


class TestYamlSubset(unittest.TestCase):
    def test_parse_scalar_forms(self):
        text = (
            "a: 1\n"
            "b: \"x: y # z\"\n"
            "c: [one, \"two\", 3]\n"
            "d:\n"
            "  - k: v\n"
            "    n: true\n"
            "  - k: w\n"
            "e: []\n"
        )
        data = rg.parse_yaml(text)
        self.assertEqual(data["a"], 1)
        self.assertEqual(data["b"], "x: y # z")
        self.assertEqual(data["c"], ["one", "two", 3])
        self.assertEqual(data["d"], [{"k": "v", "n": True}, {"k": "w"}])
        self.assertEqual(data["e"], [])

    def test_tab_indent_rejected(self):
        with self.assertRaises(rg.YamlError):
            rg.parse_yaml("a:\n\t- 1\n")

    def test_real_file_parses(self):
        data = load()
        self.assertEqual(data["owner"], "yimeng2026")
        self.assertEqual(len(data["repos"]), 120)
        self.assertEqual(len(data["relation_types"]), 9)

    @unittest.skipUnless(__import__("importlib").util.find_spec("yaml"),
                         "PyYAML 未安装，跳过等价性测试")
    def test_pyyaml_equivalence(self):
        import yaml
        with io.open(os.path.join(ROOT, "relations", "relations.yaml"), encoding="utf-8") as fh:
            text = fh.read()
        self.assertEqual(rg.parse_yaml(text), yaml.safe_load(text))


class TestValidateCurrentData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load()
        cls.report, cls.repos, cls.edges = rg.validate(cls.data)

    def test_no_errors(self):
        self.assertEqual(self.report.errors, [], "当前数据不应有校验错误")

    def test_all_repos_registered_once(self):
        ids = [r.id for r in self.repos]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(ids), 120)

    def test_every_edge_has_evidence(self):
        for e in self.edges:
            self.assertTrue((e["evidence"] or "").strip(), "%s -> %s 缺证据" % (
                e["subject"], e["object"]))

    def test_archived_repos_have_single_successor(self):
        archived = [r.id for r in self.repos if r.archived]
        self.assertEqual(len(archived), 14)
        for rid in archived:
            outs = [e for e in self.edges
                    if e["subject"] == rid and e["type"] == "archived_into"]
            self.assertEqual(len(outs), 1, "%s 的 archived_into 必须唯一" % rid)

    def test_relation_type_matches_edges(self):
        for r in self.repos:
            mine = sorted({e["type"] for e in self.edges if e["subject"] == r.id})
            self.assertEqual(mine, sorted(r.relation_type), r.id)

    def test_chains_are_paths(self):
        self.assertEqual(len(self.data["chains"]), 6)
        industry = [c for c in self.data["chains"] if c["kind"] == "industry"]
        self.assertEqual(len(industry), 5)
        for c in self.data["chains"]:
            self.assertTrue(c["trunk"], c["id"])

    def test_naming_exceptions_registered(self):
        exc = self.data["exceptions"]
        self.assertGreater(len(exc), 0)
        for ex in exc:
            self.assertIn(ex["repo"], {r.id for r in self.repos})
            self.assertTrue(ex["reason"].strip())
            self.assertTrue(ex["migration"].strip())


class TestDetectors(unittest.TestCase):
    """每个校验规则都要能被触发（防止规则空转）。"""

    def setUp(self):
        self.data = load()

    def _validate(self, data):
        return rg.validate(data)[0]

    def test_R002_dangling_reference(self):
        data = copy.deepcopy(self.data)
        data["repos"][0]["upstream"] = [{
            "repo": "no-such-repo", "type": "consumes", "status": "unverified",
            "evidence": "伪造",
        }]
        self.assertIn("R002", rules(self._validate(data)))

    def test_R003_reverse_flow_pair(self):
        data = copy.deepcopy(self.data)
        # 已有 garden-openbim-adapter consumes ai-revit-refactored，再加反向流向边
        for r in data["repos"]:
            if r["id"] == "ai-revit-refactored":
                r["upstream"] = [{
                    "repo": "garden-openbim-adapter", "type": "consumes",
                    "status": "unverified", "evidence": "伪造反向边",
                }]
        rep = self._validate(data)
        self.assertTrue({"R003", "R004"} & rules(rep), rep.errors)

    def test_R004_cycle(self):
        data = copy.deepcopy(self.data)
        # 给 garden-stage-gate 加一条 consumes garden-meta-audit（与既有方向相反）
        for r in data["repos"]:
            if r["id"] == "garden-stage-gate":
                r["upstream"].append({
                    "repo": "garden-meta-audit", "type": "consumes",
                    "status": "unverified", "evidence": "制造环",
                })
        self.assertIn("R004", rules(self._validate(data)))

    def test_R005_archived_as_upstream(self):
        data = copy.deepcopy(self.data)
        for r in data["repos"]:
            if r["id"] == "garden-index":
                r["upstream"] = [{
                    "repo": "PFE", "type": "consumes", "status": "unverified",
                    "evidence": "把归档仓当上游",
                }]
        self.assertIn("R005", rules(self._validate(data)))

    def test_R005_exemption_requires_reason(self):
        data = copy.deepcopy(self.data)
        for r in data["repos"]:
            if r["id"] == "evidence-schema":
                for it in r["upstream"]:
                    if it.get("archived_upstream"):
                        it.pop("reason")
                        break
        self.assertIn("R005", rules(self._validate(data)))

    def test_R006_archived_missing_successor(self):
        data = copy.deepcopy(self.data)
        for r in data["repos"]:
            if r["id"] == "PFE":
                r["downstream"] = []
        self.assertIn("R006", rules(self._validate(data)))

    def test_R006_successor_must_be_active(self):
        data = copy.deepcopy(self.data)
        for r in data["repos"]:
            if r["id"] == "PFE":
                r["downstream"] = [{
                    "repo": "FLORA", "type": "archived_into", "status": "unverified",
                    "evidence": "承接方也是归档仓",
                }]
        self.assertIn("R006", rules(self._validate(data)))

    def test_R007_naming_violation_without_exception(self):
        data = copy.deepcopy(self.data)
        data["repos"][0]["id"] = "Bad_Name"
        for r in data["repos"]:
            if r["id"] == "Bad_Name":
                r["role"] = "测试"
        rep = self._validate(data)
        self.assertIn("R007", rules(rep))

    def test_R007_stale_exception(self):
        data = copy.deepcopy(self.data)
        data["exceptions"].append({
            "repo": "garden-index", "rule": "prefix",
            "reason": "不存在的违规", "migration": "无",
        })
        self.assertIn("R007", rules(self._validate(data)))

    def test_R008_relation_type_mismatch(self):
        data = copy.deepcopy(self.data)
        for r in data["repos"]:
            if r["id"] == "ria-lint":
                r["relation_type"] = ["consumes"]
        self.assertIn("R008", rules(self._validate(data)))

    def test_R008_verified_repo_with_unverified_edge(self):
        data = copy.deepcopy(self.data)
        for r in data["repos"]:
            if r["id"] == "ria-lint":
                r["status"] = "verified"
                r["upstream"][0]["status"] = "unverified"
        self.assertIn("R008", rules(self._validate(data)))

    def test_R009_broken_chain_trunk(self):
        data = copy.deepcopy(self.data)
        data["chains"][0]["trunk"] = ["garden-memristor", "garden-null-registry"]
        self.assertIn("R009", rules(self._validate(data)))

    def test_R001_unknown_layer(self):
        data = copy.deepcopy(self.data)
        data["repos"][0]["layer"] = "no-such-layer"
        self.assertIn("R001", rules(self._validate(data)))


class TestNamingRules(unittest.TestCase):
    def setUp(self):
        self.naming = load()["naming"]

    def test_prefix_registry_hits(self):
        for name in ("garden-index", "petro-saf", "sylva-vea", "bloom-scores",
                     "ria-lint", "drug-line", "fyp109-map", "ai-capsule",
                     "node-chwirut-holdout"):
            self.assertEqual(rg.naming_violations(name, self.naming), [], name)

    def test_prefix_registry_misses(self):
        for name in ("toe-verification", "flora-vcell-audit", "materials-ria-audit",
                     "evidence-schema", "onefact"):
            rules_found = {r for r, _ in rg.naming_violations(name, self.naming)}
            self.assertIn("prefix", rules_found, name)

    def test_charset(self):
        self.assertIn("charset", {r for r, _ in rg.naming_violations("TOE-SYLVA", self.naming)})
        self.assertIn("charset", {r for r, _ in rg.naming_violations("a.b", self.naming)})
        self.assertNotIn("charset", {r for r, _ in rg.naming_violations("a-b", self.naming)})

    def test_forbidden_patterns(self):
        self.assertIn("forbidden", {r for r, _ in rg.naming_violations("garden-x-v2", self.naming)})
        self.assertIn("forbidden", {r for r, _ in rg.naming_violations("garden-master", self.naming)})
        # 分段匹配：killtest 不算 test
        self.assertNotIn("forbidden",
                         {r for r, _ in rg.naming_violations("scale-origination-killtest", self.naming)})

    def test_suffix_layer(self):
        self.assertEqual(rg.suffix_layer_violations("garden-index", "template", self.naming), [])
        bad = rg.suffix_layer_violations("garden-index", "vertical", self.naming)
        self.assertEqual([r for r, _ in bad], ["suffix_layer"])
        self.assertEqual(rg.suffix_layer_violations("garden-audit-live", "vertical", self.naming), [])


class TestGeneratedArtifacts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load()
        rep, cls.repos, cls.edges = rg.validate(cls.data)
        assert not rep.errors, rep.errors
        cls.artifacts = rg.generate(cls.data, cls.repos, cls.edges)

    def test_artifacts_in_sync(self):
        for rel, content in sorted(self.artifacts.items()):
            path = os.path.join(ROOT, rel)
            self.assertTrue(os.path.exists(path), "%s 缺失" % rel)
            with io.open(path, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), content, "%s 与生成结果不一致（请重跑 tools/repo_graph.py）" % rel)

    def test_json_is_valid_and_complete(self):
        payload = json.loads(self.artifacts["relations.json"])
        self.assertEqual(payload["stats"]["repos"], 120)
        self.assertEqual(len(payload["edges"]), len(self.edges))
        ids = {r["id"] for r in payload["repos"]}
        for e in payload["edges"]:
            self.assertIn(e["subject"], ids)
            self.assertIn(e["object"], ids)

    def test_markdown_contains_key_sections(self):
        md = self.artifacts["RELATIONS.md"]
        for needle in ("## 汇总", "## 产业链主干路径", "## 关系类型统计",
                       "## 命名例外", "## 逐仓关系", "```mermaid"):
            self.assertIn(needle, md)

    def test_mermaid_shape(self):
        mmd = self.artifacts[os.path.join("relations", "relations.mmd")]
        self.assertTrue(mmd.startswith("%% 由 tools/repo_graph.py 生成"))
        self.assertIn("graph LR", mmd)
        node_ids = set(re.findall(r"^\s{4}([0-9A-Za-z_]+)\[", mmd, re.M))
        for line in mmd.splitlines():
            m = re.match(r"^\s{2}([0-9A-Za-z_]+) (-?\.?->)\|([^|]+)\| ([0-9A-Za-z_]+)$", line)
            if m:
                self.assertIn(m.group(1), node_ids)
                self.assertIn(m.group(4), node_ids)

    def test_generation_is_deterministic(self):
        again = rg.generate(self.data, self.repos, self.edges)
        self.assertEqual(again, self.artifacts)


class TestPortalIndexUntouched(unittest.TestCase):
    """不破坏现有 tools/build_index.py 与首页索引。"""

    def test_groups_still_parse(self):
        names = rg.load_index_names()
        self.assertIsNotNone(names)
        self.assertEqual(len(names), len(set(names)))
        self.assertIn("yimeng2026", names)
        self.assertIn("evidence-schema", names)

    def test_readme_index_anchors_intact(self):
        with io.open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
            text = fh.read()
        self.assertEqual(text.count("## 全仓索引（"), 1)
        self.assertEqual(text.count("\n---\n\n<a id=\"online\"></a>"), 1)

    def test_build_index_not_modified_by_generator(self):
        with io.open(os.path.join(ROOT, "tools", "build_index.py"), encoding="utf-8") as fh:
            src = fh.read()
        self.assertIn("GROUPS = [", src)
        self.assertIn("def render_index", src)


if __name__ == "__main__":
    unittest.main()
