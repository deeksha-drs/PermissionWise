import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { toViewModel } from '../src/analysis.js';
import { resolveApiUrl } from '../src/config.js';

// A real backend response. backend/test_api.py fails if the API stops matching it.
const response = JSON.parse(readFileSync(new URL('./analyse-response.json', import.meta.url)));

test('every section the API sends reaches the screen', () => {
  const view = toViewModel(response);
  assert.deepEqual(view.items.map((item) => item.id), ['CAMERA', 'RECORD_AUDIO']);
  assert.deepEqual(view.unknown, ['INTERNET']);
  assert.equal(view.combinations.length, 1);
  assert.ok(view.uncertainty);
  assert.equal(view.highCount, 2);
  for (const item of view.items) {
    for (const [field, value] of Object.entries(item)) assert.ok(value, `${item.id}.${field}`);
  }
});

test('release builds accept only a configured HTTPS address', () => {
  assert.equal(resolveApiUrl(undefined, false), null);
  assert.equal(resolveApiUrl('http://example.com/analyse', false), null);
  assert.equal(resolveApiUrl('https://example.com/analyse', false), 'https://example.com/analyse');
  assert.equal(resolveApiUrl('', true), 'http://127.0.0.1:8000/analyse');
});
