// Cross-check figure regression for Volume 12 (independent reviewer pass).
// Asserts the corrected diagrams render with their corrected labels/data
// markers. Presence checks only -- geometry was verified visually against
// the captions on the rebuilt diagram pages (see production-review findings).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { figure } from '../figures.mjs';

const root = path.dirname(fileURLToPath(import.meta.url));
let failures = 0, checks = 0;
const results = [];
function ok(name, cond, detail = '') {
  checks++;
  const pass = !!cond;
  results.push({ name, pass, detail });
  if (!pass) { failures++; console.log(`FAIL ${name} ${detail}`); }
}

const kern = figure('kernel-image');
ok('kernel-image:line-label', kern.includes('ker T (line, dim 1) collapses to 0'));

const quad = figure('quadratic-levels');
ok('quadratic-levels:parallel-label', quad.includes('parallel lines'));
ok('quadratic-levels:hyperbola-label', quad.includes('hyperbolas (1,1)'));

const gs = figure('gram-schmidt');
ok('gram-schmidt:v2-label', gs.includes('v2=(1,0)'));
ok('gram-schmidt:w2-label', gs.includes('>w2<'));

const eig = figure('eigenvector-basis');
ok('eigenvector:semiaxes-label', eig.includes('semi-axes 3 (red, ×3) and 1 (green)'));

const spec = figure('spectral-ellipse');
ok('spectral:Q-label', spec.includes('Q rotates to axes'));
ok('spectral:principal-label', spec.includes('A = QDQᵀ principal axes'));

const jord = figure('jordan-chains');
ok('jordan:N-label', jord.includes('N: vi+1 ↦ vi (arrows), Nv1=0'));

const weyr = figure('weyr-counting');
ok('weyr:dims-label', weyr.includes('blocks 3,1: dims 2,3,4'));

const ls = figure('least-squares-projection');
ok('least-squares:b-label', ls.includes('>b<') && ls.includes('b = A x̂ + residual'));

const hom = figure('homogeneous-chart');
ok('homogeneous:ray-label', hom.includes('[1:1:1]→(1,1)'));
ok('homogeneous:one-ray-label', hom.includes('one ray = one projective point'));

const out = path.join(root, 'evidence', 'crosscheck-figures12.json');
fs.mkdirSync(path.dirname(out), { recursive: true });
fs.writeFileSync(out, JSON.stringify({ checks, failures, results }, null, 2) + '\n');
console.log(`${checks - failures}/${checks} cross-check figure checks passed`);
process.exit(failures ? 1 : 0);
