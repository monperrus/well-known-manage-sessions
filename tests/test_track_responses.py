"""Offline checks of track-responses.py: parsing the issue list and selecting new events."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
spec = importlib.util.spec_from_file_location("track_responses", ROOT / "track-responses.py")
assert spec and spec.loader
tr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tr)

ISSUE = "WICG/proposals#327"
COMMENT_ME = {"id": 1, "event": "commented", "user": {"login": "me"}, "body": "bump"}
COMMENT_OTHER = {"id": 2, "event": "commented", "user": {"login": "alice"}, "body": "Interested!",
                 "created_at": "2026-12-20T10:00:00Z", "html_url": "https://github.com/x#c2"}
XREF = {"event": "cross-referenced", "actor": {"login": "bob"}, "created_at": "2026-12-21T10:00:00Z",
        "source": {"issue": {"html_url": "https://github.com/mozilla/standards-positions/issues/9",
                             "title": "manage-sessions"}}}
SUBSCRIBED = {"id": 3, "event": "subscribed", "actor": {"login": "carol"}}


def test_read_issues_skips_comments(tmp_path: Path) -> None:
    path = tmp_path / "issues.txt"
    path.write_text("# header\n\nWICG/proposals#327  # the proposal\nmozilla/standards-positions#9\n")
    assert tr.read_issues(path) == ["WICG/proposals#327", "mozilla/standards-positions#9"]


def test_read_issues_rejects_garbage(tmp_path: Path) -> None:
    path = tmp_path / "issues.txt"
    path.write_text("https://github.com/WICG/proposals/issues/327\n")
    with pytest.raises(ValueError):
        tr.read_issues(path)


def test_first_run_reports_others_and_records_everything() -> None:
    fresh, ids = tr.new_events(ISSUE, [COMMENT_ME, COMMENT_OTHER, SUBSCRIBED], None, "me")
    assert [r["actor"] for r in fresh] == ["alice"]
    assert fresh[0]["text"] == "Interested!"
    assert ids == {"1", "2"}  # subscribed is not an event of interest


def test_seen_events_are_silent() -> None:
    fresh, ids = tr.new_events(ISSUE, [COMMENT_ME, COMMENT_OTHER], {"1", "2"}, "me")
    assert fresh == [] and ids == {"1", "2"}


def test_cross_reference_without_id_is_reported_once() -> None:
    fresh, ids = tr.new_events(ISSUE, [COMMENT_OTHER, XREF], {"2"}, "me")
    assert [(r["event"], r["url"]) for r in fresh] == [
        ("cross-referenced", "https://github.com/mozilla/standards-positions/issues/9")]
    again, _ = tr.new_events(ISSUE, [COMMENT_OTHER, XREF], ids, "me")
    assert again == []


def test_long_comment_is_truncated() -> None:
    long = {**COMMENT_OTHER, "body": "word " * 200}
    fresh, _ = tr.new_events(ISSUE, [long], set(), "me")
    assert len(fresh[0]["text"]) <= tr.SNIPPET + 1 and fresh[0]["text"].endswith("…")
