"""分支、标签、提交和 GitHub 事件的命名回归测试。"""

import subprocess
import sys
import unittest
from unittest.mock import patch

from tools import naming

BASE = "a" * 40
HEAD = "b" * 40
TITLE = "v1.0.0-rc.2-feat：支持导入 CSV"
BOT = "dependabot[bot]"


class NamingTests(unittest.TestCase):
    def test_cli(self):
        for mode, value in (
            ("branch", "feat/versioned-foundation"),
            ("tag", "v1.0.0-rc.2"),
            ("subject", TITLE),
        ):
            with self.subTest(value=value):
                result = subprocess.run(
                    [sys.executable, "-B", "tools/naming.py", mode, value],
                    capture_output=True,
                )
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_formats(self):
        for branch in ("main", "fix/order-12", "release/v2.0.0-beta.3"):
            naming.check("branch", branch)
        naming.check("tag", "v0.0.0-alpha.0")
        naming.check("subject", "v2.12.3-fix：Fix CSV export")
        for kind, names in (
            (
                "branch",
                ["feature/a", "docs/A", "fix/a--b", "fix/x/y", "feat/a_1"],
            ),
            ("tag", ["1.0.0", "v0.01.0", "v1.0.0-rc.01", "v1.0.1-dev.3"]),
            (
                "subject",
                [
                    "feat: 新增",
                    "v1.0.0-fix: 修复",
                    "v1.0.0-fix： ",
                    TITLE + "\nmore",
                ],
            ),
        ):
            for name in names:
                with self.subTest(name=name), self.assertRaises(ValueError):
                    naming.check(kind, name)

    def test_only_actual_merges_and_initial_root_are_special(self):
        for parents, title, valid in (
            (BASE, "Merge pull request #1", False),
            (BASE + " " + HEAD, "Merge pull request #1", True),
            ("", "Initial commit", True),
            (BASE, "Initial commit", False),
            (BASE, TITLE + "\n\nbody", True),
            (BASE, "bad\n" + TITLE, False),
        ):
            with self.subTest(title=title, parents=parents):
                record = f"{HEAD}\0{parents}\0{title}\n\0"
                with patch.object(naming, "git", return_value=record):
                    if valid:
                        naming.check_range(BASE, HEAD)
                    else:
                        with self.assertRaises(ValueError):
                            naming.check_range(BASE, HEAD)

    def test_invalid_revision(self):
        with self.assertRaises(ValueError):
            naming.check_range("--all", HEAD)

    def test_shallow_history_must_not_hide_a_parent(self):
        def git(*args):
            if "--is-shallow-repository" in args:
                return "true\n"
            return f"{HEAD}\0\0Initial commit\n\0"

        with patch.object(naming, "git", git), self.assertRaises(ValueError):
            naming.check_range("0" * 40, HEAD)

    def test_pr_title_and_bot_identity(self):
        pr = {
            "base": {"sha": BASE},
            "head": {"ref": "feat/import", "sha": HEAD},
            "user": {"login": BOT},
            "title": "Bump package",
        }
        event = {"pull_request": pr}
        with self.assertRaises(ValueError):
            naming.check_event("pull_request", event, BOT)
        pr["head"]["ref"] = "dependabot/pip/pkg"
        naming.check_event("pull_request", event, BOT)
        with self.assertRaises(ValueError):
            naming.check_event("pull_request", event, "human")
        pr["user"]["login"] = "human"
        with self.assertRaises(ValueError):
            naming.check_event("pull_request", event, BOT)

    def test_push_and_pr_look_at_exact_revision_range(self):
        pr = {
            "base": {"sha": BASE},
            "head": {"ref": "feat/import", "sha": HEAD},
            "user": {"login": "human"},
            "title": TITLE,
        }
        push = {
            "ref": "refs/heads/feat/import",
            "before": BASE,
            "after": HEAD,
            "repository": {"default_branch": "main"},
        }

        def log(*args):
            if args[0] == "rev-parse":
                return BASE if "refs/remotes/origin/main" in args else "false"
            if f"{BASE}..{HEAD}" in args:
                return f"{HEAD}\0{BASE}\0{TITLE}\n\0"
            return f"{HEAD}\0{BASE}\0invalid\n\0"

        with patch.object(naming, "git", log):
            naming.check_event("pull_request", {"pull_request": pr}, "human")
            naming.check_event("push", push, "human")
            push["before"] = "0" * 40
            naming.check_event("push", push, "human")
            push["after"] = "c" * 40
            with self.assertRaises(ValueError):
                naming.check_event("push", push, "human")

    def test_tag_push_and_deletion(self):
        event = {"ref": "refs/tags/v2.0.0"}
        with patch.object(naming, "git", return_value="tag\0v2.0.0 - 新接口"):
            naming.check_event("push", event, "human")
        for bad in ("commit\0v2.0.0 - X", "tag\0v2.0.1 - X", "tag\0v2.0.0 - "):
            with patch.object(naming, "git", return_value=bad):
                with self.assertRaises(ValueError):
                    naming.check_event("push", event, "human")
        event = {"ref": "refs/tags/old"}
        with self.assertRaises(ValueError):
            naming.check_event("push", event, "human")
        naming.check_event("push", dict(event, deleted=True), "human")

    def test_policy_activation_follows_repository_history(self):
        def run(active):
            def history(*args):
                if args[0] == "rev-parse":
                    return "false"
                if "-1" in args:
                    return "found" if args[3] in active else ""
                return f"{'c' * 40}\0{BASE}\0legacy title\0"

            with patch.object(naming, "git", history):
                naming.check_range(BASE, HEAD)

        run({HEAD})
        for active in ({BASE, HEAD}, {HEAD, "c" * 40}, set()):
            with self.assertRaises(ValueError):
                run(active)
