#!/usr/bin/env python3
"""Validate the editable, public event catalog without third-party packages."""
import json
import re
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

DATA = Path(__file__).resolve().parents[1] / "prototype" / "content" / "events.json"
SCHEMA = DATA.with_name("events.schema.json")
ALLOWED = {"id", "title", "startAt", "timezone", "status", "place", "detailsUrl"}


def validate_event(event):
    if not isinstance(event, dict) or set(event) - ALLOWED:
        return False
    if not re.fullmatch(r"[a-z0-9-]+", event.get("id", "")):
        return False
    if not isinstance(event.get("title"), str) or not event["title"].strip():
        return False
    if event.get("timezone") != "Europe/Prague":
        return False
    if event.get("status") not in {"draft", "published", "cancelled"}:
        return False
    if not isinstance(event.get("startAt"), str):
        return False
    try:
        date = datetime.fromisoformat(event["startAt"].replace("Z", "+00:00"))
    except ValueError:
        return False
    if date.tzinfo is None:
        return False
    if "place" in event and (not isinstance(event["place"], str) or not event["place"].strip()):
        return False
    if "detailsUrl" in event:
        url = urlparse(event["detailsUrl"])
        if url.scheme != "https" or not url.netloc:
            return False
    return True


def main():
    events = json.loads(DATA.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    schema_fields = set(schema["items"]["properties"])
    if schema_fields != ALLOWED or set(schema["items"]["required"]) != {"id", "title", "startAt", "timezone", "status"}:
        raise SystemExit("FAIL: JSON schema and validator fields differ")

    valid = {
        "id": "test-event", "title": "Test event", "startAt": "2099-06-01T18:00:00+02:00",
        "timezone": "Europe/Prague", "status": "published", "detailsUrl": "https://example.com/event",
    }
    if not validate_event(valid):
        raise SystemExit("FAIL: valid event fixture rejected")
    invalid = [
        {**valid, "startAt": "2099-06-01T18:00:00"},
        {**valid, "timezone": "UTC"},
        {**valid, "detailsUrl": "http://example.com/event"},
        {**valid, "status": "private"},
        {**valid, "unreviewed": True},
    ]
    if any(validate_event(event) for event in invalid):
        raise SystemExit("FAIL: invalid event fixture accepted")

    if not isinstance(events, list):
        raise SystemExit("FAIL: events.json must be an array")
    ids = set()
    for event in events:
        if not validate_event(event):
            raise SystemExit(f"FAIL: invalid event record: {event!r}")
        if event["id"] in ids:
            raise SystemExit(f"FAIL: duplicate event id {event['id']}")
        ids.add(event["id"])
    print(f"PASS: {len(events)} event records; schema parity and 6 valid/invalid fixtures incl. ISO timezone, state, IDs and HTTPS links")


if __name__ == "__main__":
    main()
