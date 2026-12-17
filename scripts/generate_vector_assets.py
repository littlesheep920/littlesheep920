#!/usr/bin/env python3
"""Generate crisp, dual-theme GitHub-safe SVG dividers and architecture diagrams."""

from __future__ import annotations

import html
from pathlib import Path

FONT_SANS = (
    "'Noto Sans CJK SC', 'PingFang SC', 'Microsoft YaHei', "
    "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'DejaVu Sans', sans-serif"
)
FONT_MONO = (
    "'DejaVu Sans Mono', 'Liberation Mono', 'SFMono-Regular', "
    "Consolas, monospace"
)


def make_divider(theme: str) -> str:
    if theme == "dark":
        line_mid = "#3B557A"
        ring = "#E2B94B"
        glass_fill = "#131A24"
        core = "#58A6FF"
    else:
        line_mid = "#C8BFA8"
        ring = "#B6891B"
        glass_fill = "#FAF8F4"
        core = "#1F4E8C"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="24" viewBox="0 0 1200 24" fill="none">
  <defs>
    <linearGradient id="div-grad-{theme}" x1="0" y1="0" x2="1200" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{line_mid}" stop-opacity="0"/>
      <stop offset="18%" stop-color="{line_mid}" stop-opacity="0.75"/>
      <stop offset="47%" stop-color="{ring}" stop-opacity="0.85"/>
      <stop offset="53%" stop-color="{ring}" stop-opacity="0.85"/>
      <stop offset="82%" stop-color="{line_mid}" stop-opacity="0.75"/>
      <stop offset="100%" stop-color="{line_mid}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <line x1="20" y1="12" x2="578" y2="12" stroke="url(#div-grad-{theme})" stroke-width="1.2"/>
  <line x1="622" y1="12" x2="1180" y2="12" stroke="url(#div-grad-{theme})" stroke-width="1.2"/>
  <!-- Geometric Magnifying Lens & Crosshair Emblem -->
  <circle cx="599" cy="11" r="6.2" fill="{glass_fill}" stroke="{ring}" stroke-width="1.6"/>
  <line x1="603.5" y1="15.5" x2="609" y2="21" stroke="{ring}" stroke-width="1.9" stroke-linecap="round"/>
  <path d="M599 7.8 L600.4 10.6 L602.2 11 L600.4 11.4 L599 14.2 L597.6 11.4 L595.8 11 L597.6 10.6 Z" fill="{core}"/>
</svg>
"""


def make_architecture(theme: str) -> str:
    if theme == "dark":
        bg = "#0D1117"
        card = "#131A24"
        bus_bg = "#101722"
        border = "#243042"
        grid_dot = "#213046"
        ink = "#EEF2F7"
        muted = "#8B949E"
        sub_ink = "#A7B4C4"
        accent_blue = "#58A6FF"
        accent_gold = "#E2B94B"
        accent_teal = "#3FB998"
        accent_purple = "#9E8CFC"
        accent_coral = "#F0885B"
        badge_bg = "rgba(88, 166, 255, 0.12)"
        badge_border = "rgba(88, 166, 255, 0.35)"
        rule = "#222E3E"
        conn = "#6BA8E5"
        tap = "#384B66"
    else:
        bg = "#FAF8F4"
        card = "#FFFFFF"
        bus_bg = "#F3EFE6"
        border = "#DED5C4"
        grid_dot = "#D6CEBD"
        ink = "#141923"
        muted = "#57606A"
        sub_ink = "#5E6977"
        accent_blue = "#1F4E8C"
        accent_gold = "#B6891B"
        accent_teal = "#1F8A7D"
        accent_purple = "#6252B8"
        accent_coral = "#C65A2E"
        badge_bg = "rgba(31, 78, 140, 0.08)"
        badge_border = "rgba(31, 78, 140, 0.25)"
        rule = "#E5DDD0"
        conn = "#2D64AB"
        tap = "#C5BBA6"

    nodes = [
        # (x, y, w, h, accent, tag, title, sub)
        (36, 168, 180, 88, accent_blue, "01 · INPUT", "问题输入 / Input", "Goal · Spec · Context"),
        (254, 102, 206, 88, accent_gold, "02 · PLANNER", "任务规划 / Planner", "Decompose & route"),
        (254, 234, 206, 88, accent_purple, "02 · MEMORY", "上下文记忆 / Memory", "Session & long-term"),
        (498, 102, 206, 88, accent_teal, "03 · TOOL & MCP", "工具调用 / Tool Use", "Functions · MCP servers"),
        (498, 234, 206, 88, accent_coral, "03 · HYBRID RAG", "混合检索 / Hybrid RAG", "BM25 + Vector + Rerank"),
        (742, 168, 198, 88, accent_blue, "04 · MULTI-AGENT", "多智能体 / Multi-Agent", "LangGraph · Cross-check"),
        (976, 168, 188, 88, accent_gold, "05 · EVAL & AUDIT", "评测留痕 / Eval & Trace", "Scoring · Evidence dossier"),
    ]

    node_svg = []
    for x, y, w, h, acc, tag, title, sub in nodes:
        node_svg.append(
            f"""  <g>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="11" fill="{card}" stroke="{border}" stroke-width="1.4"/>
    <rect x="{x + 11}" y="{y + 14}" width="4" height="{h - 28}" rx="2" fill="{acc}"/>
    <text x="{x + 25}" y="{y + 28}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="0.8" fill="{acc}">{html.escape(tag)}</text>
    <text x="{x + 25}" y="{y + 51}" font-family="{FONT_SANS}" font-size="13.5" font-weight="700" fill="{ink}">{html.escape(title)}</text>
    <text x="{x + 25}" y="{y + 71}" font-family="{FONT_SANS}" font-size="11.2" fill="{sub_ink}">{html.escape(sub)}</text>
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="440" viewBox="0 0 1200 440" fill="none">
  <style>
    @keyframes flowDash {{
      from {{ stroke-dashoffset: 36; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    .flow-line {{
      stroke-dasharray: 6 6;
      animation: flowDash 2.8s linear infinite;
    }}
    .bus-flow {{
      stroke-dasharray: 8 8;
      animation: flowDash 3.6s linear infinite;
    }}
  </style>
  <defs>
    <pattern id="dot-grid-{theme}" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="12" cy="12" r="0.9" fill="{grid_dot}" opacity="0.55"/>
    </pattern>
    <marker id="arrow-{theme}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 1 1.5 L 9 5 L 1 8.5 z" fill="{conn}"/>
    </marker>
    <linearGradient id="bus-line-{theme}" x1="36" y1="0" x2="1164" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{accent_blue}"/>
      <stop offset="50%" stop-color="{accent_gold}"/>
      <stop offset="100%" stop-color="{accent_teal}"/>
    </linearGradient>
  </defs>

  <!-- Outer Frame -->
  <rect x="1" y="1" width="1198" height="438" rx="16" fill="{bg}" stroke="{border}" stroke-width="1.6"/>
  <rect x="2" y="2" width="1196" height="436" rx="15" fill="url(#dot-grid-{theme})"/>

  <!-- Header -->
  <text x="36" y="38" font-family="{FONT_SANS}" font-size="18" font-weight="700" fill="{ink}">AGENT CASE FLOW · 可审计智能体推理链路</text>
  <text x="36" y="59" font-family="{FONT_SANS}" font-size="12.5" fill="{muted}">From question to verifiable evidence · 从问题输入到可追溯结论</text>

  <rect x="984" y="22" width="180" height="28" rx="14" fill="{badge_bg}" stroke="{badge_border}" stroke-width="1"/>
  <circle cx="1001" cy="36" r="3.5" fill="{accent_teal}"/>
  <text x="1012" y="40" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="0.8" fill="{accent_blue}">AUDITABLE PIPELINE</text>

  <line x1="36" y1="74" x2="1164" y2="74" stroke="{rule}" stroke-width="1"/>

  <!-- Flow Connectors -->
  <!-- Input -> Planner & Memory -->
  <path d="M 216 202 C 235 202, 235 146, 250 146" stroke="{conn}" stroke-width="1.8" marker-end="url(#arrow-{theme})"/>
  <path d="M 216 222 C 235 222, 235 278, 250 278" stroke="{conn}" stroke-width="1.8" marker-end="url(#arrow-{theme})"/>
  <path d="M 216 202 C 235 202, 235 146, 250 146" stroke="{accent_gold}" stroke-width="1.6" opacity="0.55" class="flow-line"/>
  <path d="M 216 222 C 235 222, 235 278, 250 278" stroke="{accent_gold}" stroke-width="1.6" opacity="0.55" class="flow-line"/>

  <!-- Planner -> Tool & MCP; Memory -> Hybrid RAG -->
  <line x1="460" y1="146" x2="493" y2="146" stroke="{conn}" stroke-width="1.8" marker-end="url(#arrow-{theme})"/>
  <line x1="460" y1="278" x2="493" y2="278" stroke="{conn}" stroke-width="1.8" marker-end="url(#arrow-{theme})"/>
  <line x1="460" y1="146" x2="493" y2="146" stroke="{accent_teal}" stroke-width="1.6" opacity="0.5" class="flow-line"/>
  <line x1="460" y1="278" x2="493" y2="278" stroke="{accent_teal}" stroke-width="1.6" opacity="0.5" class="flow-line"/>

  <!-- Tool & RAG -> Multi-Agent -->
  <path d="M 704 146 C 724 146, 722 202, 738 202" stroke="{conn}" stroke-width="1.8" marker-end="url(#arrow-{theme})"/>
  <path d="M 704 278 C 724 278, 722 222, 738 222" stroke="{conn}" stroke-width="1.8" marker-end="url(#arrow-{theme})"/>

  <!-- Multi-Agent -> Eval & Audit -->
  <line x1="940" y1="212" x2="971" y2="212" stroke="{conn}" stroke-width="1.8" marker-end="url(#arrow-{theme})"/>
  <line x1="940" y1="212" x2="971" y2="212" stroke="{accent_gold}" stroke-width="1.6" opacity="0.6" class="flow-line"/>

  <!-- Stage Cards -->
{chr(10).join(node_svg)}

  <!-- Bottom Observability & Audit Trace Bus -->
  <rect x="36" y="358" width="1128" height="54" rx="10" fill="{bus_bg}" stroke="{border}" stroke-width="1.3"/>
  <line x1="52" y1="360" x2="1148" y2="360" stroke="url(#bus-line-{theme})" stroke-width="2" class="bus-flow"/>
  <text x="56" y="383" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="0.8" fill="{accent_gold}">OBSERVABILITY &amp; AUDIT TRACE BUS</text>
  <text x="56" y="400" font-family="{FONT_SANS}" font-size="11.5" fill="{muted}">全链路可观测审计总线 · 每一步状态变更均留痕可复现</text>
  <text x="1144" y="390" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" fill="{sub_ink}">inputs · retrieval scores · tool calls · decisions · verdicts</text>

  <!-- Trace Taps from Stages down to Audit Bus -->
  <line x1="126" y1="256" x2="126" y2="358" stroke="{tap}" stroke-width="1.2" stroke-dasharray="3 3"/>
  <line x1="357" y1="322" x2="357" y2="358" stroke="{tap}" stroke-width="1.2" stroke-dasharray="3 3"/>
  <line x1="601" y1="322" x2="601" y2="358" stroke="{tap}" stroke-width="1.2" stroke-dasharray="3 3"/>
  <line x1="841" y1="256" x2="841" y2="358" stroke="{tap}" stroke-width="1.2" stroke-dasharray="3 3"/>
  <line x1="1070" y1="256" x2="1070" y2="358" stroke="{tap}" stroke-width="1.2" stroke-dasharray="3 3"/>
  <circle cx="126" cy="358" r="3.4" fill="{accent_blue}" stroke="{bg}" stroke-width="1.2"/>
  <circle cx="357" cy="358" r="3.4" fill="{accent_purple}" stroke="{bg}" stroke-width="1.2"/>
  <circle cx="601" cy="358" r="3.4" fill="{accent_coral}" stroke="{bg}" stroke-width="1.2"/>
  <circle cx="841" cy="358" r="3.4" fill="{accent_blue}" stroke="{bg}" stroke-width="1.2"/>
  <circle cx="1070" cy="358" r="3.4" fill="{accent_gold}" stroke="{bg}" stroke-width="1.2"/>
</svg>
"""


def main() -> None:
    out_dir = Path("assets")
    out_dir.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        div_path = out_dir / f"divider-{theme}.svg"
        div_path.write_text(make_divider(theme), encoding="utf-8")
        print(f"Generated {div_path} ({div_path.stat().st_size} B)")

        arch_path = out_dir / f"architecture-{theme}.svg"
        arch_path.write_text(make_architecture(theme), encoding="utf-8")
        print(f"Generated {arch_path} ({arch_path.stat().st_size} B)")


if __name__ == "__main__":
    main()
