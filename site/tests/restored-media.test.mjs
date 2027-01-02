import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFile, readdir } from 'node:fs/promises';
import test from 'node:test';
import { fullSizeOriginals, restoredFullImageLinks, restoredThumbnailSources } from '../src/content/full-size-originals.ts';

test('all 119 restored public assets match their exact filename SHA-256', async () => {
  const dir = new URL('../public/assets/', import.meta.url);
  const files = await readdir(dir);
  assert.equal(files.length, 119);
  for (const filename of files) {
    const match = /^([a-f0-9]{64})\.(jpg|png)$/.exec(filename);
    assert.ok(match, 'unexpected asset filename');
    const bytes = await readFile(new URL(filename, dir));
    assert.equal(createHash('sha256').update(bytes).digest('hex'), match[1]);
    if (match[2] === 'jpg') assert.equal(bytes.subarray(0, 3).toString('hex'), 'ffd8ff');
    else assert.equal(bytes.subarray(0, 8).toString('hex'), '89504e470d0a1a0a');
  }
});

test('full-size and observed thumbnail maps are exact, unique and confined to known assets', () => {
  const known = new Set(fullSizeOriginals);
  assert.equal(known.size, 91);
  for (const entries of [restoredFullImageLinks, restoredThumbnailSources]) {
    assert.equal(new Map(entries).size, entries.length);
    assert.equal(new Set(entries.map(([, asset]) => asset)).size, 91);
    for (const [source, asset] of entries) {
      const url = new URL(source);
      assert.equal(url.protocol, 'https:');
      assert.equal(url.hostname, 'blogger.googleusercontent.com');
      assert.equal(url.username + url.password + url.search + url.hash, '');
      assert.ok(known.has(asset));
    }
  }
  assert.equal(restoredFullImageLinks.length, 99);
  assert.equal(restoredThumbnailSources.length, 100);
});
