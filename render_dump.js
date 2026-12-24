#!/usr/bin/env node
/* render_dump.js — render every tab AND the header/ticker/rail of the shipped shell against data.json and
 * print the HTML as JSON {name: html}. The publish gate scans it for NaN / undefined / [object Object].
 * Usage: node render_dump.js <site_dir> */
const fs = require('fs'), path = require('path');
const SITE = process.argv[2] || '.';
const DATA = JSON.parse(fs.readFileSync(path.join(SITE, 'data.json'), 'utf8'));
const html = fs.readFileSync(path.join(SITE, 'index.html'), 'utf8');
const app = [...html.matchAll(/<script(?![^>]*application\/json)[^>]*>([\s\S]*?)<\/script>/g)]
  .map(m => m[1]).reduce((a, b) => (b.length > a.length ? b : a), '');
const written = {};
const mk = key => ({
  set innerHTML(v) { written[key] = String(v); }, get innerHTML() { return written[key] || ''; },
  style: {}, classList: { add() {}, remove() {}, toggle() {} }, dataset: {},
  addEventListener() {}, appendChild() {}, querySelectorAll: () => [], getContext: () => null,
  setAttribute() {}, getAttribute: () => null, scrollIntoView() {},
  textContent: JSON.stringify(DATA), getBoundingClientRect: () => ({ width: 900, height: 400 })
});
const els = {};
const get = k => els[k] || (els[k] = mk(k));
global.document = {
  getElementById: id => get('#' + id), querySelector: s => get(s), querySelectorAll: () => [],
  createElement: () => mk('new'), createElementNS: () => mk('new'), body: mk('body'), addEventListener() {},
  documentElement: { style: {}, dataset: { theme: 'light' }, classList: { add() {}, remove() {}, toggle() {} }, setAttribute() {} }
};
global.window = { addEventListener() {}, matchMedia: () => ({ matches: false, addEventListener() {} }),
  scrollTo() {}, devicePixelRatio: 1, localStorage: { getItem: () => null, setItem() {} }, innerWidth: 1200 };
global.localStorage = global.window.localStorage;
global.fetch = () => Promise.reject(new Error('offline'));
global.requestAnimationFrame = () => {};
global.setTimeout = () => 0;
const errors = [];
console.error = (...a) => errors.push(a.map(String).join(' '));
try { (0, eval)(app + '\n;globalThis.__S = SECTIONS;'); } catch (e) { errors.push('boot: ' + e.message); }
const out = {};
for (const [k, v] of Object.entries(written)) out[k] = v;
(globalThis.__S || []).forEach((fn, i) => {
  try { out['tab' + i] = fn(); } catch (e) { errors.push('tab ' + i + ' threw: ' + e.message); }
});
if (!globalThis.__S) errors.push('SECTIONS not exposed');
process.stdout.write(JSON.stringify({ parts: out, errors }));
