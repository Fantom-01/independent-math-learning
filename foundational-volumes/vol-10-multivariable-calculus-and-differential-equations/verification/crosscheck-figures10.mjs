// Cross-check figure regression for Volume 10 (independent reviewer pass).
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
const count = (s, sub) => s.split(sub).length - 1;

const helix = figure('helix-curve');
ok('helix:x-minus-label', helix.includes('x=−1'));
ok('helix:x-plus-label', helix.includes('x=+1'));
ok('helix:z2pi-label', helix.includes('z=2π'));

const vol = figure('iterated-volume');
ok('iterated-volume:bars-both-panels', count(vol, '<rect') >= 8, `rects=${count(vol, '<rect')}`);
ok('iterated-volume:labels', vol.includes('2x+4') && vol.includes('½+2y'));

const polar = figure('polar-jacobian');
ok('polar:annular-cells-filled', count(polar, 'fill-opacity=".35"') >= 2, `fills=${count(polar, 'fill-opacity=".35"')}`);
ok('polar:dA-label', polar.includes('dA = r dr dθ'));

const sph = figure('spherical-cell');
ok('spherical:patch-filled', sph.includes('fill-opacity=".45"'));
ok('spherical:latitude-label', sph.includes('radius ρ sinφ'));

const work = figure('work-line-integral');
ok('work:two-leg-path-label', work.includes('two-leg path'));

const flux = figure('flux-surface');
ok('flux:normal-label', flux.includes('upward n'));

const hemi = figure('hemisphere-param');
ok('hemisphere:pole-label', hemi.includes('pole φ=0'));

const logi = figure('direction-field-logistic');
ok('logistic:equilibrium-labels', logi.includes('y=1 equilibrium') && logi.includes('y=0 equilibrium'));

const phase = figure('phase-portraits');
ok('phase:three-panels-labelled',
  phase.includes('saddle (2,−1)') && phase.includes('stable node') && phase.includes('unstable spiral'));

const out = path.join(root, 'evidence', 'crosscheck-figures10.json');
fs.mkdirSync(path.dirname(out), { recursive: true });
fs.writeFileSync(out, JSON.stringify({ checks, failures, results }, null, 2) + '\n');
console.log(`${checks - failures}/${checks} cross-check figure checks passed`);
process.exit(failures ? 1 : 0);
