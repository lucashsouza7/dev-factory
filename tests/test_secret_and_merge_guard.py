import pathlib
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import secret_and_merge_guard as guard


class SecretAndMergeGuardTests(unittest.TestCase):
    def test_blocks_gh_pr_merge(self) -> None:
        result = guard.evaluate_payload(
            {"toolCall": {"args": {"CommandLine": "gh pr merge 1 --squash"}}}
        )
        self.assertEqual(result["decision"], "deny")

    def test_blocks_gh_pr_approve(self) -> None:
        result = guard.evaluate_payload(
            {"toolCall": {"args": {"CommandLine": "gh pr review 1 --approve"}}}
        )
        self.assertEqual(result["decision"], "deny")

    def test_blocks_direct_push_to_main_and_master(self) -> None:
        for cmd in (
            "git push origin main",
            "git push -u origin master",
            "git push origin HEAD:main",
            "git push origin +feat/x:refs/heads/main",
            "git push --force-with-lease origin main",
            "git push --mirror origin",
        ):
            with self.subTest(cmd=cmd):
                result = guard.evaluate_payload(
                    {"toolCall": {"args": {"CommandLine": cmd}}}
                )
                self.assertEqual(result["decision"], "deny")

    def test_blocks_bare_git_push_when_on_main(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["git", "-C", tmp, "init", "-q", "-b", "main"], check=True)
            result = guard.evaluate_payload(
                {"cwd": tmp, "toolCall": {"args": {"CommandLine": "git push"}}}
            )
            self.assertEqual(result["decision"], "deny")
            self.assertIn("main", result["reason"])

    def test_blocks_unsafe_force_push_but_allows_force_with_lease_on_feature_branch(self) -> None:
        for cmd in ("git push --force origin feat/x", "git push -f origin feat/x", "git push -uf origin feat/x"):
            with self.subTest(cmd=cmd):
                result = guard.evaluate_payload(
                    {"toolCall": {"args": {"CommandLine": cmd}}}
                )
                self.assertEqual(result["decision"], "deny")

        allowed = guard.evaluate_payload(
            {"toolCall": {"args": {"CommandLine": "git push --force-with-lease origin feat/x"}}}
        )
        self.assertEqual(allowed["decision"], "allow")

    def test_allows_normal_commands_and_feature_branch_push(self) -> None:
        for cmd in ("pytest -q", "git push -u origin feat/df-010-preflight"):
            with self.subTest(cmd=cmd):
                result = guard.evaluate_payload(
                    {"toolCall": {"args": {"CommandLine": cmd}}}
                )
                self.assertEqual(result["decision"], "allow")

    def test_blocks_staged_env_and_secret_keys(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["git", "-C", tmp, "init", "-q"], check=True)
            (pathlib.Path(tmp) / ".env").write_text("TOKEN=123\n", encoding="utf-8")
            fake_aws_key = "AKIA" + "IOSFODNN7EXAMPLE"
            fake_stripe_key = "sk_live_" + "1234567890abcdef12345678"
            fake_db_uri = "postgresql://admin:" + "SuperSecretProd99" + "@db.prod.example.com:5432/app"
            (pathlib.Path(tmp) / "app.py").write_text(
                f'KEY = "{fake_aws_key}"\nSTRIPE = "{fake_stripe_key}"\nDB = "{fake_db_uri}"\n',
                encoding="utf-8",
            )
            subprocess.run(["git", "-C", tmp, "add", ".env", "app.py"], check=True)

            result = guard.evaluate_payload(
                {
                    "cwd": tmp,
                    "toolCall": {"args": {"CommandLine": "git commit -m 'test'"}},
                }
            )
            self.assertEqual(result["decision"], "deny")
            self.assertIn("Sensitive file staged: .env", result["reason"])
            self.assertIn("AWS Access Key", result["reason"])

    def test_blocks_gitlab_stripe_and_db_uri_secrets_individually(self) -> None:
        cases = (
            ("GitLab Token", "glpat-" + "abcdefghijklmnopqrstuv"),
            ("Stripe Live Key", "sk_live_" + "1234567890abcdef12345678"),
            ("Database Credential URI", "postgresql://admin:" + "SuperSecretProd99" + "@db.prod.example.com:5432/app"),
        )
        for label, fake_secret in cases:
            with self.subTest(label=label), tempfile.TemporaryDirectory() as tmp:
                subprocess.run(["git", "-C", tmp, "init", "-q"], check=True)
                (pathlib.Path(tmp) / "cfg.py").write_text(f'VAL = "{fake_secret}"\n', encoding="utf-8")
                subprocess.run(["git", "-C", tmp, "add", "cfg.py"], check=True)
                result = guard.evaluate_payload(
                    {
                        "cwd": tmp,
                        "toolCall": {"args": {"CommandLine": "git commit -m 'test'"}},
                    }
                )
                self.assertEqual(result["decision"], "deny")
                self.assertIn(label, result["reason"])

    def test_allows_clean_staged_changes_env_example_and_local_db_placeholder(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["git", "-C", tmp, "init", "-q"], check=True)
            (pathlib.Path(tmp) / ".env.example").write_text(
                "API_KEY=your-key-here\nDATABASE_URL=postgresql://dev:password@localhost:5432/app\n",
                encoding="utf-8",
            )
            (pathlib.Path(tmp) / "app.py").write_text("print('hello')\n", encoding="utf-8")
            subprocess.run(["git", "-C", tmp, "add", ".env.example", "app.py"], check=True)

            result = guard.evaluate_payload(
                {
                    "cwd": tmp,
                    "toolCall": {"args": {"CommandLine": "git commit -m 'feat: init'"}},
                }
            )
            self.assertEqual(result["decision"], "allow")

    def test_blocks_chained_git_add_and_commit_with_secret_or_env(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["git", "-C", tmp, "init", "-q", "-b", "feat/x"], check=True)
            (pathlib.Path(tmp) / "config").mkdir()
            (pathlib.Path(tmp) / "config" / ".env").write_text("SECRET=1\n", encoding="utf-8")
            fake_key = "AKIA" + "IOSFODNN7EXAMPLE"
            (pathlib.Path(tmp) / "leak.py").write_text(f'K = "{fake_key}"\n', encoding="utf-8")

            for cmd in (
                "git add config/.env && git commit -m 'add env'",
                r"git add config\.env && git commit -m 'add env win'",
                "git add leak.py && git commit -m 'add leak'",
                "git add . && git commit -m 'add all'",
            ):
                with self.subTest(cmd=cmd):
                    result = guard.evaluate_payload(
                        {"cwd": tmp, "toolCall": {"args": {"CommandLine": cmd}}}
                    )
                    self.assertEqual(result["decision"], "deny")

    def test_blocks_git_commit_dash_a_with_unstaged_secret_in_tracked_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["git", "-C", tmp, "init", "-q", "-b", "feat/x"], check=True)
            subprocess.run(["git", "-C", tmp, "config", "user.email", "dev@example.com"], check=True)
            subprocess.run(["git", "-C", tmp, "config", "user.name", "Dev"], check=True)
            app_file = pathlib.Path(tmp) / "app.py"
            app_file.write_text("print('ok')\n", encoding="utf-8")
            subprocess.run(["git", "-C", tmp, "add", "app.py"], check=True)
            subprocess.run(["git", "-C", tmp, "commit", "-q", "-m", "init"], check=True)

            fake_key = "sk_live_" + "1234567890abcdef12345678"
            app_file.write_text(f'STRIPE = "{fake_key}"\n', encoding="utf-8")

            denied = guard.evaluate_payload(
                {"cwd": tmp, "toolCall": {"args": {"CommandLine": "git commit -am 'update'"}}}
            )
            self.assertEqual(denied["decision"], "deny")
            self.assertIn("Stripe Live Key", denied["reason"])

            app_file.write_text("print('clean')\n", encoding="utf-8")
            allowed = guard.evaluate_payload(
                {"cwd": tmp, "toolCall": {"args": {"CommandLine": "git commit -am 'clean'"}}}
            )
            self.assertEqual(allowed["decision"], "allow")

    def test_blocks_push_via_cd_and_windows_executables(self) -> None:
        with tempfile.TemporaryDirectory() as outer, tempfile.TemporaryDirectory() as repo:
            subprocess.run(["git", "-C", repo, "init", "-q", "-b", "main"], check=True)
            for cmd in (
                f'cd "{repo}" && git push',
                f'cd /d "{repo}" && git.exe push',
                f'Set-Location "{repo}"; git.exe push',
                "git.exe push origin main",
                r'"C:\Program Files\Git\bin\git.exe" push origin main',
                "git push origin --all",
            ):
                with self.subTest(cmd=cmd):
                    result = guard.evaluate_payload(
                        {"cwd": outer, "toolCall": {"args": {"CommandLine": cmd}}}
                    )
                    self.assertEqual(result["decision"], "deny")

    def test_blocks_gh_exe_and_gh_api_merge_or_approve_but_allows_read_only(self) -> None:
        for cmd in (
            "gh.exe pr merge 42 --squash",
            "gh.exe pr review 42 --approve",
            "gh api repos/owner/repo/pulls/42/merge -X PUT",
            "gh.exe api /repos/owner/repo/pulls/42/reviews -f event=APPROVE",
        ):
            with self.subTest(cmd=cmd):
                result = guard.evaluate_payload(
                    {"toolCall": {"args": {"CommandLine": cmd}}}
                )
                self.assertEqual(result["decision"], "deny")

        allowed = guard.evaluate_payload(
            {"toolCall": {"args": {"CommandLine": "gh api repos/owner/repo/pulls"}}}
        )
        self.assertEqual(allowed["decision"], "allow")

    def test_blocks_malformed_quotes_on_risky_git_or_gh_commands(self) -> None:
        for cmd in ('git push origin "main', 'gh pr merge "12'):
            with self.subTest(cmd=cmd):
                result = guard.evaluate_payload(
                    {"toolCall": {"args": {"CommandLine": cmd}}}
                )
                self.assertEqual(result["decision"], "deny")


if __name__ == "__main__":
    unittest.main()
