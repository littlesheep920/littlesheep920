#!/usr/bin/env python3
"""Render remastered dual-theme Conan & Haibara visual assets for the profile README."""

from __future__ import annotations

import argparse
import base64
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

FONT_SANS = (
    "'Noto Sans CJK SC', 'PingFang SC', 'Microsoft YaHei', "
    "'DejaVu Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
)
FONT_MONO = (
    "'DejaVu Sans Mono', 'Liberation Mono', 'SFMono-Regular', "
    "Consolas, monospace"
)


def b64_uri(path: Path) -> str:
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{data}"


def hero_html(banner_uri: str, theme: str) -> str:
    outer_border = "#243042" if theme == "dark" else "#D8D0C0"
    return f"""<!doctype html>
<html>
<head>
<meta charset="utf-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1600px;
    height: 400px;
    background: transparent;
    overflow: hidden;
    font-family: {FONT_SANS};
  }}
  .frame {{
    position: relative;
    width: 1600px;
    height: 400px;
    border-radius: 16px;
    overflow: hidden;
    border: 2px solid {outer_border};
    background-image: url("{banner_uri}");
    background-size: 1600px 400px;
    background-position: 0 0;
  }}
  .vignette {{
    position: absolute;
    inset: 0;
    background: linear-gradient(
      90deg,
      rgba(7, 14, 26, 0.56) 0%,
      rgba(7, 14, 26, 0.34) 36%,
      rgba(7, 14, 26, 0.04) 50%,
      rgba(7, 14, 26, 0.00) 100%
    );
  }}
  .plate {{
    position: absolute;
    left: 66px;
    top: 56px;
    width: 616px;
    height: 264px;
    border-radius: 12px;
    padding: 24px 28px 22px 28px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    background:
      linear-gradient(145deg, #081121 0%, #0F1F38 55%, #081222 100%);
    border: 1px solid rgba(226, 185, 75, 0.44);
    box-shadow: 0 18px 42px rgba(3, 8, 18, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.06);
    overflow: hidden;
  }}
  .plate-grid {{
    position: absolute;
    inset: 0;
    background-image:
      linear-gradient(rgba(88, 166, 255, 0.045) 1px, transparent 1px),
      linear-gradient(90deg, rgba(88, 166, 255, 0.045) 1px, transparent 1px);
    background-size: 24px 24px;
    pointer-events: none;
  }}
  .tick {{
    position: absolute;
    width: 11px;
    height: 11px;
    border-color: #E2B94B;
    border-style: solid;
    opacity: 0.85;
  }}
  .tick.tl {{ top: 8px; left: 8px; border-width: 1.5px 0 0 1.5px; }}
  .tick.tr {{ top: 8px; right: 8px; border-width: 1.5px 1.5px 0 0; }}
  .tick.bl {{ bottom: 8px; left: 8px; border-width: 0 0 1.5px 1.5px; }}
  .tick.br {{ bottom: 8px; right: 8px; border-width: 0 1.5px 1.5px 0; }}
  .top-row {{
    position: relative;
    z-index: 1;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}
  .case-id {{
    font-family: {FONT_MONO};
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.14em;
    color: #E2B94B;
  }}
  .status-pill {{
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 4px 10px;
    border-radius: 999px;
    background: rgba(63, 185, 152, 0.12);
    border: 1px solid rgba(63, 185, 152, 0.42);
    font-family: {FONT_MONO};
    font-size: 10.5px;
    font-weight: 700;
    letter-spacing: 0.06em;
    color: #4AD9B3;
  }}
  .status-dot {{
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #3FB998;
    box-shadow: 0 0 8px rgba(63, 185, 152, 0.9);
  }}
  .identity {{
    position: relative;
    z-index: 1;
  }}
  .title-line {{
    display: flex;
    align-items: baseline;
    gap: 12px;
    margin-bottom: 10px;
  }}
  .handle {{
    font-size: 40px;
    font-weight: 800;
    color: #F4F7FB;
    letter-spacing: -0.02em;
    line-height: 1.05;
  }}
  .sep {{
    font-size: 26px;
    font-weight: 300;
    color: rgba(226, 185, 75, 0.65);
  }}
  .zh-name {{
    font-size: 27px;
    font-weight: 600;
    color: #ECCB72;
    line-height: 1.1;
  }}
  .sub-en {{
    font-size: 16px;
    font-weight: 500;
    color: #DCE6F2;
    line-height: 1.4;
  }}
  .sub-zh {{
    font-size: 14.5px;
    font-weight: 400;
    color: #9BB2CB;
    margin-top: 3px;
    line-height: 1.4;
  }}
  .bottom-block {{
    position: relative;
    z-index: 1;
  }}
  .hairline {{
    height: 1px;
    width: 100%;
    margin-bottom: 12px;
    background: linear-gradient(90deg, rgba(226, 185, 75, 0.6) 0%, rgba(88, 166, 255, 0.35) 60%, transparent 100%);
  }}
  .meta-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}
  .meta-left {{
    font-size: 13px;
    font-weight: 500;
    color: #C9D7E6;
    letter-spacing: 0.02em;
  }}
  .meta-right {{
    font-family: {FONT_MONO};
    font-size: 11px;
    font-weight: 700;
    color: #88A2BF;
    letter-spacing: 0.09em;
  }}
</style>
</head>
<body>
  <div class="frame">
    <div class="vignette"></div>
    <div class="plate">
      <div class="plate-grid"></div>
      <div class="tick tl"></div>
      <div class="tick tr"></div>
      <div class="tick bl"></div>
      <div class="tick br"></div>

      <div class="top-row">
        <span class="case-id">CASE FILE // 0920</span>
        <span class="status-pill"><span class="status-dot"></span>OPEN TO COLLABORATION</span>
      </div>

      <div class="identity">
        <div class="title-line">
          <span class="handle">littlesheep920</span>
          <span class="sep">/</span>
          <span class="zh-name">在心沿儿</span>
        </div>
        <div class="sub-en">AI Agent Engineering · Auditable LLM Systems</div>
        <div class="sub-zh">可审计的 AI Agent 工程 · Python 与全栈实践</div>
      </div>

      <div class="bottom-block">
        <div class="hairline"></div>
        <div class="meta-row">
          <span class="meta-left">Tianjin University · 天津大学</span>
          <span class="meta-right">OBSERVE · REASON · VERIFY</span>
        </div>
      </div>
    </div>
  </div>
</body>
</html>"""


def haibara_html(intro_uri: str, theme: str) -> str:
    if theme == "dark":
        bg = "#131A24"
        border = "#28364A"
        photo_border = "#32445C"
        exhibit_color = "#E2B94B"
        tag_color = "#58A6FF"
        tag_bg = "rgba(88, 166, 255, 0.12)"
        tag_border = "rgba(88, 166, 255, 0.30)"
        title_color = "#EEF2F7"
        motto_color = "#95A3B3"
        rule_color = "rgba(226, 185, 75, 0.32)"
    else:
        bg = "#FAF8F4"
        border = "#DDD4C3"
        photo_border = "#D5CAB6"
        exhibit_color = "#B6891B"
        tag_color = "#1F4E8C"
        tag_bg = "rgba(31, 78, 140, 0.08)"
        tag_border = "rgba(31, 78, 140, 0.24)"
        title_color = "#141923"
        motto_color = "#57606A"
        rule_color = "rgba(182, 137, 27, 0.32)"

    return f"""<!doctype html>
<html>
<head>
<meta charset="utf-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 560px;
    height: 690px;
    background: transparent;
    overflow: hidden;
    font-family: {FONT_SANS};
  }}
  .card {{
    position: relative;
    width: 560px;
    height: 690px;
    border-radius: 16px;
    background: {bg};
    border: 2px solid {border};
    padding: 26px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .photo-wrap {{
    position: relative;
    width: 504px;
    height: 504px;
    border-radius: 12px;
    overflow: hidden;
    border: 1.5px solid {photo_border};
    background: #FFFFFF;
  }}
  .photo-wrap img {{
    width: 100%;
    height: 100%;
    display: block;
    object-fit: cover;
  }}
  .caption {{
    padding: 4px 4px 2px 4px;
  }}
  .cap-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 10px;
  }}
  .exhibit {{
    font-family: {FONT_MONO};
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.14em;
    color: {exhibit_color};
  }}
  .tag {{
    font-family: {FONT_MONO};
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    color: {tag_color};
    background: {tag_bg};
    border: 1px solid {tag_border};
    padding: 3px 9px;
    border-radius: 999px;
  }}
  .rule {{
    height: 1px;
    width: 100%;
    background: linear-gradient(90deg, {rule_color} 0%, transparent 100%);
    margin-bottom: 10px;
  }}
  .name {{
    font-size: 22px;
    font-weight: 700;
    color: {title_color};
    letter-spacing: -0.01em;
    line-height: 1.25;
  }}
  .motto {{
    font-size: 14px;
    font-weight: 400;
    color: {motto_color};
    margin-top: 4px;
    line-height: 1.35;
  }}
</style>
</head>
<body>
  <div class="card">
    <div class="photo-wrap">
      <img src="{intro_uri}" alt="Haibara Ai" />
    </div>
    <div class="caption">
      <div class="cap-top">
        <span class="exhibit">EXHIBIT // 0920</span>
        <span class="tag">AI AGENT LAB</span>
      </div>
      <div class="rule"></div>
      <div class="name">在心沿儿 · littlesheep920</div>
      <div class="motto">Truth is always one · 真相只有一个</div>
    </div>
  </div>
</body>
</html>"""


def footer_html(footer_uri: str, theme: str) -> str:
    outer_border = "#243042" if theme == "dark" else "#D8D0C0"
    return f"""<!doctype html>
<html>
<head>
<meta charset="utf-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1600px;
    height: 300px;
    background: transparent;
    overflow: hidden;
    font-family: {FONT_SANS};
  }}
  .frame {{
    position: relative;
    width: 1600px;
    height: 300px;
    border-radius: 16px;
    overflow: hidden;
    border: 2px solid {outer_border};
    background-image: url("{footer_uri}");
    background-size: 1600px 300px;
    background-position: 0 0;
  }}
  .vignette {{
    position: absolute;
    inset: 0;
    background: linear-gradient(
      270deg,
      rgba(7, 14, 26, 0.54) 0%,
      rgba(7, 14, 26, 0.28) 46%,
      rgba(7, 14, 26, 0.0) 56%
    );
  }}
  .plate {{
    position: absolute;
    left: 804px;
    top: 48px;
    width: 708px;
    height: 204px;
    border-radius: 12px;
    padding: 24px 34px 20px 34px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    background:
      linear-gradient(145deg, #081121 0%, #0F1F38 55%, #081222 100%);
    border: 1px solid rgba(226, 185, 75, 0.44);
    box-shadow: 0 18px 42px rgba(3, 8, 18, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.06);
    overflow: hidden;
  }}
  .plate-grid {{
    position: absolute;
    inset: 0;
    background-image:
      linear-gradient(rgba(88, 166, 255, 0.045) 1px, transparent 1px),
      linear-gradient(90deg, rgba(88, 166, 255, 0.045) 1px, transparent 1px);
    background-size: 24px 24px;
    pointer-events: none;
  }}
  .tick {{
    position: absolute;
    width: 11px;
    height: 11px;
    border-color: #E2B94B;
    border-style: solid;
    opacity: 0.85;
  }}
  .tick.tl {{ top: 8px; left: 8px; border-width: 1.5px 0 0 1.5px; }}
  .tick.tr {{ top: 8px; right: 8px; border-width: 1.5px 1.5px 0 0; }}
  .tick.bl {{ bottom: 8px; left: 8px; border-width: 0 0 1.5px 1.5px; }}
  .tick.br {{ bottom: 8px; right: 8px; border-width: 0 1.5px 1.5px 0; }}
  .eyebrow {{
    position: relative;
    z-index: 1;
    font-family: {FONT_MONO};
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.16em;
    color: #E2B94B;
  }}
  .center-copy {{
    position: relative;
    z-index: 1;
  }}
  .title {{
    font-size: 36px;
    font-weight: 800;
    color: #F4F7FB;
    letter-spacing: 0.06em;
    line-height: 1.1;
  }}
  .motto {{
    font-size: 15px;
    font-weight: 400;
    color: #C4D4E5;
    margin-top: 8px;
  }}
  .bottom-block {{
    position: relative;
    z-index: 1;
  }}
  .hairline {{
    height: 1px;
    width: 100%;
    margin-bottom: 10px;
    background: linear-gradient(90deg, rgba(226, 185, 75, 0.58) 0%, rgba(88, 166, 255, 0.32) 65%, transparent 100%);
  }}
  .sig {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 12.5px;
    color: #8CA5C2;
  }}
  .sig-mono {{
    font-family: {FONT_MONO};
    font-size: 11px;
    letter-spacing: 0.08em;
    color: #7992B0;
  }}
</style>
</head>
<body>
  <div class="frame">
    <div class="vignette"></div>
    <div class="plate">
      <div class="plate-grid"></div>
      <div class="tick tl"></div>
      <div class="tick tr"></div>
      <div class="tick bl"></div>
      <div class="tick br"></div>

      <div class="eyebrow">OBSERVE · REASON · BUILD</div>

      <div class="center-copy">
        <div class="title">KEEP OBSERVING</div>
        <div class="motto">Every step leaves evidence. · 每一步推理皆有迹可循</div>
      </div>

      <div class="bottom-block">
        <div class="hairline"></div>
        <div class="sig">
          <span>littlesheep920 · 在心沿儿 · Tianjin University</span>
          <span class="sig-mono">CASE CLOSED // 0920</span>
        </div>
      </div>
    </div>
  </div>
</body>
</html>"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--src-dir", default="pic", help="Directory containing banner.png, intro.png, footer.png")
    parser.add_argument("--out-dir", default="assets", help="Output directory for remastered PNGs")
    args = parser.parse_args()

    src_dir = Path(args.src_dir)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    banner_uri = b64_uri(src_dir / "banner.png")
    intro_uri = b64_uri(src_dir / "intro.png")
    footer_uri = b64_uri(src_dir / "footer.png")

    jobs = [
        ("hero-dark.png", 1600, 400, hero_html(banner_uri, "dark")),
        ("hero-light.png", 1600, 400, hero_html(banner_uri, "light")),
        ("haibara-card-dark.png", 560, 690, haibara_html(intro_uri, "dark")),
        ("haibara-card-light.png", 560, 690, haibara_html(intro_uri, "light")),
        ("footer-dark.png", 1600, 300, footer_html(footer_uri, "dark")),
        ("footer-light.png", 1600, 300, footer_html(footer_uri, "light")),
    ]

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            for filename, width, height, html_doc in jobs:
                page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
                page.set_content(html_doc, wait_until="load")
                out_path = out_dir / filename
                page.screenshot(path=str(out_path), omit_background=True)
                page.close()
                # Optimize PNG losslessly
                im = Image.open(out_path)
                im.save(out_path, format="PNG", optimize=True)
                print(f"Generated {out_path} ({width}x{height}, {out_path.stat().st_size // 1024} KB)")
        finally:
            browser.close()


if __name__ == "__main__":
    main()
