// Figure-data regression checks for Volume 9 (reviewer suite, post-correction).
// Imports the volume's figures.mjs, converts emitted SVG back to data
// coordinates, and checks the invariants the corrected figures must keep.
// Portable volume-local copy. Run: node verification/check-figures09.mjs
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
const attrs = tag => Object.fromEntries([...tag.matchAll(/([\w-]+)="([^"]*)"/g)].map(m => [m[1], m[2]]));
const elements = (svg, name) => [...svg.matchAll(new RegExp(`<${name}\\b([^>]*?)/?>`, 'g'))].map(m => attrs(m[1]));
const paths = svg => [...svg.matchAll(/<path d="([^"]+)"([^>]*)>/g)].map(m => ({ d: m[1], attrs: attrs(m[2]) }));
const ptsOf = d => [...d.matchAll(/([ML])(-?[\d.]+),(-?[\d.]+)/g)].map(m => [Number(m[2]), Number(m[3])]);
const near = (a, b, tol) => Math.abs(a - b) <= tol;
// invert plot({left,top,w,h,xmin,xmax,ymin,ymax}) with plot() defaults top=22
const inv = ({ left = 62, top = 22, w = 500, h = 195, xmin, xmax, ymin, ymax }) => ({
  x: px => xmin + (px - left) / w * (xmax - xmin),
  y: py => ymin + (top + h - py) / h * (ymax - ymin),
});
function pathYAt(pathPts, c, xq) {
  let best = null, bd = 1e9;
  for (const [px, py] of pathPts) { const x = c.x(px); if (Math.abs(x - xq) < bd) { bd = Math.abs(x - xq); best = c.y(py); } }
  return best;
}

// ---------------------------------------------------------- cancellation-loss (stable curve = 1/(sqrt(x+1)+sqrt(x)))
{
  const svg = figure('cancellation-loss');
  const c = inv({ left: 65, w: 500, h: 175, xmin: 0, xmax: 16, ymin: 0, ymax: 2.2 });
  const green = paths(svg).find(p => (p.attrs.stroke || '').includes('#5d8a6b'));
  const pts = ptsOf(green.d);
  check('cancellation: stable at x=0 is 1', near(pathYAt(pts, c, 0), 1, 0.03), pathYAt(pts, c, 0));
  check('cancellation: stable at x=16 is 0.123', near(pathYAt(pts, c, 16), 0.123, 0.03), pathYAt(pts, c, 16));
}

// ---------------------------------------------------------- extrapolation-danger (all curves through (0,0),(2,4))
{
  const svg = figure('extrapolation-danger');
  const c = inv({ left: 65, w: 500, h: 180, xmin: -1, xmax: 3, ymin: -2, ymax: 6 });
  for (const [label, color] of [['x^2', '#234654'], ['2x', '#487e94'], ['-2x+2x^2', '#d9a441']]) {
    const cands = paths(svg).filter(p => (p.attrs.stroke || '').includes(color));
    const pth = cands.sort((a, b) => ptsOf(b.d).length - ptsOf(a.d).length)[0];
    const pts = ptsOf(pth.d);
    check(`extrapolation ${label}: through (0,0)`, near(pathYAt(pts, c, 0), 0, 0.12), pathYAt(pts, c, 0));
    check(`extrapolation ${label}: through (2,4)`, near(pathYAt(pts, c, 2), 4, 0.12), pathYAt(pts, c, 2));
  }
}

// ---------------------------------------------------------- trapezoid-panels (Simpson dashed = curve, exact for quadratics)
{
  const svg = figure('trapezoid-panels');
  const c = inv({ left: 340, top: 22, w: 280, h: 155, xmin: 0, xmax: 3, ymin: 0, ymax: 5 });
  const warm = paths(svg).find(p => (p.attrs.stroke || '').includes('#d9a441'));
  const pts = ptsOf(warm.d);
  for (const xq of [0.5, 1.5, 2.5]) check(`trapezoid-panels: Simpson at ${xq}`, near(pathYAt(pts, c, xq), xq * xq / 1.8, 0.08), pathYAt(pts, c, xq));
}

// ---------------------------------------------------------- jacobi-contraction (zoomed: Jacobi pts, no GS point)
{
  const svg = figure('jacobi-contraction');
  // plot equal:true, xmin0.6 xmax1.8 ymin1.5 ymax2.6 w480 h190 left65 top22:
  // scale=min(480/1.2,190/1.1)=172.727, nw=207.3, left=65+(480-207.3)/2=201.36, top=22
  const c = inv({ left: 201.36, top: 22, w: 207.27, h: 190, xmin: 0.6, xmax: 1.8, ymin: 1.5, ymax: 2.6 });
  const dots = elements(svg, 'circle').map(el => [c.x(Number(el.cx)), c.y(Number(el.cy))]);
  const expect = [[1.5, 2.3333], [0.9167, 1.8333], [1.0417, 2.0278], [0.9931, 1.9861], [1.0035, 2.0023], [1, 2]];
  check('jacobi: 6 dots (5 iterates + solution)', dots.length === 6, dots.length);
  for (const [ex, ey] of expect) check(`jacobi: point (${ex},${ey})`, dots.some(([x, y]) => near(x, ex, 0.01) && near(y, ey, 0.01)), JSON.stringify(dots));
  // (The GS point (1.0035,1.9988) lies <1px from the true Jacobi point (1.0035,2.0023) at this
  // scale, so pixel data cannot separate them; the source array is checked instead.)
  const { readFileSync } = await import('node:fs');
  const src = readFileSync(join(here, '..', 'figures.mjs'), 'utf8');
  check('jacobi: source has true Jacobi step5, not GS point', src.includes('[1.0035,2.0023]') && !src.includes('[1.0035,1.9988]'));
}

// ---------------------------------------------------------- cg-subspaces (label must not collide with boxes)
{
  const svg = figure('cg-subspaces');
  const texts = elements(svg, 'text');
  const label = texts.find(t => (t.children || '').includes('minimise') || false);
  const allText = [...svg.matchAll(/<text[^>]*y="([\d.]+)"[^>]*>([^<]*)<\/text>/g)].map(m => ({ y: Number(m[1]), s: m[2] }));
  const lab = allText.find(t => t.s.includes('minimise'));
  const rects = elements(svg, 'rect');
  const minRectY = Math.min(...rects.map(r => Number(r.y)));
  check('cg: caption above boxes', lab && lab.y < minRectY, `label y=${lab?.y} boxes y=${minRectY}`);
}

// ---------------------------------------------------------- overfitting (wig passes through every data point)
{
  const svg = figure('overfitting-curves');
  const c = inv({ left: 65, w: 500, h: 185, xmin: 0, xmax: 10, ymin: -1, ymax: 11 });
  const red = paths(svg).find(p => (p.attrs.stroke || '').includes('#a85d50'));
  const pts = ptsOf(red.d);
  for (const [xq, yq] of [[1, 2], [3, 3], [5, 4], [7, 5], [9, 6]])
    check(`overfitting: interpolant at (${xq},${yq})`, near(pathYAt(pts, c, xq), yq, 0.35), pathYAt(pts, c, xq));
}

// ---------------------------------------------------------- rayleigh-quotient (actual errors from v0=(1,0))
{
  const svg = figure('rayleigh-quotient');
  const c = inv({ left: 65, w: 500, h: 180, xmin: 0, xmax: 7, ymin: 1.2, ymax: 3.4 });
  const dots = elements(svg, 'circle').filter(el => el.fill === '#d9a441')
    .map(el => [c.x(Number(el.cx)), c.y(Number(el.cy))]).sort((a, b) => a[0] - b[0]);
  const expectY = [2.0, 2.8, 2.97561, 2.99726, 2.999695, 2.999966, 2.999996];
  check('rayleigh: 7 dots', dots.length === 7, dots.length);
  expectY.forEach((ey, i) => check(`rayleigh: rho_${i}≈${ey}`, dots[i] && near(dots[i][1], ey, 0.02), dots[i]?.[1]));
}

// ---------------------------------------------------------- gradient-descent-contours (actual iterates, ratio sqrt10)
{
  const svg = figure('gradient-descent-contours');
  const ell = elements(svg, 'ellipse').filter(el => el.fill === 'none');
  const ratios = ell.map(el => Number(el.rx) / Number(el.ry));
  check('gd-contours: ellipse ratio sqrt(10)', ratios.every(r => near(r, Math.sqrt(10), 0.08)), ratios.join(','));
  const dots = elements(svg, 'circle').filter(el => el.fill === '#a85d50' && el.r === '4')
    .map(el => [(Number(el.cx) - 250) / 76, (120 - Number(el.cy)) / 76]);
  const expect = [[1, 1], [0.82, -0.8], [0.6724, 0.64], [0.5514, -0.512]];
  check('gd-contours: iterate dots ≥6', dots.length >= 6, dots.length);
  for (const [ex, ey] of expect) check(`gd-contours: iterate (${ex},${ey})`, dots.some(([x, y]) => near(x, ex, 0.02) && near(y, ey, 0.02)), JSON.stringify(dots.slice(0, 4)));
}

// ---------------------------------------------------------- constrained-tangent (dot on constraint line)
{
  const svg = figure('constrained-tangent');
  const dot = elements(svg, 'circle').find(el => el.fill === '#a85d50');
  const [px, py] = [Number(dot.cx), Number(dot.cy)];
  // line (120,215)-(500,35): distance = |(by-ay)x-(bx-ax)y+bx*ay-by*ax|/hypot(dx,dy)
  const dist = Math.abs((35 - 215) * px - (500 - 120) * py + 500 * 215 - 35 * 120) / Math.hypot(380, -180);
  check('constrained-tangent: optimum dot on line', dist < 1.5, `dist=${dist.toFixed(2)}px dot=(${px},${py})`);
}

// ---------------------------------------------------------- gauss-nodes (node positions on [0,1])
{
  const svg = figure('gauss-nodes');
  const cL = inv({ left: 20, top: 22, w: 280, h: 150, xmin: 0, xmax: 1, ymin: 0, ymax: 3 });
  const cR = inv({ left: 340, top: 22, w: 280, h: 150, xmin: 0, xmax: 1, ymin: 0, ymax: 3 });
  const warmDots = elements(svg, 'circle').filter(el => el.fill === '#d9a441').map(el => cL.x(Number(el.cx)));
  const accDots = elements(svg, 'circle').filter(el => el.fill === '#487e94').map(el => cR.x(Number(el.cx)));
  check('gauss2 nodes', warmDots.length === 2 && near(warmDots[0], 0.2113, 0.01) && near(warmDots[1], 0.7887, 0.01), warmDots.join(','));
  check('gauss3 nodes', accDots.length === 3 && near(accDots[0], 0.1127, 0.01) && near(accDots[1], 0.5, 0.01) && near(accDots[2], 0.8873, 0.01), accDots.join(','));
}

// ---------------------------------------------------------- monte-carlo-points (fraction under curve ≈ integral)
{
  const svg = figure('monte-carlo-points');
  const dots = elements(svg, 'circle');
  const under = dots.filter(el => el.fill === '#5d8a6b').length;
  check('monte-carlo: fraction under curve ≈ 0.747±0.09', Math.abs(under / dots.length - 0.7468) < 0.09, `${under}/${dots.length}=${(under / dots.length).toFixed(3)}`);
}

const summary = { checks: results.length, passed: results.length - failures.length, failed: failures.length, failures };
mkdirSync(join(here, 'evidence'), { recursive: true });
writeFileSync(join(here, 'evidence', 'figures-regression.json'), JSON.stringify({ summary, results }, null, 2) + '\n');
console.log(JSON.stringify(summary, null, 2));
process.exitCode = failures.length ? 1 : 0;
