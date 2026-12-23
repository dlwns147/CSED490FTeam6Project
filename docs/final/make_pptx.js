// Builds final_6min.pptx from the deck artifact's current slides (layout copied from the artifact's
// 1920x1080 HTML; 1 px = 1/144 in, font px / 2 = pt). Speaker notes: the EN + KO scripts.
// Usage: NODE_PATH=<dir with pptxgenjs> node make_pptx.js <deck/project dir>
const fs = require('fs');
const path = require('path');
const pptxgen = require('pptxgenjs');

const DECK = process.argv[2];
const F = path.join(__dirname, 'fig');
const ROOT = path.join(__dirname, '..', '..');
const VIDEO = path.join(ROOT, 'demo/videos/2026-12-20/candidate_spatial_lan_t8_20s.mp4');
const POSTER = path.join(__dirname, 'demo/spatial_lan_t8_poster.jpg');

const px = v => v / 144;
const FONT = 'Calibri';
const pres = new pptxgen();
pres.layout = 'LAYOUT_WIDE';
pres.title = 'A Real-Time Robot Policy on a Raspberry Pi';
pres.theme = { headFontFace: FONT, bodyFontFace: FONT };

function notes(id) {
  const f = path.join(DECK, 'slides', id + '.html');
  const m = fs.readFileSync(f, 'utf8').match(/<aside>([\s\S]*?)<\/aside>/);
  if (!m) return '';
  return m[1].replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>');
}
function slide(id) {
  const s = pres.addSlide();
  s.background = { color: 'FFFFFF' };
  const n = notes(id);
  if (n) s.addNotes(n);
  return s;
}
function title(s, t, y = 64) {
  s.addText(t, { x: px(96), y: px(y), w: px(1728), h: px(76), fontFace: FONT, fontSize: 32, color: '000000', margin: 0, valign: 'top', isTextBox: true });
}
function img(s, file, x, y, w, h) { s.addImage({ path: path.join(F, file), x: px(x), y: px(y), w: px(w), h: px(h) }); }
function text(s, t, x, y, w, h, o = {}) {
  s.addText(t, Object.assign({ x: px(x), y: px(y), w: px(w), h: px(h), fontFace: FONT, fontSize: 15, color: '404040', margin: 0, valign: 'top', isTextBox: true }, o));
}
function cite(s, t) { text(s, t, 96, 1000, 1728, 30, { fontSize: 10, color: '7F7F7F' }); }
const CITE_ALL = 'π0.5: Black et al., CoRL 2025 · SmolVLA: Shukor et al., arXiv:2506.01844 (2025) · TurboVLA: Xie et al., arXiv:2607.27205 (2026)';

// 1 cover
let s = slide('cover');
text(s, 'A Real-Time Robot Policy on a Raspberry Pi', 96, 300, 1728, 260, { fontSize: 56, color: '000000', align: 'center', valign: 'middle' });
text(s, 'A small, fast policy for a Raspberry Pi 5 + Hailo-8L NPU, compared with large robot models (VLAs)', 160, 610, 1600, 80, { fontSize: 22, color: '595959', align: 'center' });
text(s, 'CSED490F Deep Learning Implementation · Final project · Team 6', 160, 720, 1600, 50, { fontSize: 16, color: '595959', align: 'center' });

// 2 problem
s = slide('problem');
title(s, 'Problem: VLAs are too slow on a Raspberry Pi');
img(s, 'en_why.png', 285, 166, 1350, 319);
img(s, 'en_probstrip_t8.png', 430, 505, 1060, 394);
text(s, 'Same TurboVLA, same start, bowls sliding at 10 cm/s: only the decision time differs', 96, 915, 1728, 44, { align: 'center' });
cite(s, CITE_ALL);

// 3 approach
s = slide('approach');
title(s, 'Our approach: a policy built for the Pi');
img(s, 'en_approach.png', 154, 166, 1611, 842);

// 4 architecture
s = slide('architecture');
title(s, 'Model architecture: a small model that fits the Pi');
img(s, 'en_components.png', 96, 166, 1728, 703);

// 5 optimization
s = slide('optimization');
title(s, 'Model optimization and implementation');
img(s, 'en_opt.png', 96, 166, 1728, 792);

// 6 training
s = slide('training');
title(s, 'Model optimization: keep the skill');
img(s, 'en_distill.png', 96, 166, 1000, 708);
img(s, 'en_dagger.png', 1182, 175, 600, 359);
text(s, [{ text: 'On the Pi, moving target:', options: { breakLine: true } },
         { text: 'DAgger beats demos-only on every suite', options: { bold: true } }], 1152, 546, 660, 100, { color: '000000', align: 'center', fontSize: 14 });
img(s, 'en_cost.png', 1182, 662, 600, 212);
cite(s, 'DAgger: Ross, Gordon & Bagnell, AISTATS 2011 · CLIP: Radford et al., ICML 2021 · π0.5: Black et al., CoRL 2025');

// 7 setup
s = slide('setup');
title(s, 'Experiment setting');
text(s, 'Target slides at 10 cm/s · 60 episodes per suite, same starts for every policy', 96, 166, 1728, 44);
img(s, 'en_tasks.png', 372, 240, 660, 300);
img(s, 'en_pro.png', 1080, 240, 468, 300);
img(s, 'en_setup_delay.png', 210, 572, 1500, 328);
cite(s, CITE_ALL);

// 8 result
s = slide('result');
title(s, 'Results: LIBERO-PRO with a moving target');
text(s, 'Target slides at 10 cm/s · each policy waits its Pi-measured decision time', 96, 166, 1728, 44);
img(s, 'en_libero_pro.png', 210, 240, 1500, 578);

// 9 analysis
s = slide('analysis');
title(s, 'Ablation: training and speed both help');
text(s, 'Both policies run at 50 ms and at 1.2 s on the same episodes · moving target', 96, 166, 1728, 44);
img(s, 'en_gain.png', 152, 240, 1000, 600);
text(s, [
  { text: 'Training: +9.4', options: { bold: true, color: '2563C9', breakLine: true } },
  { text: 'at the same 1.2 s, ours still beats TurboVLA', options: { breakLine: true } },
  { text: ' ', options: { breakLine: true } },
  { text: 'Speed: +3.6', options: { bold: true, color: '5A6478', breakLine: true } },
  { text: 'running ours at 50 ms instead of 1.2 s adds 3.6', options: { breakLine: true } },
  { text: ' ', options: { breakLine: true } },
  { text: '→ Both count: the training and the fast model', options: { bold: true } },
], 1208, 240, 560, 600, { fontSize: 18, color: '000000', valign: 'middle' });

// 10 demo
s = slide('demo');
title(s, 'Demo: the bowl slides away while TurboVLA thinks');
text(s, '"Pick the bowl beside the plate and put it on the plate" · bowls slide at 10 cm/s', 96, 166, 1728, 44);
s.addMedia({ type: 'video', path: VIDEO, cover: 'image/jpeg;base64,' + fs.readFileSync(POSTER).toString('base64'),
             x: px(100), y: px(240), w: px(1152), h: px(730) });
const H = { bold: true, color: 'FFFFFF', fill: { color: '4472C4' } };
const rows = [
  [{ text: 'Time', options: H }, { text: 'Watch', options: H }],
  ['0–2 s', 'Left: reaches the sliding bowl'],
  ['4.5 s', [{ text: 'Left: bowl on plate → ' }, { text: 'success', options: { bold: true, color: '009E73' } }]],
  ['0–3 s', 'Right: arm barely moves, bowls slide on'],
  ['6–20 s', [{ text: 'Right: arrives late, never grasps → ' }, { text: 'failure', options: { bold: true, color: 'C0392B' } }]],
].map((r, i) => i === 0 ? r : r.map(c => ({ text: c, options: { fill: { color: i % 2 ? 'E9EBF5' : 'CFD5EA' } } })));
s.addTable(rows, { x: px(1300), y: px(390), w: px(520), colW: [px(150), px(370)], fontFace: FONT, fontSize: 14, color: '000000',
                   border: { type: 'solid', pt: 1, color: 'FFFFFF' }, valign: 'middle', margin: 0.06 });

// 11 summary
s = slide('summary');
title(s, 'Conclusion');
text(s, [
  'Large VLAs are too slow on a Raspberry Pi: when the target moves, they miss it.',
  "We built a small policy for the Pi's NPU and CPU that decides in under 50 ms.",
  "Distillation and on-policy training keep the large model's skill in the small one.",
  "With the Pi's real delays, it beats larger VLAs, and both the training and the speed count.",
].map((t, i, a) => ({ text: t, options: { breakLine: i < a.length - 1, paraSpaceAfter: 22 } })), 96, 200, 1728, 420, { fontSize: 18, color: '000000' });

// 12 thanks
s = slide('thanks');
text(s, 'Thank you', 96, 380, 1728, 160, { fontSize: 56, color: '000000', align: 'center', valign: 'middle' });
text(s, 'Questions?', 96, 560, 1728, 70, { fontSize: 22, color: '595959', align: 'center' });

// backups
function backup(id, t) { const b = slide(id); text(b, 'Backup', 96, 64, 400, 36, { fontSize: 14, color: '595959' }); title(b, t, 132); return b; }
s = backup('b-speed', 'Speed sweep and decision-time swap in full');
img(s, 'en_speed.png', 96, 234, 780, 470);
const tH = { bold: true, color: 'FFFFFF', fill: { color: '4472C4' } };
const tr = [['Ours, 50 ms', '81.7', '70.0', '63.3', '60.0'], ['Ours, 1.2 s', '85.8', '66.7', '60.0', '55.8'],
            ['TurboVLA, 50 ms', '77.5', '65.8', '54.2', '53.3'], ['TurboVLA, 1.2 s', '73.3', '55.0', '52.5', '46.7']];
s.addTable([['Success (%)', 'still', '5', '10', '15 cm/s'].map(t => ({ text: t, options: tH })),
            ...tr.map((r, i) => r.map(t => ({ text: t, options: { fill: { color: i % 2 ? 'E9EBF5' : 'CFD5EA' } } })))],
           { x: px(932), y: px(234), w: px(828), colW: [px(300), px(132), px(132), px(132), px(132)], fontFace: FONT, fontSize: 12,
             color: '000000', border: { type: 'solid', pt: 1, color: 'FFFFFF' }, margin: 0.06 });
text(s, 'Swap runs execute 12 actions, then wait for the next decision. Deployed ours (async, chunk 8): moving mean 65.0 vs 64.4 here. Ours at 1.2 s is +4.2 on still targets, unexplained. 1440 runs, none failed to run.',
     932, 520, 828, 200);
s = backup('b-model', 'Inside the model: from pixels to actions');
img(s, 'en_model.png', 160, 234, 1600, 535);
text(s, 'Vision on the NPU, the action head on the CPU; a CLIP text vector, computed once per task, steers the head (FiLM). 21.5M parameters in total.', 96, 801, 1728, 90);
s = backup('b-film', 'How the instruction steers the head (FiLM)');
img(s, 'en_film.png', 160, 234, 1600, 629);
text(s, "The instruction never enters the input; it rescales and shifts the head's features in every block.", 96, 895, 1728, 50);
s = backup('b-data', 'Training data beyond on-policy labels');
img(s, 'en_data.png', 260, 234, 1400, 665);
text(s, 'Paraphrase training, LIBERO-Plus Spatial Language on the Pi: 29 / 30 vs 23 / 30 for the previous head, level with TurboVLA and π0.5.', 96, 931, 1728, 60);

pres.writeFile({ fileName: path.join(__dirname, 'final_6min.pptx') }).then(f => console.log('wrote', f));
