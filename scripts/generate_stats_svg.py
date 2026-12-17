#!/usr/bin/env python3
"""Generate dual-theme GitHub telemetry SVGs directly from the official GraphQL API."""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import subprocess
import urllib.error
import urllib.request
from pathlib import Path

FONT_SANS = (
    "'Noto Sans CJK SC', 'PingFang SC', 'Microsoft YaHei', "
    "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'DejaVu Sans', sans-serif"
)
FONT_MONO = (
    "'DejaVu Sans Mono', 'Liberation Mono', 'SFMono-Regular', "
    "Consolas, monospace"
)

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalRepositoryContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
            date
          }
        }
      }
    }
  }
}
"""

FALLBACK_LANG_COLORS = {
    "Python": "#3572A5",
    "Vue": "#41B883",
    "TypeScript": "#3178C6",
    "HTML": "#E34C26",
    "CSS": "#663399",
    "JavaScript": "#F1E05A",
    "Shell": "#89E051",
    "Dockerfile": "#384D54",
}


def resolve_token() -> str:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        return token
    try:
        return subprocess.check_output(["gh", "auth", "token"], text=True).strip()
    except Exception as exc:
        raise RuntimeError("GITHUB_TOKEN environment variable is required") from exc


def fetch_github_stats(username: str, token: str) -> dict:
    payload = json.dumps(
        {"query": GRAPHQL_QUERY, "variables": {"login": username}}
    ).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "littlesheep920-profile-telemetry",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"GitHub GraphQL HTTP {exc.code}") from exc
    if "errors" in body:
        raise RuntimeError(f"GitHub GraphQL error: {body['errors']}")
    user = (body.get("data") or {}).get("user")
    if not user:
        raise RuntimeError(f"GitHub user {username!r} not found")
    return user


def compute_streaks(weeks: list[dict]) -> tuple[int, int]:
    days: list[tuple[str, int]] = []
    for week in weeks:
        for d in week.get("contributionDays") or []:
            days.append((d["date"], int(d["contributionCount"])))
    days.sort(key=lambda item: item[0])

    longest = 0
    run = 0
    for _, count in days:
        if count > 0:
            run += 1
            if run > longest:
                longest = run
        else:
            run = 0

    current = 0
    if days:
        # Allow today (last entry) to be 0 if user hasn't committed yet today
        idx = len(days) - 1
        if days[idx][1] == 0 and idx > 0 and days[idx - 1][1] > 0:
            idx -= 1
        while idx >= 0 and days[idx][1] > 0:
            current += 1
            idx -= 1
    return current, longest


def compute_metrics(user: dict) -> dict:
    repos = user.get("repositories") or {}
    repo_nodes = repos.get("nodes") or []
    public_repos = int(repos.get("totalCount") or len(repo_nodes))
    total_stars = sum(int(r.get("stargazerCount") or 0) for r in repo_nodes)

    lang_bytes: dict[str, int] = {}
    lang_colors: dict[str, str] = {}
    for node in repo_nodes:
        edges = ((node.get("languages") or {}).get("edges")) or []
        for edge in edges:
            size = int(edge.get("size") or 0)
            lang = edge.get("node") or {}
            name = lang.get("name")
            if not name or size <= 0:
                continue
            lang_bytes[name] = lang_bytes.get(name, 0) + size
            if name not in lang_colors:
                lang_colors[name] = lang.get("color") or FALLBACK_LANG_COLORS.get(name, "#8B949E")

    total_bytes = sum(lang_bytes.values()) or 1
    sorted_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)
    top_langs = []
    other_bytes = 0
    for idx, (name, sz) in enumerate(sorted_langs):
        pct = sz * 100.0 / total_bytes
        if idx < 4 or (idx == 4 and len(sorted_langs) == 5):
            top_langs.append({"name": name, "pct": pct, "color": lang_colors[name]})
        else:
            other_bytes += sz
    if other_bytes > 0:
        top_langs.append(
            {"name": "Other", "pct": other_bytes * 100.0 / total_bytes, "color": "#8B949E"}
        )

    cc = user.get("contributionsCollection") or {}
    cal = cc.get("contributionCalendar") or {}
    weeks = cal.get("weeks") or []
    current_streak, longest_streak = compute_streaks(weeks)

    recent_weeks = weeks[-20:] if len(weeks) >= 20 else weeks
    weekly_totals = [
        sum(int(d.get("contributionCount") or 0) for d in (w.get("contributionDays") or []))
        for w in recent_weeks
    ]
    if not weekly_totals:
        weekly_totals = [0] * 20

    return {
        "total_contributions": int(cal.get("totalContributions") or 0),
        "total_commits": int(cc.get("totalCommitContributions") or 0),
        "total_prs": int(cc.get("totalPullRequestContributions") or 0),
        "total_issues": int(cc.get("totalIssueContributions") or 0),
        "repos_created": int(cc.get("totalRepositoryContributions") or 0),
        "public_repos": public_repos,
        "total_stars": total_stars,
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "languages": top_langs,
        "weekly_totals": weekly_totals,
        "updated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d UTC"),
    }


def render_svg(metrics: dict, theme: str) -> str:
    if theme == "dark":
        bg = "#0D1117"
        card = "#131A24"
        border = "#243042"
        grid_dot = "#213046"
        ink = "#EEF2F7"
        muted = "#8B949E"
        accent_blue = "#58A6FF"
        accent_gold = "#E2B94B"
        accent_teal = "#3FB998"
        rule = "#222E3E"
        bar_bg = "#1B2535"
        spark_stop = "#58A6FF"
    else:
        bg = "#FAF8F4"
        card = "#FFFFFF"
        border = "#DED5C4"
        grid_dot = "#D6CEBD"
        ink = "#141923"
        muted = "#57606A"
        accent_blue = "#1F4E8C"
        accent_gold = "#B6891B"
        accent_teal = "#1F8A7D"
        rule = "#E5DDD0"
        bar_bg = "#EDE7DA"
        spark_stop = "#1F4E8C"

    # Left 2x2 KPI tiles
    kpis = [
        (
            36,
            74,
            accent_blue,
            "CONTRIBUTIONS (1Y) · 年度贡献",
            f"{metrics['total_contributions']:,}",
            f"Commits + {metrics['repos_created']} new repos + PRs",
        ),
        (
            305,
            74,
            accent_teal,
            "COMMITS · 代码提交",
            f"{metrics['total_commits']:,}",
            f"{metrics['total_prs']} PRs · {metrics['total_issues']} Issues",
        ),
        (
            36,
            172,
            accent_gold,
            "PUBLIC REPOS & STARS · 公开星标",
            f"{metrics['public_repos']} / ★ {metrics['total_stars']}",
            "Verified public repositories",
        ),
        (
            305,
            172,
            accent_blue,
            "ACTIVITY STREAK · 连续活跃",
            f"{metrics['longest_streak']}d max",
            f"Active streak: {metrics['current_streak']} {'day' if metrics['current_streak'] == 1 else 'days'}",
        ),
    ]

    kpi_svg = []
    for x, y, acc, label, val, sub in kpis:
        kpi_svg.append(
            f"""  <g>
    <rect x="{x}" y="{y}" width="255" height="84" rx="11" fill="{card}" stroke="{border}" stroke-width="1.3"/>
    <rect x="{x + 12}" y="{y + 15}" width="3.5" height="54" rx="1.8" fill="{acc}"/>
    <text x="{x + 25}" y="{y + 27}" font-family="{FONT_SANS}" font-size="10.5" font-weight="700" letter-spacing="0.4" fill="{muted}">{html.escape(label)}</text>
    <text x="{x + 25}" y="{y + 56}" font-family="{FONT_SANS}" font-size="23" font-weight="800" fill="{ink}">{html.escape(val)}</text>
    <text x="{x + 25}" y="{y + 74}" font-family="{FONT_SANS}" font-size="10.8" fill="{muted}">{html.escape(sub)}</text>
  </g>"""
        )

    # Language stacked bar (x=604, y=108, w=542, h=10)
    bar_x, bar_y, bar_w, bar_h = 604, 108, 542, 10
    langs = metrics["languages"] or [{"name": "Python", "pct": 100.0, "color": "#3572A5"}]
    bar_rects = []
    legend_items = []
    cursor_x = float(bar_x)
    # Estimate text widths so long names like TypeScript get slightly more breathing room
    est_widths = [18 + len(l["name"]) * 6.6 + len(f"{l['pct']:.1f}%") * 6.2 for l in langs]
    total_est = sum(est_widths)
    gap = max(14.0, (bar_w - total_est) / max(len(langs) - 1, 1)) if len(langs) > 1 else 0.0
    if len(langs) > 1:
        gap = min(gap, 36.0)
    lx = float(bar_x)
    for idx, lang in enumerate(langs):
        seg_w = bar_w * (lang["pct"] / 100.0)
        if idx == len(langs) - 1:
            seg_w = (bar_x + bar_w) - cursor_x
        bar_rects.append(
            f'    <rect x="{cursor_x:.2f}" y="{bar_y}" width="{max(seg_w, 1.5):.2f}" height="{bar_h}" fill="{lang["color"]}"/>'
        )
        cursor_x += seg_w

        legend_items.append(
            f'    <circle cx="{lx + 4:.1f}" cy="138" r="4" fill="{lang["color"]}"/>'
            f'<text x="{lx + 13:.1f}" y="142" font-family="{FONT_SANS}" font-size="11.2" font-weight="600" fill="{ink}">{html.escape(lang["name"])} '
            f'<tspan font-weight="400" fill="{muted}">{lang["pct"]:.1f}%</tspan></text>'
        )
        lx += est_widths[idx] + gap

    top_lang_summary = f"{langs[0]['name']} {langs[0]['pct']:.1f}%"

    # 20-week sparkline (x=604..1146, y=206..244)
    wt = metrics["weekly_totals"]
    n_pts = len(wt)
    max_w = max(wt) if max(wt) > 0 else 1
    peak_w = max(wt)
    active_wks = sum(1 for v in wt if v > 0)
    sx0, sx1 = 606.0, 1144.0
    sy_top, sy_bot = 208.0, 243.0
    pts: list[tuple[float, float]] = []
    for i, val in enumerate(wt):
        px = sx0 + (sx1 - sx0) * (i / max(n_pts - 1, 1))
        py = sy_bot - (sy_bot - sy_top) * (val / max_w)
        pts.append((px, py))

    line_d = " ".join(
        f"{'M' if i == 0 else 'L'} {px:.1f} {py:.1f}" for i, (px, py) in enumerate(pts)
    )
    area_d = f"{line_d} L {pts[-1][0]:.1f} {sy_bot:.1f} L {pts[0][0]:.1f} {sy_bot:.1f} Z"

    peak_idx = wt.index(peak_w)
    dots_svg = []
    for i, (px, py) in enumerate(pts):
        if i == peak_idx and peak_w > 0:
            dots_svg.append(
                f'    <circle cx="{px:.1f}" cy="{py:.1f}" r="3.6" fill="{accent_gold}" stroke="{card}" stroke-width="1.4"/>'
            )
        elif i == len(pts) - 1:
            dots_svg.append(
                f'    <circle cx="{px:.1f}" cy="{py:.1f}" r="3.4" fill="{accent_teal}" stroke="{card}" stroke-width="1.4"/>'
            )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="275" viewBox="0 0 1200 275" fill="none">
  <defs>
    <pattern id="stats-grid-{theme}" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="12" cy="12" r="0.9" fill="{grid_dot}" opacity="0.5"/>
    </pattern>
    <clipPath id="lang-bar-clip-{theme}">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5"/>
    </clipPath>
    <linearGradient id="spark-fill-{theme}" x1="0" y1="{sy_top}" x2="0" y2="{sy_bot}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{spark_stop}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="{spark_stop}" stop-opacity="0.02"/>
    </linearGradient>
  </defs>

  <rect x="1" y="1" width="1198" height="273" rx="16" fill="{bg}" stroke="{border}" stroke-width="1.6"/>
  <rect x="2" y="2" width="1196" height="271" rx="15" fill="url(#stats-grid-{theme})"/>

  <!-- Header -->
  <text x="36" y="38" font-family="{FONT_SANS}" font-size="17.5" font-weight="700" fill="{ink}">CASE TELEMETRY · 开源活跃档案</text>
  <text x="1164" y="37" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" fill="{muted}">Updated {html.escape(metrics['updated_utc'])}</text>
  <line x1="36" y1="54" x2="1164" y2="54" stroke="{rule}" stroke-width="1"/>

  <!-- 2x2 KPI Tiles -->
{chr(10).join(kpi_svg)}

  <!-- Right Top: Language Distribution -->
  <rect x="586" y="74" width="578" height="84" rx="11" fill="{card}" stroke="{border}" stroke-width="1.3"/>
  <text x="604" y="96" font-family="{FONT_SANS}" font-size="11" font-weight="700" letter-spacing="0.5" fill="{muted}">LANGUAGE DISTRIBUTION · 语言占比</text>
  <text x="1146" y="96" text-anchor="end" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{accent_gold}">{html.escape(top_lang_summary)}</text>
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5" fill="{bar_bg}"/>
  <g clip-path="url(#lang-bar-clip-{theme})">
{chr(10).join(bar_rects)}
  </g>
{chr(10).join(legend_items)}

  <!-- Right Bottom: 20-Week Rhythm -->
  <rect x="586" y="172" width="578" height="84" rx="11" fill="{card}" stroke="{border}" stroke-width="1.3"/>
  <text x="604" y="194" font-family="{FONT_SANS}" font-size="11" font-weight="700" letter-spacing="0.5" fill="{muted}">20-WEEK RHYTHM · 近 20 周贡献趋势</text>
  <text x="1146" y="194" text-anchor="end" font-family="{FONT_MONO}" font-size="11" fill="{muted}">Peak {peak_w}/wk · Active {active_wks}/20 wks</text>
  <line x1="{sx0}" y1="{sy_bot}" x2="{sx1}" y2="{sy_bot}" stroke="{rule}" stroke-width="1"/>
  <path d="{area_d}" fill="url(#spark-fill-{theme})"/>
  <path d="{line_d}" stroke="{accent_blue}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
{chr(10).join(dots_svg)}
</svg>
"""


def main() -> None:
    username = os.environ.get("GITHUB_USERNAME", "littlesheep920").strip() or "littlesheep920"
    token = resolve_token()
    user = fetch_github_stats(username, token)
    metrics = compute_metrics(user)

    out_dir = Path("assets")
    out_dir.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        out_path = out_dir / f"stats-{theme}.svg"
        out_path.write_text(render_svg(metrics, theme), encoding="utf-8")
        print(f"Generated {out_path} ({out_path.stat().st_size} B)")


if __name__ == "__main__":
    main()
