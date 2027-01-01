import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFile } from 'node:fs/promises';
import test from 'node:test';

const snapshot = new URL('../public/archive-content.json', import.meta.url);
const expectedSha256 = '93d376a8ac6a5357e4ab12557962d3a52953c0c77d7ad0d582a49f26fd1c6360';

test('pinned original archive keeps all 63 unique source records', async () => {
  const bytes = await readFile(snapshot);
  assert.equal(createHash('sha256').update(bytes).digest('hex'), expectedSha256);
  const data = JSON.parse(bytes.toString('utf8'));
  assert.equal(data.source, 'hlasdokoran.blogspot.com');
  assert.equal(data.records.length, 63);
  assert.equal(new Set(data.records.map((record) => record.url)).size, 63);
  for (const record of data.records) {
    assert.equal(typeof record.title, 'string');
    assert.equal(typeof record.html, 'string');
    assert.match(record.url, /^https?:\/\/hlasdokoran\.blogspot\.com\//);
  }
});

test('curated topic index covers every original record with known topic IDs', async () => {
  const [archiveBytes, topicBytes] = await Promise.all([
    readFile(snapshot),
    readFile(new URL('../public/archive-topics.json', import.meta.url)),
  ]);
  const archive = JSON.parse(archiveBytes.toString('utf8'));
  const index = JSON.parse(topicBytes.toString('utf8'));
  assert.equal(index.schemaVersion, 1);
  assert.equal(index.records.length, archive.records.length);
  const topicIds = new Set(index.topics.map((topic) => topic.id));
  const byUrl = new Map(index.records.map((record) => [record.url, record.topicIds]));
  assert.equal(byUrl.size, archive.records.length);
  for (const record of archive.records) {
    const ids = byUrl.get(record.url);
    assert.ok(Array.isArray(ids) && ids.length > 0, `missing topic mapping for ${record.url}`);
    assert.ok(ids.every((id) => topicIds.has(id)), `unknown topic ID for ${record.url}`);
  }
  for (const record of index.records) {
    assert.ok(archive.records.some((source) => source.url === record.url), `unmatched topic URL ${record.url}`);
  }
});
