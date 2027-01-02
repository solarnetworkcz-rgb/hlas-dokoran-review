/**
 * Preserve links to the original public archive without making arbitrary
 * insecure links safe. Old explicitly identified YouTube watch URLs had HTTP
 * in the source; they can link to the same watch resource over HTTPS.
 * Never fetch media or create an embed here.
 */
export function resolveArchiveHref(rawHref: string, base: string): string | null {
  try {
    const url = new URL(rawHref.trim(), base);
    if (url.protocol === 'http:' &&
        url.hostname === 'www.youtube.com' && url.port === '' &&
        url.username === '' && url.password === '' && url.pathname === '/watch') {
      const videoIds = url.searchParams.getAll('v');
      if (videoIds.length !== 1 || !/^[A-Za-z0-9_-]{11}$/.test(videoIds[0])) return null;
      url.protocol = 'https:';
      return url.href;
    }
    return url.protocol === 'https:' || url.protocol === 'mailto:' || url.protocol === 'tel:'
      ? url.href : null;
  } catch {
    return null;
  }
}
