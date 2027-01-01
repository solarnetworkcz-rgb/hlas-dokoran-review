# Facebook photo integration — staging

Source: https://www.facebook.com/hlasdokoran/photos?locale=cs_CZ

This branch inventories 27 photo permalinks. The CSV is **not** an asset gallery and does not imply image binaries have been downloaded.

## Integration gates

1. Inspect albums and the rest of the profile; preserve source permalink, photographer/credit, event/date and rights status for each item.
2. Download original files only where accessible and authorized; verify format, actual dimensions, hashes and deduplicate by content.
3. Review image content manually before assigning a section: hero, about, workshops, concerts, archive. Do not infer subjects from opaque Facebook filenames.
4. Create optimized local web variants with responsive sizes, descriptive Czech alt text, attribution where needed and lazy loading for below-the-fold media.
5. Add gallery and contextually relevant images using the existing site's components and conventions; no hotlinking to expiring Facebook CDN URLs.
6. RED tests for absent assets, duplicate items, accessibility and build integration; minimal implementation; GREEN and regression on exact HEAD.
7. Deploy only after copyright/portrait permissions and review. Keep source originals out of the public bundle unless explicitly approved.

Current status: 27 source URLs inventoried; 0 verified originals; 0 published assets; no runtime behavior changed.
