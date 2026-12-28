#!/usr/bin/env python3
"""Rehydrate approved Hlas Dokoran image assets from the pinned G2.34 manifest.

No publication, no repository writes, no redirects outside the allowlist.
"""
import argparse
import base64
import gzip
import hashlib
import json
import os
from pathlib import Path
import tempfile
import urllib.parse
import urllib.request

EXPECTED_MANIFEST_SHA256 = "161bc147820da3a4f40adffaf56dc4c8b1a9c29679758e4d6975e2287531e1b8"
ALLOWED_HOSTS = frozenset({
    "blogger.googleusercontent.com",
    "static.xx.fbcdn.net",
    "email.seznam.cz",
    "magazin.maitrea.cz",
})
MAX_IMAGE_BYTES = 12 * 1024 * 1024
MAX_MANIFEST_BYTES = 2 * 1024 * 1024


def load_manifest(path: Path) -> list:
    compressed = base64.b64decode(path.read_text(encoding="ascii").strip(), validate=True)
    with gzip.GzipFile(fileobj=__import__("io").BytesIO(compressed)) as source:
        raw = source.read(MAX_MANIFEST_BYTES + 1)
    if len(raw) > MAX_MANIFEST_BYTES:
        raise ValueError("manifest too large")
    if hashlib.sha256(raw).hexdigest() != EXPECTED_MANIFEST_SHA256:
        raise ValueError("manifest SHA-256 mismatch")
    records = json.loads(raw)["records"]
    if len(records) != 140:
        raise ValueError("unexpected record count")
    return records


def validate_record(record: dict) -> tuple[str, str, int]:
    if record.get("status") != "OK":
        raise ValueError("source unavailable")
    digest = record["sha256"]
    if len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest):
        raise ValueError("invalid digest")
    filename = record["file"]
    if filename != "assets/" + digest + Path(filename).suffix:
        raise ValueError("unsafe filename")
    if Path(filename).suffix not in (".jpg", ".jpeg", ".png", ".gif", ".webp", ".bin"):
        raise ValueError("unsupported suffix")
    size = record["bytes"]
    if not isinstance(size, int) or not 30 <= size <= MAX_IMAGE_BYTES:
        raise ValueError("invalid size")
    return digest, filename, size


class RestrictedRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        check_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def check_url(url: str) -> None:
    parts = urllib.parse.urlsplit(url)
    if parts.scheme != "https" or parts.hostname not in ALLOWED_HOSTS:
        raise ValueError("URL scheme or host not allowed")
    if parts.username or parts.password or parts.port not in (None, 443):
        raise ValueError("URL credentials or port not allowed")


def reject_symlink_components(path: Path) -> None:
    """Reject symlinks in existing output path components."""
    path = path.absolute()
    for component in (path, *path.parents):
        if component.is_symlink():
            raise ValueError("symlinked output path is not allowed")


def restore(records: list, dest: Path, *, dry_run: bool = False) -> dict:
    opener = urllib.request.build_opener(RestrictedRedirect())
    result = {"verified": 0, "downloaded": 0, "failed": [], "unavailable": 0}
    seen = set()
    for record in records:
        if record.get("status") != "OK":
            result["unavailable"] += 1
            continue
        try:
            digest, filename, size = validate_record(record)
            if digest in seen:
                continue
            target = dest / filename
            reject_symlink_components(target)
            if target.is_file() and target.stat().st_size == size and hashlib.sha256(target.read_bytes()).hexdigest() == digest:
                result["verified"] += 1
                seen.add(digest)
                result["failed"] = [failure for failure in result["failed"] if failure.get("sha256") != digest]
                continue
            if dry_run:
                seen.add(digest)
                continue
            url = record["url"]
            check_url(url)
            request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with opener.open(request, timeout=30) as response:
                data = response.read(MAX_IMAGE_BYTES + 1)
                if not response.headers.get("Content-Type", "").lower().startswith("image/"):
                    raise ValueError("not image content")
            if len(data) != size or hashlib.sha256(data).hexdigest() != digest:
                raise ValueError("download does not match pinned bytes/hash")
            target.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as temp:
                temp.write(data)
                temporary = Path(temp.name)
            try:
                os.replace(temporary, target)
            finally:
                temporary.unlink(missing_ok=True)
            result["downloaded"] += 1
            seen.add(digest)
            result["failed"] = [failure for failure in result["failed"] if failure.get("sha256") != digest]
        except Exception as exc:
            result["failed"].append({"identity": record.get("identity", "?"), "sha256": record.get("sha256", ""), "reason": str(exc)[:180]})
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, default=Path("docs/audit/media-asset-manifest.json.gz.base64"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    records = load_manifest(args.manifest)
    result = restore(records, args.output, dry_run=args.dry_run)
    print(json.dumps(result, ensure_ascii=False))
    if result["failed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
