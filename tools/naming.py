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
VERSION = rf"v{NUMBER}\.{NUMBER}\.{NUMBER}(?:-(?:alpha|beta|rc)\.{NUMBER})?"
RULES = {
    "branch": (
        rf"main|{ACTION}/[a-z0-9]+(?:-[a-z0-9]+)*|release/{VERSION}",
        "feat/import-csv 或 release/v1.2.3",
    ),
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


def check_range(base: str, head: str, first_parent: bool = False) -> None:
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
        if not parents and title == "Initial commit":
            continue
        try:
            check("subject", title)
        except ValueError as error:
            if (
                not policy_active(base)
                and policy_active(head)
                and not policy_active(sha)
            ):
                continue
            raise ValueError(f"{sha[:12]} {error}") from error


def check_event(kind: str, event: dict, actor: str) -> None:
    if kind == "pull_request":
        pr = event["pull_request"]
        branch = pr["head"]["ref"]
        if actor == pr["user"]["login"] == BOT and branch.startswith("dependabot/"):
            return
        check("branch", branch)
        check("subject", pr["title"])
        check_range(pr["base"]["sha"], pr["head"]["sha"])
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
    base = event["before"]
    if branch != default:
        check("branch", branch)
        if base == ZERO:
            base = git(
                "rev-parse", "--verify", f"refs/remotes/origin/{default}"
            ).strip()
    # 默认分支的合并侧链已在 PR 检查，避免重复检查机器人提交。
    check_range(base, event["after"], first_parent=branch == default)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    for kind in RULES:
        modes.add_parser(kind).add_argument("name")
    modes.add_parser("tag-ref").add_argument("name")
    commits = modes.add_parser("range")
    commits.add_argument("base")
    commits.add_argument("head")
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
    elif args.mode == "range":
        check_range(args.base, args.head)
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
