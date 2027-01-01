export function createArchiveViewGeneration() {
  let current = 0;
  return {
    current: () => current,
    advance: () => ++current,
    isCurrent: (generation: number) => generation === current,
  };
}

export async function settleIfCurrent<T>(
  generation: number,
  isCurrent: (generation: number) => boolean,
  request: Promise<T>,
  onSuccess: (value: T) => void,
  onError: () => void,
): Promise<void> {
  try {
    const value = await request;
    if (isCurrent(generation)) onSuccess(value);
  } catch {
    if (isCurrent(generation)) onError();
  }
}
