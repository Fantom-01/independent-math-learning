// Original explanatory SVG diagrams for Probability and Statistics.
const ink = '#234654', accent = '#487e94', pale = '#edf3f5', blue = '#cbdfe8', warm = '#d9b38c', red = '#a9554f';
const esc = s => String(s).replaceAll('&', '&amp;').replaceAll('<', '&lt;');
const t = (x, y, s, size = 14, anchor = 'middle', fill = ink) => `<text x="${x}" y="${y}" fill="${fill}" font-size="${size}" text-anchor="${anchor}" font-family="Arial,sans-serif">${esc(s)}</text>`;
const line = (x, y, a, b, extra = '') => `<line x1="${x}" y1="${y}" x2="${a}" y2="${b}" stroke="${ink}" stroke-width="1.3" ${extra}/>`;
const rect = (x, y, w, h, fill = pale, extra = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="3" fill="${fill}" stroke="${ink}" stroke-width="1" ${extra}/>`;
function arrow(x, y, a, b, color = accent) {
  const th = Math.atan2(b - y, a - x), r = 7;
  return `<path d="M${x},${y} L${a},${b} M${a - r * Math.cos(th - .45)},${b - r * Math.sin(th - .45)} L${a},${b} L${a - r * Math.cos(th + .45)},${b - r * Math.sin(th + .45)}" fill="none" stroke="${color}" stroke-width="2"/>`;
}
const dot = (x, y, r = 3.5, fill = accent) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}"/>`;
const wrap = (id, h, s) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 ${h}" role="img" aria-labelledby="title-${id}" style="font-family:Arial,sans-serif"><title id="title-${id}">${esc(id.replaceAll('-', ' '))}</title>${s}</svg>`;

function chart({ left = 55, top = 18, w = 510, h = 170, xmax = 10, ymin = 0, ymax = 1, xLabel = '', yLabel = '', ticks = 5, yticks = 4 } = {}) {
  const x = v => left + v * w / xmax, y = v => top + h - (v - ymin) * h / (ymax - ymin);
  let s = '';
  for (let i = 0; i <= yticks; i++) {
    const v = ymin + (ymax - ymin) * i / yticks;
    s += line(left, y(v), left + w, y(v), 'opacity=".12"');
    s += t(left - 8, y(v) + 4, Number(v.toFixed(2)), 10, 'end', '#5b6b75');
  }
  s += line(left, top, left, top + h) + line(left, top + h, left + w, top + h);
  if (xLabel) s += t(left + w / 2, top + h + 28, xLabel, 12);
  if (yLabel) s += t(12, top + h / 2, yLabel, 12);
  return { x, y, s, left, top, w, h, xmax, ymax };
}
function bars(c, values, labels = [], color = accent, gap = .18) {
  const n = values.length, bw = c.w / c.xmax;
  return values.map((v, i) => {
    const x0 = c.left + i * bw + gap * bw / 2, ww = bw * (1 - gap);
    const yy = c.y(v);
    return `<rect x="${x0}" y="${yy}" width="${ww}" height="${c.top + c.h - yy}" fill="${color}" fill-opacity=".82" stroke="${ink}" stroke-width=".8"/>` +
      (labels[i] !== undefined ? t(x0 + ww / 2, c.top + c.h + 16, labels[i], 10) : '');
  }).join('');
}
function curve(c, fn, color = accent, width = 2.4) {
  const pts = [];
  for (let i = 0; i <= 180; i++) {
    const xv = i * c.xmax / 180;
    pts.push(`${c.x(xv)},${c.y(fn(xv))}`);
  }
  return `<polyline points="${pts.join(' ')}" fill="none" stroke="${color}" stroke-width="${width}"/>`;
}
function normal(c, mean, sd, color = accent) {
  const f = v => Math.exp(-0.5 * ((v - mean) / sd) ** 2) / (sd * Math.sqrt(2 * Math.PI));
  return curve(c, f, color);
}
function shadeNormal(c, mean, sd, a, b, fill = blue) {
  const f = v => Math.exp(-0.5 * ((v - mean) / sd) ** 2) / (sd * Math.sqrt(2 * Math.PI));
  const pts = [];
  const N = 80;
  for (let i = 0; i <= N; i++) {
    const v = a + (b - a) * i / N;
    pts.push(`${c.x(v)},${c.y(f(v))}`);
  }
  pts.push(`${c.x(b)},${c.y(0)}`, `${c.x(a)},${c.y(0)}`);
  return `<polygon points="${pts.join(' ')}" fill="${fill}" fill-opacity=".75" stroke="none"/>`;
}
function stack({ x, y, w, h, rows, header = true, size = 12 }) {
  let s = '';
  const rh = h / rows.length;
  rows.forEach((row, i) => {
    const cw = w / row.length;
    row.forEach((cell, j) => {
      s += rect(x + j * cw, y + i * rh, cw, rh, i === 0 && header ? blue : (i % 2 ? '#f6f9fa' : pale)) +
        t(x + j * cw + cw / 2, y + i * rh + rh / 2 + 4, cell, size);
    });
  });
  return s;
}

export function figure(id) {
  let s = '', h = 250;
  switch (id) {
    case 'data-table': {
      h = 230;
      s = stack({ x: 55, y: 42, w: 530, h: 135, size: 12, rows: [
        ['Case', 'Age', 'Group', 'Score', 'Smoker'],
        ['1', '34', 'A', '78', 'no'],
        ['2', '51', 'B', '66', 'yes'],
        ['3', '29', 'A', '85', 'no'],
        ['4', '44', 'B', '71', 'no'],
      ] }) + t(320, 28, 'rows are cases; columns are variables', 13) + t(320, 210, 'The table stores values, not meanings. Units and coding rules belong beside it.', 12);
      break;
    }
    case 'variable-types': {
      h = 230;
      s = rect(30, 55, 180, 105, pale) + t(120, 82, 'Categorical', 15) + t(120, 108, 'nominal · ordinal', 12) + t(120, 133, 'labels or ordered labels', 11);
      s += rect(230, 55, 180, 105, blue) + t(320, 82, 'Quantitative', 15) + t(320, 108, 'discrete · continuous', 12) + t(320, 133, 'counts or measurements', 11);
      s += rect(430, 55, 180, 105, pale) + t(520, 82, 'Role in a question', 14) + t(520, 108, 'explanatory', 11) + t(520, 133, 'response', 11);
      s += arrow(210, 107, 230, 107) + arrow(410, 107, 430, 107) + t(320, 200, 'A variable can be quantitative and also play an explanatory or response role.', 12);
      break;
    }
    case 'sampling-methods': {
      h = 235;
      const groups = [['SRS', [4, 7, 2, 9, 5, 8, 1, 6]], ['Stratified', [1, 2, 3, 4, 8, 9]], ['Cluster', [1, 2, 3, 4]]];
      s = groups.map(([name, picks], i) => {
        const ox = 35 + i * 205;
        let g = t(ox + 85, 33, name, 14);
        for (let k = 0; k < 8; k++) {
          const col = k % 4, row = Math.floor(k / 4);
          g += rect(ox + 8 + col * 40, 48 + row * 38, 34, 30, picks.includes(k + 1) ? blue : pale);
          g += t(ox + 25 + col * 40, 68 + row * 38, String(k + 1), 10);
        }
        return g;
      }).join('');
      s += t(320, 175, 'Shade = selected. Stratified samples within each group; cluster selects whole groups.', 11.5) + t(320, 205, 'A bad frame or voluntary response can defeat any of these labels.', 11.5);
      break;
    }
    case 'histogram-shapes': {
      h = 240;
      const panels = [
        { name: 'symmetric', v: [2, 5, 9, 12, 9, 5, 2] },
        { name: 'skewed right', v: [13, 10, 6, 3, 1, 0, 0] },
        { name: 'bimodal', v: [2, 8, 4, 1, 5, 9, 3] },
      ];
      s = panels.map((p, i) => {
        const c = chart({ left: 38 + i * 204, top: 38, w: 160, h: 115, xmax: 7, ymax: 14, ticks: 0, yticks: 2 });
        return c.s + bars(c, p.v, [], accent, .12) + t(118 + i * 204, 190, p.name, 13);
      }).join('');
      s += t(320, 222, 'Shape is about the pattern, not a single outlier. Always report the bin width.', 11.5);
      break;
    }
    case 'bar-vs-histogram': {
      h = 230;
      const c1 = chart({ left: 45, top: 35, w: 225, h: 130, xmax: 4, ymax: 12, yticks: 2 });
      s = c1.s + bars(c1, [7, 11, 4, 2], ['A', 'B', 'C', 'D'], accent, .35) + t(157, 195, 'bar chart: categories', 12);
      const c2 = chart({ left: 345, top: 35, w: 225, h: 130, xmax: 6, ymax: 12, yticks: 2 });
      s += c2.s + bars(c2, [1, 4, 9, 11, 7, 3], ['0–9', '10–19', '20–29', '30–39', '40–49', '50–59'], accent, .08) + t(457, 195, 'histogram: touching bins', 12);
      s += t(320, 220, 'Bar gaps signal separate categories; histogram bars signal adjacent numeric intervals.', 11.5);
      break;
    }
    case 'time-series': {
      h = 230;
      const c = chart({ left: 55, top: 30, w: 500, h: 145, xmax: 12, ymax: 30, yticks: 3, xLabel: 'month' });
      const vals = [12, 15, 14, 18, 22, 26, 25, 27, 24, 20, 17, 15];
      s = c.s + vals.map((v, i) => i ? line(c.x(i - 1), c.y(vals[i - 1]), c.x(i), c.y(v), 'stroke="#487e94" stroke-width="2.2"') : '').join('') +
        vals.map((v, i) => dot(c.x(i), c.y(v)) + t(c.x(i), c.top + c.h + 16, String(i + 1), 9)).join('') + t(320, 218, 'Order matters in a time series; a histogram would erase the seasonal pattern.', 11.5);
      break;
    }
    case 'scatter-direction': {
      h = 235;
      const c = chart({ left: 45, top: 30, w: 530, h: 145, xmax: 10, ymax: 10, xLabel: 'explanatory variable', yLabel: 'response' });
      const pts = [[1, 2], [2, 2.5], [3, 3.6], [4, 3.8], [5, 5.2], [6, 5.6], [7, 6.6], [8, 7.1], [9, 8.2]];
      const pts2 = [[1, 8], [2, 7.2], [3, 7.5], [4, 6.1], [5, 5.8], [6, 4.9], [7, 4.2], [8, 3.1], [9, 2.4]];
      s = c.s + pts.map(([a, b]) => dot(c.x(a), c.y(b))) .join('') + pts2.map(([a, b]) => dot(c.x(a), c.y(b), 3, red)).join('') +
        t(185, 210, 'positive association', 12) + t(470, 210, 'negative association', 12);
      break;
    }
    case 'boxplot': {
      h = 215;
      const x = v => 70 + v * 50;
      s = line(x(0), 95, x(10), 95) + t(x(0), 125, '0', 10) + t(x(10), 125, '10', 10);
      const q1 = 2, med = 4, q3 = 7, lo = 0, hi = 10;
      s += line(x(lo), 95, x(q1), 95) + line(x(q3), 95, x(hi), 95);
      s += rect(x(q1), 72, x(q3) - x(q1), 46, blue) + line(x(med), 72, x(med), 118, 'stroke="#234654" stroke-width="2.4"');
      s += line(x(lo), 88, x(lo), 102) + line(x(hi), 88, x(hi), 102);
      s += dot(x(9.4), 95, 4, red) + t(x(9.4), 65, 'possible outlier', 10);
      s += t(320, 160, 'box = middle half (Q1 to Q3); line = median; whiskers extend to non-outlier values.', 11.5);
      s += t(320, 184, 'Fences: below Q1 − 1.5 IQR or above Q3 + 1.5 IQR.', 11.5);
      break;
    }
    case 'mean-median-skew': {
      h = 220;
      const c = chart({ left: 45, top: 30, w: 530, h: 130, xmax: 10, ymax: 1, yticks: 2 });
      const f = v => Math.exp(-((v - 3) ** 2) / 3) / 2.4 + Math.exp(-((v - 5) ** 2) / 28) / 9;
      s = c.s + curve(c, f) + line(c.x(3.1), c.y(0), c.x(3.1), c.y(.82), 'stroke="#487e94" stroke-width="1.5" stroke-dasharray="4 3"') +
        line(c.x(4.4), c.y(0), c.x(4.4), c.y(.55), 'stroke="#a9554f" stroke-width="1.5" stroke-dasharray="4 3"');
      s += t(c.x(3.1), 48, 'median', 11) + t(c.x(4.4), 70, 'mean', 11, 'middle', red) + t(320, 200, 'Right skew pulls the mean toward the long tail; the median resists.', 11.5);
      break;
    }
    case 'venn': {
      h = 235;
      s = `<circle cx="255" cy="105" r="78" fill="${blue}" fill-opacity=".7" stroke="${ink}"/><circle cx="385" cy="105" r="78" fill="${pale}" fill-opacity=".7" stroke="${ink}"/>`;
      s += t(205, 86, 'A', 18) + t(437, 86, 'B', 18) + t(320, 72, 'A ∩ B', 12) + t(320, 155, 'A ∪ B', 12);
      s += t(320, 210, 'Mutually exclusive means A ∩ B is empty. Independence is a product condition.', 11.5);
      s += t(320, 230, 'They are different ideas, and cannot both hold when both probabilities are positive.', 11.5);
      break;
    }
    case 'counting-tree': {
      h = 235;
      s = t(90, 38, 'first choice', 12) + t(330, 38, 'second choice', 12) + t(535, 38, 'outcomes', 12);
      s += dot(100, 80) + dot(100, 145);
      s += line(100, 80, 300, 62) + line(100, 80, 300, 105) + line(100, 145, 300, 130) + line(100, 145, 300, 175);
      [[300, 62, 'A1'], [300, 105, 'A2'], [300, 130, 'B1'], [300, 175, 'B2']].forEach(([x, y, z]) => { s += dot(x, y) + line(x, y, 470, y) + t(500, y + 4, z, 12, 'middle'); });
      s += t(320, 215, '2 first options × 2 second options = 4 ordered outcomes.', 11.5);
      break;
    }
    case 'conditional-tree': {
      h = 245;
      s = t(85, 36, 'prior', 11) + t(310, 36, 'test result', 11) + t(540, 36, 'joint', 11);
      s += dot(100, 115) + line(100, 115, 285, 70) + line(100, 115, 285, 160);
      s += t(185, 82, 'disease 1%', 11) + t(185, 150, 'no disease 99%', 11);
      s += line(285, 70, 455, 52) + line(285, 70, 455, 92) + line(285, 160, 455, 142) + line(285, 160, 455, 182);
      s += t(370, 48, '+ 99%', 10) + t(370, 104, '− 1%', 10) + t(370, 138, '+ 5%', 10) + t(370, 198, '− 95%', 10);
      s += t(535, 57, '0.0099', 10) + t(535, 97, '0.0001', 10) + t(535, 147, '0.0495', 10) + t(535, 187, '0.9405', 10);
      s += t(320, 226, 'Only the two “+” paths enter the numerator: 0.0099 / (0.0099 + 0.0495).', 11);
      break;
    }
    case 'bayes-frequency': {
      h = 235;
      s = t(320, 30, '10,000 people: natural frequencies', 13);
      s = s + stack({ x: 90, y: 52, w: 460, h: 120, size: 12, rows: [
        ['', 'Test +', 'Test −', 'Total'],
        ['Disease', '99', '1', '100'],
        ['No disease', '495', '9,405', '9,900'],
        ['Total', '594', '9,406', '10,000'],
      ] });
      s += t(320, 205, 'P(disease | positive) = 99 / 594 ≈ 0.167, not 99%.', 12);
      break;
    }
    case 'rvar-bars': {
      h = 225;
      const c = chart({ left: 55, top: 30, w: 500, h: 130, xmax: 4, ymax: .5, yticks: 2, xLabel: 'x', yLabel: 'P(X=x)' });
      s = c.s + bars(c, [.2, .5, .3], ['0', '1', '2'], accent, .45) + t(320, 198, 'The bars sum to 1. The mean is the probability-weighted balance point.', 11.5);
      break;
    }
    case 'binomial-bars': {
      h: 230;
      const c = chart({ left: 55, top: 30, w: 500, h: 135, xmax: 11, ymax: .3, yticks: 2, xLabel: 'number of successes', yLabel: 'probability' });
      const vals = [0.0282, 0.1211, 0.2335, 0.2668, 0.2001, 0.1029, 0.0368, 0.0090, 0.0014, 0.0001, 0.0000];
      s = c.s + bars(c, vals, ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10'], accent, .12) + t(320, 205, 'Binomial n = 10, p = 0.3: mean 3, SD ≈ 1.45.', 11.5);
      break;
    }
    case 'geometric-bars': {
      h = 230;
      const c = chart({ left: 55, top: 30, w: 500, h: 135, xmax: 8, ymax: .25, yticks: 2, xLabel: 'trial of first success', yLabel: 'probability' });
      const vals = [.2, .16, .128, .1024, .0819, .0655, .0524, .0419];
      s = c.s + bars(c, vals, ['1', '2', '3', '4', '5', '6', '7', '8'], accent, .18) + t(320, 205, 'Geometric p = 0.2: probabilities decay by 0.8 each trial; mean 5 trials.', 11.5);
      break;
    }
    case 'poisson-bars': {
      h = 230;
      const c = chart({ left: 55, top: 30, w: 500, h: 135, xmax: 10, ymax: .25, yticks: 2, xLabel: 'count in interval', yLabel: 'probability' });
      const vals = [.1353, .2707, .2707, .1804, .0902, .0361, .0120, .0034, .0009, .0002];
      s = c.s + bars(c, vals, ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9'], accent, .15) + t(320, 205, 'Poisson λ = 2: mean = variance = 2; SD = √2 ≈ 1.414.', 11.5);
      break;
    }
    case 'urn': {
      h = 225;
      s = `<ellipse cx="250" cy="112" rx="95" ry="65" fill="${pale}" stroke="${ink}"/>`;
      for (let i = 0; i < 5; i++) s += `<circle cx="${205 + (i % 3) * 42}" cy="${90 + Math.floor(i / 3) * 42}" r="13" fill="${i < 3 ? red : blue}" stroke="${ink}"/>`;
      s += t(250, 200, '3 red, 2 blue: sampling without replacement changes later probabilities.', 11.5);
      s += t(455, 82, 'P(R₁) = 3/5', 12) + t(455, 112, 'P(R₂ | R₁) = 2/4', 12) + t(455, 142, 'P(R₂ | B₁) = 3/4', 12);
      break;
    }
    case 'density-area': {
      h = 230;
      const c = chart({ left: 55, top: 25, w: 500, h: 145, xmax: 10, ymax: .3, yticks: 2, xLabel: 'x', yLabel: 'density' });
      const f = v => v < 1 ? 0 : v > 9 ? 0 : (Math.PI / 16) * Math.sin((v - 1) * Math.PI / 8);
      s = c.s + `<polygon points="${Array.from({ length: 60 }, (_, i) => { const v = 1 + 4 * i / 59; return `${c.x(v)},${c.y(f(v))}`; }).join(' ')} ${c.x(5)},${c.y(0)} ${c.x(1)},${c.y(0)}" fill="${blue}" fill-opacity=".8"/>`;
      s += curve(c, f) + t(c.x(3), 55, 'area = P(1 < X < 5)', 11) + t(320, 205, 'A density is height; probability is area. Densities may exceed 1 on short intervals.', 11.5);
      break;
    }
    case 'uniform-density': {
      h = 220;
      const c = chart({ left: 55, top: 30, w: 500, h: 130, xmax: 12, ymax: .2, yticks: 2, xLabel: 'minutes', yLabel: 'density' });
      s = c.s + `<rect x="${c.x(2)}" y="${c.y(.125)}" width="${c.x(10) - c.x(2)}" height="${c.y(0) - c.y(.125)}" fill="${blue}" fill-opacity=".75" stroke="${ink}"/>`;
      s += t(320, 200, 'Uniform on 2 to 10: height 1/8, total area 1; P(4 < X < 7) = 3/8.', 11.5);
      break;
    }
    case 'normal-empirical': {
      h = 235;
      const c = chart({ left: 55, top: 25, w: 500, h: 145, xmax: 10, ymax: .45, yticks: 2 });
      s = shadeNormal(c, 5, 1, 2, 3) + shadeNormal(c, 5, 1, 3, 4, '#e4eef2') + shadeNormal(c, 5, 1, 4, 6) + shadeNormal(c, 5, 1, 6, 7, '#e4eef2') + shadeNormal(c, 5, 1, 7, 8) + normal(c, 5, 1);
      s += line(c.x(5), c.y(0), c.x(5), c.y(.42), 'stroke="#234654" stroke-dasharray="4 3"');
      s += t(c.x(5), 20, '68% within 1 SD', 11) + t(c.x(3.5), 188, '13.5%', 10) + t(c.x(6.5), 188, '13.5%', 10) + t(c.x(2.5), 206, '2.35%', 10) + t(c.x(7.5), 206, '2.35%', 10) + t(320, 222, '95% within 2 SD; 99.7% within 3 SD (normal model).', 11.5);
      break;
    }
    case 'z-curve': {
      h = 215;
      const c = chart({ left: 55, top: 25, w: 500, h: 120, xmax: 7, ymax: .45, yticks: 1 });
      s = shadeNormal(c, 3.5, 1, 5, 7) + normal(c, 3.5, 1) + line(c.x(5), c.y(0), c.x(5), c.y(.42), 'stroke="#a9554f" stroke-dasharray="4 3"');
      s += t(c.x(5), 36, 'z = 1.5', 11, 'start', red) + t(320, 175, 'P(Z > 1.5) = 0.0668 from a standard normal table.', 11.5) + t(320, 197, 'The table is supplied; no integration is required.', 11);
      break;
    }
    case 'normal-approx': {
      h = 230;
      const c = chart({ left: 55, top: 25, w: 500, h: 135, xmax: 100, ymax: .09, yticks: 2, xLabel: 'number of successes', yLabel: 'probability' });
      const f = v => Math.exp(-0.5 * ((v - 50) / 5) ** 2) / (5 * Math.sqrt(2 * Math.PI));
      const logC = k => { let out = 0; for (let i = 1; i <= k; i++) out += Math.log((100 - k + i) / i); return out; };
      const bin = k => Math.exp(logC(k) - 100 * Math.log(2));
      let barSvg = '';
      for (let k = 35; k <= 65; k++) {
        const pk = bin(k), xx = c.x(k - .5), yy = c.y(pk), ww = c.x(k + .5) - c.x(k - .5);
        barSvg += `<rect x="${xx}" y="${yy}" width="${ww}" height="${c.top + c.h - yy}" fill="${accent}" fill-opacity=".82" stroke="${ink}" stroke-width=".5"/>`;
        if (k % 5 === 0) barSvg += t(c.x(k), c.top + c.h + 16, String(k), 10);
      }
      s = c.s + barSvg;
      s += `<polyline points="${Array.from({ length: 100 }, (_, i) => { const v = 40 + 20 * i / 99; return `${c.x(v)},${c.y(f(v))}`; }).join(' ')}" fill="none" stroke="#a9554f" stroke-width="2"/>`;
      s += t(320, 205, 'Normal approximation to Binomial(100, 0.5), with a continuity correction.', 11);
      break;
    }
    case 'sampling-dist': {
      h = 235;
      const c = chart({ left: 55, top: 25, w: 500, h: 135, xmax: 12, ymax: .5, yticks: 2, xLabel: 'sample mean', yLabel: 'density' });
      s = normal(c, 6, .45) + normal(c, 6, 1.0, warm) + t(320, 195, 'Larger samples make the sampling distribution narrower: SE = σ / √n.', 11.5) + t(320, 217, 'The centre stays at μ; the spread shrinks.', 11);
      break;
    }
    case 'clt-skew': {
      h = 240;
      const c = chart({ left: 45, top: 25, w: 520, h: 140, xmax: 12, ymax: .5, yticks: 2, xLabel: 'value or sample mean' });
      const f = v => v < 0 ? 0 : Math.exp(-v / 4.5) / 4.5;
      s = c.s + curve(c, f, warm, 2.2) + normal(c, 4.5, .9) + t(75, 190, 'skewed exponential population', 10, 'start') + t(c.x(7.6), 205, 'sample mean, n = 25', 10, 'start') + t(320, 228, 'The CLT describes the sampling distribution of a mean, not the raw population.', 11);
      break;
    }
    case 'se-shrink': {
      h = 220;
      const c = chart({ left: 55, top: 25, w: 500, h: 130, xmax: 10, ymax: 1.1, yticks: 2, xLabel: 'sample size n', yLabel: 'SE relative to σ' });
      s = c.s + curve(c, v => 1 / Math.sqrt(Math.max(v, 1)), accent, 2.5) + dot(c.x(1), c.y(1)) + dot(c.x(4), c.y(.5)) + dot(c.x(9), c.y(1 / 3));
      s += t(320, 195, 'Quadrupling n halves the standard error. Precision has diminishing returns.', 11.5);
      break;
    }
    case 'ci-coverage': {
      h = 235;
      const y = i => 42 + i * 8;
      s = t(320, 25, '20 simulated 95% intervals for a fixed μ', 12);
      s += line(320, 38, 320, 205, 'stroke="#a9554f" stroke-width="1.2" stroke-dasharray="4 3"');
      let hits = 0;
      for (let i = 0; i < 20; i++) {
        const center = 320 + (Math.sin(i * 2.3) * 28 + Math.cos(i * 1.1) * 18);
        const half = 12 + (i % 4) * 3;
        const miss = i === 4 || i === 15;
        if (!miss) hits++;
        s += line(center - half, y(i), center + half, y(i), `stroke="${miss ? red : accent}" stroke-width="3"`);
        s += dot(center, y(i), 2, miss ? red : ink);
      }
      s += t(90, 225, `${hits} of 20 intervals contain μ. Coverage is about the procedure, not one interval.`, 10.5);
      break;
    }
    case 'ci-width': {
      h = 220;
      const c = chart({ left: 55, top: 25, w: 500, h: 130, xmax: 100, ymax: 1.1, yticks: 2, xLabel: 'confidence level (%)', yLabel: 'relative width' });
      s = c.s + curve(c, v => .4 + .6 * v / 100, accent, 2.4) + t(320, 195, 'Higher confidence requires a wider interval when the data and model stay fixed.', 11.5);
      break;
    }
    case 'hypothesis-tail': {
      h = 225;
      const c = chart({ left: 55, top: 25, w: 500, h: 125, xmax: 7, ymax: .45, yticks: 2 });
      s = shadeNormal(c, 3.5, 1, 5.2, 7, blue) + normal(c, 3.5, 1) + line(c.x(5.2), c.y(0), c.x(5.2), c.y(.4), 'stroke="#a9554f" stroke-dasharray="4 3"');
      s += t(c.x(5.2), 36, 'observed z', 11, 'start', red) + t(320, 180, 'One-sided p-value = shaded tail area, assuming H₀ and the model.', 11.5) + t(320, 202, 'It is not the probability that H₀ is true.', 11);
      break;
    }
    case 'errors-power': {
      h = 235;
      s = t(320, 28, 'Decision versus reality', 13);
      s = s + stack({ x: 105, y: 48, w: 430, h: 120, size: 12, rows: [
        ['', 'H₀ true', 'H₀ false'],
        ['Reject H₀', 'Type I (α)', 'correct (power)'],
        ['Do not reject', 'correct', 'Type II (β)'],
      ] });
      s += t(320, 200, 'Power = 1 − β. Lower α and lower β compete for fixed sample size.', 11.5);
      break;
    }
    case 'two-proportions': {
      h: 225;
      const c = chart({ left: 55, top: 30, w: 500, h: 125, xmax: 2, ymax: .8, yticks: 2, yLabel: 'proportion' });
      s = c.s + bars(c, [.6, .4], ['Group A', 'Group B'], accent, .45) + t(320, 190, 'Difference 0.20; uncertainty depends on both sample sizes.', 11.5);
      break;
    }
    case 'chi-square': {
      h = 225;
      s = t(320, 28, 'Observed counts and expected counts', 12);
      s = s + stack({ x: 95, y: 48, w: 450, h: 110, size: 11, rows: [
        ['', 'Outcome A', 'Outcome B'],
        ['Group 1', '30 (25)', '20 (25)'],
        ['Group 2', '20 (25)', '30 (25)'],
      ] });
      s += t(320, 190, 'χ² = Σ (O − E)² / E = 1 + 1 + 1 + 1 = 4; df = 1.', 11.5);
      break;
    }
    case 'correlation': {
      h = 235;
      const c = chart({ left: 55, top: 30, w: 500, h: 140, xmax: 10, ymax: 10, xLabel: 'x', yLabel: 'y' });
      const pts = [[1, 2.2], [2, 2.8], [3, 3.1], [4, 4.5], [5, 4.2], [6, 5.8], [7, 6.5], [8, 6.1], [9, 8.2]];
      const mx = 5, my = 4.82;
      const b = pts.reduce((a, [x, y]) => a + (x - mx) * (y - my), 0) / pts.reduce((a, [x]) => a + (x - mx) ** 2, 0);
      const a0 = my - b * mx;
      s = c.s + line(c.x(0), c.y(a0), c.x(10), c.y(a0 + 10 * b)) + pts.map(([a, b2]) => dot(c.x(a), c.y(b2))).join('');
      s += t(320, 205, 'Least-squares line minimises the sum of squared vertical residuals.', 11.5);
      break;
    }
    case 'residual-plot': {
      h = 225;
      const c = chart({ left: 55, top: 30, w: 500, h: 125, xmax: 10, ymin: -1, ymax: 1, yticks: 2, xLabel: 'fitted value', yLabel: 'residual' });
      s = c.s + line(c.left, c.y(0), c.left + c.w, c.y(0), 'stroke="#a9554f" stroke-dasharray="4 3"');
      const pts = [[1, -.5], [2, -.15], [3, .15], [4, .4], [5, .55], [6, .35], [7, -.05], [8, -.45], [9, -.8]];
      s += pts.map(([a, v]) => dot(c.x(a), c.y(v))).join('') + t(320, 195, 'A curved pattern in residuals warns that a line may be the wrong summary.', 11.5);
      break;
    }
    case 'leverage': {
      h = 230;
      const c = chart({ left: 55, top: 30, w: 500, h: 135, xmax: 10, ymax: 10, xLabel: 'x', yLabel: 'y' });
      const pts = [[1, 2], [2, 2.4], [3, 3.2], [4, 3.8], [5, 4.5], [6, 5.0]];
      s = c.s + pts.map(([a, b]) => dot(c.x(a), c.y(b))).join('') + dot(c.x(9.5), c.y(9.5), 5, red);
      s += t(c.x(9.5), c.y(9.5) - 14, 'high leverage', 10, 'end', red);
      s += line(c.x(0), c.y(1.7), c.x(10), c.y(5.2)) + line(c.x(0), c.y(1.4), c.x(10), c.y(8.3), 'stroke="#a9554f" stroke-dasharray="4 3"');
      s += t(320, 205, 'A distant point can swing the line even when its residual is not large.', 11.5);
      break;
    }
    case 'confounding': {
      h = 230;
      s = rect(55, 80, 130, 55, blue) + t(120, 112, 'Exercise', 14) + rect(455, 80, 130, 55, blue) + t(520, 112, 'Health', 14);
      s += rect(255, 35, 130, 55, pale) + t(320, 67, 'Age / diet', 12);
      s += arrow(185, 100, 255, 85) + arrow(385, 85, 455, 100) + arrow(185, 120, 455, 120);
      s += t(320, 145, 'direct?', 10) + t(320, 190, 'A common cause can create an association without a causal arrow.', 11.5);
      s += t(320, 212, 'Randomisation breaks the back-door paths from treatment to outcome.', 11);
      break;
    }
    case 'design-flow': {
      h = 230;
      s = rect(30, 85, 120, 52, pale) + t(90, 116, 'Population', 12) + arrow(150, 111, 195, 111);
      s += rect(195, 85, 120, 52, pale) + t(255, 116, 'Randomise', 12) + arrow(315, 111, 360, 85) + arrow(315, 111, 360, 142);
      s += rect(360, 55, 130, 48, blue) + t(425, 84, 'Treatment', 12) + rect(360, 135, 130, 48, blue) + t(425, 164, 'Control', 12);
      s += arrow(490, 79, 555, 79) + arrow(490, 159, 555, 159) + t(575, 83, 'outcomes', 10) + t(575, 163, 'outcomes', 10);
      s += t(320, 215, 'Comparison, randomisation, and enough replication make causal claims credible.', 11);
      break;
    }
    case 'simulation-loop': {
      h = 225;
      s = rect(60, 75, 120, 55, pale) + t(120, 107, 'model', 13) + arrow(180, 102, 245, 102);
      s += rect(245, 75, 130, 55, blue) + t(310, 100, 'generate', 12) + t(310, 118, 'synthetic data', 10) + arrow(375, 102, 440, 102);
      s += rect(440, 75, 140, 55, pale) + t(510, 100, 'summarise', 12) + t(510, 118, 'repeat B times', 10);
      s += `<path d="M510,130 C510,180 120,190 120,130" fill="none" stroke="#487e94" stroke-width="1.8" marker-end="url(#arr)"/>`;
      s += `<defs><marker id="arr" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8" fill="#487e94"/></marker></defs>`;
      s += t(320, 205, 'Simulation is an argument about a model, not evidence that the model is true.', 11);
      break;
    }
    case 'p-curve': {
      h = 220;
      const c = chart({ left: 55, top: 30, w: 500, h: 120, xmax: 10, ymax: .5, yticks: 2, xLabel: 'p-value bins', yLabel: 'relative count' });
      s = c.s + bars(c, [.32, .26, .20, .15, .11, .08, .06, .04, .03, .02], ['0–.1', '.1–.2', '.2–.3', '.3–.4', '.4–.5', '.5–.6', '.6–.7', '.7–.8', '.8–.9', '.9–1'], accent, .08);
      s += t(320, 190, 'Selected reporting can make a p-value histogram look nothing like the truth.', 11);
      break;
    }
    default: throw Error(`Unknown figure: ${id}`);
  }
  return wrap(id, h, s);
}

export function coverArt() {
  const c = chart({ left: 120, top: 20, w: 400, h: 180, xmax: 10, ymax: .5, ticks: 0, yticks: 0 });
  const f = v => Math.exp(-0.5 * ((v - 5) / 1.45) ** 2) / (1.45 * Math.sqrt(2 * Math.PI));
  let s = c.s + `<polygon points="${Array.from({ length: 80 }, (_, i) => { const v = 1.3 + 7.4 * i / 79; return `${c.x(v)},${c.y(f(v))}`; }).join(' ')} ${c.x(8.7)},${c.y(0)} ${c.x(1.3)},${c.y(0)}" fill="#cbdfe8" fill-opacity=".75"/>`;
  s += `<polyline points="${Array.from({ length: 120 }, (_, i) => { const v = 1.3 + 7.4 * i / 119; return `${c.x(v)},${c.y(f(v))}`; }).join(' ')}" fill="none" stroke="#234654" stroke-width="2.4"/>`;
  const pts = [[2.1, .07], [3.2, .12], [4.0, .10], [5.0, .17], [5.8, .14], [6.9, .23], [7.9, .20]];
  s += pts.map(([a, b]) => dot(c.x(a), c.y(b), 4)).join('');
  s += t(320, 242, 'DESCRIBE  ·  QUANTIFY  ·  QUALIFY', 13);
  return wrap('cover-probability-statistics', 255, s);
}
