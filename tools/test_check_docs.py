"""文档索引和项目模板兼容性回归测试。"""

import unittest
from unittest.mock import patch

import check_docs


class DocumentationTests(unittest.TestCase):
    def test_library_index_lists_standards_and_reference_documents(self):
        docs = check_docs.read_docs()
        _, links = check_docs.scan("README.md", docs["README.md"])
        indexed = {url.split("#", 1)[0] for _, url in links}
        catalog = "编码规范/README.md"
        self.assertIn(catalog, indexed)
        _, links = check_docs.scan(catalog, docs[catalog])
        indexed.update("编码规范/" + url.split("#", 1)[0] for _, url in links)
        for name in docs:
            if name.startswith(("编码规范/", "工程规范/", "文档模板/")):
                with self.subTest(name=name):
                    self.assertIn(name, indexed)

    def test_style_guide_contract(self):
        docs = check_docs.read_docs()
        check_docs.check_guides(docs)
        guide = "编码规范/Go.md"
        for broken in (
            {key: value for key, value in docs.items() if key != guide},
            {**docs, guide: docs[guide].replace("## 示例", "## 说明")},
            {**docs, guide: docs[guide].replace("https://", "http://")},
        ):
            with self.assertRaisesRegex(ValueError, guide):
                check_docs.check_guides(broken)

    def test_missing_required_file(self):
        with patch.object(check_docs, "ROOT", check_docs.ROOT / "文档模板"):
            with self.assertRaisesRegex(ValueError, "公司研发与交付规范.md"):
                check_docs.read_docs()

    def test_nested_links_and_duplicate_headings(self):
        check_docs.check_links(
            {
                "README.md": "# 首页\n[跳转](<模板/AI 任务.md#使用-api-1>)",
                "模板/AI 任务.md": (
                    "# 使用 API\n## 使用 API\n[首页](../README.md#%E9%A6%96%E9%A1%B5)"
                    "\n[本页](#使用-api) [外链](https://example.org/#other)"
                ),
            }
        )

    def test_code_examples_are_not_links_or_headings(self):
        body = (
            "# 说明\n```markdown\n## 示例\n[链接](缺失.md)\n```\n`[例](x.md)`"
            "\n<!--\n[忽略](隐藏.md)\n-->"
        )
        check_docs.check_links({"README.md": body})
        with self.assertRaisesRegex(ValueError, "README.md:10"):
            check_docs.check_links({"README.md": body + "\n[跳转](#示例)"})

    def test_invalid_link_on_same_line_as_valid_one(self):
        for bad in ("损坏.md", "#缺失", "../README.md", "%2E%2E/README.md"):
            with (
                self.subTest(bad=bad),
                self.assertRaisesRegex(ValueError, "README.md:2"),
            ):
                body = f"# 标题\n[有效](#标题) [失效]({bad})"
                check_docs.check_links({"README.md": body})

    def test_unclosed_fence(self):
        with self.assertRaisesRegex(ValueError, "围栏"):
            check_docs.scan("示例.md", "# 标题\n```markdown\n## 示例")
        with self.assertRaisesRegex(ValueError, "注释"):
            check_docs.scan("示例.md", "# 标题\n<!-- 说明")

    def test_agent_imports(self):
        for name in ("CLAUDE.md", "GEMINI.md"):
            with self.subTest(name=name):
                docs = {name: "@AGENTS.md\n"}
                check_docs.check_links({**docs, "AGENTS.md": "# 说明"})
                with self.assertRaisesRegex(ValueError, "无效的内部链接"):
                    check_docs.check_links(docs)
                with self.assertRaisesRegex(ValueError, "导入"):
                    check_docs.scan(name, "@other.md")
        with self.assertRaisesRegex(ValueError, "标题"):
            check_docs.scan("普通文档.md", "@AGENTS.md")

    def test_form_contracts(self):
        for name, token in (
            ("Bug Report.md", "about:"),
            ("Feature Request.md", "name:"),
            ("Pull Request.md", "## 验证方式与结果"),
            ("AI 开发任务单.md", "```markdown"),
            ("AI 开发任务单.md", "## 验收条件"),
        ):
            with self.subTest(name=name, token=token):
                path = check_docs.ROOT / "文档模板" / name
                text = path.read_text(encoding="utf-8")
                check_docs.check_form(name, text)
                broken = text.replace(token, "无", 1)
                if name == "AI 开发任务单.md":
                    broken += "\n## 验收条件\n"
                with self.assertRaises(ValueError):
                    check_docs.check_form(name, broken)

    def test_shared_skill_example_can_be_copied_to_the_documented_path(self):
        docs = check_docs.read_docs()
        path = "文档模板/SKILL.md"
        check_docs.check_forms(docs)
        for original, replacement in (
            ("name: task-delivery-check", "name: wrong-name"),
            ("description:", "missing:"),
            ("\n---\n", "\n"),
            ("task-delivery-check/SKILL.md", "other/SKILL.md"),
        ):
            with self.subTest(original=original):
                changed = docs[path].replace(original, replacement)
                with self.assertRaisesRegex(ValueError, "SKILL.md"):
                    check_docs.check_forms({**docs, path: changed})

    def test_template_fields_have_one_visible_heading(self):
        name = "Pull Request.md"
        body = "## 变更说明\n## 关联 Issue\n"
        for sample in (
            "<!--\n## 验证方式与结果\n-->",
            "```md\n## 验证方式与结果\n```",
        ):
            with (
                self.subTest(sample=sample),
                self.assertRaisesRegex(ValueError, "缺少字段 验证方式与结果"),
            ):
                check_docs.check_form(name, body + sample)
        with self.assertRaisesRegex(ValueError, "重复字段 关联 Issue"):
            check_docs.check_form(name, body + "## 关联 Issue\n## 验证方式与结果")

    def test_repository_templates(self):
        docs = check_docs.read_docs()
        for path, field in (
            (".github/ISSUE_TEMPLATE/bug-report.md", "实际行为"),
            (".github/ISSUE_TEMPLATE/feature-request.md", "建议方案"),
            (".github/pull_request_template.md", "验证方式与结果"),
        ):
            with self.subTest(path=path):
                self.assertIn(path, check_docs.REQUIRED)
                broken = docs[path].replace(f"## {field}", "## 其他", 1)
                with self.assertRaisesRegex(ValueError, f"缺少字段 {field}"):
                    check_docs.check_forms({**docs, path: broken})

    def check_sections(self, path, sections):
        docs = check_docs.read_docs()
        self.assertIn(path, check_docs.REQUIRED)
        for section in sections:
            with self.subTest(section=section), self.assertRaisesRegex(
                ValueError, f"缺少字段 {section}"
            ):
                text = docs[path].replace(f"## {section}", "## 其他")
                check_docs.check_forms({**docs, path: text})

    def test_project_entry_covers_preparation_and_delivery(self):
        self.check_sections(
            "文档模板/项目入口与交付.md", ("项目入口", "实现准备", "交付复核")
        )

    def test_handoff_has_distinct_impact_and_evidence_sections(self):
        self.check_sections(
            "文档模板/变更影响与交接.md", ("影响分析", "交接记录", "验收证据")
        )
