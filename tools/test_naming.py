"""分支、标签、提交和 GitHub 事件的命名回归测试。"""

import sys
import unittest
from unittest.mock import patch

from tools import naming

BASE = "a" * 40
HEAD = "b" * 40
TITLE = "v1.0.0-rc.2-feat：支持导入 CSV"
BOT = "dependabot[bot]"


class NamingTests(unittest.TestCase):
    def cli(self, *args):
        with (
            patch.object(sys, "argv", ["naming.py", *args]),
            patch("sys.stdout"),
        ):
            naming.main()

    def test_cli(self):
        with patch.object(naming, "git", return_value=""):
            self.cli("branch", "1.0.0")
            self.cli("tag", "v1.0.0-rc.2")
            self.cli("subject", TITLE)
            self.cli("subject", TITLE, "--branch", "1.0.0")
            self.cli("subject", "v1.0.0-fix：Fix CSV", "--branch", "1.0.0")
            for name in ("1.0.1", "1.0.00", "main"):
                with self.subTest(branch=name), self.assertRaises(ValueError):
                    self.cli("subject", TITLE, "--branch", name)

    def test_hook_argument_cannot_return_success_as_help(self):
        for args in (
            ("subject", "--help", "--branch", "1.0.0"),
            ("branch", "-h"),
            ("tag-ref", "--help"),
        ):
            with self.subTest(args=args), patch("sys.stderr"):
                with self.assertRaises(SystemExit) as exit_status:
                    self.cli(*args)
                self.assertNotEqual(exit_status.exception.code, 0)

    def test_formats(self):
        for branch in ("0.0.0", "1.0.0", "1.0.1", "25.12.39"):
            naming.check("branch", branch)
        naming.check("tag", "v0.0.0-alpha.0")
        naming.check("subject", "v2.12.3-fix：Fix CSV export")
        for kind, names in (
            (
                "branch",
                [
                    "main",
                    "master",
                    "feat/a",
                    "release/v1.0.0",
                    "v1.0.0",
                    "1.0.0-rc.1",
                    "1.0",
                    "01.2.3",
                    "1.02.3",
                    "1.2.03",
                    "１.0.0",
                ],
            ),
            ("tag", ["1.0.0", "v0.01.0", "v1.0.0-rc.01", "v1.0.1-dev.3"]),
            (
                "subject",
                [
                    "feat: 新增",
                    "v1.0.0-fix: 修复",
                    "v1.0.0-fix： ",
                    "v1.0.0-random：修订",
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
            "head": {"ref": "1.0.0", "sha": HEAD},
            "user": {"login": BOT},
            "title": "Bump package",
        }
        event = {"pull_request": pr}
        with (
            patch.object(naming, "git", return_value=""),
            self.assertRaises(ValueError),
        ):
            naming.check_event("pull_request", event, BOT)
        pr["head"]["ref"] = "dependabot/pip/pkg"
        naming.check_event("pull_request", event, BOT)
        with self.assertRaises(ValueError):
            naming.check_event("pull_request", event, "human")
        pr["user"]["login"] = "human"
        with self.assertRaises(ValueError):
            naming.check_event("pull_request", event, BOT)

    def test_branch_push_excludes_synced_main_and_pr_uses_target(self):
        pr = {
            "base": {"sha": BASE},
            "head": {"ref": "1.0.0", "sha": HEAD},
            "user": {"login": "human"},
            "title": TITLE,
        }
        push = {
            "ref": "refs/heads/1.0.0",
            "before": "d" * 40,
            "after": HEAD,
            "repository": {"default_branch": "main"},
        }

        def log(*args):
            if args[0] == "tag":
                return ""
            if args[0] == "rev-parse":
                return BASE if "refs/remotes/origin/main" in args else "false"
            if f"{BASE}..{HEAD}" in args:
                return f"{HEAD}\0{BASE}\0{TITLE}\n\0"
            return f"{HEAD}\0{BASE}\0v0.9.0-fix：主线修复\n\0"

        with patch.object(naming, "git", log):
            naming.check_event("pull_request", {"pull_request": pr}, "human")
            naming.check_event("push", push, "human")
            push["before"] = "0" * 40
            naming.check_event("push", push, "human")
            push["after"] = "c" * 40
            with self.assertRaises(ValueError):
                naming.check_event("push", push, "human")

    def test_versions_and_released_branch(self):
        pr = {
            "base": {"sha": BASE},
            "head": {"ref": "1.0.0", "sha": HEAD},
            "user": {"login": "human"},
            "title": TITLE,
        }
        push = {
            "ref": "refs/heads/1.0.0",
            "before": BASE,
            "after": HEAD,
            "repository": {"default_branch": "main"},
        }
        events = (("pull_request", {"pull_request": pr}), ("push", push))
        tags = {"v1.0.0-rc.2", "v1.0.1"}
        wrong = "v1.0.01-fix：测试"
        title = TITLE

        def git(*args):
            if args[0] == "tag":
                return args[-1] if args[-1] in tags else ""
            if args[0] == "rev-parse":
                return BASE if "refs/remotes/origin/main" in args else "false"
            return f"{HEAD}\0{BASE}\0{TITLE}\n\0{BASE}\0{HEAD}\0{title}\n\0"

        with patch.object(naming, "git", git):
            for kind, event in events:
                naming.check_event(kind, event, "human")
            pr["title"] = "v1.0.10-fix：修复"
            with self.assertRaises(ValueError):
                naming.check_event("pull_request", events[0][1], "human")
            pr["title"] = TITLE
            for title in (wrong, "v1.0.10-fix：修复", "v1.1.0-rc.1-test：验证"):
                for kind, event in events:
                    with (
                        self.subTest(kind=kind, title=title),
                        self.assertRaises(ValueError),
                    ):
                        naming.check_event(kind, event, "human")
            title = TITLE
            tags.add("v1.0.0")
            for kind, event in events:
                with self.subTest(kind=kind), self.assertRaises(ValueError):
                    naming.check_event(kind, event, "human")
            with self.assertRaises(ValueError):
                self.cli("branch", "1.0.0")
            with self.assertRaises(ValueError):
                self.cli("subject", TITLE, "--branch", "1.0.0")
            push["ref"] = "refs/heads/main"
            naming.check_event("push", push, "human")
            push["ref"] = "refs/heads/dependabot/pip/pkg"
            naming.check_event("push", push, BOT)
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
