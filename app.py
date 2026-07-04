"""
GitHub Profile Analyzer
A Flask application that pulls public data from the GitHub REST API for any
username and produces an at-a-glance analysis: repo stats, star/fork totals,
top languages, and most-starred repositories.
"""
import os
from collections import Counter
from datetime import datetime

import requests
from flask import Flask, render_template, request

app = Flask(__name__)

API_BASE = "https://api.github.com"
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")  # optional, raises rate limit from 60 -> 5000/hr


def gh_headers():
    headers = {"Accept": "application/vnd.github+json"}
    if GITHUB_TOKEN:
        headers["Authorization"] = f"token {GITHUB_TOKEN}"
    return headers


def gh_get(path, params=None):
    try:
        resp = requests.get(f"{API_BASE}{path}", headers=gh_headers(), params=params, timeout=8)
        if resp.status_code == 404:
            return None, "User not found"
        if resp.status_code == 403:
            return None, "GitHub API rate limit exceeded. Try again later or set a GITHUB_TOKEN."
        resp.raise_for_status()
        return resp.json(), None
    except requests.RequestException as exc:
        return None, f"Network error: {exc}"


def fetch_all_repos(username):
    repos = []
    page = 1
    while True:
        data, error = gh_get(f"/users/{username}/repos", {"per_page": 100, "page": page, "type": "owner"})
        if error or not data:
            break
        repos.extend(data)
        if len(data) < 100:
            break
        page += 1
    return repos


def analyze(username):
    profile, error = gh_get(f"/users/{username}")
    if error:
        return None, error

    repos = fetch_all_repos(username)

    total_stars = sum(r.get("stargazers_count", 0) for r in repos)
    total_forks = sum(r.get("forks_count", 0) for r in repos)
    total_watchers = sum(r.get("watchers_count", 0) for r in repos)

    language_counts = Counter(r["language"] for r in repos if r.get("language"))
    top_languages = language_counts.most_common(8)
    total_lang_repos = sum(language_counts.values()) or 1
    language_breakdown = [
        {"name": lang, "count": count, "pct": round(count / total_lang_repos * 100, 1)}
        for lang, count in top_languages
    ]

    top_repos = sorted(repos, key=lambda r: r.get("stargazers_count", 0), reverse=True)[:6]

    created = datetime.strptime(profile["created_at"], "%Y-%m-%dT%H:%M:%SZ")
    account_age_years = round((datetime.utcnow() - created).days / 365.25, 1)

    stats = {
        "profile": profile,
        "repo_count": len(repos),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "total_watchers": total_watchers,
        "language_breakdown": language_breakdown,
        "top_repos": top_repos,
        "account_age_years": account_age_years,
    }
    return stats, None


@app.route("/")
def index():
    username = request.args.get("username", "").strip()
    stats, error = (None, None)
    if username:
        stats, error = analyze(username)
    return render_template("index.html", stats=stats, error=error, username=username)


if __name__ == "__main__":
    app.run(debug=True, port=5003)
