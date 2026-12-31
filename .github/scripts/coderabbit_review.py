"""Ask CodeRabbit to review main in the standing pull request, main into coderabbit-base.

CodeRabbit starts no review by itself in a public repository with fewer than 10 stars, and its plan limits the reviews
per hour. So a push asks for one, and a scheduled run asks again while the newest commit has none and is younger than DAYS.
CodeRabbit ignores a command from github-actions[bot], so the comment is written with the owner's token: it stands in the
environment "coderabbit" of this repository, reaches pull requests of this repository only, and is used for nothing else.
"""
from datetime import datetime, timedelta, timezone
import json
import os
import subprocess
import sys

BASE, APP, SECRET = "coderabbit-base", "coderabbiteu", "CODERABBIT_REVIEW_TOKEN"
COMMAND = "@coderabbitai review"        # CodeRabbit runs a command only when it is the whole comment
DAYS = 2


def api(path, *args, token=None):
    env = {**os.environ, "GH_TOKEN": token} if token else None
    out = subprocess.run(["gh", "api", path, *args], check=True, stdout=subprocess.PIPE, text=True, timeout=60, env=env).stdout
    return json.loads(out) if out.strip() else None


def state(checks, committed, now):
    """'reviewed', 'running', 'old' or 'ask' for one commit and the checks on it."""
    runs = [run for run in checks if (run["app"] or {}).get("slug") == APP]
    if any(run["conclusion"] == "success" for run in runs):
        return "reviewed"
    if any(run["status"] != "completed" for run in runs):
        return "running"
    return "old" if now - committed > timedelta(days=DAYS) else "ask"


def main():
    token = os.environ.pop(SECRET, None)        # out of the environment: only the command that writes gets it
    repo = os.environ["GITHUB_REPOSITORY"]
    owner = repo.split("/")[0]
    pulls = api(f"repos/{repo}/pulls?state=open&base={BASE}&head={owner}:main")
    if not pulls:
        print(f"::error::The standing pull request of main into {BASE} is not open, so nothing is reviewed.")
        return 1
    number, head = pulls[0]["number"], pulls[0]["head"]["sha"]
    now = committed = datetime.now(timezone.utc)
    if os.environ["GITHUB_EVENT_NAME"] == "schedule":       # a push asks for its commit however old the commit is
        committed = datetime.fromisoformat(api(f"repos/{repo}/commits/{head}")["commit"]["committer"]["date"])
    checks = api(f"repos/{repo}/commits/{head}/check-runs?per_page=100")["check_runs"]
    found = state(checks, committed, now)
    print(f"pull request {number}, commit {head[:7]}: {found}")
    if found != "ask":
        return 0
    if not token:
        print(f"::error::The secret {SECRET} is missing in the environment coderabbit, so CodeRabbit cannot be asked.")
        return 1
    api(f"repos/{repo}/issues/{number}/comments", "--method", "POST", "-f", f"body={COMMAND}", token=token)
    return 0


if __name__ == "__main__":
    sys.exit(main())
