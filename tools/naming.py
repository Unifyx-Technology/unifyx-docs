"""校验分支、版本标签、提交首行和 PR 标题。"""

import argparse
import json
import os
import re
import subprocess
from itertools import batched
from pathlib import Path

ACTION = "(?:feat|fix|docs|refactor|test|build|ci|chore|perf|style|revert)"
NUMBER = r"(?:0|[1-9][0-9]*)"
CORE = rf"{NUMBER}\.{NUMBER}\.{NUMBER}"
VERSION = rf"v{CORE}(?:-(?:alpha|beta|rc)\.{NUMBER})?"
RULES = {
    "branch": (CORE, "1.2.3"),
    "tag": (VERSION, "v1.2.3 或 v1.2.3-rc.1"),
    "subject": (rf"{VERSION}-{ACTION}： ?\S[^\r\n]*", "v1.2.3-feat：支持导入"),
}
BOT = "dependabot[bot]"
ZERO = "0" * 40


def check(kind: str, value: str) -> None:
    pattern, example = RULES[kind]
    if not re.fullmatch(pattern, value):
        raise ValueError(f"{kind} 命名不合规 {value!r}，示例 {example}")


def git(*args: str) -> str:
    return subprocess.check_output(
        ["git", "--no-replace-objects", *args], encoding="utf-8"
    )


def check_branch(branch: str) -> None:
    check("branch", branch)
    if git("tag", "--list", f"v{branch}"):
        raise ValueError(f"正式标签 v{branch} 已存在，请使用未发布的版本号")


def check_subject(title: str, branch: str | None) -> None:
    check("subject", title)
    if branch is not None and not title.startswith(f"v{branch}-"):
        raise ValueError(f"标题 {title!r} 与开发分支 {branch} 的版本不一致")


def check_tag_ref(version: str) -> None:
    check("tag", version)
    record = git(
        "for-each-ref",
        "--format=%(objecttype)%00%(subject)",
        f"refs/tags/{version}",
    ).splitlines()
    prefix = f"tag\0{version} - "
    if (
        len(record) != 1
        or not record[0].startswith(prefix)
        or not record[0][len(prefix) :].strip()
    ):
        raise ValueError(f"需要带注释的标签，首行示例 {version} - 变更摘要")


def policy_active(revision: str) -> bool:
    """命名规范从仓库引入提交校验钩子起生效。"""
    return revision != ZERO and bool(
        git("log", "-1", "--format=%H", revision, "--", ".githooks/commit-msg")
    )


def check_range(
    base: str, head: str, first_parent: bool = False, branch: str | None = None
) -> None:
    for sha in (base, head):
        if not re.fullmatch("[0-9a-f]{40}", sha):
            raise ValueError("请使用完整的提交 SHA")
    if git("rev-parse", "--is-shallow-repository").strip() == "true":
        raise ValueError("检查提交范围需要完整历史，请设置 fetch-depth: 0")
    span = head if base == ZERO else f"{base}..{head}"
    options = ["--first-parent"] if first_parent else []
    records = git(
        "log",
        "-z",
        "--no-show-signature",
        "--format=%H%x00%P%x00%B",
        *options,
        span,
        "--",
    ).split("\0")
    for sha, parents, message in batched(records[:-1], 3, strict=True):
        if " " in parents:
            continue
        title = message.partition("\n")[0]
        if branch is None and not parents and title == "Initial commit":
            continue
        try:
            check_subject(title, branch)
        except ValueError as error:
            if (
                branch is None
                and not policy_active(base)
                and policy_active(head)
                and not policy_active(sha)
            ):
                continue
            raise ValueError(f"{sha[:12]} {error}") from error


def check_event(kind: str, event: dict, actor: str) -> None:
    if kind == "pull_request":
        pr = event["pull_request"]
        branch = pr["head"]["ref"]
        if actor == pr["user"]["login"] == BOT and branch.startswith(
            "dependabot/"
        ):
            return
        check_branch(branch)
        check_subject(pr["title"], branch)
        check_range(pr["base"]["sha"], pr["head"]["sha"], branch=branch)
        return
    if kind != "push":
        raise ValueError(f"不支持的事件 {kind!r}")
    if event.get("deleted"):
        return
    ref = event["ref"]
    if ref.startswith("refs/tags/"):
        check_tag_ref(ref.removeprefix("refs/tags/"))
        return
    branch = ref.removeprefix("refs/heads/")
    if actor == BOT and branch.startswith("dependabot/"):
        return
    default = event["repository"]["default_branch"]
    if branch == default:
        # 默认分支的合并侧链已在 PR 检查，避免重复检查机器人提交。
        check_range(event["before"], event["after"], first_parent=True)
        return
    check_branch(branch)
    # 版本分支同步主线后，排除已属于主线的其他版本提交。
    base = git(
        "rev-parse", "--verify", f"refs/remotes/origin/{default}"
    ).strip()
    check_range(base, event["after"], branch=branch)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    # 钩子传入的提交首行或引用名即使是 --help 也必须接受校验。
    for kind in ("branch", "tag", "tag-ref"):
        modes.add_parser(kind, add_help=False).add_argument("name")
    subject = modes.add_parser("subject", add_help=False)
    subject.add_argument("name")
    subject.add_argument("--branch")
    commits = modes.add_parser("range", add_help=False)
    commits.add_argument("base")
    commits.add_argument("head")
    commits.add_argument("--branch")
    modes.add_parser("ci")
    args = parser.parse_args()
    if args.mode == "ci":
        path = Path(os.environ["GITHUB_EVENT_PATH"])
        check_event(
            os.environ["GITHUB_EVENT_NAME"],
            json.loads(path.read_text(encoding="utf-8")),
            os.environ.get("GITHUB_ACTOR", ""),
        )
    elif args.mode == "tag-ref":
        check_tag_ref(args.name)
    elif args.mode == "branch":
        check_branch(args.name)
    elif args.mode in ("range", "subject"):
        if args.branch is not None:
            check_branch(args.branch)
        if args.mode == "range":
            check_range(args.base, args.head, branch=args.branch)
        else:
            check_subject(args.name, args.branch)
    else:
        check(args.mode, args.name)
    print("命名检查通过")


if __name__ == "__main__":
    try:
        main()
    except (
        ValueError,
        KeyError,
        OSError,
        TypeError,
        subprocess.SubprocessError,
    ) as error:
        raise SystemExit(str(error)) from error
