import unittest

from scripts import svg_layout_lint


class SvgLayoutLintTests(unittest.TestCase):
    def test_detects_text_overflowing_container_rect(self) -> None:
        svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 120" width="600" height="120">
          <style>.card-p { font-family: Arial, sans-serif; font-size: 11px; }</style>
          <rect x="20" y="20" width="200" height="46"/>
          <text class="card-p" x="32" y="46">Urgent bugs: Preflight fix/ -&gt; Red-Green -&gt; Gates -&gt; HITL -&gt; PATCH PR</text>
        </svg>"""
        findings = svg_layout_lint.audit_svg_content(svg, label="overflow.svg")
        codes = [f.code for f in findings]
        self.assertIn("SVG_CONTAINER_OVERFLOW", codes)

    def test_passes_clean_contained_text(self) -> None:
        svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 120" width="600" height="120">
          <style>.card-p { font-family: Arial, sans-serif; font-size: 11px; }</style>
          <rect x="20" y="20" width="420" height="46"/>
          <text class="card-p" x="32" y="46">Preflight fix/ -&gt; Red-Green -&gt; Gates -&gt; HITL -&gt; PATCH PR</text>
        </svg>"""
        findings = svg_layout_lint.audit_svg_content(svg, label="clean.svg")
        self.assertEqual(findings, [])

    def test_detects_unsafe_script_tag(self) -> None:
        svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 100">
          <script>alert(1)</script>
        </svg>"""
        findings = svg_layout_lint.audit_svg_content(svg, label="xss.svg")
        self.assertTrue(any(f.code == "SVG_UNSAFE_SCRIPT" for f in findings))


if __name__ == "__main__":
    unittest.main()
