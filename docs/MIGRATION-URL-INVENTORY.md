# Blogger URL inventory — read-only export

Fetched 2026-07-14 from the public Blogger Pages Atom feed:
`https://hlasdokoran.blogspot.com/feeds/pages/default?alt=json&max-results=10&start-index=N`.
The feed reports 62 pages; seven paginated read-only requests produced 62 entries. The Posts feed reports one post and it is also included in the CSV. The sitemap exposed only one URL, so sitemap alone is not a complete inventory.

A read-only HTTP GET check of all 63 listed source URLs returned `200` for all 63 on 2026-07-14 (five concurrent workers, 20-second per-request timeout). This records availability only; it does not verify page semantics, redirects, ownership or content completeness.

[`MIGRATION-URL-INVENTORY.csv`](MIGRATION-URL-INVENTORY.csv) preserves each public page title and canonical source URL and assigns a tentative content-area destination from its title. `REVIEW_REQUIRED` means no destination could be inferred. **Every row remains UNREVIEWED**: this is discovery data, not permission to copy, publish or redirect. Manual review must verify content, current usefulness, language, media rights and the destination before any migration.

The existing prototype links to a subset of Blogger pages; the full feed inventory includes archived, duplicate and operational pages that may not belong in the new navigation. Do not automatically redirect them. Confirm one-to-one mappings and deep-link behavior on a staging site first. Blogger, DNS and production routing were not changed.

This inventory covers Blogger Pages and the single post exposed by the public feed. It does not inventory images, audio, video, documents, comments or linked third-party resources. Media licenses and owner approval remain unknown.
