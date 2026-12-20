#!/usr/bin/env python3
"""Validate the editable, public event catalog without third-party packages."""
import json
import re
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

DATA = Path(__file__).resolve().parents[1] / "prototype" / "content" / "events.json"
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
    if not isinstance(events, list):
        raise SystemExit("FAIL: events.json must be an array")
    ids = set()
    for event in events:
        if not validate_event(event):
            raise SystemExit(f"FAIL: invalid event record: {event!r}")
        if event["id"] in ids:
            raise SystemExit(f"FAIL: duplicate event id {event['id']}")
        ids.add(event["id"])
    print(f"PASS: {len(events)} event records; schema, ISO timezone, state, IDs and safe HTTPS details links")


if __name__ == "__main__":
    main()
