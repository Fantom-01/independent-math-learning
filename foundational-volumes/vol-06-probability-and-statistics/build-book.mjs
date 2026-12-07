import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { spawnSync } from 'node:child_process';
import MarkdownIt from 'markdown-it';
import katex from 'katex';
import { chromium } from 'playwright-core';
import { figure, coverArt } from './figures.mjs';

const root = path.dirname(fileURLToPath(import.meta.url));
const md = new MarkdownIt({ html: true, typographer: true });
md.renderer.rules.table_open = () => '<div class="table-wrap"><table>\n';
md.renderer.rules.table_close = () => '</table></div>\n';
const math = (s, displayMode) => katex.renderToString(s.trim(), {
  displayMode, throwOnError: true, strict: 'error', output: 'htmlAndMathml',
});
let currentChapter = 0;
let figureCount = 0;
const figureCounts = {};
const figureIDs = new Set();
md.block.ruler.before('paragraph', 'display_math', (state, start, end, silent) => {
  if (state.src.slice(state.bMarks[start] + state.tShift[start], state.eMarks[start]).trim() !== '\\[') return false;
  let last = start + 1;
  while (last < end && state.src.slice(state.bMarks[last], state.eMarks[last]).trim() !== '\\]') last++;
  if (last === end) throw new Error('Unclosed display math');
  if (silent) return true;
  state.push('html_block', '', 0).content = `<div class="math-display">${math(state.getLines(start + 1, last, 0, false), true)}</div>\n`;
  state.line = last + 1;
  return true;
});
md.block.ruler.before('paragraph', 'book_figure', (state, start, end, silent) => {
  const first = state.src.slice(state.bMarks[start], state.eMarks[start]).trim();
  const match = first.match(/^:::figure ([\w-]+)$/);
  if (!match) return false;
  let last = start + 1;
  while (last < end && state.src.slice(state.bMarks[last], state.eMarks[last]).trim() !== ':::') last++;
  if (last === end) throw new Error('Unclosed figure');
  if (silent) return true;
  const caption = state.getLines(start + 1, last, 0, false).trim();
  const n = figureCounts[currentChapter] = (figureCounts[currentChapter] ?? 0) + 1;
  if (figureIDs.has(match[1])) throw new Error(`Duplicate figure ${match[1]}`);
  figureIDs.add(match[1]); figureCount++;
  state.push('html_block', '', 0).content = `<figure id="figure-${match[1]}">${figure(match[1])}<figcaption><span class="figure-number">Figure ${currentChapter}.${n}.</span> ${md.renderInline(caption)}</figcaption></figure>\n`;
  state.line = last + 1;
  return true;
});
md.inline.ruler.before('escape', 'inline_math', (state, silent) => {
  if (state.src.slice(state.pos, state.pos + 2) !== '\\(') return false;
  const end = state.src.indexOf('\\)', state.pos + 2);
  if (end === -1) throw new Error('Unclosed inline math');
  if (!silent) state.push('html_inline', '', 0).content = math(state.src.slice(state.pos + 2, end), false);
  state.pos = end + 2;
  return true;
});
md.renderer.rules.heading_open = (tokens, i, options, env, renderer) => {
  const content = tokens[i + 1]?.content ?? '';
  if (/^Worked example/.test(content)) tokens[i].attrJoin('class', 'worked-title');
  if (content === 'Independent exercises') tokens[i].attrJoin('class', 'exercise-section');
  if (content === 'D. Applications') tokens[i].attrJoin('class', 'application-section');
  return renderer.renderToken(tokens, i, options);
};

const escape = md.utils.escapeHtml;
const id = label => label.replaceAll('.', '-');
const chapters = [];
const allLabels = [];
const files = (await fs.readdir(path.join(root, 'chapters'))).filter(f => f.endsWith('.md')).sort();
if (files.length !== 16) throw new Error(`Expected 16 chapters, found ${files.length}`);
for (const file of files) {
  const source = await fs.readFile(path.join(root, 'chapters', file), 'utf8');
  const [questions, answers] = source.split('<!-- SOLUTIONS -->');
  if (answers === undefined) throw new Error(`No solutions separator: ${file}`);
  const title = questions.match(/^# (.+)$/m)[1];
  const number = Number(title.split('.')[0]);
  if (!Number.isInteger(number) || number < 1 || number > 16) throw new Error(`Bad chapter title: ${file}`);
  currentChapter = number;
  const q = [...questions.matchAll(/^- \*\*(\d+\.(?:R\d+|G\d+|\d+)):\*\*/gm)].map(m => m[1]);
  const a = [...answers.matchAll(/^\*\*(\d+\.(?:R\d+|G\d+|\d+))\*\*/gm)].map(m => m[1]);
  if (JSON.stringify(q) !== JSON.stringify(a) || q.some(l => !l.startsWith(`${number}.`))) throw new Error(`Question/solution mismatch in ${file}`);
  if (q.length !== 25) throw new Error(`Expected 25 indexed questions in ${file}, found ${q.length}`);
  const readiness = q.filter(l => /R\d+$/.test(l)).length;
  const guided = q.filter(l => /G\d+$/.test(l)).length;
  const independent = q.filter(l => /\.\d+$/.test(l)).length;
  if (readiness !== 3 || guided !== 2 || independent !== 20) throw new Error(`Question mix wrong in ${file}`);
  allLabels.push(...q);
  const linkedQ = questions.replace(
    /^- \*\*(\d+\.(?:R\d+|G\d+|\d+)):\*\*/gm,
    (_, label) => `- <a class="question-label" id="question-${id(label)}" href="#answer-${id(label)}" title="Go to worked solution">${label}</a>:`,
  );
  let questionHTML = md.render(linkedQ).replace('<h1>', `<h1 id="chapter-${number}">`);
  questionHTML = questionHTML.replace(/<li>(?=(?:<p>)?<a class="question-label")/g, '<li class="question">');
  const pieces = answers.split(/(?=^\*\*\d+\.(?:R\d+|G\d+|\d+)\*\*)/m);
  let answerHTML = '';
  for (const piece of pieces) {
    const match = piece.match(/^\*\*(\d+\.(?:R\d+|G\d+|\d+))\*\*/);
    if (!match) continue;
    const clean = piece.trim();
    const linked = clean.replace(/^\*\*(\d+\.(?:R\d+|G\d+|\d+))\*\*/, (_, label) =>
      `<a class="answer-label" id="answer-${id(label)}" href="#question-${id(label)}" title="Return to question">${label}<span class="return-label">↩ back to question</span></a>`,
    );
    answerHTML += `<div class="solution">${md.render(linked)}</div>\n`;
  }
  chapters.push({ number, title, questionHTML, answerHTML, count: q.length, readiness, guided, independent });
}
if (allLabels.length !== new Set(allLabels).size) throw new Error('Duplicate question labels');
if (allLabels.length !== 400) throw new Error(`Expected 400 question labels, found ${allLabels.length}`);

const frontSource = await fs.readFile(path.join(root, 'front-matter.md'), 'utf8');
const front = md.render(frontSource.replace(/^# .+\n\n\*\*.+\*\*\n\n/, ''))
  .replace('<h2>', '<h2 id="how-to-use">');
const reference = md.render(await fs.readFile(path.join(root, 'reference.md'), 'utf8'))
  .replace('<h1>', '<h1 id="quick-reference">');
const css = await fs.readFile(path.join(root, 'book.css'), 'utf8');
const katexFile = path.join(root, 'node_modules/katex/dist/katex.min.css');
const katexCSS = (await fs.readFile(katexFile, 'utf8')).replace(/url\(([^)]+)\)/g, (_, value) => {
  const clean = value.replace(/^['"]|['"]$/g, '');
  return `url("${pathToFileURL(path.resolve(path.dirname(katexFile), clean)).href}")`;
});
const entries = [
  { anchor: 'how-to-use', title: 'How to use this book' },
  ...chapters.map(c => ({ anchor: `chapter-${c.number}`, title: c.title })),
  { anchor: 'quick-reference', title: 'Quick reference · Glossary, symbols, and tables' },
  { anchor: 'worked-solutions', title: 'Worked solutions' },
  ...chapters.map(c => ({ anchor: `solutions-${c.number}`, title: `Solutions · Chapter ${c.number}`, minor: true })),
];
function documentHTML(pageMap = {}) {
  const tocRow = e =>
    `<a class="toc-row${e.minor ? ' minor' : ''}" href="#${e.anchor}"><span class="title">${escape(e.title)}</span><span class="page">${pageMap[e.anchor] ?? '—'}</span></a>`;
  const contents = `<nav class="contents" aria-label="Contents"><h1 id="contents">Contents</h1>${entries.filter(e => !e.minor).map(tocRow).join('')}<div class="solution-contents">${entries.filter(e => e.minor).map(tocRow).join('')}</div><p class="toc-note">Page numbers refer to the PDF's numbered pages, including the cover. Every question links to its worked solution; every solution links back. Chapter and section bookmarks are available in the PDF sidebar.</p></nav>`;
  return `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Probability and Statistics · Volume 6</title><style>${katexCSS}</style><style>${css}
  .contents .minor { font-size:9pt; padding:5px 0 5px 17px; }
  </style></head><body><main>
  <section class="cover"><div class="series">Mathematics for Independent Learners</div><h1>Probability<br>and Statistics</h1><div class="volume">Volume 6</div><div class="cover-line"></div><p class="subtitle">Uncertainty, data, and inference without shortcuts</p>${coverArt()}<p class="edition">First study edition · 2026</p></section>
  ${contents}<section class="front">${front}</section>
  ${chapters.map(c => `<section class="chapter" aria-label="Chapter ${c.number}">${c.questionHTML}</section>`).join('\n')}
  <section class="reference">${reference}</section>
  <section class="solutions"><h1 id="worked-solutions">Worked Solutions</h1><p class="part-note">Try each question before reading its solution. A different method can be correct: compare the reasoning as well as the result. Click a solution label to return to the question.</p>${chapters.map((c, i) => `<h2 id="solutions-${c.number}" class="solution-chapter${i === 0 ? ' first' : ''}">Chapter ${escape(c.title)}</h2>${c.answerHTML}`).join('\n')}</section>
  </main></body></html>`;
}
const htmlPath = path.join(root, 'probability-and-statistics.html');
const pdfPath = path.join(root, 'probability-and-statistics.pdf');
const python = process.env.PYTHON ?? path.join(root, '.venv/bin/python');
const browser = await chromium.launch({
  executablePath: process.env.CHROME_PATH ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  headless: true,
});
try {
  const page = await browser.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  let pageMap = {};
  let previousMap = null;
  for (let pass = 0; pass < 6; pass++) {
    await fs.writeFile(htmlPath, documentHTML(pageMap));
    await page.goto(pathToFileURL(htmlPath).href, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    await page.pdf({
      path: pdfPath, format: 'A4', printBackground: true, preferCSSPageSize: true,
      tagged: true, outline: true, displayHeaderFooter: true,
      headerTemplate: '<div style="font:8px Arial;color:#65737c;width:100%;margin:0 19mm;">PROBABILITY AND STATISTICS · VOLUME 6</div>',
      footerTemplate: '<div style="font:8px Arial;color:#65737c;width:100%;margin:0 19mm;display:flex;justify-content:space-between;"><span>Mathematics for Independent Learners</span><span class="pageNumber"></span></div>',
    });
    const inspected = spawnSync(python, [path.join(root, 'inspect-pdf.py'), '--map', pdfPath], { encoding: 'utf8' });
    if (inspected.status !== 0) throw new Error(inspected.stderr || inspected.stdout || 'PDF inspection failed');
    const next = JSON.parse(inspected.stdout);
    const stable = entries.every(e => pageMap[e.anchor] === next[e.anchor]);
    if (stable) { pageMap = next; break; }
    if (pass === 5) throw new Error('Contents pagination failed to stabilise');
    previousMap = { ...next };
    pageMap = next;
  }
  if (!previousMap) previousMap = pageMap;
  const audit = await page.evaluate(() => {
    const links = [...document.querySelectorAll('a[href^="#"]')];
    const ids = [...document.querySelectorAll('[id]')].map(e => e.id);
    return {
      questionCount: document.querySelectorAll('.question-label').length,
      solutionCount: document.querySelectorAll('.answer-label').length,
      mathExpressions: document.querySelectorAll('.katex').length,
      figures: document.querySelectorAll('figure').length,
      brokenLinks: links.filter(a => !document.getElementById(a.getAttribute('href').slice(1))).map(a => a.getAttribute('href')),
      duplicateIDs: ids.filter((v, i) => ids.indexOf(v) !== i),
      mathOverflow: [...document.querySelectorAll('.math-display')].filter(e => e.scrollWidth > e.clientWidth + 1).length,
      rawLatex: document.body.innerText.includes('\\frac'),
      rawBold: document.body.innerText.includes('**'),
    };
  });
  if (audit.questionCount !== allLabels.length || audit.solutionCount !== allLabels.length || audit.brokenLinks.length || audit.duplicateIDs.length || audit.mathOverflow || audit.rawLatex || audit.rawBold || errors.length) {
    throw new Error(`Browser audit failed: ${JSON.stringify({ audit, errors })}`);
  }
  const manuscript = [
    frontSource,
    ...await Promise.all(files.map(async f => (await fs.readFile(path.join(root, 'chapters', f), 'utf8')).split('<!-- SOLUTIONS -->')[0])),
    await fs.readFile(path.join(root, 'reference.md'), 'utf8'),
    '# Worked Solutions\n',
    ...await Promise.all(files.map(async (f, i) => `## Chapter ${i + 1}\n\n${(await fs.readFile(path.join(root, 'chapters', f), 'utf8')).split('<!-- SOLUTIONS -->')[1]}`)),
  ].join('\n\n---\n\n');
  await fs.writeFile(path.join(root, 'complete-manuscript.md'), manuscript);
  await fs.writeFile(path.join(root, 'build-audit.json'), JSON.stringify({
    ...audit,
    chapters: chapters.map(c => ({ number: c.number, title: c.title, questions: c.count, readiness: c.readiness, guided: c.guided, independent: c.independent })),
    contents: pageMap,
  }, null, 2));
  console.log(JSON.stringify(audit, null, 2));
  console.log(`Built ${pdfPath}`);
} finally { await browser.close(); }
