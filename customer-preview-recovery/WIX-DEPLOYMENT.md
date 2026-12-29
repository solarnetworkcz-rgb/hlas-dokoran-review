# Wix Headless customer-preview recovery — G3.7

**Site:** https://headless-dttvwrkgzxl-cestyhvezd-140a.wix-site-host.com/  
**Wix metaSiteId:** `9828643d-d2ec-4d6c-ac45-a72209059638`  
**Dashboard:** https://manage.wix.com/dashboard/9828643d-d2ec-4d6c-ac45-a72209059638

This is a **separate customer preview**, not the original website, canonical alias, or production. **RELEASE_HOLD** remains.

## Deployed files

- `index.html`, `style.css`: customer-preview-recovery originals with a minor style tweak.
- `app.js`: versioned as [wix-preview-app.js](./wix-preview-app.js).
- Imported image-path mappings are embedded directly in `app.js`, avoiding extra Wix static-file requests. The audit trail consists of `wix-media-batch-00.json` through `wix-media-batch-06.json` in this folder: **80 attempted, 78 READY, 2 FAILED**. The previously deployed `wix-local-map.json` was deleted because it was unused and sometimes returned HTTP 429.
- Original archive (63 records, 3,296,021 bytes, SHA-256 `93d376a8ac6a5357e4ab12557962d3a52953c0c77d7ad0d582a49f26fd1c6360`) imported as Wix document: https://9828643d-d2ec-4d6c-ac45-a72209059638.usrfiles.com/ugd/dacc44_69618ae6c8ac4ef8ba8f365f56d1b810.json .
- Original media URL map imported as Wix document: https://9828643d-d2ec-4d6c-ac45-a72209059638.usrfiles.com/ugd/dacc44_74fab8a1925d4809a71199d3945df328.json .

The live Wix app loads the original content and URL map from **Wix-hosted documents**, not Vercel. It uses 78 imported Wix Media Manager images and falls back to existing SHA-addressed Vercel assets for remaining images. One original JPEG embedded in records #60 and #61 is restored **only after verifying its exact SHA-256** using Web Crypto; it is not an unverified arbitrary data URI.

## Verification and limitations

- Public Chromium 375px smoke after G3.7: home, archive, gallery, records #60/#61 render; **5/5 WCAG 2/2.1 A/AA automated scans zero findings**, zero page JavaScript errors, zero HTTP errors in observed test. The browser confirms 78 READY mappings, with 82 gallery image instances sourced from Wix due to repeats. This is not a full manual accessibility audit.
- Reproducible, low-rate public smoke test: [`qa_wix_live.py`](./qa_wix_live.py) (5 paths, source digest, axe-core, decoding and HTTP error checks). Executed from isolated cloud desktop on the exact GitHub version: **5/5 PASS at 375px and 5/5 PASS at 1280px**, both process exit 0. Full public 66×2 audit remains unverified because Wix previously rate-limited aggressive crawling.
- Previous high-volume image import returned HTTP 429 from Wix. Later bounded batches brought READY imports to **78**; one new import failed for another image, distinct from the known previously unavailable SHA. Maintain low request volume and stop on provider throttling. Two original SHA-pinned assets remained unreachable during the latest rebuild. A SHA-matching 2,230,803-byte copy of one of those assets was independently found in the prior cloud build output, but it has not been incorporated into a durable independent deployment.
- Wix Media Manager may re-encode uploaded images; Wix URLs should not be claimed byte-identical to source hashes without independent verification.
- Wix auto-generated `robots.txt` currently contains `Allow: /`, despite the preview's `noindex,nofollow,noarchive` meta tag. This is **not access control**. Consider private access protection if the customer requires secrecy.
- The Wix preview uses the **original 63-record snapshot**, not the latest fully static G3.4 derived `content.json`; in-browser inline-image validation restores the two image-only articles.
- No production/DNS changes, no GitHub-hosted CI, no merge. No customer acceptance or manual accessibility audit.

## Next actions

1. Continue remaining available image imports in **small bounded batches**, committing each verified READY/FAILED mapping to GitHub. Avoid duplicates; preserve fail-closed handling of unavailable sources.
2. Regenerate the embedded map within `wix-preview-app.js`, deploy it to this *same* Wix site, and use limited public browser QA after each significant migration. After rate limits stabilize, perform a paced full 66×2 regression.
3. Check Wix robots/privacy configuration and confirm customer acceptance before any domain or production change.
