// Figure regression for Volume 11: every used figure id renders a
// substantive SVG (no missing-figure placeholder), landmark labels present.
// Run: node verification/check-figures11.mjs  (no npm packages needed)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { figure } from '../figures.mjs';
const vol = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const chapters = fs.readdirSync(path.join(vol, 'chapters')).filter(f => f.endsWith('.md')).sort();
const used = new Set();
for (const f of chapters) {
  for (const m of fs.readFileSync(path.join(vol, 'chapters', f), 'utf8').matchAll(/^:::figure ([\w-]+)$/gm)) used.add(m[1]);
}
const landmarks = {
  'nested-intervals': '√2',
  'sequence-convergence': '1/n',
  'geometric-partial-sums': 'partial sums',
  'mean-value-theorem': 'secant slope = 2 = f′(1)',
  'riemann-rectangles': 'lower rectangles',
  'xn-uniform': 'sup gap stays 1',
};
let pass = 0; const failures = []; const results = [];
for (const id of [...used].sort()) {
  let svg = '';
  try { svg = figure(id); } catch (e) { failures.push(`${id}: threw ${e.message}`); continue; }
  const checks = {
    renders: svg.startsWith('<svg'),
    notPlaceholder: !svg.includes('Missing figure'),
    hasTitle: svg.includes('<title'),
    pathsOrShapes: (svg.match(/<path|<circle|<line|<rect|<ellipse|<polygon/g) || []).length >= 1 && svg.includes('<text'),
  };
  if (landmarks[id]) checks.landmark = svg.includes(landmarks[id]);
  const good = Object.values(checks).every(Boolean);
  results.push({ id, pass: good, checks });
  if (good) pass++; else failures.push(`${id}: ${JSON.stringify(checks)}`);
}
const report = { figures: used.size, passed: pass, failures, results };
const out = path.join(vol, 'verification', 'evidence');
fs.mkdirSync(out, { recursive: true });
fs.writeFileSync(path.join(out, 'figures-regression.json'), JSON.stringify(report, null, 2) + '\n');
console.log(JSON.stringify({ figures: used.size, passed: pass, failures }, null, 2));
if (failures.length) process.exit(1);
