// Run: npm i jsdom (in any temp dir, then NODE_PATH=<that dir>/node_modules) ; node tests/check_source_stamps.js
// Runs the REAL code lifted out of index.html (not a copy) against a fake DOM.
const fs = require('fs'); const { JSDOM } = require('jsdom');
const html = fs.readFileSync(require('path').join(__dirname, '..', 'index.html'), 'utf8');
const dom = new JSDOM('<div id="c"></div>'); const document = dom.window.document;
const sb = { storage: { from: () => ({ createSignedUrl: async () => ({}) }) } };

// --- the stamp block, between its two markers
const a = html.indexOf('const sourceStamp = (p, secLabel, qNum) => {');
const b = html.indexOf('let wsRefresh = null;');
if (a < 0 || b < 0) throw new Error('markers not found');
const stampSrc = html.slice(a, b);
// --- assemble()
const a2 = html.indexOf('function assemble(rows, lk){'), b2 = html.indexOf('function applyQuestions');
const asmSrc = html.slice(a2, b2);

const draw = new Function('document', 'sb', 'q', 'el', stampSrc + '\nreturn el;');
const assemble = new Function('byCode', asmSrc + '\nreturn assemble;')(() => 0);

let fails = 0; const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; };
const papers = [
  { id: 'p1', school: 'EJC', year: 2024, level: 'H2', paper_number: 1, source_path: null },
  { id: 'p2', school: 'CJC', year: 2024, level: 'H2', paper_number: 1, source_path: null },
  { id: 'p3', school: 'HCI', year: 2026, level: 'H2', paper_number: 1, source_path: null }];
const rows = [{ id: 'q7', paper_id: 'p1', type: 'mcq', section_label: null, question_number: 7, status: 'approved' },
              { id: 'q9', paper_id: 'p1', type: 'mcq', section_label: null, question_number: 9, status: 'approved' }];
const lkBase = { papers, topics: [], los: [], types: [] };

// A. assemble: sources attached, oldest first; a question without any gets []
let out = assemble(rows, { ...lkBase, sources: [
  { question_id: 'q7', paper_id: 'p3', question_number: 1, section_label: null },
  { question_id: 'q7', paper_id: 'p2', question_number: 1, section_label: null },
  { question_id: 'q7', paper_id: 'gone', question_number: 5, section_label: null }] });
ok(out[0].sources.length === 2, 'assemble: 2 sources attached (the one whose paper is unknown is dropped)');
ok(out[0].sources[0].paper.school === 'CJC' && out[0].sources[1].paper.school === 'HCI', 'assemble: sources sorted oldest first (CJC 2024, HCI 2026)');
ok(Array.isArray(out[1].sources) && out[1].sources.length === 0, 'assemble: a question with no repeats has sources = []');
out = assemble(rows, lkBase);      // a list cached BEFORE question_sources existed has no lk.sources
ok(out[0].sources.length === 0, 'assemble: a cached lookup without sources does not throw');

// B. the card
const q7 = assemble(rows, { ...lkBase, sources: [
  { question_id: 'q7', paper_id: 'p2', question_number: 1, section_label: null },
  { question_id: 'q7', paper_id: 'p3', question_number: 1, section_label: null }] })[0];
let el = draw(document, sb, q7, document.createElement('div'));
const wrap = el.querySelector(':scope > .sources');
ok(!!wrap && wrap.children.length === 3, 'card: 3 stamps inside one .sources wrapper');
const texts = [...wrap.querySelectorAll('.source')].map(s => [...s.children].map(c => c.textContent).join(' / '));
ok(texts[0] === 'EJC 2024 / H2 P1 MCQ 7', 'card: own stamp  -> ' + texts[0]);
ok(texts[1] === 'CJC 2024 / H2 P1 MCQ 1' && texts[2] === 'HCI 2026 / H2 P1 MCQ 1', 'card: source stamps -> ' + texts[1] + ' | ' + texts[2]);

const q9 = assemble(rows, lkBase)[1];
el = draw(document, sb, q9, document.createElement('div'));
ok(el.children.length === 1 && el.firstElementChild.classList.contains('source') && !el.querySelector('.sources'),
   'card: no repeats -> ONE plain .source, no wrapper (layout unchanged)');
ok([...el.firstElementChild.children].map(c => c.textContent).join(' / ') === 'EJC 2024 / H2 P1 MCQ 9', 'card: single stamp text unchanged');

const noPaper = { ...q9, paper: null, sources: [] };
el = draw(document, sb, noPaper, document.createElement('div'));
ok(el.children.length === 0, 'card: question with no paper draws no stamp (as before)');
console.log(fails ? '\n' + fails + ' FAILED' : '\nall passed'); process.exit(fails ? 1 : 0);
