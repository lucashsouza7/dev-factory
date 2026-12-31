#!/usr/bin/env python3
"""Unit tests for scripts/git_privacy_hygiene.py (DF-014)."""

from __future__ import annotations

import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT_DIR = pathlib.Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import git_privacy_hygiene as hygiene  # noqa: E402


def _git(repo: pathlib.Path, *args: str) -> str:
    proc = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        check=True,
    )
    return proc.stdout.strip()


class GitPrivacyHygieneTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)
        self.remote = self.root / "remote.git"
        self.local = self.root / "repo"
        subprocess.run(["git", "init", "--bare", "-b", "main", str(self.remote)], check=True, capture_output=True)
        subprocess.run(["git", "clone", str(self.remote), str(self.local)], check=True, capture_output=True)
        _git(self.local, "config", "user.name", "Test Bot")
        _git(self.local, "config", "user.email", "bot@users.noreply.github.com")
        _git(self.local, "checkout", "-b", "main")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_audit_allows_placeholders_and_flags_real_paths_emails_and_custom_terms(self) -> None:
        # Build sensitive test literals dynamically so this test file stays 100% leak-free.
        leaked_path = "/" + "Users" + "/" + "alice_dev" + "/project"
        leaked_email = "alice.personal" + "@" + "gmail.com"
        leaked_ip = "192.168." + "15.42"
        custom_secret_project = "internal-" + "codename.ai"

        clean_doc = self.local / "CONTRIBUTING.md"
        clean_doc.write_text(
            "Never commit `/Users/...`, `/Users/<user>`, `/home/...`, or `C:\\Users\\...`.\n",
            encoding="utf-8",
        )
        _git(self.local, "add", "CONTRIBUTING.md")
        _git(self.local, "commit", "-m", "docs: add safe path placeholders")

        self.assertEqual(hygiene.audit_repository(self.local, include_history=True), [])

        dirty_doc = self.local / "NOTES.md"
        dirty_doc.write_text(
            f"Path: {leaked_path}\nEmail: {leaked_email}\nIP: {leaked_ip}\nRef: {custom_secret_project}\n",
            encoding="utf-8",
        )
        _git(self.local, "add", "NOTES.md")
        _git(self.local, "commit", "-m", f"chore: mention {custom_secret_project}")

        findings = hygiene.audit_repository(
            self.local,
            include_history=False,
            redact_terms=[custom_secret_project],
        )
        rules = {f.rule for f in findings}
        self.assertIn("local_macos_path", rules)
        self.assertIn("personal_email", rules)
        self.assertIn("private_lan_ip", rules)
        self.assertIn(f"custom_term:{custom_secret_project}", rules)

    def test_rewrite_history_scrubs_past_commits_with_varying_byte_lengths_and_creates_backup(self) -> None:
        leaked_path = "/" + "Users" + "/" + "short"
        safe_path = "/Users/<longer-redacted-placeholder-user>"
        private_proj = "secretproj" + ".ai"

        readme = self.local / "README.md"
        readme.write_text(f"Run from {leaked_path}/app — built for {private_proj} (ação).\n", encoding="utf-8")
        _git(self.local, "add", "README.md")
        _git(self.local, "commit", "-m", f"docs: initial note for {private_proj}")

        # Later commit fixes HEAD, leaving leak only in past history
        readme.write_text("Run from ~/app — clean public docs (ação).\n", encoding="utf-8")
        _git(self.local, "add", "README.md")
        _git(self.local, "commit", "-m", "docs: remove local path from head")

        self.assertEqual(
            hygiene.audit_repository(self.local, include_history=False, redact_terms=[private_proj]),
            [],
        )
        hist_before = hygiene.audit_repository(
            self.local, include_history=True, redact_terms=[private_proj]
        )
        self.assertGreaterEqual(len(hist_before), 2)

        # Dry run leaves history untouched
        dry = hygiene.rewrite_git_history(
            self.local,
            replacements=[(leaked_path, safe_path), (private_proj, "example-app.local")],
            apply=False,
        )
        self.assertGreaterEqual(int(dry["replacements_applied"]), 2)
        self.assertEqual(dry["backup_bundle"], "")

        # Apply creates backup bundle and scrubs all historical blobs & commit messages
        backup_file = self.root / "backup.bundle"
        applied = hygiene.rewrite_git_history(
            self.local,
            replacements=[(leaked_path, safe_path), (private_proj, "example-app.local")],
            backup_bundle=backup_file,
            apply=True,
        )
        self.assertTrue(backup_file.is_file())
        self.assertEqual(applied["backup_bundle"], str(backup_file.resolve()))

        hist_after = hygiene.audit_repository(
            self.local, include_history=True, redact_terms=[private_proj]
        )
        self.assertEqual(hist_after, [])
        self.assertIn("clean public docs (ação)", readme.read_text(encoding="utf-8"))

    def test_prune_merged_remote_branches_keeps_unmerged_and_main(self) -> None:
        (self.local / "a.txt").write_text("base\n", encoding="utf-8")
        _git(self.local, "add", "a.txt")
        _git(self.local, "commit", "-m", "feat: base")
        _git(self.local, "push", "-u", "origin", "main")

        # Create a merged branch
        _git(self.local, "checkout", "-b", "feat/merged-one")
        (self.local / "m.txt").write_text("merged\n", encoding="utf-8")
        _git(self.local, "add", "m.txt")
        _git(self.local, "commit", "-m", "feat: merged work")
        _git(self.local, "push", "-u", "origin", "feat/merged-one")

        _git(self.local, "checkout", "main")
        _git(self.local, "merge", "--no-ff", "feat/merged-one", "-m", "Merge feat/merged-one")
        _git(self.local, "push", "origin", "main")

        # Create an unmerged branch
        _git(self.local, "checkout", "-b", "feat/still-open")
        (self.local / "u.txt").write_text("open\n", encoding="utf-8")
        _git(self.local, "add", "u.txt")
        _git(self.local, "commit", "-m", "feat: wip")
        _git(self.local, "push", "-u", "origin", "feat/still-open")
        _git(self.local, "checkout", "main")

        dry = hygiene.prune_merged_remote_branches(self.local, apply=False)
        self.assertEqual(dry["eligible_branches"], ["feat/merged-one"])
        self.assertEqual(dry["deleted_branches"], [])

        applied = hygiene.prune_merged_remote_branches(self.local, apply=True)
        self.assertEqual(applied["deleted_branches"], ["feat/merged-one"])
        _git(self.local, "fetch", "origin", "--prune")
        remotes_left = _git(self.local, "branch", "-r")
        self.assertNotIn("origin/feat/merged-one", remotes_left)
        self.assertIn("origin/feat/still-open", remotes_left)
        self.assertIn("origin/main", remotes_left)

    def test_audit_scans_tsx_sql_example_and_all_windows_path_variants(self) -> None:
        win_slash = "C:" + "/Users/" + "bob_win/work"
        win_escaped = "C:" + "\\\\Users\\\\" + "carol_win\\\\repo"
        linux_path = "/" + "home/" + "dave_dev/src"

        (self.local / "App.tsx").write_text(f'const p = "{win_slash}";\n', encoding="utf-8")
        (self.local / "schema.sql").write_text(f"-- exported from {linux_path}\n", encoding="utf-8")
        (self.local / ".env.example").write_text(f'WIN_PATH="{win_escaped}"\n', encoding="utf-8")
        _git(self.local, "add", "App.tsx", "schema.sql", ".env.example")
        _git(self.local, "commit", "-m", "feat: add tsx sql and env example")

        findings = hygiene.audit_repository(self.local, include_history=False)
        locations = {f.location.split(":")[0] for f in findings}
        rules = {f.rule for f in findings}
        self.assertIn("App.tsx", locations)
        self.assertIn("schema.sql", locations)
        self.assertIn(".env.example", locations)
        self.assertIn("local_windows_path", rules)
        self.assertIn("local_linux_path", rules)

    def test_audit_and_rewrite_history_scrub_author_and_committer_emails(self) -> None:
        personal_email = "real.person" + "@" + "gmail.com"
        _git(self.local, "config", "user.email", personal_email)
        (self.local / "clean.md").write_text("Clean file body.\n", encoding="utf-8")
        _git(self.local, "add", "clean.md")
        _git(self.local, "commit", "-m", "docs: clean commit message")

        hist_before = hygiene.audit_repository(self.local, include_history=True)
        self.assertTrue(any(f.rule == "personal_email" for f in hist_before))

        backup_file = self.root / "author-backup.bundle"
        applied = hygiene.rewrite_git_history(
            self.local,
            replacements=[(personal_email, "bot@users.noreply.github.com")],
            backup_bundle=backup_file,
            apply=True,
        )
        self.assertGreaterEqual(int(applied["replacements_applied"]), 2)
        self.assertEqual(hygiene.audit_repository(self.local, include_history=True), [])


if __name__ == "__main__":
    unittest.main()
