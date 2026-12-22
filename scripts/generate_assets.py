"""Generate custom adaptive (dark & light) animated SVG assets for YotaGod's GitHub Profile."""

from pathlib import Path
import xml.etree.ElementTree as ET

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', 'Fira Code', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "surface": "#131923",
        "surface_alt": "#161b22",
        "surface_hud": "#0b1018",
        "border": "#263042",
        "border_soft": "#1f2937",
        "grid": "#1e293b",
        "text": "#f0f6fc",
        "text_sub": "#94a3b8",
        "text_muted": "#64748b",
        "accent": "#38bdf8",
        "accent_2": "#a78bfa",
        "accent_3": "#34d399",
        "accent_4": "#fbbf24",
        "accent_5": "#f472b6",
        "chip_bg": "#172033",
        "chip_border": "#293954",
        "track_bg": "#1e293b",
        "glow_opacity": "0.22",
        "flag_border": "#334155",
    },
    "light": {
        "bg": "#ffffff",
        "surface": "#f8fafc",
        "surface_alt": "#f1f5f9",
        "surface_hud": "#ffffff",
        "border": "#cbd5e1",
        "border_soft": "#e2e8f0",
        "grid": "#e2e8f0",
        "text": "#0f172a",
        "text_sub": "#475569",
        "text_muted": "#64748b",
        "accent": "#0284c7",
        "accent_2": "#7c3aed",
        "accent_3": "#059669",
        "accent_4": "#d97706",
        "accent_5": "#db2777",
        "chip_bg": "#eff6ff",
        "chip_border": "#bfdbfe",
        "track_bg": "#e2e8f0",
        "glow_opacity": "0.14",
        "flag_border": "#cbd5e1",
    },
}


def render_hero(mode: str) -> str:
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 280" width="100%" role="img" aria-label="Rizalul — YotaGod Profile Banner">
  <title>Rizalul — YotaGod</title>
  <desc>Full-Stack Architect, AI Agent Toolmaker, Data &amp; ML Builder from Indonesia</desc>
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg']}"/>
      <stop offset="55%" stop-color="{t['surface']}"/>
      <stop offset="100%" stop-color="{t['bg']}"/>
    </linearGradient>
    <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.7"/>
      <stop offset="50%" stop-color="{t['accent_2']}" stop-opacity="0.4"/>
      <stop offset="100%" stop-color="{t['accent_3']}" stop-opacity="0.7"/>
    </linearGradient>
    <linearGradient id="accentGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent']}"/>
      <stop offset="100%" stop-color="{t['accent_2']}"/>
    </linearGradient>
    <linearGradient id="scanGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['accent']}" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="orbBlue" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="{t['glow_opacity']}"/>
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="orbViolet" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['accent_2']}" stop-opacity="{t['glow_opacity']}"/>
      <stop offset="100%" stop-color="{t['accent_2']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dotGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{t['grid']}" opacity="0.85"/>
    </pattern>
    <clipPath id="cardClip">
      <rect x="2" y="2" width="996" height="276" rx="18"/>
    </clipPath>
    <style>
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
      .spin-slow {{ transform-origin: 112px 140px; animation: spin 26s linear infinite; }}
      .spin-rev {{ transform-origin: 112px 140px; animation: spinRev 18s linear infinite; }}
      .pulse {{ animation: pulse 2.4s ease-in-out infinite; }}
      .scan {{ animation: scan 7s ease-in-out infinite; }}
      .blink {{ animation: blink 1.1s steps(2, start) infinite; }}
      .bar1 {{ transform-origin: 0 18px; animation: eq 1.4s ease-in-out infinite; }}
      .bar2 {{ transform-origin: 0 18px; animation: eq 1.1s ease-in-out 0.2s infinite; }}
      .bar3 {{ transform-origin: 0 18px; animation: eq 1.6s ease-in-out 0.4s infinite; }}
      .bar4 {{ transform-origin: 0 18px; animation: eq 1.2s ease-in-out 0.1s infinite; }}
      .bar5 {{ transform-origin: 0 18px; animation: eq 1.5s ease-in-out 0.35s infinite; }}
      .role1 {{ opacity: 1; animation: roleCycle 16s ease-in-out -0.8s infinite; }}
      .role2 {{ opacity: 0; animation: roleCycle 16s ease-in-out 3.2s infinite; }}
      .role3 {{ opacity: 0; animation: roleCycle 16s ease-in-out 7.2s infinite; }}
      .role4 {{ opacity: 0; animation: roleCycle 16s ease-in-out 11.2s infinite; }}
      @keyframes spin {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
      @keyframes spinRev {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
      @keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @keyframes scan {{ 0% {{ transform: translateX(-260px); }} 100% {{ transform: translateX(1180px); }} }}
      @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      @keyframes eq {{ 0%, 100% {{ transform: scaleY(0.35); }} 50% {{ transform: scaleY(1); }} }}
      @keyframes roleCycle {{
        0% {{ opacity: 0; transform: translateY(6px); }}
        4%, 21% {{ opacity: 1; transform: translateY(0px); }}
        25%, 100% {{ opacity: 0; transform: translateY(-6px); }}
      }}
    </style>
  </defs>

  <g clip-path="url(#cardClip)">
    <!-- Background -->
    <rect x="0" y="0" width="1000" height="280" fill="url(#bgGrad)"/>
    <rect x="0" y="0" width="1000" height="280" fill="url(#dotGrid)"/>

    <!-- Ambient glow orbs -->
    <circle cx="130" cy="140" r="190" fill="url(#orbBlue)"/>
    <circle cx="830" cy="60" r="210" fill="url(#orbViolet)"/>

    <!-- Subtle animated scan sweep -->
    <rect class="scan" x="0" y="0" width="220" height="280" fill="url(#scanGrad)"/>

    <!-- Architectural corner brackets -->
    <path d="M22 34 L22 22 L34 22" fill="none" stroke="{t['accent']}" stroke-width="1.5" opacity="0.6"/>
    <path d="M966 22 L978 22 L978 34" fill="none" stroke="{t['accent_2']}" stroke-width="1.5" opacity="0.6"/>
    <path d="M22 246 L22 258 L34 258" fill="none" stroke="{t['accent_2']}" stroke-width="1.5" opacity="0.6"/>
    <path d="M966 258 L978 258 L978 246" fill="none" stroke="{t['accent_3']}" stroke-width="1.5" opacity="0.6"/>

    <!-- LEFT: Cyber Garuda / YotaGod Crest -->
    <g>
      <!-- Outer dashed orbital ring -->
      <circle class="spin-slow" cx="112" cy="140" r="70" fill="none" stroke="{t['accent']}" stroke-width="1.2" stroke-dasharray="6 8" opacity="0.55"/>
      <!-- Inner counter-rotating ring -->
      <circle class="spin-rev" cx="112" cy="140" r="56" fill="none" stroke="{t['accent_2']}" stroke-width="1.2" stroke-dasharray="18 10 4 10" opacity="0.65"/>
      <!-- Hexagonal crest base -->
      <polygon points="112,92 154,116 154,164 112,188 70,164 70,116" fill="{t['surface_hud']}" stroke="url(#accentGrad)" stroke-width="2"/>
      <!-- Stylized winged Y monogram -->
      <path d="M88 122 L112 142 L136 122 M95 117 L112 132 L129 117 M112 142 L112 169" fill="none" stroke="url(#accentGrad)" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Wing accent chevrons -->
      <path d="M82 132 L98 144 M142 132 L126 144" fill="none" stroke="{t['accent_3']}" stroke-width="2.2" stroke-linecap="round" opacity="0.9"/>
      <!-- Orbiting cardinal nodes -->
      <circle cx="112" cy="70" r="3" fill="{t['accent']}"/>
      <circle cx="112" cy="210" r="3" fill="{t['accent_2']}"/>
      <circle cx="42" cy="140" r="2.5" fill="{t['accent_3']}"/>
    </g>

    <!-- CENTER: Identity & Animated Role Ticker -->
    <g transform="translate(216, 0)">
      <!-- Live status pill -->
      <rect x="0" y="42" width="260" height="26" rx="13" fill="{t['chip_bg']}" stroke="{t['chip_border']}" stroke-width="1"/>
      <circle class="pulse" cx="16" cy="55" r="4" fill="{t['accent_3']}"/>
      <text x="28" y="59" class="mono" font-size="11" font-weight="600" fill="{t['text_sub']}" letter-spacing="0.5">ONLINE · INDONESIA</text>
      <!-- Tiny crisp Indonesian flag SVG -->
      <g transform="translate(168, 49)">
        <rect x="0" y="0" width="16" height="6" fill="#e11d48" rx="1"/>
        <rect x="0" y="6" width="16" height="6" fill="#ffffff" rx="1"/>
        <rect x="0" y="0" width="16" height="12" fill="none" stroke="{t['flag_border']}" stroke-width="0.7" rx="1"/>
      </g>
      <text x="192" y="59" class="mono" font-size="11" font-weight="600" fill="{t['text_muted']}">· UTC+7</text>

      <!-- Name + Handle -->
      <text x="0" y="120" class="sans" font-size="48" font-weight="800" fill="{t['text']}" letter-spacing="1.5">RIZALUL</text>
      <rect x="226" y="88" width="118" height="30" rx="8" fill="url(#accentGrad)" opacity="0.16"/>
      <rect x="226" y="88" width="118" height="30" rx="8" fill="none" stroke="url(#accentGrad)" stroke-width="1.2"/>
      <text x="285" y="108" class="mono" font-size="15" font-weight="700" fill="{t['accent']}" text-anchor="middle">@YotaGod</text>

      <!-- Animated rotating role line -->
      <g transform="translate(0, 152)">
        <text x="0" y="0" class="mono" font-size="16" font-weight="700" fill="{t['accent_3']}">&gt;_</text>
        <text x="26" y="0" class="sans role1" font-size="17" font-weight="600" fill="{t['text']}">Full-Stack Web Architect &amp; UI Craftsman</text>
        <text x="26" y="0" class="sans role2" font-size="17" font-weight="600" fill="{t['text']}">AI Agent Toolmaker — Creator of blu* Skills</text>
        <text x="26" y="0" class="sans role3" font-size="17" font-weight="600" fill="{t['text']}">Data Science &amp; Deep Learning Explorer</text>
        <text x="26" y="0" class="sans role4" font-size="17" font-weight="600" fill="{t['text']}">Offline Desktop &amp; Indie 2D Game Builder</text>
      </g>

      <!-- Tagline -->
      <text x="0" y="184" class="sans" font-size="13.5" fill="{t['text_muted']}">Turning ideas into clean systems, AI workflows, and playful software.</text>

      <!-- Stack micro-pills -->
      <g transform="translate(0, 206)">
        <rect x="0" y="0" width="98" height="26" rx="7" fill="{t['chip_bg']}" stroke="{t['chip_border']}"/>
        <circle cx="14" cy="13" r="3.5" fill="#3178C6"/>
        <text x="24" y="17" class="mono" font-size="11.5" font-weight="600" fill="{t['text']}">TypeScript</text>

        <rect x="108" y="0" width="76" height="26" rx="7" fill="{t['chip_bg']}" stroke="{t['chip_border']}"/>
        <circle cx="122" cy="13" r="3.5" fill="#3776AB"/>
        <text x="132" y="17" class="mono" font-size="11.5" font-weight="600" fill="{t['text']}">Python</text>

        <rect x="194" y="0" width="58" height="26" rx="7" fill="{t['chip_bg']}" stroke="{t['chip_border']}"/>
        <circle cx="208" cy="13" r="3.5" fill="#777BB4"/>
        <text x="218" y="17" class="mono" font-size="11.5" font-weight="600" fill="{t['text']}">PHP</text>

        <rect x="262" y="0" width="96" height="26" rx="7" fill="{t['chip_bg']}" stroke="{t['chip_border']}"/>
        <circle cx="276" cy="13" r="3.5" fill="{t['accent_2']}"/>
        <text x="286" y="17" class="mono" font-size="11.5" font-weight="600" fill="{t['text']}">AI Agents</text>
      </g>
    </g>

    <!-- RIGHT: Telemetry HUD Panel -->
    <g transform="translate(696, 36)">
      <rect x="0" y="0" width="268" height="208" rx="14" fill="{t['surface_hud']}" stroke="{t['border']}" stroke-width="1.2"/>
      <!-- HUD Header bar -->
      <line x1="0" y1="34" x2="268" y2="34" stroke="{t['border_soft']}" stroke-width="1"/>
      <circle cx="18" cy="17" r="4.5" fill="#ff5f56"/>
      <circle cx="33" cy="17" r="4.5" fill="#ffbd2e"/>
      <circle cx="48" cy="17" r="4.5" fill="#27c93f"/>
      <text x="254" y="21" class="mono" font-size="10.5" font-weight="600" fill="{t['text_muted']}" text-anchor="end">TELEMETRY // LIVE</text>

      <!-- Signal equalizer + header -->
      <text x="18" y="58" class="mono" font-size="10.5" font-weight="700" fill="{t['accent']}" letter-spacing="0.8">SIGNAL.ACTIVITY</text>
      <g transform="translate(212, 44)">
        <rect class="bar1" x="0" y="0" width="4" height="18" rx="2" fill="{t['accent']}"/>
        <rect class="bar2" x="8" y="0" width="4" height="18" rx="2" fill="{t['accent_2']}"/>
        <rect class="bar3" x="16" y="0" width="4" height="18" rx="2" fill="{t['accent_3']}"/>
        <rect class="bar4" x="24" y="0" width="4" height="18" rx="2" fill="{t['accent']}"/>
        <rect class="bar5" x="32" y="0" width="4" height="18" rx="2" fill="{t['accent_2']}"/>
      </g>

      <!-- Telemetry rows -->
      <g class="mono" font-size="11.5">
        <text x="18" y="88" fill="{t['text_muted']}">ECOSYSTEM</text>
        <text x="250" y="88" fill="{t['text']}" font-weight="600" text-anchor="end">blu* AI Skills</text>

        <line x1="18" y1="99" x2="250" y2="99" stroke="{t['border_soft']}" stroke-dasharray="3 3"/>

        <text x="18" y="118" fill="{t['text_muted']}">DOMAINS</text>
        <text x="250" y="118" fill="{t['text']}" font-weight="600" text-anchor="end">Web · AI · Data · Game</text>

        <line x1="18" y1="129" x2="250" y2="129" stroke="{t['border_soft']}" stroke-dasharray="3 3"/>

        <text x="18" y="148" fill="{t['text_muted']}">REPOS</text>
        <text x="250" y="148" fill="{t['accent_3']}" font-weight="700" text-anchor="end">19+ Shipped</text>

        <line x1="18" y1="159" x2="250" y2="159" stroke="{t['border_soft']}" stroke-dasharray="3 3"/>

        <text x="18" y="182" fill="{t['accent_3']}">$</text>
        <text x="30" y="182" fill="{t['text_sub']}">craft --daily</text>
        <rect class="blink" x="128" y="171" width="7" height="13" rx="1.5" fill="{t['accent']}"/>
      </g>
    </g>
  </g>

  <!-- Crisp Outer Border -->
  <rect x="2" y="2" width="996" height="276" rx="18" fill="none" stroke="url(#borderGrad)" stroke-width="1.5"/>
</svg>
"""


def render_terminal(mode: str) -> str:
    t = THEMES[mode]
    swatches = ["#38bdf8", "#a78bfa", "#34d399", "#fbbf24", "#f472b6", "#fb7185", "#60a5fa", "#94a3b8"]
    swatch_svg = "\n        ".join(
        f'<rect x="{i * 22}" y="0" width="16" height="10" rx="3" fill="{c}"/>'
        for i, c in enumerate(swatches)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 326" width="100%" role="img" aria-label="Rizalul Developer Profile Terminal">
  <title>whoami — Rizalul (YotaGod)</title>
  <desc>Terminal neofetch style developer card for Rizalul (YotaGod)</desc>
  <defs>
    <linearGradient id="termAccent" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['accent']}"/>
      <stop offset="100%" stop-color="{t['accent_2']}"/>
    </linearGradient>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .blink {{ animation: blink 1.1s steps(2, start) infinite; }}
      .float {{ animation: floatY 4.5s ease-in-out infinite; }}
      @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      @keyframes floatY {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-4px); }} }}
    </style>
  </defs>

  <!-- Terminal Window -->
  <rect x="2" y="2" width="996" height="322" rx="16" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.4"/>

  <!-- Title Bar -->
  <path d="M18 2 H982 A16 16 0 0 1 998 18 V44 H2 V18 A16 16 0 0 1 18 2 Z" fill="{t['surface_alt']}"/>
  <line x1="2" y1="44" x2="998" y2="44" stroke="{t['border']}" stroke-width="1"/>
  <circle cx="24" cy="23" r="5.5" fill="#ff5f56"/>
  <circle cx="43" cy="23" r="5.5" fill="#ffbd2e"/>
  <circle cx="62" cy="23" r="5.5" fill="#27c93f"/>
  <text x="500" y="27" class="mono" font-size="12" font-weight="600" fill="{t['text_muted']}" text-anchor="middle">rizalul@yotagod: ~/profile — zsh</text>
  <rect x="892" y="13" width="88" height="20" rx="6" fill="{t['chip_bg']}" stroke="{t['chip_border']}"/>
  <text x="936" y="27" class="mono" font-size="10.5" font-weight="600" fill="{t['accent_3']}" text-anchor="middle">git:(main)</text>

  <!-- Left Column: Geometric Cyber Sigil -->
  <g transform="translate(36, 72)">
    <g class="float">
      <rect x="18" y="4" width="164" height="164" rx="22" fill="{t['surface_hud']}" stroke="{t['border']}" stroke-width="1.2"/>
      <!-- Stylized Geometric Eagle / Winged YotaGod Emblem -->
      <g transform="translate(100, 86)">
        <!-- Outer wings -->
        <path d="M-56 -24 L-18 -8 L-50 4 L-14 10 L-40 24 L0 18 L40 24 L14 10 L50 4 L18 -8 L56 -24 L14 -26 L0 -46 L-14 -26 Z"
              fill="url(#termAccent)" opacity="0.18"/>
        <path d="M-54 -22 L-16 -6 L-46 5 L-12 11 L-34 23 L0 16 L34 23 L12 11 L46 5 L16 -6 L54 -22"
              fill="none" stroke="url(#termAccent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
        <!-- Center crest diamond -->
        <polygon points="0,-38 14,-14 0,34 -14,-14" fill="none" stroke="{t['accent_3']}" stroke-width="2.2" stroke-linejoin="round"/>
        <circle cx="0" cy="-14" r="4" fill="{t['accent']}"/>
      </g>
    </g>
    <text x="100" y="196" class="mono" font-size="12" font-weight="700" fill="{t['accent']}" text-anchor="middle" letter-spacing="1.6">YOTAGOD // OS</text>
    <text x="100" y="213" class="mono" font-size="10.5" fill="{t['text_muted']}" text-anchor="middle">Indonesia · Creator Mode</text>
    <!-- Palette bar -->
    <g transform="translate(14, 224)">
        {swatch_svg}
    </g>
  </g>

  <!-- Vertical Separator -->
  <line x1="274" y1="68" x2="274" y2="298" stroke="{t['border_soft']}" stroke-width="1.2" stroke-dasharray="4 4"/>

  <!-- Right Column: Neofetch Output -->
  <g transform="translate(304, 82)" class="mono" font-size="13">
    <!-- Command line -->
    <text x="0" y="0" font-weight="700" fill="{t['accent_3']}">➜</text>
    <text x="18" y="0" font-weight="700" fill="{t['accent']}">~</text>
    <text x="36" y="0" fill="{t['text']}">neofetch --developer</text>

    <!-- Header -->
    <text x="0" y="30" font-weight="700" fill="{t['accent']}">rizalul</text>
    <text x="58" y="30" fill="{t['text_muted']}">@</text>
    <text x="68" y="30" font-weight="700" fill="{t['accent_2']}">yotagod.dev</text>
    <line x1="0" y1="40" x2="220" y2="40" stroke="{t['border']}" stroke-width="1"/>

    <!-- Spec Rows -->
    <text x="0" y="64" font-weight="700" fill="{t['accent']}">Role</text>
    <text x="108" y="64" fill="{t['text_muted']}">:</text>
    <text x="124" y="64" fill="{t['text']}">Full-Stack Engineer, AI Agent Toolmaker &amp; Data Explorer</text>

    <text x="0" y="90" font-weight="700" fill="{t['accent']}">Location</text>
    <text x="108" y="90" fill="{t['text_muted']}">:</text>
    <text x="124" y="90" fill="{t['text']}">Indonesia (WIB / UTC+7)</text>

    <text x="0" y="116" font-weight="700" fill="{t['accent']}">Core Stack</text>
    <text x="108" y="116" fill="{t['text_muted']}">:</text>
    <text x="124" y="116" fill="{t['text']}">TypeScript · Next.js · Python · PHP · Supabase · MySQL</text>

    <text x="0" y="142" font-weight="700" fill="{t['accent']}">AI Toolkit</text>
    <text x="108" y="142" fill="{t['text_muted']}">:</text>
    <text x="124" y="142" fill="{t['accent_3']}" font-weight="600">bluArc</text>
    <text x="176" y="142" fill="{t['text_muted']}">·</text>
    <text x="188" y="142" fill="{t['accent_3']}" font-weight="600">blupaw</text>
    <text x="240" y="142" fill="{t['text_muted']}">·</text>
    <text x="252" y="142" fill="{t['accent_3']}" font-weight="600">bluwus</text>
    <text x="304" y="142" fill="{t['text_muted']}">·</text>
    <text x="316" y="142" fill="{t['accent_3']}" font-weight="600">bluapi</text>
    <text x="372" y="142" fill="{t['text_sub']}">(AI Agent Skills)</text>

    <text x="0" y="168" font-weight="700" fill="{t['accent']}">Side Quests</text>
    <text x="108" y="168" fill="{t['text_muted']}">:</text>
    <text x="124" y="168" fill="{t['text']}">Deep Learning (BiLSTM) · Offline PySide6 Apps · Phaser 3</text>

    <text x="0" y="194" font-weight="700" fill="{t['accent']}">Philosophy</text>
    <text x="108" y="194" fill="{t['text_muted']}">:</text>
    <text x="124" y="194" fill="{t['accent_4']}">&quot;Architect clean, automate the boring, ship every day.&quot;</text>

    <!-- Bottom Prompt -->
    <text x="0" y="226" font-weight="700" fill="{t['accent_3']}">➜</text>
    <text x="18" y="226" font-weight="700" fill="{t['accent']}">~/workspace</text>
    <text x="114" y="226" fill="{t['text_sub']}">git commit -m &quot;build something unforgettable&quot;</text>
    <rect class="blink" x="470" y="214" width="8" height="14" rx="1.5" fill="{t['accent']}"/>
  </g>
</svg>
"""


def render_roadmap(mode: str) -> str:
    t = THEMES[mode]
    goals = [
        ("Expand blu* AI Agent Memory &amp; Skills Ecosystem", 75, "ACTIVE", t["accent"], t["accent_2"]),
        ("Master Production Full-Stack TypeScript &amp; Next.js", 70, "SHIPPING", "#06b6d4", t["accent"]),
        ("Build &amp; Deploy Applied AI &amp; Deep Learning Systems", 60, "TRAINING", t["accent_3"], "#06b6d4"),
        ("Ship Open-Source Developer Tools &amp; Offline Apps", 65, "CRAFTING", t["accent_4"], t["accent_5"]),
        ("Maintain Daily GitHub Commit Craft &amp; Clean Code", 85, "ON FIRE", t["accent_5"], t["accent_2"]),
    ]

    bar_x = 468
    bar_w = 344
    rows_svg = []
    defs_svg = []
    for idx, (label, pct, badge, c1, c2) in enumerate(goals):
        y = 76 + idx * 42
        fill_w = round(bar_w * pct / 100)
        defs_svg.append(
            f'<linearGradient id="gBar{idx}" x1="0%" y1="0%" x2="100%" y2="0%">'
            f'<stop offset="0%" stop-color="{c1}"/>'
            f'<stop offset="100%" stop-color="{c2}"/>'
            f"</linearGradient>"
        )
        rows_svg.append(
            f"""  <g transform="translate(0, {y})">
    <circle cx="34" cy="11" r="4.5" fill="{c1}"/>
    <text x="50" y="15" class="sans" font-size="13.5" font-weight="600" fill="{t['text']}">{label}</text>
    <!-- Track -->
    <rect x="{bar_x}" y="5" width="{bar_w}" height="12" rx="6" fill="{t['track_bg']}"/>
    <!-- Fill -->
    <rect x="{bar_x}" y="5" width="{fill_w}" height="12" rx="6" fill="url(#gBar{idx})"/>
    <!-- Percentage -->
    <text x="832" y="15" class="mono" font-size="12.5" font-weight="700" fill="{t['text']}">{pct}%</text>
    <!-- Status pill -->
    <rect x="884" y="0" width="84" height="22" rx="6" fill="{t['chip_bg']}" stroke="{t['chip_border']}"/>
    <text x="926" y="15" class="mono" font-size="10.5" font-weight="700" fill="{c1}" text-anchor="middle">{badge}</text>
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 296" width="100%" role="img" aria-label="2026 Engineering Roadmap">
  <title>2026 Mission Roadmap — YotaGod</title>
  <desc>Visual progress tracker for Rizalul's 2026 engineering goals</desc>
  <defs>
    {"".join(defs_svg)}
    <linearGradient id="shimmer" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="barsClip">
      <rect x="{bar_x}" y="70" width="{bar_w}" height="210"/>
    </clipPath>
    <style>
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
      .shimmer {{ animation: glide 4.2s ease-in-out infinite; }}
      @keyframes glide {{ 0% {{ transform: translateX(-120px); }} 100% {{ transform: translateX(420px); }} }}
    </style>
  </defs>

  <rect x="2" y="2" width="996" height="292" rx="16" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.4"/>

  <!-- Header -->
  <text x="28" y="38" class="mono" font-size="12" font-weight="700" fill="{t['accent']}" letter-spacing="1.2">MISSION CONTROL // 2026 ROADMAP</text>
  <rect x="854" y="21" width="114" height="24" rx="8" fill="{t['chip_bg']}" stroke="{t['chip_border']}"/>
  <text x="911" y="37" class="mono" font-size="10.5" font-weight="700" fill="{t['accent_3']}" text-anchor="middle">5 ACTIVE TRACKS</text>
  <line x1="26" y1="56" x2="974" y2="56" stroke="{t['border_soft']}" stroke-width="1"/>

  <!-- Goal Rows -->
{chr(10).join(rows_svg)}

  <!-- Subtle shimmer sweep over progress bars -->
  <g clip-path="url(#barsClip)">
    <rect class="shimmer" x="{bar_x}" y="70" width="90" height="210" fill="url(#shimmer)"/>
  </g>
</svg>
"""


def render_divider() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 20" width="100%" role="presentation">
  <defs>
    <linearGradient id="divLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/>
      <stop offset="25%" stop-color="#38bdf8" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#a78bfa" stop-opacity="0.8"/>
      <stop offset="75%" stop-color="#34d399" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#34d399" stop-opacity="0"/>
    </linearGradient>
    <style>
      .orb { animation: slide 5.5s ease-in-out infinite; }
      @keyframes slide {
        0% { transform: translateX(120px); opacity: 0; }
        15% { opacity: 1; }
        85% { opacity: 1; }
        100% { transform: translateX(880px); opacity: 0; }
      }
    </style>
  </defs>
  <line x1="40" y1="10" x2="960" y2="10" stroke="url(#divLine)" stroke-width="1.5"/>
  <g class="orb">
    <circle cx="0" cy="10" r="3.5" fill="#38bdf8"/>
    <circle cx="0" cy="10" r="7" fill="#38bdf8" opacity="0.25"/>
  </g>
</svg>
"""


def render_footer(mode: str) -> str:
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 120" width="100%" role="img" aria-label="YotaGod Footer">
  <title>YotaGod Footer</title>
  <defs>
    <linearGradient id="footBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg']}"/>
      <stop offset="50%" stop-color="{t['surface']}"/>
      <stop offset="100%" stop-color="{t['bg']}"/>
    </linearGradient>
    <linearGradient id="waveGrad1" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.24"/>
      <stop offset="50%" stop-color="{t['accent_2']}" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="{t['accent_3']}" stop-opacity="0.24"/>
    </linearGradient>
    <linearGradient id="footBorder" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.5"/>
      <stop offset="50%" stop-color="{t['accent_2']}" stop-opacity="0.6"/>
      <stop offset="100%" stop-color="{t['accent_3']}" stop-opacity="0.5"/>
    </linearGradient>
    <clipPath id="footClip">
      <rect x="2" y="2" width="996" height="116" rx="16"/>
    </clipPath>
    <style>
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
      .twinkle1 {{ animation: tw 2.8s ease-in-out infinite; }}
      .twinkle2 {{ animation: tw 3.6s ease-in-out 1.1s infinite; }}
      .twinkle3 {{ animation: tw 2.4s ease-in-out 0.6s infinite; }}
      @keyframes tw {{ 0%, 100% {{ opacity: 0.9; }} 50% {{ opacity: 0.2; }} }}
    </style>
  </defs>

  <g clip-path="url(#footClip)">
    <rect x="0" y="0" width="1000" height="120" fill="url(#footBg)"/>
    <!-- Subtle horizon waves -->
    <path d="M0 94 Q 250 74, 500 92 T 1000 84 L 1000 120 L 0 120 Z" fill="url(#waveGrad1)"/>
    <path d="M0 105 Q 280 90, 560 104 T 1000 98 L 1000 120 L 0 120 Z" fill="{t['accent']}" opacity="0.09"/>

    <!-- Minimal stars -->
    <circle class="twinkle1" cx="120" cy="30" r="2" fill="{t['accent']}"/>
    <circle class="twinkle2" cx="240" cy="52" r="1.5" fill="{t['accent_2']}"/>
    <circle class="twinkle3" cx="760" cy="34" r="2" fill="{t['accent_3']}"/>
    <circle class="twinkle1" cx="885" cy="50" r="1.8" fill="{t['accent']}"/>

    <!-- Centered copy -->
    <text x="500" y="48" class="sans" font-size="16" font-weight="600" font-style="italic" fill="{t['text']}" text-anchor="middle">&quot;Building one commit at a time — Rizalul (YotaGod)&quot;</text>
    <text x="500" y="74" class="mono" font-size="11" font-weight="600" fill="{t['text_sub']}" text-anchor="middle" letter-spacing="1.4">OPEN TO COLLABORATION · CRAFTED IN INDONESIA</text>
  </g>

  <rect x="2" y="2" width="996" height="116" rx="16" fill="none" stroke="url(#footBorder)" stroke-width="1.2"/>
</svg>
"""


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    outputs = {
        "hero-dark.svg": render_hero("dark"),
        "hero-light.svg": render_hero("light"),
        "terminal-dark.svg": render_terminal("dark"),
        "terminal-light.svg": render_terminal("light"),
        "roadmap-dark.svg": render_roadmap("dark"),
        "roadmap-light.svg": render_roadmap("light"),
        "divider.svg": render_divider(),
        "footer-dark.svg": render_footer("dark"),
        "footer-light.svg": render_footer("light"),
    }

    for filename, svg in outputs.items():
        # Validate XML syntax before writing
        ET.fromstring(svg)
        path = ASSETS_DIR / filename
        path.write_text(svg, encoding="utf-8", newline="\n")
        print(f"✅ Generated {path.relative_to(ASSETS_DIR.parent)}")


if __name__ == "__main__":
    main()
