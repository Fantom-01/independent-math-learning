// Regression checks for the quantitative diagrams, run with:
//   node verification/check-figures.mjs
// It imports the volume's figure generator directly and measures the emitted
// SVG in data coordinates, so a reverted or rescaled diagram fails.
import { writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { figure } from '../figures.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const results = [];
const failures = [];
function check(name, ok, detail = '') {
  results.push({ name, pass: Boolean(ok), detail: String(detail) });
  if (!ok) failures.push(name);
}

const attrs = tag => Object.fromEntries([...tag.matchAll(/([\w-]+)="([^"]*)"/g)].map(m => [m[1], m[2]]));
const elements = (svg, name) =>
  [...svg.matchAll(new RegExp(`<${name}\\b([^>]*?)/?>`, 'g'))].map(m => attrs(m[1]));
const points = p => p.split(/\s+/).map(pair => pair.split(',').map(Number));

// Convert a chart pixel position back to data coordinates.
const inverter = ({ left, top, w, h, xmax, ymin = 0, ymax }) => ({
  x: px => (px - left) / w * xmax,
  y: py => (top + h - py) / h * (ymax - ymin) + ymin,
});

// Area, mean, and SD of a sampled density by the trapezoid rule.
function moments(pts) {
  let A = 0, M = 0;
  for (let i = 0; i < pts.length - 1; i++) {
    const [x0, y0] = pts[i], [x1, y1] = pts[i + 1];
    const w = (y0 + y1) / 2 * (x1 - x0), xm = (x0 + x1) / 2;
    A += w; M += xm * w;
  }
  const mean = M / A;
  let M2 = 0;
  for (let i = 0; i < pts.length - 1; i++) {
    const [x0, y0] = pts[i], [x1, y1] = pts[i + 1];
    const dx = x1 - x0, w = (y0 + y1) / 2 * dx, xm = (x0 + x1) / 2;
    M2 += w * ((xm - mean) ** 2 + dx * dx / 12);
  }
  return { area: A, mean, sd: Math.sqrt(M2 / A) };
}

const near = (a, b, tol) => Math.abs(a - b) <= tol;

// ---------------------------------------------------------------- uniform density
{
  // chart: left 55, top 30, w 500, h 130, xmax 12, ymax .2
  const svg = figure('uniform-density');
  const c = inverter({ left: 55, top: 30, w: 500, h: 130, xmax: 12, ymax: .2 });
  const bar = elements(svg, 'rect').find(r => r.fill === '#cbdfe8');
  const height = c.y(Number(bar.y)) - c.y(Number(bar.y) + Number(bar.height));
  const width = c.x(Number(bar.x) + Number(bar.width)) - c.x(Number(bar.x));
  check('uniform-density: height 1/8', near(height, 0.125, 1e-9), height);
  check('uniform-density: total area 1', near(height * width, 1, 1e-9), height * width);
}

// ---------------------------------------------------------------- density area
{
  // chart: left 55, top 25, w 500, h 145, xmax 10, ymax .3
  const svg = figure('density-area');
  const c = inverter({ left: 55, top: 25, w: 500, h: 145, xmax: 10, ymax: .3 });
  const curve = elements(svg, 'polyline').find(p => p.stroke === '#487e94');
  const pts = points(curve.points).map(([px, py]) => [c.x(px), c.y(py)]);
  const { area } = moments(pts);
  check('density-area: total area 1', near(area, 1, 5e-3), area);
  const poly = elements(svg, 'polygon')[0];
  const pp = points(poly.points).map(([px, py]) => [c.x(px), c.y(py)]);
  const polygonArea = Math.abs(pp.reduce((acc, [x, y], i) => {
    const [x2, y2] = pp[(i + 1) % pp.length];
    return acc + (x * y2 - x2 * y);
  }, 0) / 2);
  check('density-area: shaded P(1<X<5) = 1/2',
    near(polygonArea, 0.5, 5e-3), polygonArea);
}

// ---------------------------------------------------------------- empirical rule
{
  const svg = figure('normal-empirical');
  check('normal-empirical: 68% label', svg.includes('68% within 1 SD'));
  check('normal-empirical: two 13.5% labels',
    (svg.match(/13\.5%/g) || []).length === 2);
  check('normal-empirical: two 2.35% labels',
    (svg.match(/2\.35%/g) || []).length === 2);
}

// ---------------------------------------------------------------- binomial/normal
{
  // chart: left 55, top 25, w 500, h 135, xmax 100, ymax .09
  const svg = figure('normal-approx');
  const c = inverter({ left: 55, top: 25, w: 500, h: 135, xmax: 100, ymax: .09 });
  const bars = elements(svg, 'rect').filter(r => r.fill === '#487e94');
  const heights = bars.map(r => c.y(Number(r.y)) - c.y(Number(r.y) + Number(r.height)));
  const centres = bars.map(r => c.x(Number(r.x) + Number(r.width) / 2));
  const total = heights.reduce((a, b) => a + b, 0);
  const peak = centres[heights.indexOf(Math.max(...heights))];
  check('normal-approx: 31 bars', bars.length === 31, bars.length);
  check('normal-approx: probabilities sum to 1', near(total, 1, 2e-3), total);
  check('normal-approx: tallest bar at 50', near(peak, 50, 0.51), peak);
}

// ---------------------------------------------------------------- CLT sketch
{
  // chart: left 45, top 25, w 520, h 140, xmax 12, ymax .5
  const svg = figure('clt-skew');
  const c = inverter({ left: 45, top: 25, w: 520, h: 140, xmax: 12, ymax: .5 });
  const lines = elements(svg, 'polyline').map(p => ({ stroke: p.stroke, pts: points(p.points).map(([px, py]) => [c.x(px), c.y(py)]) }));
  const pop = lines.find(l => l.stroke === '#d9b38c').pts;
  const samp = lines.find(l => l.stroke === '#487e94').pts;
  const popScale = -(pop[10][0] - pop[2][0]) / Math.log(pop[10][1] / pop[2][1]);
  check('clt-skew: population is exponential with mean = SD', near(popScale, 4.5, 0.05), popScale);
  const m = moments(samp);
  check('clt-skew: sampling distribution centred at the mean', near(m.mean, 4.5, 0.02), m.mean);
  check('clt-skew: SE = SD/sqrt(25)', near(m.sd, 4.5 / 5, 0.01), m.sd);
  check('clt-skew: sampling density has area 1', near(m.area, 1, 0.01), m.area);
}

// ---------------------------------------------------------------- residuals
{
  // chart: left 55, top 30, w 500, h 125, xmax 10, ymin -1, ymax 1
  const svg = figure('residual-plot');
  const c = inverter({ left: 55, top: 30, w: 500, h: 125, xmax: 10, ymin: -1, ymax: 1 });
  const ref = elements(svg, 'line').find(l => l.stroke === '#a9554f');
  check('residual-plot: reference line at residual 0', near(c.y(Number(ref.y1)), 0, 1e-9), c.y(Number(ref.y1)));
  const ys = elements(svg, 'circle').map(d => c.y(Number(d.cy)));
  check('residual-plot: residuals straddle zero', ys.some(v => v > 0) && ys.some(v => v < 0), ys.join(','));
  check('residual-plot: curved pattern present', ys[0] < ys[4] && ys[4] > ys[ys.length - 1], ys.join(','));
}

// ---------------------------------------------------------------- report
const summary = { checks: results.length, passed: results.length - failures.length, failed: failures.length, failures };
mkdirSync(join(here, 'evidence'), { recursive: true });
writeFileSync(join(here, 'evidence', 'figures-regression.json'), JSON.stringify({ summary, results }, null, 2) + '\n');
console.log(JSON.stringify(summary, null, 2));
process.exitCode = failures.length ? 1 : 0;
