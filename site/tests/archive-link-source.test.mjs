import assert from 'node:assert/strict';
import test from 'node:test';
import { readFile } from 'node:fs/promises';
import { resolveArchiveHref } from '../src/lib/archive-link-source.ts';

const base = 'https://preview.fixture.invalid/archiv/';

test('legacy exact YouTube watch HTTP links retain ID and query over HTTPS', () => {
  const result = resolveArchiveHref('http://www.youtube.com/watch?v=AbC_def-123&feature=share', base);
  assert.equal(result, 'https://www.youtube.com/watch?v=AbC_def-123&feature=share');
});
test('do not broaden the HTTP allowlist or normalize ambiguous watch links', () => {
  for (const bad of [
    'http://www.youtube.com.evil.invalid/watch?v=AbC_def-123',
    'http://user@www.youtube.com/watch?v=AbC_def-123',
    'http://www.youtube.com:8080/watch?v=AbC_def-123',
    'http://www.youtube.com/redirect?v=AbC_def-123',
    'http://www.youtube.com/watch?v=invalid',
    'http://www.youtube.com/watch?v=AbC_def-123&v=Def_abc-321',
    'http://example.invalid/watch?v=AbC_def-123',
    'javascript:alert(1)',
    'data:text/html,test'
  ]) assert.equal(resolveArchiveHref(bad, base), null);
});
test('existing HTTPS navigation, mail and phone links remain unchanged', () => {
  for (const href of ['https://www.youtube.com/results?search_query=fixture','https://example.invalid/path','mailto:fixture@example.invalid','tel:+420000000000'])
    assert.equal(resolveArchiveHref(href, base), href);
});
test('archive renderer calls the helper only for anchor href after exact local media mapping', async () => {
  const source = await readFile(new URL('../src/pages/archiv/index.astro', import.meta.url), 'utf8');
  assert.match(source, /import \{ resolveArchiveHref \} from '\.\.\/\.\.\/lib\/archive-link-source\.ts'/);
  assert.match(source, /if \(element\.tagName === 'A' && name === 'href'\) \{\s*const safeHref = resolveArchiveHref\(rawSource, base\);\s*if \(safeHref === null\) element\.removeAttribute\(name\);\s*else element\.setAttribute\(name, safeHref\);\s*continue;\s*\}/);
});
