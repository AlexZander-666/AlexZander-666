"""Build a public-only repository index for the profile and the interactive sky."""

import json
import os
import re
import time
from http.client import IncompleteRead
from urllib.request import Request, urlopen

OWNER = "AlexZander-666"
PER_PAGE = 100

# Topic matches take priority over heuristics, e.g. an ML paper written in TeX.
TOPICS = {
    "math": {"algebraic-combinatorics", "lean4", "mathematics", "number-theory"},
    "skills": {"codex-skill", "agent-skills", "claude-skills", "academic-writing"},
    "ml": {"deep-learning", "machine-learning", "computer-vision", "gnn"},
    "apps": {"llm-application", "ai-agent", "llm", "rag"},
    "tools": {"tools", "coursework"},
}


def category(repo):
    if repo["fork"]:
        return "forks"
    topics = set(repo.get("topics") or [])
    for key, tags in TOPICS.items():
        if topics & tags:
            return key

    words = set(re.split(r"[-_.]+", repo["name"].lower()))
    if repo["language"] == "Lean" or words & {"math", "lean4", "hurwitz", "cyclotomic"}:
        return "math"
    if words & {"skill", "skills", "codex"}:
        return "skills"
    if words & {"gnn", "cnn", "phycl", "pytorch"}:
        return "ml"
    if words & {"agent", "agents", "llm", "rag"}:
        return "apps"
    return "tools"


def _get(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-catalog"}
    token = os.getenv("GH_TOKEN") or os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = Request(f"https://api.github.com/users/{OWNER}{path}", headers=headers)
    for attempt in range(3):
        try:
            with urlopen(request, timeout=30) as response:
                return json.load(response)
        except (OSError, IncompleteRead, json.JSONDecodeError):
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)


def fetch() -> list[dict]:
    """Fail before publishing if GitHub returns an empty or incomplete catalog."""
    expected = _get("")["public_repos"]
    repos = {}
    for page in range(1, expected // PER_PAGE + 2):
        batch = _get(f"/repos?type=owner&per_page={PER_PAGE}&page={page}&sort=full_name")
        for repo in batch:
            if (repo.get("private") is not False or repo.get("visibility") != "public"
                    or repo["owner"]["login"].casefold() != OWNER.casefold()):
                continue
            repos[repo["id"]] = repo
        if len(batch) < PER_PAGE:
            break
    if not expected or len(repos) != expected:
        raise ValueError(f"Expected {expected} public repositories, got {len(repos)}")

    rows = [
        {
            "id": repo["id"],
            "name": repo["name"],
            "description": repo["description"] or "",
            "language": repo["language"] or "",
            "stars": repo["stargazers_count"],
            "pushed": repo["pushed_at"] or repo["created_at"],
            "category": category(repo),
        }
        for repo in repos.values() if repo["name"].casefold() != OWNER.casefold()
    ]
    if not rows:
        raise ValueError("Empty project catalog")
    return sorted(rows, key=lambda row: (row["pushed"], row["id"]), reverse=True)
