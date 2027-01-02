import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import test from 'node:test';
import { createArchiveViewGeneration, settleIfCurrent } from '../src/lib/archive-view-generation.ts';

function makeDeferredArchiveFixture() {
  let resolve;
  let reject;
  const pending = new Promise((resolvePending, rejectPending) => {
    resolve = resolvePending;
    reject = rejectPending;
  });
  return { pending, resolve, reject };
}

test('stale detail success after synthetic search keeps the current list', async () => {
  const view = createArchiveViewGeneration();
  const generation = view.advance();
  const deferred = makeDeferredArchiveFixture();
  let visible = 'synthetic-filtered-list';
  const settled = settleIfCurrent(generation, view.isCurrent, deferred.pending,
    () => { visible = 'synthetic-detail'; },
    () => { visible = 'synthetic-detail-error'; },
  );
  view.advance();
  deferred.resolve({ marker: 'synthetic-detail' });
  await settled;
  assert.equal(visible, 'synthetic-filtered-list');
});

test('stale detail rejection after synthetic topic change keeps the current list', async () => {
  const view = createArchiveViewGeneration();
  const generation = view.advance();
  const deferred = makeDeferredArchiveFixture();
  let visible = 'synthetic-topic-list';
  const settled = settleIfCurrent(generation, view.isCurrent, deferred.pending,
    () => { visible = 'synthetic-detail'; },
    () => { visible = 'synthetic-detail-error'; },
  );
  view.advance();
  deferred.reject(new Error('fixture-only rejection'));
  await settled;
  assert.equal(visible, 'synthetic-topic-list');
});

test('current synthetic detail success commits', async () => {
  const view = createArchiveViewGeneration();
  const generation = view.advance();
  const deferred = makeDeferredArchiveFixture();
  const visible = [];
  const settled = settleIfCurrent(generation, view.isCurrent, deferred.pending,
    (value) => visible.push(value.marker),
    () => visible.push('synthetic-error'),
  );
  deferred.resolve({ marker: 'synthetic-detail' });
  await settled;
  assert.deepEqual(visible, ['synthetic-detail']);
});

test('current synthetic detail error commits its error state', async () => {
  const view = createArchiveViewGeneration();
  const generation = view.advance();
  const deferred = makeDeferredArchiveFixture();
  const visible = [];
  const settled = settleIfCurrent(generation, view.isCurrent, deferred.pending,
    () => visible.push('synthetic-detail'),
    () => visible.push('synthetic-error'),
  );
  deferred.reject(new Error('fixture-only rejection'));
  await settled;
  assert.deepEqual(visible, ['synthetic-error']);
});

test('early synthetic search invalidates initial detail while index is pending', async () => {
  const view = createArchiveViewGeneration();
  const initialGeneration = view.current();
  const index = makeDeferredArchiveFixture();
  let visible = 'synthetic-index-loading';
  const loaded = index.pending.then(() => {
    visible = view.isCurrent(initialGeneration) ? 'synthetic-deep-link-detail' : 'synthetic-filtered-list';
  });
  view.advance();
  index.resolve({ marker: 'synthetic-index' });
  await loaded;
  assert.equal(visible, 'synthetic-filtered-list');
});

test('unchanged synthetic deep link remains eligible after index load', async () => {
  const view = createArchiveViewGeneration();
  const initialGeneration = view.current();
  const index = makeDeferredArchiveFixture();
  let visible = 'synthetic-index-loading';
  const loaded = index.pending.then(() => {
    visible = view.isCurrent(initialGeneration) ? 'synthetic-deep-link-detail' : 'synthetic-filtered-list';
  });
  index.resolve({ marker: 'synthetic-index' });
  await loaded;
  assert.equal(visible, 'synthetic-deep-link-detail');
});

test('archive renderer wires generation changes to list, detail, and initial-route paths', async () => {
  const source = await readFile(new URL('../src/pages/archiv/index.astro', import.meta.url), 'utf8');
  assert.ok(source.includes("import { createArchiveViewGeneration, settleIfCurrent } from '../../lib/archive-view-generation.ts';"));
  assert.ok(source.includes("function showList() {\n    archiveView.advance();"));
  assert.ok(source.includes("async function showArticle(index: number) {\n    const generation = archiveView.advance();"));
  assert.ok(source.includes("await settleIfCurrent(\n      generation,\n      archiveView.isCurrent,"));
  assert.ok(source.includes('archiveView.isCurrent(initialViewGeneration)'));
  assert.ok(source.includes("archiveIndexState === 'loading'"));
});
