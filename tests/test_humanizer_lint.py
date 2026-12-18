import io
import json
import pathlib
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import humanizer_lint as hl


class HumanizerLintTests(unittest.TestCase):
    def test_passes_clean_direct_english_and_portuguese_prose(self) -> None:
        sample = (
            "# Project Title\n\n"
            "This CLI checks database migrations before deploy and stops on breaking changes.\n\n"
            "Este utilitario valida migracoes de banco antes do deploy e para quando encontra risco.\n\n"
            "| Step | Command |\n"
            "| :--- | :--- |\n"
            "| Run tests | `python3 -m unittest` |\n"
            "| Empty cell | — |\n"
        )
        findings = hl.lint_text(sample, "README.md")
        self.assertEqual(findings, [])

    def test_catches_english_and_portuguese_ai_cliches(self) -> None:
        sample = (
            "In today's fast-paced world, this tool keeps control firmly in the hands of teams.\n"
            "It provides seamless automation and serves as a testament to clean engineering.\n"
            "No mundo acelerado de hoje, potencialize seu fluxo e vale ressaltar que e um divisor de aguas.\n"
        )
        findings = hl.lint_text(sample, "README.md")
        rules = {f.rule for f in findings}
        self.assertIn("H1", rules)
        self.assertGreaterEqual(len(findings), 5)

    def test_catches_artificial_contrasts_en_and_pt(self) -> None:
        sample = (
            "This is not just a linter, but also a workflow partner.\n"
            "Nao e apenas um plugin, mas tambem um sistema completo.\n"
        )
        findings = hl.lint_text(sample, "README.md")
        h2 = [f for f in findings if f.rule == "H2"]
        self.assertEqual(len(h2), 2)

    def test_catches_em_dash_overuse_and_mechanical_bold_list_runs(self) -> None:
        sample = (
            "Line one — with a dash — and another dash.\n"
            "Line two — dash three.\n"
            "Line three — dash four.\n\n"
            "- **First:** one.\n"
            "- **Second:** two.\n"
            "- **Third:** three.\n"
            "- **Fourth:** four.\n"
        )
        findings = hl.lint_text(sample, "README.md")
        rules = {f.rule for f in findings}
        self.assertIn("H3", rules)
        self.assertIn("H4", rules)

    def test_ignores_code_blocks_inline_code_and_urls(self) -> None:
        sample = (
            "Check `seamless` and [example](https://example.com/cutting-edge).\n\n"
            "```text\n"
            "In today's fast-paced world — seamless — firmly in the hands of AI.\n"
            "- **A:** 1\n"
            "- **B:** 2\n"
            "- **C:** 3\n"
            "- **D:** 4\n"
            "```\n"
        )
        findings = hl.lint_text(sample, "README.md")
        self.assertEqual(findings, [])

    def test_cli_exit_codes_and_json_output(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            clean = pathlib.Path(tmp) / "clean.md"
            clean.write_text("# Clean\n\nDirect sentence describing what the tool does.\n", encoding="utf-8")
            bad = pathlib.Path(tmp) / "bad.md"
            bad.write_text("# Bad\n\nUnlock the power of seamless cutting-edge workflows.\n", encoding="utf-8")

            buf = io.StringIO()
            with redirect_stdout(buf):
                code_ok = hl.main([str(clean), "--json"])
            self.assertEqual(code_ok, 0)
            self.assertEqual(json.loads(buf.getvalue())["status"], "pass")

            buf = io.StringIO()
            with redirect_stdout(buf):
                code_fail = hl.main([str(bad), "--json"])
            self.assertEqual(code_fail, 1)
            payload = json.loads(buf.getvalue())
            self.assertEqual(payload["status"], "fail")
            self.assertGreaterEqual(payload["count"], 2)


if __name__ == "__main__":
    unittest.main()
