# GitHub Profile Analyzer

A Flask web app that analyzes any public GitHub profile using the GitHub REST
API — surfacing repo counts, star/fork totals, top programming languages, and
the most-starred repositories, all in one dashboard.

## Features

- Look up any public GitHub username
- Profile summary: avatar, bio, location, company, account age
- Aggregate stats: public repos, followers, following, total stars, total forks
- Top languages used across all repos, visualized as percentage bars
- Top 6 repositories ranked by star count, linking straight to GitHub
- Graceful handling of invalid usernames and API rate limits

## Tech Stack

- **Backend:** Python, Flask
- **External API:** GitHub REST API v3
- **Frontend:** Jinja2 templates, vanilla CSS

## Getting Started

```bash
git clone https://github.com/Reshika2004/github-profile-analyzer.git
cd github-profile-analyzer

python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

pip install -r requirements.txt
python app.py
```

Visit `http://127.0.0.1:5003` in your browser and enter any GitHub username.

### Optional: raise the API rate limit

The GitHub API allows 60 unauthenticated requests/hour, which is enough for
casual use. To raise this to 5,000/hour, generate a
[Personal Access Token](https://github.com/settings/tokens) and set it as an
environment variable before running:

```bash
export GITHUB_TOKEN=your_token_here   # Windows: set GITHUB_TOKEN=your_token_here
python app.py
```

## Project Structure

```
github-profile-analyzer/
├── app.py                 # Flask app and GitHub API integration
├── requirements.txt
├── templates/
│   ├── base.html
│   └── index.html
└── static/
    └── style.css
```

## Possible Extensions

- Contribution graph / commit activity chart
- Compare two profiles side by side
- Organization-level analysis
- Caching to reduce API calls for repeat lookups

## License

MIT
