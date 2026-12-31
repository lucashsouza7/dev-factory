#!/usr/bin/env python3
"""Unit tests for scripts/release_notes_helper.py (DF-016)."""

from __future__ import annotations

import json
import os
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

SCRIPT_DIR = pathlib.Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import release_notes_helper as rel  # noqa: E402


class ReleaseNotesHelperTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = pathlib.Path(self.tmp.name)
        (self.repo / "plugin.json").write_text(
            json.dumps({"name": "demo", "version": "1.2.0"}),
            encoding="utf-8",
        )
        (self.repo / "CHANGELOG.md").write_text(
            "[English](./CHANGELOG.md) | [Português](./CHANGELOG.pt-BR.md)\n\n"
            "# Changelog\n\n"
            "## [v1.2.0] - 2026-12-29\n"
            "### Added\n"
            "- Added automated bilingual release validation.\n\n"
            "## [v1.1.0] - 2026-12-20\n"
            "### Added\n"
            "- Added local hook safety check.\n\n"
            "## [v1.0.0] - 2026-12-15\n"
            "### Added\n"
            "- Initial release.\n",
            encoding="utf-8",
        )
        (self.repo / "CHANGELOG.pt-BR.md").write_text(
            "[English](./CHANGELOG.md) | [Português](./CHANGELOG.pt-BR.md)\n\n"
            "# Histórico de Versões\n\n"
            "## [v1.2.0] - 2026-12-29\n"
            "### Adicionado\n"
            "- Validação automatizada de releases bilíngues.\n\n"
            "## [v1.1.0] - 2026-12-20\n"
            "### Adicionado\n"
            "- Verificação local de segurança por hook.\n\n"
            "## [v1.0.0] - 2026-12-15\n"
            "### Adicionado\n"
            "- Lançamento inicial.\n",
            encoding="utf-8",
        )
        (self.repo / "README.md").write_text(
            "[English](./README.md) | [Português](./README.pt-BR.md)\n\n"
            "# Demo\n\n"
            "## Recent Releases\n"
            "- `v1.2.0` (2026-12-29): Automated releases.\n"
            "- `v1.1.0` (2026-12-20): Safety hooks.\n"
            "- `v1.0.0` (2026-12-15): Initial release.\n"
            "Full history in [CHANGELOG.md](./CHANGELOG.md).\n",
            encoding="utf-8",
        )
        (self.repo / "README.pt-BR.md").write_text(
            "[English](./README.md) | [Português](./README.pt-BR.md)\n\n"
            "# Demo\n\n"
            "## Versões Recentes\n"
            "- `v1.2.0` (2026-12-29): Releases automatizados.\n"
            "- `v1.1.0` (2026-12-20): Travas locais.\n"
            "- `v1.0.0` (2026-12-15): Lançamento inicial.\n"
            "Histórico completo em [CHANGELOG.pt-BR.md](./CHANGELOG.pt-BR.md).\n",
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_verify_passes_on_valid_mirrored_bilingual_setup(self) -> None:
        self.assertEqual(rel.detect_project_version(self.repo), "1.2.0")
        self.assertEqual(rel.verify_release_docs(self.repo, top_n=3), [])

    def test_verify_detects_version_drift_and_missing_readme_release(self) -> None:
        (self.repo / "plugin.json").write_text(
            json.dumps({"name": "demo", "version": "1.3.0"}),
            encoding="utf-8",
        )
        errors = rel.verify_release_docs(self.repo)
        self.assertTrue(any("expected active version v1.3.0" in e for e in errors))

        (self.repo / "plugin.json").write_text(
            json.dumps({"name": "demo", "version": "1.2.0"}),
            encoding="utf-8",
        )
        (self.repo / "README.pt-BR.md").write_text(
            "[English](./README.md) | [Português](./README.pt-BR.md)\n# Demo\n",
            encoding="utf-8",
        )
        errors_readme = rel.verify_release_docs(self.repo)
        self.assertTrue(any("README.pt-BR.md" in e for e in errors_readme))

    def test_extract_combines_english_and_portuguese_notes(self) -> None:
        notes = rel.extract_bilingual_release_notes(self.repo, "v1.2.0")
        self.assertIn("## English (`v1.2.0` - 2026-12-29)", notes)
        self.assertIn("Added automated bilingual release validation.", notes)
        self.assertIn("## Português - PT-BR (`v1.2.0` - 2026-12-29)", notes)
        self.assertIn("Validação automatizada de releases bilíngues.", notes)

    def test_verify_enforces_dedicated_recent_releases_section_and_top_n_cap(self) -> None:
        # Version mentioned outside ## Recent Releases must not satisfy the check
        (self.repo / "README.md").write_text(
            "[English](./README.md) | [Português](./README.pt-BR.md)\n\n"
            "# Demo v1.2.0 v1.1.0 v1.0.0\n\n"
            "See [CHANGELOG.md](./CHANGELOG.md).\n",
            encoding="utf-8",
        )
        errors_missing_sec = rel.verify_release_docs(self.repo, top_n=3)
        self.assertTrue(any("missing a dedicated" in e for e in errors_missing_sec))

        # Listing 4 releases when top_n=3 must fail the exact cap check
        (self.repo / "README.md").write_text(
            "[English](./README.md) | [Português](./README.pt-BR.md)\n\n"
            "# Demo\n\n"
            "## Recent Releases\n"
            "| Version | Date | Highlights |\n"
            "| :--- | :--- | :--- |\n"
            "| `v1.2.0` | `2026-12-29` | Latest |\n"
            "| `v1.1.0` | `2026-12-20` | Prev |\n"
            "| `v1.0.0` | `2026-12-15` | Init |\n"
            "| `v0.9.0` | `2026-12-10` | Extra old release |\n\n"
            "Full history in [CHANGELOG.md](./CHANGELOG.md).\n",
            encoding="utf-8",
        )
        errors_cap = rel.verify_release_docs(self.repo, top_n=3)
        self.assertTrue(any("lists 4 releases (maximum allowed: 3)" in e for e in errors_cap))

    def test_default_release_notes_path_honors_runner_temp_and_tempfile_fallback(self) -> None:
        custom_tmp = str(self.repo / "runner_tmp")
        with mock.patch.dict(os.environ, {"RUNNER_TEMP": custom_tmp}, clear=False):
            p = rel.default_release_notes_path()
            self.assertEqual(p, pathlib.Path(custom_tmp) / "release_notes.md")

        with mock.patch.dict(os.environ, {"RUNNER_TEMP": ""}, clear=False):
            p = rel.default_release_notes_path()
            self.assertEqual(p, pathlib.Path(tempfile.gettempdir()) / "release_notes.md")

    def test_toml_parsing_reads_project_and_package_sections_cleanly(self) -> None:
        (self.repo / "plugin.json").unlink()
        (self.repo / "pyproject.toml").write_text(
            '[build-system]\nrequires = ["setuptools"]\nversion = "9.9.9"\n\n'
            '[tool.ruff]\nversion = "8.8.8"\n\n'
            '[project]\nname = "demo"\nversion = "2.4.1"\n',
            encoding="utf-8",
        )
        self.assertEqual(rel.detect_project_version(self.repo), "2.4.1")
        # Also verify Python 3.9/3.10 fallback path without tomllib
        with mock.patch.object(rel, "tomllib", None):
            self.assertEqual(rel.detect_project_version(self.repo), "2.4.1")

        (self.repo / "pyproject.toml").unlink()
        (self.repo / "Cargo.toml").write_text(
            '[workspace.package]\nversion = "9.0.0"\n\n'
            '[dependencies]\nserde = { version = "1.0.0" }\n\n'
            '[package]\nname = "demo"\nversion = "0.7.3"\n',
            encoding="utf-8",
        )
        self.assertEqual(rel.detect_project_version(self.repo), "0.7.3")
        with mock.patch.object(rel, "tomllib", None):
            self.assertEqual(rel.detect_project_version(self.repo), "0.7.3")


if __name__ == "__main__":
    unittest.main()
