export interface PublicEvent {
  id: string;
  title: string;
  startAt: string;
  timezone: 'Europe/Prague';
  place?: string;
  detailsUrl?: string;
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null && !Array.isArray(value);
}

function isPublishedEvent(value: unknown): value is PublicEvent & { status: 'published' } {
  if (!isRecord(value)) return false;
  const date = value.startAt;
  const details = value.detailsUrl;
  return typeof value.id === 'string' &&
    typeof value.title === 'string' &&
    value.title.trim().length > 0 &&
    typeof date === 'string' &&
    /(?:Z|[+-]\d{2}:\d{2})$/i.test(date) &&
    Number.isFinite(Date.parse(date)) &&
    value.timezone === 'Europe/Prague' &&
    value.status === 'published' &&
    (value.place === undefined || typeof value.place === 'string') &&
    (details === undefined || (typeof details === 'string' && /^https:\/\//i.test(details)));
}

export function partitionPublishedEvents(values: unknown, now = Date.now()) {
  const published = Array.isArray(values) ? values.filter(isPublishedEvent) : [];
  const upcoming = published
    .filter((event) => Date.parse(event.startAt) >= now)
    .sort((a, b) => Date.parse(a.startAt) - Date.parse(b.startAt));
  const archive = published
    .filter((event) => Date.parse(event.startAt) < now)
    .sort((a, b) => Date.parse(b.startAt) - Date.parse(a.startAt));
  return { upcoming, archive };
}

export function formatEventDate(startAt: string) {
  return new Intl.DateTimeFormat('cs-CZ', {
    dateStyle: 'full',
    timeStyle: 'short',
    timeZone: 'Europe/Prague',
  }).format(new Date(startAt));
}
