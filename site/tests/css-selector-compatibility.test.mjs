import assert from 'node:assert/strict';
import test from 'node:test';
import { createRequire } from 'node:module';
import { optimize } from 'svgo';

test('pinned css-what override keeps SVGO CSS selector optimization compatible', () => {
  const svg = '<svg xmlns="http://www.w3.org/2000/svg"><style>.shape:hover{fill:red}.shape > path:not([fill="none"]){stroke:black}</style><g class="shape"><path d="M0 0h10v10z"/></g></svg>';
  const result = optimize(svg).data;

  assert.match(result, /<svg/);
  assert.match(result, /style="stroke:#000"/);
  assert.match(result, /\.shape:hover\{fill:red\}/);
});

test('SVGO ESM and CommonJS optimize the same selector through patched dependencies', () => {
  const svg = '<svg xmlns="http://www.w3.org/2000/svg"><style>.probe > rect { fill: red }</style><g class="probe"><rect width="8" height="8"/></g></svg>';
  const esm = optimize(svg, { plugins: ['inlineStyles'] }).data;
  const cjs = createRequire(import.meta.url)('svgo').optimize(svg, { plugins: ['inlineStyles'] }).data;
  assert.match(esm, /fill[:=]["']?(?:red|#f00)/);
  assert.match(cjs, /fill[:=]["']?(?:red|#f00)/);
  assert.equal(esm, cjs);
});
