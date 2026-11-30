"""Rewrite the "Recently shipped" block of README.md from public GitHub activity.

Runs daily in GitHub Actions. Uses only the standard library.
"""
import json
import os
import re
import urllib.request

USER = os.environ.get("PROFILE_USER", "Anasteiro")
LIMIT = 5
README = "README.md"


def fetch(url):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
    })
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def items():
    """Latest release or commit per public repo, newest first."""
    found = []
    repos = fetch(f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=10")
    for r in repos:
        name = r["name"]
        if name.lower() == USER.lower() or r.get("fork"):
            continue
        try:
            rel = fetch(f"https://api.github.com/repos/{USER}/{name}/releases/latest")
            found.append((rel["published_at"], f"Released **{rel['name'] or rel['tag_name']}** in [{name}]({rel['html_url']})"))
        except Exception:
            pass
        try:
            c = fetch(f"https://api.github.com/repos/{USER}/{name}/commits?per_page=1")[0]
            msg = c["commit"]["message"].splitlines()[0][:90]
            found.append((c["commit"]["committer"]["date"], f"[{name}]({r['html_url']}): {msg}"))
        except Exception:
            pass
    found.sort(reverse=True)
    return [f"- `{d[:10]}` {t}" for d, t in found[:LIMIT]]


def main():
    lines = items() or ["- Nothing public this month."]
    src = open(README, encoding="utf-8").read()
    new = re.sub(r"(<!-- RECENT:START -->).*?(<!-- RECENT:END -->)",
                 lambda m: m.group(1) + "\n" + "\n".join(lines) + "\n" + m.group(2),
                 src, flags=re.S)
    if new != src:
        open(README, "w", encoding="utf-8").write(new)


if __name__ == "__main__":
    main()
