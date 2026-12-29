# G3 recovery: independent customer preview (2026-12-29)

## Live preview
- Deployment: `dpl_67S2RyhqgJVBb1p9sGucnAA6UHb9` (READY, separate Vercel customer project).
- URL: https://hlas-dokoran-zakaznicky-navrh-qjz4st5yx-solarnetworkcz-4760.vercel.app/
- No alias reassignment, no original production/DNS/Blogger modifications.
- Four source files in this directory recovered from the exact Vercel deployment. `app.js` and `style.css` were fetched back from GitHub at commit `d2b3fbd62ab1cdba9ef207b9b968b1f2960821d9` and compared byte-for-byte against the deployed public resources: PASS.
- `build.js` fetches the previously verified immutable G2.38 static snapshot, pins its exact size 3,296,021 B and SHA-256 `93d376a8ac6a5357e4ab12557962d3a52953c0c77d7ad0d582a49f26fd1c6360`, verifies 63 unique source URLs, and copies 63 original records into local `dist/content.json`. Build requires network access to this immutable snapshot *at build time only*, not Blogger at runtime.

## Verified
- Vercel deployment READY.
- `/content.json` HTTP 200; 63 entries; exact pinned byte length and SHA-256 PASS.
- Isolated cloud Chromium browser QA on 1280 px desktop and 375 px mobile: `/`, `/?view=archiv`, `/?view=archiv&id=8`, `/?view=media`; 8/8 page/view combinations rendered with zero JavaScript page errors and zero horizontal overflow. Archive view 63 links.
- Browser-based sanitization is implemented in `app.js` with an allowlist; independent adversarial security review is NOT complete.

## Known limitations and release gates
- This is a new functional recovery candidate, **not the original unpushed 73-page Astro build from Codex**. The Codex local commits were reported as `6f038a1`, `443912f`, `07ec593` and are not confirmed pushed to GitHub.
- The media view currently uses external image and YouTube URLs. The 130 unique image binaries in the G2.34 manifest have not been durably published on this preview. Two original Maitrea URLs were broken. Media parity, content completeness beyond 63 records, accessibility, and full 63-page E2E tests are NOT complete.
- Historic prices, dates and event information are marked as archival.
- Customer preview is public to anyone with the URL; no authentication guarantee. `noindex` and robots disallow are not access control.
- No GitHub-hosted CI, PR merge, production deploy, alias change, or DNS change was performed. **RELEASE_HOLD** remains.

## Next steps
1. Search Codex's original cloud workspace for its unpublished 73-page Astro implementation; if recovered, compare against this candidate instead of overwriting.
2. Port/pin all approved media into a durable cloud asset store; preserve SHA-256, reject mismatched responses, explicitly document missing originals.
3. Add offline automated tests for sanitization, static content, navigation and media; run full cloud E2E and accessibility.
4. Only after independent QA, consider moving the customer-only alias with rollback; production requires explicit owner approval.
