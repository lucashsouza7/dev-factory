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

    def test_allows_normal_commands(self) -> None:
        result = guard.evaluate_payload(
            {"toolCall": {"args": {"CommandLine": "pytest -q"}}}
        )
        self.assertEqual(result["decision"], "allow")

    def test_blocks_staged_env_and_secret_key(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["git", "-C", tmp, "init", "-q"], check=True)
            (pathlib.Path(tmp) / ".env").write_text("TOKEN=123\n", encoding="utf-8")
            fake_aws_key = "AKIA" + "IOSFODNN7EXAMPLE"
            (pathlib.Path(tmp) / "app.py").write_text(f'KEY = "{fake_aws_key}"\n', encoding="utf-8")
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

    def test_allows_clean_staged_changes_and_env_example(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["git", "-C", tmp, "init", "-q"], check=True)
            (pathlib.Path(tmp) / ".env.example").write_text("API_KEY=your-key-here\n", encoding="utf-8")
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
