# G2.34 — Original Hlas Dokořán media manifest (offline audit)

Extracted 2026-12-28 from 63 public Blogger pages/posts; user confirmed reuse rights.

The attached `media-asset-manifest.json.gz.base64` is a deterministic gzip-compressed, base64-encoded JSON manifest of **140 normalized image identities**. 138 identities had downloadable image data, 2 original Maitrea links returned HTTP 404. 130 unique downloaded binary files by SHA-256, 8 identities share binary hashes. Total downloaded bytes per identity: 59,596,258. Actual distinct asset directory occupied approximately 54 MiB. All 130 downloaded files decoded successfully with Pillow (118 JPEG, 11 PNG, 1 MPO).

**Important:** this repository contains the *manifest*, **not the 130 binary images**. Those downloads were held in a temporary cloud desktop sandbox and must be copied to durable storage before claiming completed media migration. The manifest includes source URLs, SHA-256 hashes, local proposed paths, size, content type, originating page IDs and per-URL failures. Verify every file against the SHA-256 hash after durable download.

Decode:

```bash
base64 -d docs/audit/media-asset-manifest.json.gz.base64 | gzip -dc > media-asset-manifest.json
sha256sum media-asset-manifest.json
# expected: 161bc147820da3a4f40adffaf56dc4c8b1a9c29679758e4d6975e2287531e1b8
```

Security: keep original HTML sanitized, do not fetch arbitrary URLs from untrusted input, verify image magic/type and dimensions, and avoid shipping raw remote scripts/forms. Historic calendar and pricing must remain explicitly archival. Original production, DNS, GitHub-hosted CI, and PR #3 remain untouched. RELEASE_HOLD.
