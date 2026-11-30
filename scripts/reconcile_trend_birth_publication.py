#!/usr/bin/env python3
"""Idempotent infrastructure-only reconciliation of the production Trend Birth branch.

Reads the active, fully verified Unified Pages publication. Reserves one explicit
publisher dispatch per exact activation before sending it. Review/Kell builds,
Vercel, and Telegram retain their own gates.
"""
from __future__ import annotations

import base64
import datetime as dt
import json
import os
import re
import sys
import urllib.parse
import urllib.request

from refresh_review_publication import read_target

UPSTREAM = "Garrincha077/StockScout-Unified"
REPO = "Garrincha077/StockScout-Trend-Birth"
BRANCH = "feature/unified-review-grid-lab"
TRIGGER_PATH = "lab/refresh-trigger.txt"
PUB_PATH = "lab/data/publication.json"
PUBLISHER_WORKFLOW = "unified-review-grid-lab.yml"
API = "https://api.github.com"
RUN_PATTERN = re.compile(r"^(\d{4}-\d{2}-\d{2})-eod-(\d+)-(\d+)$")
TOKEN = os.environ.get("GH_TOKEN", "")


def json_request(url: str, *, authenticated: bool = False,
                 method: str = "GET", data: dict | None = None) -> dict:
    headers = {"Accept": "application/vnd.github+json",
               "User-Agent": "TrendBirth-Daily-Reconciler",
               "Cache-Control": "no-cache"}
    if authenticated:
        if not TOKEN:
            raise RuntimeError("GH_TOKEN is required for same-repo operations")
        headers["Authorization"] = "Bearer " + TOKEN
    payload = json.dumps(data).encode() if data is not None else None
    if payload is not None:
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(url, data=payload, headers=headers, method=method)
    with urllib.request.urlopen(request, timeout=35) as response:
        return json.load(response)


def github(path: str, *, method: str = "GET", data: dict | None = None) -> dict:
    return json_request(API + path, authenticated=True, method=method, data=data)


def contents(path: str) -> tuple[str, str]:
    endpoint = f"/repos/{REPO}/contents/{path}?ref={urllib.parse.quote(BRANCH, safe='')}"
    data = github(endpoint)
    if data.get("encoding") != "base64" or not data.get("sha"):
        raise RuntimeError("Unexpected GitHub contents response: " + path)
    return base64.b64decode(data["content"]).decode("utf-8"), data["sha"]


def verify_unified() -> dict:
    # Reuse the sole refresher's completed-session and all-mode hash checks.
    target = read_target()
    session, run_id = target["sessionDate"], target["runId"]
    match = RUN_PATTERN.fullmatch(run_id)
    if not match or match.group(1) != session:
        raise RuntimeError(f"Invalid Unified EOD identity: {session} {run_id}")
    run_number = int(match.group(2))
    attempt = int(match.group(3))
    # Use the workflow token for Actions API reads; anonymous API requests hit 60/hour limits.
    run = github(f"/repos/{UPSTREAM}/actions/runs/{run_number}")
    if (run.get("status"), run.get("conclusion"), run.get("head_branch"), run.get("run_attempt")) != (
            "completed", "success", "main", attempt):
        raise RuntimeError(f"Upstream EOD run is not complete and successful: {run.get('html_url')}")
    jobs_data = github(f"/repos/{UPSTREAM}/actions/runs/{run_number}/attempts/{attempt}/jobs?per_page=100")
    jobs = {job["name"]: job for job in jobs_data.get("jobs", [])}
    for name, step in (
        ("deploy-pages / smoke", "Verify exact remote run and every mode hash"),
        ("verify-notify", "Deliver five resumable Telegram series"),
    ):
        job = jobs.get(name)
        if not job or job.get("conclusion") != "success":
            raise RuntimeError(f"Upstream {name} not SUCCESS in EOD {run_number}")
        if not any(s.get("name") == step and s.get("conclusion") == "success"
                   for s in job.get("steps", [])):
            raise RuntimeError(f"Upstream {name}/{step} not SUCCESS in EOD {run_number}")
    return target


def previous_request(existing: str, target: dict) -> str | None:
    """Recognize both historical marker forms and exact activation reservations."""
    for line in existing.splitlines():
        parts = line.split()
        if len(parts) < 3 or parts[0] != "unified-recovery":
            continue
        fields = dict(part.split("=", 1) for part in parts[2:] if "=" in part)
        if fields.get("session") != target["sessionDate"]:
            continue
        if not fields.get("activation"):
            # Both `session=DATE` and `session=DATE source-run=ID` were used.
            return "legacy session-only request"
        if fields["activation"] != target["runId"]:
            continue
        if not fields.get("manifest"):
            return "legacy activation without a manifest digest"
        if fields["manifest"] == target["unifiedManifestSha256"]:
            return "exact activation has a pending or prior dispatch"
    return None


def dispatch_publisher() -> None:
    """Dispatch the existing publisher; a GITHUB_TOKEN push cannot trigger it."""
    if not TOKEN:
        raise RuntimeError("GH_TOKEN required for Review Lab dispatch")
    endpoint = f"{API}/repos/{REPO}/actions/workflows/{PUBLISHER_WORKFLOW}/dispatches"
    payload = json.dumps({"ref": BRANCH}).encode("utf-8")
    request = urllib.request.Request(
        endpoint, data=payload, method="POST",
        headers={"Accept": "application/vnd.github+json",
                 "Authorization": "Bearer " + TOKEN,
                 "Content-Type": "application/json",
                 "User-Agent": "TrendBirth-Daily-Reconciler"})
    with urllib.request.urlopen(request, timeout=35) as response:
        if response.status != 204:
            raise RuntimeError(f"Review Lab dispatch returned HTTP {response.status}")


def reconcile() -> None:
    target = verify_unified()
    session, run_id = target["sessionDate"], target["runId"]
    manifest = target["unifiedManifestSha256"]
    pub_text, _ = contents(PUB_PATH)
    pub = json.loads(pub_text)
    if all(pub.get(key) == value for key, value in target.items()):
        print(f"CURRENT: Review production publication already matches Unified {session} / {run_id}")
        return
    if str(pub.get("sessionDate", "")) > session:
        raise RuntimeError("Refusing to roll back a newer Trend Birth publication")
    before = RUN_PATTERN.fullmatch(str(pub.get("runId") or ""))
    after = RUN_PATTERN.fullmatch(run_id)
    if (pub.get("sessionDate") == session and before and after and
            tuple(map(int, before.groups()[1:])) > tuple(map(int, after.groups()[1:]))):
        raise RuntimeError("Refusing to roll back a newer Unified run or attempt")

    runs = github(
        f"/repos/{REPO}/actions/workflows/{PUBLISHER_WORKFLOW}/runs"
        f"?branch={urllib.parse.quote(BRANCH, safe='')}&per_page=100"
    ).get("workflow_runs", [])
    active_runs = [r for r in runs if r.get("status") != "completed"
                   and r.get("head_branch") == BRANCH]
    if active_runs:
        print("IN_PROGRESS: existing Review Lab; no duplicate dispatch: " +
              ", ".join(str(r.get("html_url")) for r in active_runs))
        return

    existing, sha = contents(TRIGGER_PATH)
    previous = previous_request(existing, target)
    if previous:
        recent = next((r for r in runs if r.get("name") == "Unified Review Grid Lab"), None)
        raise RuntimeError(
            f"BLOCKED: unresolved Review for {run_id}: {previous}. "
            f"Investigate {recent.get('html_url') if recent else 'Review Lab runs'}; no blind redispatch."
        )
    if verify_unified() != target:
        raise RuntimeError("Unified activation changed during reconciliation")

    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    # Reserve before POST. A crash or ambiguous response must not cause a retry.
    # Keep this single branch write before the publisher starts; a later write
    # could race its publication commit. A matching publication resolves it.
    new_line = (f"unified-recovery {now} session={session} activation={run_id} "
                f"manifest={manifest} dispatch=pending")
    new_content = existing.rstrip("\n") + "\n" + new_line + "\n"
    result = github(f"/repos/{REPO}/contents/{TRIGGER_PATH}", method="PUT", data={
        "message": f"ops: reconcile verified Unified activation {run_id} into Trend Birth",
        "content": base64.b64encode(new_content.encode("utf-8")).decode("ascii"),
        "sha": sha,
        "branch": BRANCH,
    })
    try:
        dispatch_publisher()
    except Exception as exc:
        raise RuntimeError(
            f"BLOCKED: publisher dispatch failed or is ambiguous for {run_id}; "
            f"pending reservation retained in {result['commit']['sha']}; inspect runs before retrying"
        ) from exc
    print(f"DISPATCHED: {session} / {run_id}; trigger commit {result['commit']['sha']}")
    print("Review Lab must finish successfully; reconciler sends no alerts.")


if __name__ == "__main__":
    try:
        reconcile()
    except Exception as exc:
        print(f"ATTENTION: {exc}", file=sys.stderr)
        raise

