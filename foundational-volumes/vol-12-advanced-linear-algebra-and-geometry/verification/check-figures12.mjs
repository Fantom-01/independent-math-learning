// Figure-data regression for Volume 12: every chapter figure id must render
// a real SVG (not the missing-figure fallback), and key numeric labels from
// the printed captions must be present.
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
  ok(`${id}:nontrivial`, svg.length > 350, `len=${svg.length}`);
}
const expectText = {
  'basis-coordinates': ['(3,1)'],
  'fibres-projection': ['T(x,y,z)=(x,y)'],
  'tensor-basis': ['e1⊗e1'],
  'spectral-ellipse': ['Q rotates to axes'],
  'cayley-hamilton': ['p(λ)=λ²−1:  p(A)=A²−I=0'],
  'homogeneous-chart': ['one ray = one projective point'],
  'isometry-types': ['four plane isometry types'],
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
