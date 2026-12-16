import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import github_pr_helper as helper


class GitHubPrHelperTests(unittest.TestCase):
    def test_parse_github_remote_https_and_ssh(self) -> None:
        self.assertEqual(
            helper.parse_github_remote("https://github.com/lucashsouza7/dev-factory.git"),
            ("lucashsouza7", "dev-factory"),
        )
        self.assertEqual(
            helper.parse_github_remote("https://github.com/lucashsouza7/dev-factory"),
            ("lucashsouza7", "dev-factory"),
        )
        self.assertEqual(
            helper.parse_github_remote("git@github.com:lucashsouza7/dev-factory.git"),
            ("lucashsouza7", "dev-factory"),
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


if __name__ == "__main__":
    unittest.main()
