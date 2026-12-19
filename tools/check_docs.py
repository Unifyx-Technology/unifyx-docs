"""离线检查文档结构、站内链接和项目模板读取的表单。"""

import argparse
import re
from collections.abc import Iterator
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
AGENT_IMPORTS = {"CLAUDE.md", "GEMINI.md"}
FIELDS = {
    "项目入口与交付.md": ("项目入口", "实现准备", "交付复核"),
    "变更影响与交接.md": ("影响分析", "交接记录", "验收证据"),
    "Bug Report.md": ("实际行为", "预期行为", "复现步骤", "版本与环境"),
    "Feature Request.md": ("问题与使用场景", "建议方案"),
    "Pull Request.md": ("变更说明", "关联 Issue", "验证方式与结果"),
    "AI 开发任务单.md": (
        "目标与依据",
        "改动边界",
        "验收条件",
        "验证方式",
        "暂停条件",
        "交付证据",
    ),
}
FORMS = {
    **{f"文档模板/{name}": name for name in FIELDS},
    ".github/ISSUE_TEMPLATE/bug-report.md": "Bug Report.md",
    ".github/ISSUE_TEMPLATE/feature-request.md": "Feature Request.md",
    ".github/pull_request_template.md": "Pull Request.md",
}
GUIDES = {
    f"编码规范/{slug}.md"
    for slug in (
        "Angular Common-Lisp C++ CSharp Dart Go Haskell HTML-CSS JavaScript Java "
        "JSON Kotlin Markdown Objective-C Python R Rust Shell Swift Tcl-Tk "
        "TypeScript Verilog Vim-script XML"
    ).split()
}
REQUIRED = {
    "README.md",
    "AGENTS.md",
    *AGENT_IMPORTS,
    "公司研发与交付规范.md",
    "工程规范/仓库结构.md",
    "工程规范/Agent 协作.md",
    "工程规范/场景验收.md",
    "文档模板/PRD.md",
    "文档模板/TDD.md",
    "编码规范/README.md",
    *GUIDES,
    "文档模板/AGENTS.md",
    "文档模板/Issue.md",
    "文档模板/SKILL.md",
    "文档模板/GitHub Actions 接入说明.md",
    "文档模板/工具与数据权限登记表.md",
    "文档模板/业务 Agent 评测与发布记录.md",
    *FORMS,
}


def prose_lines(name: str, text: str) -> Iterator[tuple[int, str]]:
    """跳过围栏代码和独立的 HTML 注释，保留原行号。"""
    fence = ""
    comment = False
    for number, line in enumerate(text.splitlines(), 1):
        if fence:
            end = line.strip()
            if end.startswith(fence) and not end.strip(fence[0]):
                fence = ""
            continue
        if comment or line.lstrip().startswith("<!--"):
            comment = "-->" not in line
            continue
        if match := re.match(r" {0,3}(`{3,}|~{3,})", line):
            fence = match[1]
            continue
        yield number, line
    if fence:
        raise ValueError(f"{name} 的代码围栏未闭合")
    if comment:
        raise ValueError(f"{name} 的 HTML 注释未闭合")


def scan(name: str, text: str) -> tuple[set[str], list[tuple[int, str]]]:
    """收集仓库使用的井号标题及行内链接。"""
    if name in AGENT_IMPORTS:
        if text.splitlines() != ["@AGENTS.md"]:
            raise ValueError(f"{name} 应使用单行 @AGENTS.md 导入项目指令")
        return set(), [(1, "AGENTS.md")]
    anchors = set()
    links = []
    for number, line in prose_lines(name, text):
        if match := re.match(r" {0,3}#{1,6}\s+(.+)", line):
            title = re.sub(r"\s+#+$", "", match[1].strip().lower())
            slug = re.sub(r"[^\w -]", "", title).replace(" ", "-")
            anchor = slug
            suffix = 0
            while anchor in anchors:
                suffix += 1
                anchor = f"{slug}-{suffix}"
            anchors.add(anchor)
        prose = re.sub(r"(`+).*?\1", "", line)
        for url in re.findall(r"\[[^\]]*\]\(\s*(<[^>]*>|[^)]*)\)", prose):
            links.append((number, url.strip().strip("<>")))
    if not anchors:
        raise ValueError(f"{name} 缺少 Markdown 标题")
    return anchors, links


def check_links(docs: dict[str, str]) -> None:
    index = {name: scan(name, text) for name, text in docs.items()}
    for source, (_, links) in index.items():
        for number, url in links:
            ref = urlsplit(url)
            if ref.scheme or ref.netloc:
                continue
            path = ROOT / source
            if ref.path:
                path = (path.parent / unquote(ref.path)).resolve()
            error = f"{source}:{number} 无效的内部链接 {url!r}"
            if not url or not path.is_relative_to(ROOT):
                raise ValueError(error)
            dest = path.relative_to(ROOT).as_posix()
            if dest not in index:
                if dest.endswith(".md") or not path.exists():
                    raise ValueError(error)
            elif ref.fragment and unquote(ref.fragment) not in index[dest][0]:
                raise ValueError(error)


def check_form(path: str, text: str) -> None:
    """按下游 tools/forms.py 的分隔符和提取顺序检查源模板。"""
    name = FORMS.get(path, path)
    if name in ("Bug Report.md", "Feature Request.md"):
        front, end, text = text.rstrip().partition("\n---\n")
        if not front.startswith("---\n") or not end:
            raise ValueError(f"{path} 缺少 Issue 元数据")
        for key in ("name", "about"):
            if not re.search(rf"^{key}:[ \t]+\S", front, re.MULTILINE):
                raise ValueError(f"{path} 缺少 {key}")
    elif name == "AI 开发任务单.md":
        _, start, body = text.partition("```markdown\n")
        text, end, _ = body.partition("\n```")
        if not start or not end:
            raise ValueError(f"{path} 缺少可提取的 markdown 代码块")
    lines = [line for _, line in prose_lines(path, text)]
    for field in FIELDS[name]:
        count = lines.count(f"## {field}")
        if not count:
            raise ValueError(f"{path} 缺少字段 {field}")
        if count > 1:
            raise ValueError(f"{path} 重复字段 {field}")


def check_forms(docs: dict[str, str]) -> None:
    for path in FORMS:
        check_form(path, docs[path])
    # 本库的可复制示例固定使用两行纯文本字段，完整 YAML 校验由项目模板负责。
    path = "文档模板/SKILL.md"
    header = re.match(
        r"---\nname: ([a-z0-9]+(?:-[a-z0-9]+)*)\n"
        r"description: [^\s#][^\n]*\n---\n",
        docs[path],
    )
    if not header or len(header[1]) > 64:
        raise ValueError(f"{path} 的示例须提供有效名称和单行描述")
    if f"`.agents/skills/{header[1]}/SKILL.md`" not in docs[path]:
        raise ValueError(f"{path} 的安装路径与技能名称不一致")


def check_guides(docs: dict[str, str]) -> None:
    """核对目录覆盖、结构和来源入口，外部原文由评审核实。"""
    for name in sorted(GUIDES):
        if name not in docs:
            raise ValueError(f"缺少规范 {name}")
        text = docs[name]
        lines = [line for _, line in prose_lines(name, text)]
        for title in ("强制项", "示例", "项目验证", "推荐项"):
            if lines.count(f"## {title}") != 1:
                raise ValueError(f"{name} 须包含唯一的 {title} 章节")
        _, links = scan(name, text.partition("\n## ")[0])
        if not any(url.startswith("https://") for _, url in links):
            raise ValueError(f"{name} 请在开篇链接上游指南")


def read_docs() -> dict[str, str]:
    docs = {}
    for path in sorted(ROOT.rglob("*.md")):
        relative = path.relative_to(ROOT)
        if relative.parts[0] not in {".git", ".venv"} and not path.is_symlink():
            docs[relative.as_posix()] = path.read_text(encoding="utf-8")
    if missing := REQUIRED - docs.keys():
        raise ValueError("缺少文档 " + "、".join(sorted(missing)))
    return docs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("lint", "build"))
    mode = parser.parse_args().mode
    docs = read_docs()
    if mode == "lint":
        for name, text in docs.items():
            scan(name, text)
    else:
        check_links(docs)
        check_forms(docs)
        check_guides(docs)
    print(f"{mode} 通过，共检查 {len(docs)} 份文档")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        raise SystemExit(str(error)) from error
