import assert from 'node:assert/strict';
import test from 'node:test';
import { optimize } from 'svgo';

test('pinned css-what override keeps SVGO CSS selector optimization compatible', () => {
  const svg = '<svg xmlns="http://www.w3.org/2000/svg"><style>.shape:hover{fill:red}.shape > path:not([fill="none"]){stroke:black}</style><g class="shape"><path d="M0 0h10v10z"/></g></svg>';
  const result = optimize(svg).data;

  assert.match(result, /<svg/);
  assert.match(result, /style="stroke:#000"/);
  assert.match(result, /\.shape:hover\{fill:red\}/);
});
