"""Ask CodeRabbit to review main in the standing pull request, main into coderabbit-base.

CodeRabbit starts no review by itself in a public repository with fewer than 10 stars, and its plan limits the reviews
per hour. So a push asks for one, and a scheduled run asks again while the newest commit has none, for DAYS at most.
"""
from datetime import datetime, timedelta, timezone
import json
import os
import subprocess
import sys

BASE, APP, ASKER = "coderabbit-base", "coderabbiteu", "github-actions[bot]"
COMMAND = "@coderabbitai review"        # CodeRabbit runs a command only when it is the whole comment
DAYS = 2


def api(path, *args):
    out = subprocess.run(["gh", "api", path, *args], check=True, capture_output=True, text=True, timeout=60).stdout
    return json.loads(out) if out.strip() else None


def state(checks, committed, now):
    """'reviewed', 'running', 'old' or 'ask' for one commit and the checks on it."""
    runs = [run for run in checks if run["app"]["slug"] == APP]
    if any(run["conclusion"] == "success" for run in runs):
        return "reviewed"
    if any(run["status"] != "completed" for run in runs):
        return "running"
    return "old" if now - committed > timedelta(days=DAYS) else "ask"


def main():
    repo = os.environ["GITHUB_REPOSITORY"]
    owner = repo.split("/")[0]
    pulls = api(f"repos/{repo}/pulls?state=open&base={BASE}&head={owner}:main")
    if not pulls:
        print(f"::error::The standing pull request of main into {BASE} is not open, so nothing is reviewed.")
        return 1
    number, head = pulls[0]["number"], pulls[0]["head"]["sha"]
    committed = datetime.fromisoformat(api(f"repos/{repo}/commits/{head}")["commit"]["committer"]["date"])
    checks = api(f"repos/{repo}/commits/{head}/check-runs?per_page=100")["check_runs"]
    found = state(checks, committed, datetime.now(timezone.utc))
    print(f"pull request {number}, commit {head[:7]}: {found}")
    if found != "ask":
        return 0
    comments = api(f"repos/{repo}/issues/{number}/comments?per_page=100")
    for comment in comments:            # one request at a time stands in the conversation
        if comment["user"]["login"] == ASKER and comment["body"].strip() == COMMAND:
            api(f"repos/{repo}/issues/comments/{comment['id']}", "--method", "DELETE")
    api(f"repos/{repo}/issues/{number}/comments", "--method", "POST", "-f", f"body={COMMAND}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
