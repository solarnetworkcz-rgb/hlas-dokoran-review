# Blogger URL inventory — read-only export

Fetched 2026-07-14 from the public Blogger Pages Atom feed:
`https://hlasdokoran.blogspot.com/feeds/pages/default?alt=json&max-results=10&start-index=N`.
The feed reports 62 pages; seven paginated read-only requests produced 62 entries. The Posts feed reports one post and it is also included in the CSV. The sitemap exposed only one URL, so sitemap alone is not a complete inventory.

A read-only HTTP GET check of all 63 listed source URLs returned `200` for all 63 on 2026-07-14 (five concurrent workers, 20-second per-request timeout). This records availability only; it does not verify page semantics, redirects, ownership or content completeness.

A fresh read-only live content fetch on 2026-12-20 again returned HTTP 200 for all 63 URLs. The retrieved titles, extracted-text lengths, image references and YouTube-link counts are recorded in [MIGRATION-CONTENT-AUDIT.csv](MIGRATION-CONTENT-AUDIT.csv); the interpretation and next steps are in [MIGRATION-CONTENT-AUDIT.md](MIGRATION-CONTENT-AUDIT.md).

[`MIGRATION-URL-INVENTORY.csv`](MIGRATION-URL-INVENTORY.csv) preserves each public page title and canonical source URL and assigns a tentative content-area destination from its title. `REVIEW_REQUIRED` means no destination could be inferred. **Every row still needs editorial, ownership and destination approval**: fetching the public source is discovery evidence, not permission to copy, publish or redirect. Manual review must verify content, current usefulness, language, media rights and the destination before any migration.

The existing prototype links to a subset of Blogger pages; the full feed inventory includes archived, duplicate and operational pages that may not belong in the new navigation. Do not automatically redirect them. Confirm one-to-one mappings and deep-link behavior on a staging site first. Blogger, DNS and production routing were not changed.

The base URL inventory covers Blogger Pages and the single post exposed by the public feed. The content audit adds counts of embedded image references and YouTube links, but does not enumerate every asset for a rights decision or check any license. Media permissions and owner approval remain unknown.
