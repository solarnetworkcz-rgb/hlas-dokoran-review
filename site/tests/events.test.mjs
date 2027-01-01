import assert from 'node:assert/strict';
import test from 'node:test';
import { partitionPublishedEvents, formatEventDate } from '../src/lib/events.ts';

const events = [
  { id: 'later', title: 'Pozdější potvrzená akce', startAt: '2099-06-02T18:00:00+02:00', timezone: 'Europe/Prague', status: 'published' },
  { id: 'earlier', title: 'Dřívější potvrzená akce', startAt: '2099-06-01T18:00:00+02:00', timezone: 'Europe/Prague', status: 'published' },
  { id: 'past', title: 'Archivní akce', startAt: '2000-06-01T18:00:00+02:00', timezone: 'Europe/Prague', status: 'published' },
  { id: 'draft', title: 'Návrh', startAt: '2099-06-03T18:00:00+02:00', timezone: 'Europe/Prague', status: 'draft' },
  { id: 'cancelled', title: 'Zrušená akce', startAt: '2099-06-04T18:00:00+02:00', timezone: 'Europe/Prague', status: 'cancelled' },
  { id: 'unsafe-date', title: 'Datum bez offsetu', startAt: '2099-06-05T18:00:00', timezone: 'Europe/Prague', status: 'published' },
  { id: 'unsafe-link', title: 'Nebezpečný odkaz', startAt: '2099-06-06T18:00:00+02:00', timezone: 'Europe/Prague', status: 'published', detailsUrl: 'javascript:alert(1)' },
];

test('only published valid events are separated and sorted', () => {
  const { upcoming, archive } = partitionPublishedEvents(events, Date.parse('2026-12-20T00:00:00Z'));
  assert.deepEqual(upcoming.map((event) => event.id), ['earlier', 'later']);
  assert.deepEqual(archive.map((event) => event.id), ['past']);
});

test('non-array input produces empty groups', () => {
  assert.deepEqual(partitionPublishedEvents(null), { upcoming: [], archive: [] });
});

test('impossible calendar days are rejected while a real leap day is preserved', () => {
  const dated = [
    { id: 'valid-leap-day', title: 'Platný přestupný den', startAt: '2028-02-29T18:00:00+01:00', timezone: 'Europe/Prague', status: 'published' },
    { id: 'non-leap-february-29', title: 'Neplatný den', startAt: '2099-02-29T18:00:00+01:00', timezone: 'Europe/Prague', status: 'published' },
    { id: 'february-30', title: 'Neplatný den', startAt: '2028-02-30T18:00:00+01:00', timezone: 'Europe/Prague', status: 'published' },
    { id: 'april-31', title: 'Neplatný den', startAt: '2028-04-31T18:00:00+02:00', timezone: 'Europe/Prague', status: 'published' },
  ];

  const { upcoming, archive } = partitionPublishedEvents(dated, Date.parse('2027-01-01T00:00:00Z'));
  assert.deepEqual(upcoming.map((event) => event.id), ['valid-leap-day']);
  assert.deepEqual(archive, []);
});

test('event dates use the Prague time zone and Czech locale', () => {
  const label = formatEventDate('2099-06-01T18:00:00+02:00');
  assert.match(label, /pondělí/);
  assert.match(label, /18:00/);
});

test('Prague offsets, DST gaps and repeated hours are validated before partitioning', () => {
  const input = [
    { id: 'summer-ok', startAt: '2027-07-01T18:00:00+02:00' },
    { id: 'utc-z-ok', startAt: '2027-07-01T18:00:00Z' },
    { id: 'utc-z-rollover', startAt: '2027-07-01T24:00:00Z' },
    { id: 'summer-wrong', startAt: '2027-07-01T18:00:00+01:00' },
    { id: 'spring-gap', startAt: '2027-03-28T02:30:00+01:00' },
    { id: 'fold-first', startAt: '2027-10-31T02:30:00+02:00' },
    { id: 'fold-second', startAt: '2027-10-31T02:30:00+01:00' },
    { id: 'rollover', startAt: '2027-07-01T24:00:00+02:00' },
    { id: 'no-offset', startAt: '2027-07-01T18:00:00' },
    { id: 'wrong-zone', startAt: '2027-07-01T18:00:00+02:00', timezone: 'UTC' },
    { id: 'old', startAt: '2020-07-01T18:00:00+02:00' },
  ].map((event) => ({ title: event.id, timezone: 'Europe/Prague', status: 'published', ...event }));
  const { upcoming, archive } = partitionPublishedEvents(input, Date.parse('2027-01-01T00:00:00Z'));
  assert.deepEqual(upcoming.map((event) => event.id), ['summer-ok', 'utc-z-ok', 'fold-first', 'fold-second']);
  assert.deepEqual(archive.map((event) => event.id), ['old']);
});
