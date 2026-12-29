# Wix Headless customer-preview recovery — G3.6

**Site:** https://headless-dttvwrkgzxl-cestyhvezd-140a.wix-site-host.com/  
**Wix metaSiteId:** `9828643d-d2ec-4d6c-ac45-a72209059638`  
**Dashboard:** https://manage.wix.com/dashboard/9828643d-d2ec-4d6c-ac45-a72209059638

This is a **separate customer preview**, not the original website, canonical alias, or production. **RELEASE_HOLD** remains.

## Deployed files

- `index.html`, `style.css`: customer-preview-recovery originals with a minor style tweak.
- `app.js`: versioned as [wix-preview-app.js](./wix-preview-app.js).
- `wix-local-map.json`: map of original SHA-addressed paths to Wix Media Manager URLs, constructed from [wix-media-batch-00.json](./wix-media-batch-00.json), [01](./wix-media-batch-01.json), and [02](./wix-media-batch-02.json). **59 ready, 1 unavailable original**.
- Original archive (63 records, 3,296,021 bytes, SHA-256 `93d376a8ac6a5357e4ab12557962d3a52953c0c77d7ad0d582a49f26fd1c6360`) imported as Wix document: https://9828643d-d2ec-4d6c-ac45-a72209059638.usrfiles.com/ugd/dacc44_69618ae6c8ac4ef8ba8f365f56d1b810.json .
- Original media URL map imported as Wix document: https://9828643d-d2ec-4d6c-ac45-a72209059638.usrfiles.com/ugd/dacc44_74fab8a1925d4809a71199d3945df328.json .

The live Wix app loads the original content and URL map from **Wix-hosted documents**, not Vercel. It uses 59 imported Wix Media Manager images and falls back to existing SHA-addressed Vercel assets for remaining images. One original JPEG embedded in records #60 and #61 is restored **only after verifying its exact SHA-256** using Web Crypto; it is not an unverified arbitrary data URI.

## Verification and limitations

- Public Chromium smoke: home, archive, gallery, records #60/#61 render, 1196px decoded inline image on both, no page JS errors.
- Independent live 66-route axe-core mobile and desktop regression: see issue #4 for most recent run results.
- Further bulk image import returned **HTTP 429** from Wix after importing 59 files; do not loop/retry aggressively. 2 original SHA-pinned media hashes were already unavailable in source.
- Wix Media Manager may re-encode uploaded images; Wix URLs should not be claimed byte-identical to source hashes without independent verification.
- Wix auto-generated `robots.txt` currently contains `Allow: /`, despite the preview's `noindex,nofollow,noarchive` meta tag. This is **not access control**. Consider private access protection if the customer requires secrecy.
- The Wix preview uses the **original 63-record snapshot**, not the latest fully static G3.4 derived `content.json`; in-browser inline-image validation restores the two image-only articles.
- No production/DNS changes, no GitHub-hosted CI, no merge. No customer acceptance or manual accessibility audit.

## Next actions

1. After HTTP 429 cooldown, import the remaining ~69 available media assets in **small bounded batches**, saving each URL mapping to GitHub. Avoid duplicates and preserve fail-closed handling of unavailable SHA sources.
2. Update `wix-local-map.json` and rerun full 66×2 live Chromium/axe regression after each significant migration.
3. Check Wix robots/privacy configuration and confirm customer acceptance before any domain or production change.
