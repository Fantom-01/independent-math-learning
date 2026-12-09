// Figure-data regression for Volume 10: every chapter figure id must render
// a real SVG (not the missing-figure fallback), and key numeric labels from
// the printed captions must be present. Geometry itself is reviewed in
// review-layout.py diagram pages; this script checks data presence.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { figure } from '../figures.mjs';

const root = path.dirname(fileURLToPath(import.meta.url));
const chaptersDir = path.join(root, '..', 'chapters');
const used = new Set();
for (const f of fs.readdirSync(chaptersDir).filter(f => f.endsWith('.md')).sort()) {
  const text = fs.readFileSync(path.join(chaptersDir, f), 'utf8');
  for (const m of text.matchAll(/^:::figure ([\w-]+)$/gm)) used.add(m[1]);
}
let failures = 0, checks = 0;
const results = [];
function ok(name, cond, detail = '') {
  checks++;
  const pass = !!cond;
  results.push({ name, pass, detail });
  if (!pass) { failures++; console.log(`FAIL ${name} ${detail}`); }
}
ok('figures:count-32', used.size === 32, `got ${used.size}`);
for (const id of [...used].sort()) {
  const svg = figure(id);
  ok(`${id}:renders-svg`, svg.includes('<svg') && svg.includes('</svg>'));
  ok(`${id}:not-missing`, !svg.includes('Missing figure'));
  ok(`${id}:nontrivial`, svg.length > 400, `len=${svg.length}`);
}
// Caption-critical labels that must appear in their figures
const expectText = {
  'squeeze-disk': ['r&lt;0.1'],
  'tangent-plane': ['(1,2)'],
  'lagrange-tangent': ['(1/2,1/2)'],
  'polar-jacobian': ['dA = r dr dθ'],
  'divergence-ball': ['F·n = R'],
  'resonance-growth': ['y=sin t − (t/2)cos t'],
  'euler-stability': ['h=2.5 (1, −1.5, 2.25)'],
  'rk4-steps': ['RK4 circles'],
};
for (const [id, needles] of Object.entries(expectText)) {
  const svg = figure(id);
  for (const n of needles) ok(`${id}:label:${n}`, svg.includes(n));
}
const out = path.join(root, 'evidence', 'figures-regression.json');
fs.mkdirSync(path.dirname(out), { recursive: true });
fs.writeFileSync(out, JSON.stringify({ checks, failures, results }, null, 2) + '\n');
console.log(`${checks - failures}/${checks} figure checks passed`);
process.exit(failures ? 1 : 0);
