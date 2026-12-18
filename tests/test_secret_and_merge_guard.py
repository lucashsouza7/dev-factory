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


if __name__ == "__main__":
    unittest.main()
