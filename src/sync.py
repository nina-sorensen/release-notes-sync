#!/usr/bin/env python3
"""Pull release-issue titles into CHANGELOG entries."""
import json
import urllib.request


def fetch_issues(owner, repo, label="release"):
    url = f"https://api.github.com/repos/{owner}/{repo}/issues?labels={label}&state=closed"
    with urllib.request.urlopen(url) as r:
        return json.load(r)


def entries(issues):
    return [f"- {i['title']} (#{i['number']})" for i in issues]


if __name__ == "__main__":
    print("\n".join(entries(fetch_issues("nina-sorensen", "release notes-sync"))))
