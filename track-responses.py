#!/usr/bin/env python3
"""Report new responses to the manage-sessions proposal and its outreach issues.

Usage: track-responses.py [--json] [--issues FILE] [--state FILE]

Reads the GitHub issues listed in tracked-issues.txt (one `owner/repo#number` per line, `#` starts a
comment), fetches each issue's timeline with `gh`, and prints the events that appeared since the
previous run: comments, references from other issues or pull requests, labels, closing and
reopening. Events by the proposer (the `gh` user) are skipped. Silent when nothing is new.

The first run of an issue records its current events as seen and reports nothing, unless the issue
has events by other people already.

State (the ids of seen events): ~/.local/state/well-known-manage-sessions/seen.json.
Exit 0 on success (whether or not something is new), 1 when an issue cannot be fetched.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
DEFAULT_ISSUES = HERE / "tracked-issues.txt"
DEFAULT_STATE = Path.home() / ".local/state/well-known-manage-sessions/seen.json"
EVENTS = {"commented", "cross-referenced", "labeled", "unlabeled", "closed", "reopened", "renamed"}
REF_RE = re.compile(r"^([\w.-]+/[\w.-]+)#(\d+)$")
SNIPPET = 400


def read_issues(path: Path) -> list[str]:
    issues = []
    for line in path.read_text().splitlines():
        line = line.split(" #", 1)[0].strip()  # a comment is a line starting with # or text after " #"
        if not line or line.startswith("#"):
            continue
        if not REF_RE.match(line):
            raise ValueError(f"{path}: not owner/repo#number: {line!r}")
        issues.append(line)
    return issues


def event_id(event: dict[str, Any]) -> str:
    """A stable id: comments and most events have one; cross-references do not."""
    if event.get("id") is not None:
        return str(event["id"])
    source = (event.get("source") or {}).get("issue") or {}
    return f"xref:{source.get('html_url')}:{event.get('created_at')}"


def actor(event: dict[str, Any]) -> str:
    who = event.get("actor") or event.get("user") or {}
    return who.get("login") or "?"


def describe(issue: str, event: dict[str, Any]) -> dict[str, Any]:
    kind = event.get("event")
    record: dict[str, Any] = {"issue": issue, "event": kind, "actor": actor(event),
                              "at": event.get("created_at"), "url": event.get("html_url")}
    if kind == "commented":
        body = " ".join((event.get("body") or "").split())
        record["text"] = body[:SNIPPET] + ("…" if len(body) > SNIPPET else "")
    elif kind == "cross-referenced":
        source = (event.get("source") or {}).get("issue") or {}
        record["url"] = source.get("html_url")
        record["text"] = source.get("title")
    elif kind in ("labeled", "unlabeled"):
        record["text"] = (event.get("label") or {}).get("name")
    elif kind == "renamed":
        record["text"] = (event.get("rename") or {}).get("to")
    return record


def new_events(issue: str, timeline: list[dict[str, Any]], seen: set[str] | None,
               me: str) -> tuple[list[dict[str, Any]], set[str]]:
    """Events of interest not in seen, by others than me. seen None: first run of this issue."""
    relevant = [e for e in timeline if e.get("event") in EVENTS]
    ids = {event_id(e) for e in relevant}
    fresh = [e for e in relevant if (seen is None or event_id(e) not in seen) and actor(e) != me]
    return [describe(issue, e) for e in fresh], ids | (seen or set())


def gh_json(args: list[str]) -> Any:
    done = subprocess.run(["gh", *args], capture_output=True, text=True, check=True, timeout=120)
    return json.loads(done.stdout)


def fetch_timeline(issue: str) -> list[dict[str, Any]]:
    match = REF_RE.match(issue)
    assert match
    pages = gh_json(["api", "--paginate", "--slurp", f"repos/{match[1]}/issues/{match[2]}/timeline"])
    return [event for page in pages for event in page]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--json", action="store_true", help="print new events as a JSON list")
    parser.add_argument("--issues", type=Path, default=DEFAULT_ISSUES, help="file of owner/repo#number lines")
    parser.add_argument("--state", type=Path, default=DEFAULT_STATE, help="file of seen event ids")
    arguments = parser.parse_args(argv)

    state: dict[str, list[str]] = json.loads(arguments.state.read_text()) if arguments.state.exists() else {}
    me = gh_json(["api", "user"])["login"]
    found: list[dict[str, Any]] = []
    failed = []
    for issue in read_issues(arguments.issues):
        try:
            timeline = fetch_timeline(issue)
        except (subprocess.SubprocessError, ValueError) as error:
            failed.append(f"{issue}: {error}")
            continue
        seen = set(state[issue]) if issue in state else None
        fresh, ids = new_events(issue, timeline, seen, me)
        found += fresh
        state[issue] = sorted(ids)
    arguments.state.parent.mkdir(parents=True, exist_ok=True)
    arguments.state.write_text(json.dumps(state, indent=1, sort_keys=True) + "\n")

    if arguments.json:
        if found:
            print(json.dumps(found, indent=2, ensure_ascii=False))
    else:
        icons = {"commented": "💬", "cross-referenced": "🔗", "labeled": "🏷️", "unlabeled": "🏷️",
                 "closed": "🔒", "reopened": "🔓", "renamed": "✏️"}
        for record in found:
            print(f"{icons.get(record['event'], '•')} {record['issue']} {record['event']} by "
                  f"{record['actor']} at {record['at']}: {record.get('text') or ''} {record.get('url') or ''}".rstrip())
    for message in failed:
        print(f"❌ {message}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
