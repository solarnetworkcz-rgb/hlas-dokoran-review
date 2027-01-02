export function resolveVerifiedArchiveImageSrc(
  rawSource: string,
  verifiedOriginalImageAssets: ReadonlyMap<string, string>,
  base: string,
): string | null {
  const localAsset = verifiedOriginalImageAssets.get(rawSource);
  if (localAsset) return localAsset;

  const raw = rawSource.trim();
  try {
    const url = new URL(raw, base);
    return url.protocol === 'https:' ? url.href : null;
  } catch {
    return null;
  }
}
