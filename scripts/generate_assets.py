"""Generate adaptive (dark & light) editorial QA SVG assets for Rizalul's GitHub profile.

Design Read (miqdadbadjuber/anti-slop aligned):
  Personal GitHub profile dossier for engineering peers and hiring managers,
  in an editorial QA test-bench & archival print-sheet style,
  dial ENERGY 3 / RHYTHM 3 / MOTION 2.

Purpose notes (R-31):
- Palette: GitHub graphite/paper + crisp ink rules + one deliberate accent (QA pass green).
- Typography: Editorial serif for display & pull-quote (human warmth & authority),
  system sans for body legibility, monospace strictly for QA spec indices (01..04, PASS).
- Motif: Print registration crop marks (+) and verification trace lines linking
  process stages to a PASS stamp, reinforcing Software Quality Assurance identity.
- Motion (MOTION 2): Single purposeful stroke trace along SPEC -> TRACE -> ASSERT -> PASS
  inside @media (prefers-reduced-motion: no-preference) to guide the eye from process to verdict.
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
        "surface_raised": "#1c2128",
        "rule": "#30363d",
        "rule_strong": "#6e7681",
        "ink": "#f0f6fc",
        "ink_sub": "#b1bac4",
        "ink_muted": "#8b949e",
        "accent": "#3fb950",
        "accent_soft": "#12261e",
        "accent_border": "#2ea043",
        "watermark": "#21262d",
    },
    "light": {
        "bg": "#ffffff",
        "surface": "#f6f8fa",
        "surface_raised": "#ffffff",
        "rule": "#d0d7de",
        "rule_strong": "#57606a",
        "ink": "#1f2328",
        "ink_sub": "#424a53",
        "ink_muted": "#57606a",
        "accent": "#1a7f37",
        "accent_soft": "#dafbe1",
        "accent_border": "#2da44e",
        "watermark": "#eaeef2",
    },
}


def crop_marks(w: int, h: int, color: str, pad: int = 12, size: int = 7) -> str:
    """Subtle architectural print registration marks (+) at the four corners."""
    pts = [(pad, pad), (w - pad, pad), (pad, h - pad), (w - pad, h - pad)]
    lines = []
    for cx, cy in pts:
        lines.append(
            f'<path d="M{cx - size} {cy} H{cx + size} M{cx} {cy - size} V{cy + size}" '
            f'stroke="{color}" stroke-width="1" opacity="0.7"/>'
        )
    return "\n  ".join(lines)


def render_masthead(mode: str) -> str:
    """Editorial QA test-bench masthead with print registration marks and verification trace."""
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 246" width="100%" role="img" aria-label="Rizalul, Software Quality Assurance">
  <title>Rizalul | Software Quality Assurance</title>
  <desc>Editorial QA dossier masthead for Rizalul, Software Quality Assurance and Information Systems Graduate</desc>
  <style>
    .serif {{ font-family: {FONT_SERIF}; }}
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    .trace-pulse {{ stroke-dasharray: 28 240; stroke-dashoffset: 268; opacity: 0; }}
    @media (prefers-reduced-motion: no-preference) {{
      .trace-pulse {{
        opacity: 1;
        animation: traceFlow 4.2s cubic-bezier(0.4, 0, 0.2, 1) infinite;
      }}
    }}
    @keyframes traceFlow {{
      0% {{ stroke-dashoffset: 268; opacity: 0; }}
      10% {{ opacity: 1; }}
      82% {{ opacity: 1; }}
      100% {{ stroke-dashoffset: -40; opacity: 0; }}
    }}
  </style>

  <!-- Outer sheet -->
  <rect x="0" y="0" width="1000" height="246" rx="10" fill="{t['bg']}"/>

  <!-- Print registration marks -->
  {crop_marks(1000, 246, t['rule_strong'], pad=14, size=5)}

  <!-- Top broadsheet double hairline -->
  <line x1="28" y1="26" x2="972" y2="26" stroke="{t['rule_strong']}" stroke-width="2"/>
  <line x1="28" y1="31" x2="972" y2="31" stroke="{t['rule']}" stroke-width="1"/>

  <!-- Running edition header -->
  <text x="28" y="51" class="mono" font-size="11" font-weight="600" fill="{t['ink_muted']}">DOSSIER 01 · INDONESIA</text>
  <text x="500" y="51" class="mono" font-size="11" fill="{t['ink_muted']}" text-anchor="middle">QUALITY ENGINEERING &amp; SYSTEMS</text>
  <text x="972" y="51" class="mono" font-size="11" font-weight="600" fill="{t['accent']}" text-anchor="end">STATUS: VERIFYING</text>
  <line x1="28" y1="61" x2="972" y2="61" stroke="{t['rule']}" stroke-width="1"/>

  <!-- Vertical editorial column rule separating identity and schematic -->
  <line x1="604" y1="74" x2="604" y2="206" stroke="{t['rule']}" stroke-width="1"/>

  <!-- LEFT: Strong serif display identity -->
  <text x="28" y="132" class="serif" font-size="66" font-weight="700" fill="{t['ink']}" letter-spacing="-0.6">Rizalul</text>

  <!-- Accent hairline bar under name -->
  <rect x="30" y="146" width="54" height="3" fill="{t['accent']}"/>
  <line x1="92" y1="147.5" x2="574" y2="147.5" stroke="{t['rule']}" stroke-width="1"/>

  <!-- Role & degree (single text with tspan so spacing never collides across OS fonts) -->
  <text x="30" y="175" class="sans" font-size="15.5">
    <tspan font-weight="600" fill="{t['ink']}">Software Quality Assurance</tspan>
    <tspan fill="{t['ink_muted']}">  ·  </tspan>
    <tspan font-weight="400" fill="{t['ink_sub']}">Information Systems Graduate</tspan>
  </text>

  <!-- Grounded human thesis line -->
  <text x="30" y="201" class="sans" font-size="13.5" fill="{t['ink_muted']}">Studying how systems fail, then building tests and tools so they fail less.</text>

  <!-- RIGHT: Precision QA Verification Schematic (SPEC -> TRACE -> ASSERT -> PASS) -->
  <g transform="translate(626, 74)">
    <text x="0" y="11" class="mono" font-size="10.5" font-weight="700" fill="{t['ink_muted']}">VERIFICATION TRACE // BENCH 01</text>

    <!-- Stepped schematic connector path routing cleanly into QA PASS -->
    <path d="M 38 42 H 126 V 72 H 196 V 42 H 284 V 74" fill="none" stroke="{t['rule_strong']}" stroke-width="1.5" stroke-linejoin="round"/>
    <!-- Purposeful single-trace motion respecting prefers-reduced-motion -->
    <path class="trace-pulse" d="M 38 42 H 126 V 72 H 196 V 42 H 284 V 74" fill="none" stroke="{t['accent']}" stroke-width="2.2" stroke-linejoin="round"/>

    <!-- Node 1: SPEC -->
    <rect x="0" y="28" width="74" height="28" rx="4" fill="{t['surface']}" stroke="{t['rule_strong']}" stroke-width="1.2"/>
    <text x="37" y="46" class="mono" font-size="11" font-weight="700" fill="{t['ink']}" text-anchor="middle">SPEC</text>

    <!-- Node 2: TRACE -->
    <rect x="88" y="58" width="80" height="28" rx="4" fill="{t['surface']}" stroke="{t['rule_strong']}" stroke-width="1.2"/>
    <text x="128" y="76" class="mono" font-size="11" font-weight="700" fill="{t['ink']}" text-anchor="middle">TRACE</text>

    <!-- Node 3: ASSERT -->
    <rect x="172" y="28" width="82" height="28" rx="4" fill="{t['surface']}" stroke="{t['rule_strong']}" stroke-width="1.2"/>
    <text x="213" y="46" class="mono" font-size="11" font-weight="700" fill="{t['ink']}" text-anchor="middle">ASSERT</text>

    <!-- Node 4: PASS Stamp (angled ink press, cleanly cleared of left caption) -->
    <g transform="translate(284, 98) rotate(-5)">
      <rect x="-60" y="-23" width="120" height="46" rx="5" fill="{t['accent_soft']}" stroke="{t['accent_border']}" stroke-width="1.8"/>
      <rect x="-55" y="-18" width="110" height="36" rx="3" fill="none" stroke="{t['accent']}" stroke-width="1" stroke-dasharray="4 3"/>
      <path d="M-43 -1 L-36 6 L-24 -7" fill="none" stroke="{t['accent']}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
      <text x="-15" y="-1" class="mono" font-size="11.5" font-weight="700" fill="{t['accent']}" letter-spacing="0.6">QA PASS</text>
      <text x="-15" y="12" class="mono" font-size="9" fill="{t['ink_sub']}">PROCESS FIRST</text>
    </g>

    <!-- Clean left-aligned spec caption well clear of stamp -->
    <text x="0" y="118" class="mono" font-size="10.5" fill="{t['ink_muted']}">OBSERVE · ISOLATE · VERIFY</text>
  </g>

  <!-- Bottom broadsheet rule -->
  <line x1="28" y1="220" x2="972" y2="220" stroke="{t['rule']}" stroke-width="1"/>
  <line x1="28" y1="225" x2="972" y2="225" stroke="{t['rule_strong']}" stroke-width="1.8"/>
</svg>
"""


def render_process(mode: str) -> str:
    """Asymmetric stepped 4-stage QA workflow blueprint (RHYTHM 3, zero identical card boxes)."""
    t = THEMES[mode]
    stages = [
        ("01", "OBSERVE", "Read real routes &amp; state", "Map user flows before asserting.", 58, False),
        ("02", "ISOLATE", "Narrow the failure", "Turn bugs into exact repro steps.", 74, False),
        ("03", "AUTOMATE", "Guard regressions", "Run Playwright &amp; agent checks.", 58, False),
        ("04", "VERDICT", "Judge by evidence", "Ship on proof, not guesswork.", 74, True),
    ]
    cols = []
    for idx, (num, code, title, desc, top_y, is_final) in enumerate(stages):
        x = 24 + idx * 242
        w = 224
        h = 92
        stroke_c = t["accent_border"] if is_final else t["rule"]
        bg_c = t["accent_soft"] if is_final else t["surface_raised"]
        code_c = t["accent"] if is_final else t["ink_muted"]
        top_bar = (
            f'<rect x="{x}" y="{top_y}" width="{w}" height="3" fill="{t["accent"]}"/>'
            if is_final
            else f'<rect x="{x}" y="{top_y}" width="32" height="3" fill="{t["rule_strong"]}"/>'
        )
        connector = ""
        if idx < len(stages) - 1:
            next_top = stages[idx + 1][4]
            y1 = top_y + 44
            y2 = next_top + 44
            mid_x = x + w + 9
            connector = (
                f'<path d="M{x + w} {y1} H{mid_x} V{y2} H{x + w + 18}" '
                f'fill="none" stroke="{t["rule_strong"]}" stroke-width="1.2"/>'
                f'<circle cx="{x + w + 18}" cy="{y2}" r="2.5" fill="{t["accent"] if idx == 2 else t["rule_strong"]}"/>'
            )
        cols.append(
            f"""  <g>
    <rect x="{x}" y="{top_y}" width="{w}" height="{h}" rx="6" fill="{bg_c}" stroke="{stroke_c}" stroke-width="1.2"/>
    {top_bar}
    <text x="{x + 14}" y="{top_y + 24}" class="mono" font-size="10.5" font-weight="700" fill="{code_c}">{num} / {code}</text>
    <text x="{x + 14}" y="{top_y + 48}" class="sans" font-size="14" font-weight="700" fill="{t['ink']}">{title}</text>
    <text x="{x + 14}" y="{top_y + 70}" class="sans" font-size="11.5" fill="{t['ink_sub']}">{desc}</text>
    {connector}
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 188" width="100%" role="img" aria-label="How a test becomes a verdict: Observe, Isolate, Automate, Verdict">
  <title>How a Test Becomes a Verdict</title>
  <desc>Four-stage stepped quality assurance workflow from observing real routes to issuing an evidence-based verdict</desc>
  <style>
    .serif {{ font-family: {FONT_SERIF}; }}
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
  </style>

  <!-- Sheet background -->
  <rect x="1" y="1" width="998" height="186" rx="10" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="1"/>

  <!-- Section header -->
  <text x="24" y="30" class="mono" font-size="11" font-weight="700" fill="{t['ink']}" letter-spacing="0.6">WORKFLOW SCHEMATIC</text>
  <text x="176" y="30" class="sans" font-size="12.5" fill="{t['ink_sub']}">How a test becomes a release verdict</text>
  <text x="976" y="30" class="mono" font-size="10.5" fill="{t['accent']}" text-anchor="end">4 STAGES · EVIDENCE DRIVEN</text>
  <line x1="24" y1="42" x2="976" y2="42" stroke="{t['rule']}" stroke-width="1"/>

  <!-- Stepped asymmetric stages -->
{chr(10).join(cols)}
</svg>
"""


def render_quote(mode: str) -> str:
    """Museum-placard editorial colophon with sculptural serif quote mark and zero author/handle."""
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 160" width="100%" role="img" aria-label="Understand the process to judge the result.">
  <title>Understand the process to judge the result.</title>
  <desc>Editorial colophon pull-quote: Understand the process to judge the result.</desc>
  <style>
    .serif {{ font-family: {FONT_SERIF}; }}
    .mono {{ font-family: {FONT_MONO}; }}
  </style>

  <rect x="1" y="1" width="998" height="158" rx="10" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="1.2"/>

  <!-- Corner print crop marks -->
  {crop_marks(1000, 160, t['rule_strong'], pad=16, size=5)}

  <!-- Sculptural low-contrast serif quotation watermarks -->
  <text x="58" y="142" class="serif" font-size="148" font-weight="700" fill="{t['watermark']}">&#8220;</text>
  <text x="942" y="142" class="serif" font-size="148" font-weight="700" fill="{t['watermark']}" text-anchor="end">&#8221;</text>

  <!-- Inner editorial hairline rules -->
  <line x1="120" y1="34" x2="880" y2="34" stroke="{t['rule']}" stroke-width="1"/>
  <rect x="468" y="32" width="64" height="4" rx="2" fill="{t['accent']}"/>

  <!-- Pull-quote text (strictly no name, no handle, no em dash) -->
  <text x="500" y="92" class="serif" font-size="29" font-style="italic" font-weight="400" fill="{t['ink']}" text-anchor="middle">&#8220;Understand the process to judge the result.&#8221;</text>

  <line x1="120" y1="126" x2="880" y2="126" stroke="{t['rule']}" stroke-width="1"/>
</svg>
"""


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    outputs = {
        "masthead-dark.svg": render_masthead("dark"),
        "masthead-light.svg": render_masthead("light"),
        "process-dark.svg": render_process("dark"),
        "process-light.svg": render_process("light"),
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
