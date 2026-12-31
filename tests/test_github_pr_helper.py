import pathlib
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import github_pr_helper as helper


def _run_git(cwd: str, *args: str) -> str:
    proc = subprocess.run(
        ["git", "-C", cwd, *args],
        capture_output=True,
        text=True,
        check=True,
    )
    return proc.stdout.strip()


def _init_repo_with_origin(tmp: str) -> tuple[str, str]:
    """Create a bare origin and local clone with an initial commit on main."""
    origin = str(pathlib.Path(tmp) / "origin.git")
    local = str(pathlib.Path(tmp) / "local")
    subprocess.run(["git", "init", "--bare", "-q", "-b", "main", origin], check=True)
    subprocess.run(["git", "init", "-q", "-b", "main", local], check=True)
    _run_git(local, "config", "user.name", "Test User")
    _run_git(local, "config", "user.email", "test@example.com")
    (pathlib.Path(local) / "README.md").write_text("# Test\n", encoding="utf-8")
    _run_git(local, "add", "README.md")
    _run_git(local, "commit", "-q", "-m", "chore: init")
    _run_git(local, "remote", "add", "origin", origin)
    _run_git(local, "push", "-q", "-u", "origin", "main")
    # Set GitHub remote URL after pushing to local bare repo? Instead use push/fetch via bare
    # and simulate origin/main via a second clone when needed.
    return origin, local


class GitHubPrHelperTests(unittest.TestCase):
    def test_parse_github_remote_https_and_ssh(self) -> None:
        self.assertEqual(
            helper.parse_github_remote("https://github.com/example-org/example-repo.git"),
            ("example-org", "example-repo"),
        )
        self.assertEqual(
            helper.parse_github_remote("https://github.com/example-org/example-repo"),
            ("example-org", "example-repo"),
        )
        self.assertEqual(
            helper.parse_github_remote("git@github.com:example-org/example-repo.git"),
            ("example-org", "example-repo"),
        )

    def test_parse_github_remote_rejects_invalid_url(self) -> None:
        with self.assertRaises(ValueError):
            helper.parse_github_remote("https://gitlab.com/user/repo.git")

    def test_evaluate_check_runs_states(self) -> None:
        state, _ = helper.evaluate_check_runs([])
        self.assertEqual(state, "pending")

        state, _ = helper.evaluate_check_runs(
            [{"name": "validate-plugin", "status": "in_progress", "conclusion": None}]
        )
        self.assertEqual(state, "pending")

        state, _ = helper.evaluate_check_runs(
            [
                {"name": "validate-plugin", "status": "completed", "conclusion": "success"},
                {"name": "secret-scan", "status": "completed", "conclusion": "success"},
            ]
        )
        self.assertEqual(state, "pass")

        state, _ = helper.evaluate_check_runs(
            [
                {"name": "validate-plugin", "status": "completed", "conclusion": "success"},
                {"name": "secret-scan", "status": "completed", "conclusion": "failure"},
            ]
        )
        self.assertEqual(state, "fail")

    def test_preflight_blocks_when_open_prs_exist(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            _, local = _init_repo_with_origin(tmp)
            _run_git(local, "remote", "set-url", "origin", "https://github.com/example-org/example-repo.git")

            open_prs = [
                {
                    "number": 42,
                    "title": "feat: previous sprint",
                    "head": "feat/sprint-01",
                    "base": "main",
                    "draft": False,
                    "html_url": "https://github.com/example-org/example-repo/pull/42",
                    "head_sha": "abc1234",
                }
            ]
            code, payload = helper.run_preflight(
                local,
                fetch=False,
                pr_fetcher=lambda owner, repo: open_prs,
            )
            self.assertEqual(code, 3)
            self.assertEqual(payload["status"], "open_prs_found")
            self.assertEqual(payload["open_prs"][0]["number"], 42)

    def test_preflight_blocks_dirty_worktree(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            _, local = _init_repo_with_origin(tmp)
            _run_git(local, "remote", "set-url", "origin", "https://github.com/example-org/example-repo.git")
            (pathlib.Path(local) / "dirty.txt").write_text("wip\n", encoding="utf-8")

            code, payload = helper.run_preflight(
                local,
                fetch=False,
                pr_fetcher=lambda owner, repo: [],
            )
            self.assertEqual(code, 2)
            self.assertEqual(payload["status"], "dirty_worktree")

    def test_preflight_fast_forwards_main_and_creates_branch(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            origin, local = _init_repo_with_origin(tmp)
            # Advance origin/main from a second clone
            other = str(pathlib.Path(tmp) / "other")
            subprocess.run(["git", "clone", "-q", origin, other], check=True)
            _run_git(other, "config", "user.name", "Other")
            _run_git(other, "config", "user.email", "other@example.com")
            (pathlib.Path(other) / "README.md").write_text("# Updated\n", encoding="utf-8")
            _run_git(other, "add", "README.md")
            _run_git(other, "commit", "-q", "-m", "feat: upstream change")
            _run_git(other, "push", "-q", "origin", "main")
            upstream_sha = _run_git(other, "rev-parse", "HEAD")

            # Fetch into local while on a stale feature branch, then swap remote URL to GitHub format
            _run_git(local, "checkout", "-q", "-b", "feat/old-merged")
            _run_git(local, "fetch", "origin", "--prune")
            _run_git(local, "remote", "set-url", "origin", "https://github.com/example-org/example-repo.git")

            code, payload = helper.run_preflight(
                local,
                base="main",
                create_branch="feat/sprint-02-next",
                fetch=False,
                pr_fetcher=lambda owner, repo: [],
            )
            self.assertEqual(code, 0)
            self.assertEqual(payload["status"], "ready")
            self.assertEqual(payload["branch"], "feat/sprint-02-next")
            self.assertEqual(payload["head_sha"], upstream_sha)
            self.assertEqual(_run_git(local, "branch", "--show-current"), "feat/sprint-02-next")
            self.assertEqual(_run_git(local, "rev-parse", "main"), upstream_sha)

    def test_preflight_rejects_diverged_main_and_protected_branch_creation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            origin, local = _init_repo_with_origin(tmp)
            # Diverge local main and origin/main
            other = str(pathlib.Path(tmp) / "other")
            subprocess.run(["git", "clone", "-q", origin, other], check=True)
            _run_git(other, "config", "user.name", "Other")
            _run_git(other, "config", "user.email", "other@example.com")
            (pathlib.Path(other) / "a.txt").write_text("upstream\n", encoding="utf-8")
            _run_git(other, "add", "a.txt")
            _run_git(other, "commit", "-q", "-m", "feat: upstream")
            _run_git(other, "push", "-q", "origin", "main")

            (pathlib.Path(local) / "b.txt").write_text("local\n", encoding="utf-8")
            _run_git(local, "add", "b.txt")
            _run_git(local, "commit", "-q", "-m", "feat: local diverged")
            _run_git(local, "fetch", "origin", "--prune")
            _run_git(local, "remote", "set-url", "origin", "https://github.com/example-org/example-repo.git")

            code, payload = helper.run_preflight(
                local,
                fetch=False,
                pr_fetcher=lambda owner, repo: [],
            )
            self.assertEqual(code, 2)
            self.assertEqual(payload["status"], "non_ff_base")

            bad_code, bad_payload = helper.run_preflight(
                local,
                create_branch="main",
                fetch=False,
                pr_fetcher=lambda owner, repo: [],
            )
            self.assertEqual(bad_code, 2)
            self.assertEqual(bad_payload["status"], "invalid_branch")

    def test_evaluate_combined_checks_merges_legacy_commit_statuses(self) -> None:
        runs = [{"name": "validate-plugin", "status": "completed", "conclusion": "success"}]
        state, summary = helper.evaluate_combined_checks(
            runs,
            [{"context": "ci/legacy-lint", "state": "pending", "target_url": "https://example.com/1"}],
        )
        self.assertEqual(state, "pending")
        self.assertEqual(len(summary), 2)

        state, _ = helper.evaluate_combined_checks(
            runs,
            [{"context": "ci/legacy-lint", "state": "error", "target_url": "https://example.com/2"}],
        )
        self.assertEqual(state, "fail")

        state, _ = helper.evaluate_combined_checks(
            runs,
            [{"context": "ci/legacy-lint", "state": "success", "target_url": "https://example.com/3"}],
        )
        self.assertEqual(state, "pass")

    def test_wait_for_checks_paginates_and_stabilizes_workflow_registration(self) -> None:
        calls: list[str] = []
        poll_idx = {"count": 0}
        now = {"t": 0.0}

        def fake_request(method: str, path: str, token: str) -> tuple[int, dict]:
            calls.append(path)
            if "/check-runs?" in path:
                assert "per_page=100" in path
                if "page=1" in path:
                    poll_idx["count"] += 1
                    p = poll_idx["count"]
                    if p == 1:
                        # 100 passing runs on page 1, total_count=101 -> triggers page 2
                        batch = [
                            {"name": f"job-{i}", "status": "completed", "conclusion": "success"}
                            for i in range(100)
                        ]
                        return 200, {"total_count": 101, "check_runs": batch}
                    if p == 2:
                        # Second workflow registers late as in_progress -> resets stabilization
                        return 200, {
                            "total_count": 2,
                            "check_runs": [
                                {"name": "validate-plugin", "status": "completed", "conclusion": "success"},
                                {"name": "secret-scan", "status": "in_progress", "conclusion": None},
                            ],
                        }
                    return 200, {
                        "total_count": 2,
                        "check_runs": [
                            {"name": "validate-plugin", "status": "completed", "conclusion": "success"},
                            {"name": "secret-scan", "status": "completed", "conclusion": "success"},
                        ],
                    }
                if "page=2" in path:
                    return 200, {
                        "total_count": 101,
                        "check_runs": [{"name": "job-100", "status": "completed", "conclusion": "success"}],
                    }
            if "/status?" in path:
                assert "per_page=100" in path
                return 200, {
                    "statuses": [
                        {"context": "legacy/security", "state": "success", "target_url": "https://example.com"}
                    ]
                }
            raise AssertionError(f"Unexpected path: {path}")

        def fake_sleep(seconds: float) -> None:
            now["t"] += seconds

        state, summary = helper.wait_for_checks(
            "example-org",
            "example-repo",
            "tok",
            "deadbeef",
            interval=5,
            timeout=120,
            stabilization_polls=2,
            request_fn=fake_request,
            sleep_fn=fake_sleep,
            monotonic_fn=lambda: now["t"],
        )
        self.assertEqual(state, "pass")
        self.assertEqual(poll_idx["count"], 4)
        self.assertTrue(any("page=2" in c for c in calls))
        self.assertTrue(any(item.get("source") == "commit_status" for item in summary))

    def test_wait_for_checks_fails_fast_on_legacy_commit_status_failure(self) -> None:
        def fake_request(method: str, path: str, token: str) -> tuple[int, dict]:
            if "/check-runs?" in path:
                return 200, {
                    "total_count": 1,
                    "check_runs": [{"name": "validate-plugin", "status": "completed", "conclusion": "success"}],
                }
            if "/status?" in path:
                return 200, {"statuses": [{"context": "legacy/gate", "state": "failure"}]}
            raise AssertionError(f"Unexpected path: {path}")

        state, summary = helper.wait_for_checks(
            "example-org",
            "example-repo",
            "tok",
            "deadbeef",
            stabilization_polls=2,
            request_fn=fake_request,
            sleep_fn=lambda _: None,
            monotonic_fn=lambda: 0.0,
        )
        self.assertEqual(state, "fail")
        self.assertEqual(len(summary), 2)


if __name__ == "__main__":
    unittest.main()
