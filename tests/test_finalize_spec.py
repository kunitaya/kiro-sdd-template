"""Exercise the delivery state machine with isolated Git, GitHub and filesystem boundaries."""

import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from scripts import finalize_spec as helper


class DeliveryTests(unittest.TestCase):
    def setUp(self):
        self.base = "a" * 40
        self.repo = "example/template"
        self.branch = "feat/1-order"
        self.args = SimpleNamespace(
            spec="1-order", pr=7, check=False, reviewed_commit=self.base,
            review_url=f"https://github.com/{self.repo}/pull/7#issuecomment-123",
        )
        self.source = f".kiro/specs/{self.args.spec}"
        self.archive = f"docs/spec-archive/{self.args.spec}"
        self.tasks = (
            b"- [x] Work\n- [ ] Review <!-- final-review -->\n"
            b"- [ ] Delivery <!-- finalize-spec -->\n"
        )
        self.files = {
            f"{self.source}/{name}": ("100644", helper.blob(content))
            for name, content in (
                ("requirements.md", b"requirements"),
                ("design.md", b"design"),
                ("tasks.md", self.tasks),
            )
        }
        self.head = self.remote = self.base
        self.trees = {self.base: dict(self.files)}
        self.pushes = []
        self.writes = []
        self.pr = {
            "number": 7, "state": "OPEN", "isDraft": False, "headRefName": self.branch,
            "headRepository": {"name": "template"}, "headRepositoryOwner": {"login": "example"},
            "baseRefName": "main",
        }
        self.observe = self.mock(helper, "pr_state", side_effect=self.pr_state)
        self.mock(helper, "repository_from_origin", return_value=self.repo)
        self.mock(helper, "remote_check")
        self.mock(helper, "git", side_effect=self.git)
        self.mock(helper, "tree", side_effect=self.tree)
        self.mock(helper.subprocess, "check_output", return_value=self.tasks)
        self.mock(helper, "working_spec", side_effect=lambda *_: dict(self.files))
        self.mock(helper, "atomic_write", side_effect=self.write)
        self.mock(Path, "exists", return_value=False)
        self.mock(Path, "mkdir")
        self.move = self.mock(Path, "rename", side_effect=self.rename)
        self.command = self.mock(helper, "run", side_effect=AssertionError("Unexpected command"))
        self.mock(helper, "print", create=True)

    def mock(self, owner, name, **kwargs):
        patcher = patch.object(owner, name, **kwargs)
        self.addCleanup(patcher.stop)
        return patcher.start()

    def pr_state(self, *_):
        return {"headRefOid": self.remote, **self.pr}

    def tree(self, ref):
        if ref == "index":
            return dict(self.files)
        return self.trees[self.head if ref == "HEAD" else ref]

    def rename(self, target):
        self.assertEqual(target, self.archive)
        self.files = {k.replace(self.source, self.archive): v for k, v in self.files.items()}

    def write(self, path, content):
        self.assertEqual(path.as_posix(), f"{self.archive}/tasks.md")
        self.writes.append(content)
        self.files[path.as_posix()] = ("100644", helper.blob(content))

    def git(self, *args):
        if args == ("rev-parse", "--show-toplevel"):
            return str(Path.cwd())
        if args[:2] == ("rev-parse", "--git-path"):
            return ".git/" + args[-1]
        if args == ("rev-parse", "HEAD"):
            return self.head
        if args[0] == "symbolic-ref":
            return self.branch
        if args[0] == "ls-remote":
            return self.remote
        if args[0] == "write-tree":
            return "index"
        if args[:3] == ("diff", "--cached", "--name-only"):
            return "" if self.files == self.tree("HEAD") else f"{self.archive}/tasks.md"
        if args[0] == "commit":
            self.head = str(len(self.trees)) * 40
            self.trees[self.head] = dict(self.files)
        elif args[0] == "push":
            self.assertEqual(args, ("push", "origin", f"{self.head}:refs/heads/{self.branch}"))
            self.remote = args[2].split(":")[0]
            self.pushes.append(self.remote)
        elif args[0] not in {"merge-base", "diff", "ls-files", "status", "add"}:
            self.fail(f"Unexpected Git invocation {args}")
        return ""

    def test_ready_preflight_is_read_only(self):
        self.args.check = True
        helper.finalize(self.args)
        self.move.assert_not_called()
        self.assertEqual((self.writes, self.pushes), ([], []))

    def test_draft_or_unknown_readiness_blocks_preflight_and_delivery(self):
        for check in (True, False):
            for draft in (True, None):
                with self.subTest(check=check, draft=draft), self.assertRaises(helper.Blocked):
                    self.args.check = check
                    self.pr["isDraft"] = draft
                    helper.finalize(self.args)
        self.move.assert_not_called()
        self.assertFalse(self.pushes)

    def test_wrong_pr_or_head_is_rejected_before_mutation(self):
        for change in ({"number": 8}, {"state": "CLOSED"}, {"headRefOid": "b" * 40},
                       {"baseRefName": "other"}, {"headRefName": "other"},
                       {"headRepositoryOwner": {"login": "other"}}):
            with self.subTest(change=change), patch.dict(self.pr, change), self.assertRaises(helper.Blocked):
                helper.finalize(self.args)
        self.move.assert_not_called()

    def test_local_completion_cannot_skip_archive_publication(self):
        self.rename(self.archive)
        reviewed = self.tasks.replace(b"[ ] Review", b"[x] Review")
        completed = helper.task_completion(reviewed, self.base, self.args.review_url)
        self.write(Path(self.archive, "tasks.md"), completed)
        with self.assertRaisesRegex(helper.Blocked, "published archive"):
            helper.finalize(self.args)
        self.assertFalse(self.pushes)

    def test_unreviewed_local_change_cannot_be_archived(self):
        self.files[f"{self.source}/design.md"] = ("100644", helper.blob(b"changed"))
        with self.assertRaises(helper.Blocked):
            helper.finalize(self.args)
        self.move.assert_not_called()

    def test_ready_publishes_archive_then_completion_and_repeats_safely(self):
        helper.finalize(self.args)
        self.assertEqual(len(self.pushes), 2)
        self.assertIn(b"[x] Review", self.writes[0])
        self.assertIn(b"[ ] Delivery", self.writes[0])
        self.assertIn(b"[x] Delivery", self.writes[1])
        self.assertIn(self.args.review_url.encode(), self.writes[1])
        self.assertEqual(self.tree(self.pushes[0])[f"{self.archive}/tasks.md"][1], helper.blob(self.writes[0]))
        helper.finalize(self.args)
        self.assertEqual((len(self.pushes), len(self.writes)), (2, 2))
        self.command.assert_not_called()

    def test_head_change_before_first_push_stops_publication(self):
        self.observe.side_effect = [self.pr_state(), dict(self.pr, headRefOid="b" * 40)]
        with self.assertRaises(helper.Blocked):
            helper.finalize(self.args)
        self.assertFalse(self.pushes)

    def assert_local_drift_stops_push(self, previous_pushes):
        def read_pr(*_):
            if len(self.pushes) == previous_pushes and len(self.writes) == previous_pushes + 1:
                self.head = "f" * 40
            return self.pr_state()

        self.observe.side_effect = read_pr
        with self.assertRaisesRegex(helper.Blocked, "Local branch or HEAD"):
            helper.finalize(self.args)
        self.assertEqual(len(self.pushes), previous_pushes)
        self.assertNotEqual(self.remote, "f" * 40)

    def test_local_head_moves_while_checking_pr_before_archive(self):
        self.assert_local_drift_stops_push(0)

    def test_local_head_moves_while_checking_pr_before_completion(self):
        self.assert_local_drift_stops_push(1)

    def test_draft_after_archive_stops_completion_and_retry_resumes(self):
        def read_pr(*_):
            return dict(self.pr_state(), isDraft=bool(self.pushes))

        self.observe.side_effect = read_pr
        with self.assertRaises(helper.Blocked):
            helper.finalize(self.args)
        self.assertEqual(len(self.pushes), 1)
        self.assertNotIn(b"[x] Delivery", self.writes[-1])
        self.observe.side_effect = self.pr_state
        helper.finalize(self.args)
        self.assertEqual(len(self.pushes), 2)
        self.assertIn(b"[x] Delivery", self.writes[-1])

    def test_changed_identity_before_completion_push_blocks_until_reconciled(self):
        def read_pr(*_):
            return dict(self.pr_state(), number=8 if len(self.writes) == 2 else 7)

        self.observe.side_effect = read_pr
        with self.assertRaises(helper.Blocked):
            helper.finalize(self.args)
        self.assertEqual(len(self.pushes), 1)
        self.observe.side_effect = self.pr_state
        helper.finalize(self.args)
        self.assertEqual(self.pushes, ["1" * 40, "2" * 40])

    def test_drift_after_last_push_cannot_report_success(self):
        def read_pr(*_):
            return dict(self.pr_state(), headRefOid=self.base) if len(self.pushes) == 2 else self.pr_state()

        self.observe.side_effect = read_pr
        with self.assertRaises(helper.Blocked):
            helper.finalize(self.args)
        self.assertEqual(len(self.pushes), 2)
