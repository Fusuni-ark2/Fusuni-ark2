#!/usr/bin/env python3
"""Generate GitHub profile SVG cards using the GitHub REST API."""
import json
import os
import urllib.request
import urllib.error
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape

USERNAME = os.environ.get("GITHUB_USERNAME", "Fusuni-ark2")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT = Path("profile")
OUT.mkdir(parents=True, exist_ok=True)

BG, BORDER = "#0B1120", "#263A59"
TEXT, MUTED, ACCENT = "#E2E8F0", "#9FB2CC", "#93C5FD"


def api_json(url):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "snow-moon-profile-generator",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def make_card(title, rows, height):
    lines = []
    y = 96
    for label, value in rows:
        lines.append(
            '<text x="40" y="' + str(y) + '" fill="' + MUTED +
            '" font-size="17">' + escape(str(label)) + '</text>'
            '<text x="860" y="' + str(y) + '" text-anchor="end" fill="' +
            TEXT + '" font-size="18" font-weight="700">' +
            escape(str(value)) + '</text>'
        )
        y += 38
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="' +
        str(height) + '" viewBox="0 0 900 ' + str(height) + '">'
        '<rect x="1" y="1" width="898" height="' + str(height - 2) +
        '" rx="14" fill="' + BG + '" stroke="' + BORDER + '"/>'
        '<text x="40" y="52" fill="' + ACCENT +
        '" font-family="Segoe UI,Arial,sans-serif" font-size="24" '
        'font-weight="700">' + escape(title) + '</text>'
        '<path d="M40 68H860" stroke="' + BORDER + '"/>'
        + ''.join(lines) + '</svg>'
    )


def main():
    user = api_json("https://api.github.com/users/" + USERNAME)
    repos = api_json(
        "https://api.github.com/users/" + USERNAME +
        "/repos?per_page=100&sort=updated"
    )
    owned = [repo for repo in repos if not repo.get("fork", False)]
    stars = sum(repo.get("stargazers_count", 0) for repo in owned)
    forks = sum(repo.get("forks_count", 0) for repo in owned)

    stats = [
        ("Public repositories", user.get("public_repos", 0)),
        ("Followers", user.get("followers", 0)),
        ("Following", user.get("following", 0)),
        ("Stars on non-fork repositories", stars),
        ("Forks on non-fork repositories", forks),
    ]
    (OUT / "stats.svg").write_text(
        make_card("GitHub Overview", stats, 270), encoding="utf-8"
    )

    totals = Counter()
    for repo in owned[:30]:
        try:
            languages = api_json(repo["languages_url"])
            totals.update(languages)
        except (urllib.error.URLError, KeyError, json.JSONDecodeError):
            continue

    top = totals.most_common(6)
    if top:
        total_bytes = sum(totals.values()) or 1
        rows = [(name, "{:.1f}%".format(amount * 100 / total_bytes))
                for name, amount in top]
    else:
        rows = [("No language data yet", "Add code to public repositories")]

    height = max(130, 90 + len(rows) * 38)
    (OUT / "top-langs.svg").write_text(
        make_card("Most Used Languages (repository bytes)", rows, height),
        encoding="utf-8"
    )


if __name__ == "__main__":
    main()
