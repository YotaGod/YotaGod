"""Generate adaptive (dark & light) editorial SVG assets for Rizalul's GitHub profile.

Design system (anti-slop aligned):
- Palette: GitHub graphite/paper surfaces + ink hierarchy + one deliberate accent (QA pass green).
- Typography: Editorial serif for display & pull-quote, system sans for body, monospace for QA spec codes.
- Motion: Static (MOTION 1) to stay calm, readable, and respectful of prefers-reduced-motion.
- Zero em dashes, zero neon glows, zero dot grids, zero fabricated metrics.
"""

from pathlib import Path
import xml.etree.ElementTree as ET

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

FONT_SERIF = "Georgia, 'Times New Roman', Times, serif"
FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "surface": "#161b22",
        "rule": "#30363d",
        "rule_strong": "#6e7681",
        "ink": "#f0f6fc",
        "ink_sub": "#9198a1",
        "ink_muted": "#8b949e",
        "accent": "#3fb950",
        "accent_soft": "#12261e",
        "accent_border": "#238636",
    },
    "light": {
        "bg": "#ffffff",
        "surface": "#f6f8fa",
        "rule": "#d0d7de",
        "rule_strong": "#57606a",
        "ink": "#1f2328",
        "ink_sub": "#4b5563",
        "ink_muted": "#57606a",
        "accent": "#1a7f37",
        "accent_soft": "#dafbe1",
        "accent_border": "#2da44e",
    },
}


def render_masthead(mode: str) -> str:
    """Editorial broadsheet masthead with a clean QA inspection stamp."""
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 184" width="100%" role="img" aria-label="Rizalul, Software Quality Assurance">
  <title>Rizalul | Software Quality Assurance</title>
  <desc>Editorial profile masthead for Rizalul, Software Quality Assurance and Information Systems Graduate</desc>
  <style>
    .serif {{ font-family: {FONT_SERIF}; }}
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
  </style>

  <!-- Canvas -->
  <rect x="0" y="0" width="1000" height="184" rx="10" fill="{t['bg']}"/>

  <!-- Top broadsheet double rule -->
  <line x1="24" y1="18" x2="976" y2="18" stroke="{t['rule_strong']}" stroke-width="2"/>
  <line x1="24" y1="23" x2="976" y2="23" stroke="{t['rule']}" stroke-width="1"/>

  <!-- Running metadata line -->
  <text x="24" y="44" class="mono" font-size="11.5" fill="{t['ink_muted']}">PROFILE SHEET · INDONESIA</text>
  <text x="976" y="44" class="mono" font-size="11.5" fill="{t['ink_muted']}" text-anchor="end">TESTING · AUTOMATION · WEB SYSTEMS</text>
  <line x1="24" y1="54" x2="976" y2="54" stroke="{t['rule']}" stroke-width="1"/>

  <!-- Main Display Title -->
  <text x="24" y="114" class="serif" font-size="52" font-weight="700" fill="{t['ink']}" letter-spacing="0.4">Rizalul</text>

  <!-- Subtitle & Credentials -->
  <text x="26" y="144" class="sans" font-size="16" font-weight="500" fill="{t['ink_sub']}">Software Quality Assurance · Information Systems Graduate</text>

  <!-- Right: Angled QA Inspection Stamp (ink-press style, no glow) -->
  <g transform="translate(866, 112) rotate(-6)">
    <rect x="-86" y="-34" width="172" height="68" rx="6" fill="{t['accent_soft']}" stroke="{t['accent_border']}" stroke-width="1.8"/>
    <rect x="-80" y="-28" width="160" height="56" rx="3" fill="none" stroke="{t['accent']}" stroke-width="1" stroke-dasharray="4 3"/>
    <!-- Checkmark glyph -->
    <path d="M-64 -1 L-56 7 L-42 -9" fill="none" stroke="{t['accent']}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
    <text x="-30" y="-3" class="mono" font-size="13" font-weight="700" fill="{t['accent']}" letter-spacing="1.2">QA VERIFIED</text>
    <text x="-30" y="14" class="mono" font-size="10" fill="{t['ink_sub']}">PROCESS FIRST</text>
  </g>

  <!-- Bottom rule -->
  <line x1="24" y1="166" x2="976" y2="166" stroke="{t['rule']}" stroke-width="1"/>
  <line x1="24" y1="170" x2="976" y2="170" stroke="{t['rule_strong']}" stroke-width="1.5"/>
</svg>
"""


def render_qa_strip(mode: str) -> str:
    """Full-width horizontal QA verification strip paired beneath AT A GLANCE."""
    t = THEMES[mode]
    items = [
        ("01", "Evidence-based E2E", "Playwright &amp; real routes"),
        ("02", "Reproducible defects", "Clear steps, zero guesswork"),
        ("03", "Regression safety", "Automated checks on change"),
        ("04", "Process over verdict", "Verify how results happen"),
    ]
    col_w = 240
    cols = []
    for idx, (num, title, note) in enumerate(items):
        x = 20 + idx * col_w
        divider = (
            f'<line x1="{x - 10}" y1="48" x2="{x - 10}" y2="108" stroke="{t["rule"]}" stroke-width="1"/>'
            if idx > 0
            else ""
        )
        cols.append(
            f"""  <g>
    {divider}
    <text x="{x}" y="66" class="mono" font-size="10.5" fill="{t['ink_muted']}">{num}</text>
    <rect x="{x + 174}" y="53" width="44" height="17" rx="3" fill="{t['accent_soft']}" stroke="{t['accent_border']}" stroke-width="1"/>
    <text x="{x + 196}" y="65" class="mono" font-size="9.5" font-weight="700" fill="{t['accent']}" text-anchor="middle">PASS</text>
    <text x="{x}" y="88" class="sans" font-size="13.5" font-weight="600" fill="{t['ink']}">{title}</text>
    <text x="{x}" y="106" class="sans" font-size="12" fill="{t['ink_sub']}">{note}</text>
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 124" width="100%" role="img" aria-label="QA Verification Principles">
  <title>QA Verification Strip</title>
  <desc>Four software quality assurance principles practiced by Rizalul</desc>
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
  </style>

  <rect x="1" y="1" width="998" height="122" rx="8" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="1.2"/>

  <!-- Header bar -->
  <text x="20" y="25" class="mono" font-size="11" font-weight="700" fill="{t['ink']}" letter-spacing="0.8">QA VERIFICATION PRINCIPLES</text>
  <text x="980" y="25" class="mono" font-size="10.5" fill="{t['ink_muted']}" text-anchor="end">SPEC 01 · 4/4 CHECKS</text>
  <line x1="1" y1="36" x2="999" y2="36" stroke="{t['rule']}" stroke-width="1"/>

  <!-- 4 horizontal columns -->
{chr(10).join(cols)}
</svg>
"""


def render_quote(mode: str) -> str:
    """Quiet editorial pull-quote colophon without author name or handle."""
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 124" width="100%" role="img" aria-label="Understand the process to judge the result.">
  <title>Understand the process to judge the result.</title>
  <desc>Editorial pull-quote: Understand the process to judge the result.</desc>
  <style>
    .serif {{ font-family: {FONT_SERIF}; }}
    .mono {{ font-family: {FONT_MONO}; }}
  </style>

  <rect x="0" y="0" width="1000" height="124" rx="10" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="1"/>

  <!-- Editorial inner framing lines -->
  <line x1="40" y1="22" x2="960" y2="22" stroke="{t['rule']}" stroke-width="1"/>
  <line x1="40" y1="102" x2="960" y2="102" stroke="{t['rule']}" stroke-width="1"/>

  <!-- Small green accent bracket marks -->
  <rect x="40" y="20" width="36" height="4" rx="2" fill="{t['accent']}"/>
  <rect x="924" y="100" width="36" height="4" rx="2" fill="{t['accent']}"/>

  <!-- Quote text (no name, no handle, no em dash) -->
  <text x="500" y="70" class="serif" font-size="25" font-style="italic" font-weight="400" fill="{t['ink']}" text-anchor="middle">&#8220;Understand the process to judge the result.&#8221;</text>
</svg>
"""


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    outputs = {
        "masthead-dark.svg": render_masthead("dark"),
        "masthead-light.svg": render_masthead("light"),
        "qa-strip-dark.svg": render_qa_strip("dark"),
        "qa-strip-light.svg": render_qa_strip("light"),
        "quote-dark.svg": render_quote("dark"),
        "quote-light.svg": render_quote("light"),
    }

    for filename, svg in outputs.items():
        ET.fromstring(svg)
        path = ASSETS_DIR / filename
        path.write_text(svg, encoding="utf-8", newline="\n")
        print(f"Generated {path.relative_to(ASSETS_DIR.parent)}")


if __name__ == "__main__":
    main()
