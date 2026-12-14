"""Automated GitHub profile telemetry and README updater for @na-real.

Fetches public GitHub user, repository, language, and event metadata via the
GitHub REST API (or an optional JSON snapshot for offline/deterministic runs),
renders adaptive dark/light SVG telemetry cards, and updates bounded marker
sections in README.md without external dependencies.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import html
import json
import os
from pathlib import Path
import re
import sys
from typing import Any
import urllib.error
import urllib.request

GITHUB_API = "https://api.github.com"

LANGUAGE_COLORS: dict[str, str] = {
    "Python": "#3572A5",
    "JavaScript": "#F1E05A",
    "TypeScript": "#3178C6",
    "HTML": "#E34C26",
    "CSS": "#663399",
    "C++": "#F34B7D",
    "Java": "#B07219",
    "Shell": "#89E051",
    "Dockerfile": "#384D54",
    "SQL": "#E38C00",
    "Other": "#94A3B8",
}

SVG_THEMES: dict[str, dict[str, str]] = {
    "dark": {
        "bg_start": "#090D16",
        "bg_end": "#101829",
        "border": "#1E293B",
        "card_bg": "#0D1322",
        "card_border": "#1E293B",
        "title": "#F8FAFC",
        "text": "#CBD5E1",
        "muted": "#64748B",
        "accent": "#38BDF8",
        "track_bg": "#1E293B",
        "tile_accent_1": "#818CF8",
        "tile_accent_2": "#22D3EE",
        "tile_accent_3": "#34D399",
        "tile_accent_4": "#FBBF24",
    },
    "light": {
        "bg_start": "#F8FAFC",
        "bg_end": "#EEF2FF",
        "border": "#CBD5E1",
        "card_bg": "#FFFFFF",
        "card_border": "#E2E8F0",
        "title": "#0F172A",
        "text": "#334155",
        "muted": "#64748B",
        "accent": "#4F46E5",
        "track_bg": "#E2E8F0",
        "tile_accent_1": "#4F46E5",
        "tile_accent_2": "#0284C7",
        "tile_accent_3": "#059669",
        "tile_accent_4": "#D97706",
    },
}

# Known live deployments for repositories whose GitHub `homepage` field may be unset.
KNOWN_LIVE_DEMOS: dict[str, str] = {
    "nexora": "https://nexora-shimmering-voice-4094.fly.dev/",
    "flight-price-tracker": "https://flight-price-tracker-30xk.onrender.com",
}


def github_get_json(url: str, token: str | None = None, timeout: int = 15) -> Any:
    """Perform an authenticated or public GET request to the GitHub API."""
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "na-real-profile-updater/1.0",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def fetch_github_data(username: str, token: str | None = None) -> dict[str, Any]:
    """Fetch user profile, repositories, language breakdowns, and public events."""
    user = github_get_json(f"{GITHUB_API}/users/{username}", token=token)
    repos = github_get_json(
        f"{GITHUB_API}/users/{username}/repos?per_page=100&sort=pushed",
        token=token,
    )

    repo_languages: dict[str, dict[str, int]] = {}
    for repo in repos:
        if repo.get("fork"):
            continue
        lang_url = repo.get("languages_url")
        if not lang_url:
            continue
        try:
            lang_map = github_get_json(lang_url, token=token)
            if isinstance(lang_map, dict) and lang_map:
                repo_languages[repo["name"]] = {
                    k: int(v) for k, v in lang_map.items() if isinstance(v, (int, float))
                }
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
            # Preserve pipeline resilience if an individual repo language query fails.
            continue

    events: list[dict[str, Any]] = []
    try:
        raw_events = github_get_json(
            f"{GITHUB_API}/users/{username}/events/public?per_page=15",
            token=token,
        )
        if isinstance(raw_events, list):
            events = raw_events
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        events = []

    return {
        "user": user,
        "repos": repos,
        "repo_languages": repo_languages,
        "events": events,
    }


def compute_language_breakdown(
    repos: list[dict[str, Any]],
    repo_languages: dict[str, dict[str, int]] | None = None,
    top_n: int = 5,
) -> list[dict[str, Any]]:
    """Aggregate language shares across non-fork repositories.

    Uses exact byte counts from `repo_languages` when available, and falls back
    to primary `repo["language"]` weighted by repository size when byte maps
    are unavailable.
    """
    totals: dict[str, int] = {}
    repo_languages = repo_languages or {}

    for repo in repos:
        if repo.get("fork"):
            continue
        name = repo.get("name", "")
        lang_map = repo_languages.get(name)
        if lang_map:
            for lang, byte_count in lang_map.items():
                if byte_count > 0:
                    totals[lang] = totals.get(lang, 0) + int(byte_count)
        elif repo.get("language"):
            lang = str(repo["language"])
            weight = max(int(repo.get("size") or 1), 1)
            totals[lang] = totals.get(lang, 0) + weight

    grand_total = sum(totals.values())
    if grand_total <= 0:
        return [{"name": "Python", "percent": 100.0, "color": LANGUAGE_COLORS["Python"]}]

    ordered = sorted(totals.items(), key=lambda item: item[1], reverse=True)
    # Keep up to `top_n` visible rows (default 5) so the SVG panel never overflows.
    visible: list[tuple[str, int]] = []
    tail_total = 0
    for lang, val in ordered:
        pct = round((val / grand_total) * 100, 1)
        if len(visible) < top_n and pct >= 0.1:
            visible.append((lang, val))
        else:
            tail_total += val

    if tail_total > 0 and round((tail_total / grand_total) * 100, 1) >= 0.1:
        if len(visible) >= top_n:
            _, dropped_val = visible.pop()
            tail_total += dropped_val
        visible.append(("Other", tail_total))

    if not visible:
        top_lang, _ = ordered[0]
        return [{"name": top_lang, "percent": 100.0, "color": LANGUAGE_COLORS.get(top_lang, LANGUAGE_COLORS["Other"])}]

    visible_sum = sum(val for _, val in visible)
    return [
        {
            "name": lang,
            "percent": round((val / visible_sum) * 100, 1),
            "color": LANGUAGE_COLORS.get(lang, LANGUAGE_COLORS["Other"]),
        }
        for lang, val in visible
    ]


def compute_stats(data: dict[str, Any], synced_at: datetime | None = None) -> dict[str, Any]:
    """Compute telemetry KPIs and language footprint from GitHub snapshot data."""
    user = data.get("user") or {}
    repos = data.get("repos") or []
    repo_languages = data.get("repo_languages") or {}

    original_repos = [r for r in repos if not r.get("fork")]
    fork_repos = [r for r in repos if r.get("fork")]
    total_stars = sum(int(r.get("stargazers_count") or 0) for r in repos)
    live_apps = sum(
        1
        for r in original_repos
        if (r.get("homepage") or KNOWN_LIVE_DEMOS.get(r.get("name", "")))
    )

    languages = compute_language_breakdown(repos, repo_languages)
    timestamp = (synced_at or datetime.now(timezone.utc)).strftime("%Y-%m-%d %H:%M UTC")

    return {
        "login": user.get("login") or "na-real",
        "public_repos": int(user.get("public_repos") or len(repos)),
        "original_count": len(original_repos),
        "fork_count": len(fork_repos),
        "live_apps": live_apps,
        "total_stars": total_stars,
        "followers": int(user.get("followers") or 0),
        "languages": languages,
        "synced_at": timestamp,
    }


def render_stats_svg(stats: dict[str, Any], theme_name: str) -> str:
    """Render an adaptive dark or light telemetry SVG card from computed stats."""
    if theme_name not in SVG_THEMES:
        raise ValueError(f"Unsupported theme: {theme_name}")

    t = SVG_THEMES[theme_name]
    esc = lambda s: html.escape(str(s), quote=True)

    tiles = [
        ("Public Repos", stats["public_repos"], t["tile_accent_1"]),
        ("Original Builds", stats["original_count"], t["tile_accent_2"]),
        ("OSS Forks", stats["fork_count"], t["tile_accent_3"]),
        ("Live Apps", stats["live_apps"], t["tile_accent_4"]),
    ]

    tile_svg_parts: list[str] = []
    for idx, (label, value, accent) in enumerate(tiles):
        col = idx % 2
        row = idx // 2
        x = 24 + col * 256
        y = 66 + row * 74
        tile_svg_parts.append(
            f'<g transform="translate({x}, {y})">'
            f'<rect width="240" height="62" rx="10" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>'
            f'<rect x="0" y="12" width="3.5" height="38" rx="1.75" fill="{accent}"/>'
            f'<text x="16" y="25" class="mono" font-size="11" fill="{t["muted"]}">{esc(label.upper())}</text>'
            f'<text x="16" y="49" class="sans" font-size="22" font-weight="800" fill="{t["title"]}">{esc(value)}</text>'
            f"</g>"
        )

    # Stacked horizontal language progress bar (width 532 inside 580px panel -> 24px padding each side)
    bar_width = 532.0
    cursor_x = 0.0
    bar_segments: list[str] = []
    lang_rows: list[str] = []

    langs = stats["languages"]
    total_pct = sum(float(item["percent"]) for item in langs) or 100.0

    for idx, item in enumerate(langs):
        pct = float(item["percent"])
        seg_w = (pct / total_pct) * bar_width
        if idx == len(langs) - 1:
            seg_w = max(0.0, bar_width - cursor_x)
        bar_segments.append(
            f'<rect x="{cursor_x:.2f}" y="0" width="{seg_w:.2f}" height="12" fill="{esc(item["color"])}"/>'
        )
        cursor_x += seg_w

        row_y = 104 + idx * 28
        lang_rows.append(
            f'<g transform="translate(24, {row_y})">'
            f'<circle cx="6" cy="6" r="5" fill="{esc(item["color"])}"/>'
            f'<text x="20" y="10" class="sans" font-size="13" font-weight="600" fill="{t["text"]}">{esc(item["name"])}</text>'
            f'<text x="532" y="10" text-anchor="end" class="mono" font-size="12.5" font-weight="600" fill="{t["muted"]}">{pct:.1f}%</text>'
            f"</g>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 272" width="1200" height="272" role="img" aria-label="GitHub engineering telemetry for {esc(stats['login'])}">
  <defs>
    <linearGradient id="stats-bg-{theme_name}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_start']}"/>
      <stop offset="100%" stop-color="{t['bg_end']}"/>
    </linearGradient>
    <clipPath id="bar-clip-{theme_name}">
      <rect x="0" y="0" width="532" height="12" rx="6"/>
    </clipPath>
    <style>
      .sans {{ font-family: ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    </style>
  </defs>

  <rect width="1200" height="272" rx="16" fill="url(#stats-bg-{theme_name})" stroke="{t['border']}" stroke-width="1.2"/>

  <!-- Left Panel: Engineering Telemetry -->
  <g transform="translate(20, 18)">
    <rect width="560" height="236" rx="12" fill="{t['card_bg']}" fill-opacity="0.55" stroke="{t['card_border']}" stroke-width="1"/>
    <text x="24" y="34" class="sans" font-size="16" font-weight="700" fill="{t['title']}">GitHub Engineering Telemetry</text>
    <text x="536" y="34" text-anchor="end" class="mono" font-size="11.5" fill="{t['accent']}">@{esc(stats['login'])}</text>
    {''.join(tile_svg_parts)}
    <text x="24" y="220" class="mono" font-size="11" fill="{t['muted']}">Synced {esc(stats['synced_at'])} • Followers: {esc(stats['followers'])} • Stars: {esc(stats['total_stars'])}</text>
  </g>

  <!-- Right Panel: Language Footprint -->
  <g transform="translate(600, 18)">
    <rect width="580" height="236" rx="12" fill="{t['card_bg']}" fill-opacity="0.55" stroke="{t['card_border']}" stroke-width="1"/>
    <text x="24" y="34" class="sans" font-size="16" font-weight="700" fill="{t['title']}">Language Footprint</text>
    <text x="556" y="34" text-anchor="end" class="mono" font-size="11.5" fill="{t['muted']}">Original Repositories</text>

    <g transform="translate(24, 62)">
      <rect width="532" height="12" rx="6" fill="{t['track_bg']}"/>
      <g clip-path="url(#bar-clip-{theme_name})">
        {''.join(bar_segments)}
      </g>
    </g>

    {''.join(lang_rows)}
  </g>
</svg>
"""


def format_repo_table(repos: list[dict[str, Any]]) -> str:
    """Format public repositories into a clean Markdown index table."""
    sorted_repos = sorted(
        repos,
        key=lambda r: (bool(r.get("fork")), -(r.get("stargazers_count") or 0), r.get("pushed_at") or ""),
    )
    # Show originals sorted newest-pushed first, then forks sorted newest-pushed first.
    originals = sorted(
        [r for r in sorted_repos if not r.get("fork")],
        key=lambda r: r.get("pushed_at") or "",
        reverse=True,
    )
    forks = sorted(
        [r for r in sorted_repos if r.get("fork")],
        key=lambda r: r.get("pushed_at") or "",
        reverse=True,
    )
    ordered = originals + forks

    lines = [
        "| Repository | Type | Primary Stack | Live / Reference | Last Updated |",
        "| :--- | :---: | :---: | :---: | :---: |",
    ]
    for repo in ordered:
        name = repo.get("name", "")
        url = repo.get("html_url", f"https://github.com/na-real/{name}")
        kind = "OSS Fork" if repo.get("fork") else "Original"
        lang = repo.get("language") or ("Markdown" if name == "na-real" else "—")
        live = repo.get("homepage") or KNOWN_LIVE_DEMOS.get(name, "")
        live_cell = f"[Live Demo]({live})" if live else "—"
        pushed = (repo.get("pushed_at") or "")[:10] or "—"
        lines.append(f"| [**{name}**]({url}) | `{kind}` | `{lang}` | {live_cell} | `{pushed}` |")
    return "\n".join(lines)


def format_activity_feed(data: dict[str, Any], limit: int = 6) -> str:
    """Format recent public GitHub events or fallback to latest repository updates."""
    events = data.get("events") or []
    items: list[str] = []

    for event in events:
        etype = event.get("type", "")
        repo_name = (event.get("repo") or {}).get("name", "")
        date_str = (event.get("created_at") or "")[:10]
        repo_url = f"https://github.com/{repo_name}" if repo_name else "https://github.com/na-real"

        if etype == "PushEvent":
            count = int((event.get("payload") or {}).get("size") or 1)
            noun = "commit" if count == 1 else "commits"
            items.append(f"- `{date_str}` — Pushed **{count} {noun}** to [{repo_name}]({repo_url})")
        elif etype == "CreateEvent":
            ref_type = (event.get("payload") or {}).get("ref_type") or "repository"
            items.append(f"- `{date_str}` — Created {ref_type} in [{repo_name}]({repo_url})")
        elif etype == "PullRequestEvent":
            action = (event.get("payload") or {}).get("action") or "updated"
            items.append(f"- `{date_str}` — {action.capitalize()} a pull request on [{repo_name}]({repo_url})")
        elif etype == "ForkEvent":
            items.append(f"- `{date_str}` — Forked [{repo_name}]({repo_url}) for open-source contribution")

        if len(items) >= limit:
            break

    if not items:
        repos = sorted(
            data.get("repos") or [],
            key=lambda r: r.get("pushed_at") or "",
            reverse=True,
        )[:limit]
        for repo in repos:
            name = repo.get("name", "")
            full_name = repo.get("full_name") or f"na-real/{name}"
            url = repo.get("html_url") or f"https://github.com/{full_name}"
            date_str = (repo.get("pushed_at") or "")[:10] or "—"
            action = "Updated fork" if repo.get("fork") else "Shipped updates to"
            items.append(f"- `{date_str}` — {action} [{full_name}]({url})")

    return "\n".join(items)


def replace_marker_section(content: str, marker: str, body: str) -> str:
    """Replace content between `<!-- MARKER:START -->` and `<!-- MARKER:END -->`."""
    start_tag = f"<!-- {marker}:START -->"
    end_tag = f"<!-- {marker}:END -->"
    pattern = re.compile(
        rf"({re.escape(start_tag)})(.*?)({re.escape(end_tag)})",
        flags=re.DOTALL,
    )
    if not pattern.search(content):
        raise ValueError(f"Marker pair {start_tag} ... {end_tag} not found in README")
    return pattern.sub(rf"\1\n{body}\n\3", content, count=1)


def update_profile(
    readme_path: Path,
    assets_dir: Path,
    data: dict[str, Any],
    dry_run: bool = False,
) -> tuple[str, dict[str, str]]:
    """Generate updated README text and SVG contents from GitHub data."""
    stats = compute_stats(data)
    svgs = {
        "stats-dark.svg": render_stats_svg(stats, "dark"),
        "stats-light.svg": render_stats_svg(stats, "light"),
    }

    readme_text = readme_path.read_text(encoding="utf-8")
    readme_text = replace_marker_section(
        readme_text, "PROJECTS", format_repo_table(data.get("repos") or [])
    )
    readme_text = replace_marker_section(
        readme_text, "ACTIVITY", format_activity_feed(data)
    )

    if not dry_run:
        assets_dir.mkdir(parents=True, exist_ok=True)
        for filename, svg_content in svgs.items():
            (assets_dir / filename).write_text(svg_content, encoding="utf-8")
        readme_path.write_text(readme_text, encoding="utf-8")

    return readme_text, svgs


def load_snapshot(snapshot_path: Path) -> dict[str, Any]:
    """Load JSON snapshot (supports raw API JSON or log-prefixed JSON files)."""
    raw = snapshot_path.read_text(encoding="utf-8")
    brace_index = raw.find("{")
    if brace_index == -1:
        raise ValueError(f"No JSON object found in snapshot: {snapshot_path}")
    return json.loads(raw[brace_index:])


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for profile synchronization."""
    parser = argparse.ArgumentParser(description="Sync @na-real GitHub profile README and SVGs.")
    parser.add_argument(
        "--username",
        default=os.environ.get("GITHUB_REPOSITORY_OWNER") or "na-real",
        help="GitHub username to query (default: na-real).",
    )
    parser.add_argument("--readme", type=Path, default=Path("README.md"))
    parser.add_argument("--assets-dir", type=Path, default=Path("assets"))
    parser.add_argument(
        "--snapshot",
        type=Path,
        default=None,
        help="Optional local JSON snapshot path instead of calling the GitHub API.",
    )
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    if args.snapshot:
        data = load_snapshot(args.snapshot)
    else:
        token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        data = fetch_github_data(args.username, token=token)

    update_profile(args.readme, args.assets_dir, data, dry_run=args.dry_run)
    print(f"Successfully updated profile assets for @{args.username}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
