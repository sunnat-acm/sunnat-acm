#!/usr/bin/env python3
"""Generate accurate self-hosted GitHub profile statistics and activity SVGs."""

import argparse
import datetime as dt
import html
import json
import math
import os
import urllib.request
from pathlib import Path

LOGIN = "sunnat-acm"
API = "https://api.github.com"
COLORS = ("#161b22", "#344a31", "#4d683c", "#698b4d", "#8aac62")


def fetch_json(url):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "sunnat-acm-profile-cards",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.load(response)


def collect_data(login=LOGIN, fetch=fetch_json):
    profile = fetch(f"{API}/users/{login}")
    repos = []
    page = 1
    while True:
        batch = fetch(
            f"{API}/users/{login}/repos?type=owner&per_page=100&page={page}"
        )
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    events = []
    for page in range(1, 4):
        batch = fetch(f"{API}/users/{login}/events/public?per_page=100&page={page}")
        events.extend(batch)
        if len(batch) < 100:
            break
    return profile, repos, events


def stats_svg(profile, repos):
    stars = sum(int(repo.get("stargazers_count", 0)) for repo in repos)
    metrics = (
        ("PUBLIC REPOSITORIES", str(int(profile["public_repos"]))),
        ("PUBLIC REPOSITORY STARS", str(stars)),
        ("FOLLOWERS", str(int(profile["followers"]))),
    )
    cards = []
    for index, (label, value) in enumerate(metrics):
        x = 26 + index * 294
        cards.append(
            f'<g transform="translate({x} 54)">'
            '<rect width="270" height="92" rx="12" fill="#161b22" stroke="#30363d"/>'
            f'<text x="20" y="35" fill="#9da7b3" font-size="12" font-weight="600">{html.escape(label)}</text>'
            f'<text x="20" y="73" fill="#b6d38e" font-size="30" font-weight="700">{html.escape(value)}</text>'
            "</g>"
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="920" height="176" '
        'viewBox="0 0 920 176" role="img" aria-labelledby="title desc">'
        '<title id="title">Live GitHub profile statistics</title>'
        '<desc id="desc">Public repositories, stars across owned public repositories, and followers from the GitHub REST API.</desc>'
        '<rect width="920" height="176" rx="14" fill="#0d1117"/>'
        '<text x="26" y="31" fill="#f0f6fc" font-family="Inter,Segoe UI,Arial,sans-serif" '
        'font-size="15" font-weight="700">GITHUB PROFILE SNAPSHOT</text>'
        '<g font-family="Inter,Segoe UI,Arial,sans-serif">'
        + "".join(cards)
        + "</g></svg>"
    )


def activity_svg(events, today=None):
    today = today or dt.datetime.now(dt.timezone.utc).date()
    start = today - dt.timedelta(days=89)
    grid_start = start - dt.timedelta(days=start.weekday())
    counts = {}
    for event in events:
        timestamp = event.get("created_at")
        if not timestamp:
            continue
        try:
            date = dt.datetime.fromisoformat(timestamp.replace("Z", "+00:00")).date()
        except ValueError:
            continue
        if start <= date <= today:
            counts[date] = counts.get(date, 0) + 1

    max_count = max(counts.values(), default=0)
    cells = []
    weeks = math.ceil(((today - grid_start).days + 1) / 7)
    for week in range(weeks):
        for weekday in range(7):
            date = grid_start + dt.timedelta(days=week * 7 + weekday)
            if date < start or date > today:
                continue
            count = counts.get(date, 0)
            level = 0 if count == 0 else min(4, math.ceil(count * 4 / max_count))
            x = 112 + week * 18
            y = 82 + weekday * 19
            title = html.escape(f"{date.isoformat()}: {count} public event(s)")
            cells.append(
                f'<rect x="{x}" y="{y}" width="12" height="12" rx="3" '
                f'fill="{COLORS[level]}"><title>{title}</title></rect>'
            )
    label = (
        f"{sum(counts.values())} public events in the last 90 days"
        if counts
        else "No public events returned by the GitHub API in the last 90 days"
    )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="920" height="252" '
        'viewBox="0 0 920 252" role="img" aria-labelledby="title desc">'
        '<title id="title">Recent public GitHub activity</title>'
        '<desc id="desc">A day-by-day visualization of events returned by the GitHub public events API for the last 90 days. '
        "It is not a count of all GitHub contributions.</desc>"
        '<rect width="920" height="252" rx="14" fill="#0d1117"/>'
        '<text x="28" y="35" fill="#f0f6fc" font-family="Inter,Segoe UI,Arial,sans-serif" '
        'font-size="15" font-weight="700">PUBLIC ACTIVITY · LAST 90 DAYS</text>'
        '<text x="28" y="57" fill="#9da7b3" font-family="Inter,Segoe UI,Arial,sans-serif" '
        f'font-size="12">{html.escape(label)} · GitHub public events API</text>'
        '<g font-family="Inter,Segoe UI,Arial,sans-serif" font-size="10" fill="#9da7b3">'
        '<text x="28" y="91">Mon</text><text x="28" y="129">Wed</text><text x="28" y="167">Fri</text>'
        "</g>"
        + "".join(cells)
        + '<g font-family="Inter,Segoe UI,Arial,sans-serif" font-size="10" fill="#9da7b3">'
        '<text x="700" y="226">Less</text>'
        + "".join(
            f'<rect x="{733 + index * 18}" y="215" width="12" height="12" rx="3" fill="{color}"/>'
            for index, color in enumerate(COLORS)
        )
        + '<text x="832" y="226">More</text></g></svg>'
    )


def load_fixture(data_dir):
    root = Path(data_dir)
    return tuple(
        json.loads((root / filename).read_text(encoding="utf-8"))
        for filename in ("profile.json", "repos.json", "events.json")
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("assets"))
    parser.add_argument(
        "--data-dir",
        type=Path,
        help="Use profile.json, repos.json, and events.json instead of GitHub API calls",
    )
    args = parser.parse_args()
    profile, repos, events = (
        load_fixture(args.data_dir)
        if args.data_dir
        else collect_data()
    )
    if not isinstance(profile.get("public_repos"), int) or not isinstance(
        profile.get("followers"), int
    ):
        parser.error("GitHub profile response is missing numeric public_repos/followers")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "stats.svg").write_text(stats_svg(profile, repos), encoding="utf-8")
    (args.output_dir / "activity.svg").write_text(
        activity_svg(events), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
