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

    def test_detects_inline_xss_event_handlers_and_data_html(self) -> None:
        svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 100" onload="alert(1)">
          <image href="data:text/html,&lt;script&gt;alert(1)&lt;/script&gt;" onerror="alert(2)"/>
          <rect x="10" y="10" width="80" height="30" onclick="alert(3)"/>
        </svg>"""
        findings = svg_layout_lint.audit_svg_content(svg, label="xss-handlers.svg")
        xss_findings = [f for f in findings if f.code == "SVG_UNSAFE_XSS"]
        messages = " ".join(f.message for f in xss_findings)
        self.assertIn("onload=", messages)
        self.assertIn("onerror=", messages)
        self.assertIn("onclick=", messages)
        self.assertIn("data:text/html", messages)

    def test_detects_left_edge_and_vertical_container_overflows(self) -> None:
        svg_left = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 120">
          <rect x="100" y="20" width="120" height="40"/>
          <text x="115" y="45" font-size="14" text-anchor="middle">Very Wide Centered Label</text>
        </svg>"""
        left_codes = [f.code for f in svg_layout_lint.audit_svg_content(svg_left, label="left.svg")]
        self.assertIn("SVG_CONTAINER_LEFT_OVERFLOW", left_codes)

        svg_vert = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 120">
          <rect x="20" y="20" width="200" height="16"/>
          <text x="30" y="34" font-size="24">Tall Text</text>
        </svg>"""
        vert_codes = [f.code for f in svg_layout_lint.audit_svg_content(svg_vert, label="vert.svg")]
        self.assertIn("SVG_CONTAINER_VERTICAL_OVERFLOW", vert_codes)

    def test_accumulates_nested_group_translate_offsets(self) -> None:
        clean_grouped = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 200">
          <g transform="translate(50, 40)">
            <g transform="translate(20 10)">
              <rect x="0" y="0" width="200" height="40"/>
              <text x="12" y="25" font-size="12">Translated OK</text>
            </g>
          </g>
        </svg>"""
        self.assertEqual(svg_layout_lint.audit_svg_content(clean_grouped, label="grouped-ok.svg"), [])

        overflow_grouped = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 200">
          <rect x="70" y="50" width="110" height="40"/>
          <g transform="translate(50, 40)">
            <g transform="translate(30, 35)">
              <text x="0" y="0" font-size="12">Translated text overflowing rect right edge</text>
            </g>
          </g>
        </svg>"""
        codes = [f.code for f in svg_layout_lint.audit_svg_content(overflow_grouped, label="grouped-overflow.svg")]
        self.assertIn("SVG_CONTAINER_OVERFLOW", codes)


if __name__ == "__main__":
    unittest.main()
