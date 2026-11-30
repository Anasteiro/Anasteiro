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
    seen, out = set(), []
    for ev in fetch(f"https://api.github.com/users/{USER}/events/public?per_page=100"):
        repo = ev["repo"]["name"]
        if repo.lower() == f"{USER}/{USER}".lower():
            continue
        day = ev["created_at"][:10]
        if ev["type"] == "ReleaseEvent" and ev["payload"]["action"] == "published":
            rel = ev["payload"]["release"]
            key = ("rel", repo, rel["tag_name"])
            text = f"Released **{rel['name'] or rel['tag_name']}** in [{repo.split('/')[1]}]({rel['html_url']})"
        elif ev["type"] == "PushEvent" and ev["payload"].get("commits"):
            msg = ev["payload"]["commits"][-1]["message"].splitlines()[0][:90]
            key = ("push", repo, msg)
            text = f"[{repo.split('/')[1]}](https://github.com/{repo}): {msg}"
        elif ev["type"] == "PullRequestEvent" and ev["payload"]["action"] == "closed" and ev["payload"]["pull_request"].get("merged"):
            pr = ev["payload"]["pull_request"]
            key = ("pr", pr["html_url"])
            text = f"Merged PR [{pr['title'][:80]}]({pr['html_url']}) in {repo}"
        else:
            continue
        if key in seen:
            continue
        seen.add(key)
        out.append(f"- `{day}` {text}")
        if len(out) == LIMIT:
            break
    return out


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
