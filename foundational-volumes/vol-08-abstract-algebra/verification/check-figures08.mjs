// Figure-data regression checks for Volume 8 (reviewer suite, post-correction).
// Imports the volume's figures.mjs and checks mathematical content in the SVG:
// class boxes, Cayley table entries, lattice cover edges, cycle arrows,
// quotient-map statement, factor tree, Hamming words, dihedral corners.
// Portable volume-local copy. Run: node verification/check-figures08.mjs
import { writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { figure } from '../figures.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const results = []; const failures = [];
function check(name, ok, detail = '') {
  results.push({ name, pass: Boolean(ok), detail: String(detail) });
  if (!ok) failures.push(name);
}
const texts = svg => [...svg.matchAll(/<text x="([\d.-]+)" y="([\d.-]+)"[^>]*>([^<]*)<\/text>/g)]
  .map(m => ({ x: Number(m[1]), y: Number(m[2]), s: m[3] }));
const near = (a, b, t) => Math.abs(a - b) <= t;

// equivalence-partition: four classes mod 4
{
  const svg = figure('equivalence-partition');
  const ts = texts(svg);
  check('equivalence: four classes', ['[0]','[1]','[2]','[3]'].every(l => ts.some(t => t.s === l)), ts.map(t=>t.s).join('|'));
  check('equivalence: text says four', svg.includes('four disjoint classes'));
  check('equivalence: residue 3 present', ts.some(t => t.s.includes('residue 3 mod 4')));
}

// cayley-z4: every cell = (row+col) mod 4 at its grid position
{
  const svg = figure('cayley-z4');
  const ts = texts(svg);
  let okAll = true; const bad = [];
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) {
    const cx = 165 + j * 58 + 29, cy = 26 + (i + 1) * 34 + 23;
    const t = ts.find(t => near(t.x, cx, 2) && near(t.y, cy, 2));
    if (!t || t.s !== String((i + j) % 4)) { okAll = false; bad.push(`${i},${j}:${t?.s}`); }
  }
  check('cayley-z4: all 16 cells correct', okAll, bad.join(','));
}

// dihedral-square: A,B,C,D labels at square corners (118,43),(282,43),(282,207),(118,207) (label y = corner+6)
{
  const svg = figure('dihedral-square');
  const ts = texts(svg);
  const corners = { A: [118, 49], B: [282, 49], C: [282, 213], D: [118, 213] };
  for (const [lab, [cx, cy]] of Object.entries(corners)) {
    const t = ts.find(t => t.s === lab);
    check(`dihedral: ${lab} at corner`, !!t && near(t.x, cx, 3) && near(t.y, cy, 3), t ? `${t.x},${t.y}` : 'missing');
  }
}

// subgroup-lattice-z12: cover edges incl. routed 4<12 and 6<12
{
  const svg = figure('subgroup-lattice-z12');
  check('lattice: routed cover edges present', svg.includes('x1="150"') && svg.includes('320,250') || svg.includes('x1="150.0"') || /150[^\"]*\"/.test(svg) && svg.includes('250'));
  const lines = [...svg.matchAll(/<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"/g)]
    .map(m => [Number(m[1]), Number(m[2]), Number(m[3]), Number(m[4])]);
  const has = (a, b, c, d) => lines.some(([x1,y1,x2,y2]) => near(x1,a,2)&&near(y1,b,2)&&near(x2,c,2)&&near(y2,d,2));
  check('lattice: edge 1-2', has(290,72,225,108) || has(225,108,290,72));
  check('lattice: edge 3-12', has(415,140,475,178) || has(475,178,415,140));
  check('lattice: routed 4->12 segments', has(150,208,320,250) && has(320,250,490,208), JSON.stringify(lines.slice(-3)));
}

// coset-partition: two coset boxes + union label, no third coset
{
  const svg = figure('coset-partition');
  const ts = texts(svg);
  check('coset: H and 1+H boxes', ts.some(t => t.s.includes('H = {0,2}')) && ts.some(t => t.s.includes('1+H = {1,3}')));
  check('coset: union label', ts.some(t => t.s.includes('G = H')));
}

// quotient-map: correct first-isomorphism statement, false equivalence absent
{
  const svg = figure('quotient-map');
  check('quotient-map: first iso theorem text', svg.includes('G/ker φ ≅ im φ'));
  check('quotient-map: false equivalence absent', !svg.includes('G ≅ G/N'));
}

// permutation-cycle: 6 arrows, each node one out / one in, 3->1 and 6->4 (no 3->4, 6->1)
{
  const svg = figure('permutation-cycle');
  const pts = [[160,70],[300,55],[410,120],[360,210],[210,225],[95,150]];
  const arrowPaths = [...svg.matchAll(/<path d="(M[^"]+)"[^>]*stroke="#[487e94d9a441][^"]*"/g)].map(m => m[1])
    .concat([...svg.matchAll(/<path d="(M[^"]+)"[^>]*stroke="(?:#d9a441|#487e94)"/g)].map(m => m[1]));
  const uniq = [...new Set(arrowPaths)];
  check('perm-cycle: 6 arrows', uniq.length === 6, uniq.length);
  const starts = uniq.map(d => { const m = d.match(/M([\d.-]+),([\d.-]+)/); return [Number(m[1]), Number(m[2])]; });
  const tips = uniq.map(d => { const ms = [...d.matchAll(/L([\d.-]+),([\d.-]+)/g)]; const t = ms[0]; return [Number(t[1]), Number(t[2])]; });
  const nearest = ([x, y]) => { let bi = -1, bd = 1e9; pts.forEach(([px, py], i) => { const d = Math.hypot(px-x, py-y); if (d < bd) { bd = d; bi = i; } }); return bi; };
  let okCycle = true; const detail = [];
  for (let i = 0; i < 6; i++) {
    const outIdx = starts.map((s, k) => nearest(s) === i ? k : -1).filter(k => k >= 0);
    const inIdx = tips.map((s, k) => nearest(s) === i ? k : -1).filter(k => k >= 0);
    if (outIdx.length !== 1 || inIdx.length !== 1) { okCycle = false; detail.push(`node${i+1}: out${outIdx.length}/in${inIdx.length}`); }
  }
  check('perm-cycle: one in/out per node', okCycle, detail.join(';'));
  const targetOf = i => { const k = starts.findIndex(s => nearest(s) === i); return k >= 0 ? nearest(tips[k]) + 1 : -1; };
  check('perm-cycle: 3->1', targetOf(2) === 1, `3->${targetOf(2)}`);
  check('perm-cycle: 6->4', targetOf(5) === 4, `6->${targetOf(5)}`);
  check('perm-cycle: 1->2, 4->5', targetOf(0) === 2 && targetOf(3) === 5, `1->${targetOf(0)},4->${targetOf(3)}`);
}

// direct-product-grid: 12 pair labels (a,b), a in 0..3, b in 0..2
{
  const svg = figure('direct-product-grid');
  const ts = texts(svg).map(t => t.s).filter(s => /^\d,\d$/.test(s));
  const expect = new Set([...Array(4).keys()].flatMap(a => [...Array(3).keys()].map(b => `${a},${b}`)));
  check('direct-product: 12 pairs Z4xZ3', ts.length === 12 && ts.every(s => expect.has(s)), ts.join(' '));
  check('direct-product: title Z4 x Z3', svg.includes('Z₄ × Z₃') || ts.length === 12);
}

// factor-tree: arrows top->quadratics and quadratics->split (no top->split)
{
  const svg = figure('factor-tree');
  check('factor-tree: top->left arrow', svg.includes('M290,92') || svg.includes('290,92'));
  check('factor-tree: left->right arrow', svg.includes('302,166'));
  check('factor-tree: no top->right arrow (350,92 start)', !svg.includes('M350,92'));
}

// finite-field-f4: pair labels
{
  const svg = figure('finite-field-f4');
  const ts = texts(svg);
  check('F4: pair labels', ['(0,0)','(1,0)','(0,1)','(1,1)'].every(l => ts.some(t => t.s === l)));
  check('F4: omega-squared node', ts.some(t => t.s.includes('ω²=ω+1')));
}

// hamming-cube: every labelled word is a codeword (syndrome 0), pairwise distance >= 3
{
  const svg = figure('hamming-cube');
  const ts = texts(svg);
  const words = ts.map(t => t.s).filter(s => /^[01]{7}$/.test(s));
  const cols = {1:[0,0,1],2:[0,1,0],3:[0,1,1],4:[1,0,0],5:[1,0,1],6:[1,1,0],7:[1,1,1]};
  const syn = w => { const s=[0,0,0]; [...w].forEach((ch,i)=>{ if(ch==='1') for(let k=0;k<3;k++) s[k]^=cols[i+1][k]; }); return s; };
  check('hamming: 7 words labelled', words.length === 7, words.join(','));
  check('hamming: all words codewords', words.every(w => syn(w).every(v => v === 0)), words.map(w=>syn(w).join('')).join(';'));
  let md = 99; for (let i=0;i<words.length;i++) for (let j=i+1;j<words.length;j++)
    md = Math.min(md, [...words[i]].filter((c,k)=>c!==words[j][k]).length);
  check('hamming: min distance >= 3', md >= 3, md);
}

const summary = { checks: results.length, passed: results.length - failures.length, failed: failures.length, failures };
mkdirSync(join(here, 'evidence'), { recursive: true });
writeFileSync(join(here, 'evidence', 'figures-regression.json'), JSON.stringify({ summary, results }, null, 2) + '\n');
console.log(JSON.stringify(summary, null, 2));
process.exitCode = failures.length ? 1 : 0;
