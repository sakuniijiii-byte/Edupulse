/* EduPulse Lectures v3 (fresh) — premium interactive whiteboard lecture.
   Source of #ep-lectures-js in index.html (CSS: Js/lectures.css).
   Scene sync: each scene script is chunked per board line; cue fractions
   = chunk char-offsets / total chars, so words, diagrams, captions and
   the teacher face land on the spoken moment. Timed fallback (wall-clock)
   when audio is unavailable. */
(function () {
'use strict';
var D = document, W = window;
function $(id) { return D.getElementById(id); }
function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
function pad2(n) { return (n < 10 ? '0' : '') + n; }
function fmtT(sec) { if (!isFinite(sec) || sec < 0) sec = 0; var m = Math.floor(sec / 60), s = Math.floor(sec % 60); return m + ':' + pad2(s); }
function fmtLine(s) {
  return esc(s)
    .replace(/\*\*([^*]+)\*\*/g, '<span class="lw3-hl">$1</span>')
    .replace(/\b(Homo|Mangifera|Panthera|Felis|Canis|Solanum)\b/g, '<span class="lw3-tc-genus">$1</span>')
    .replace(/\b(sapiens|indica|leo|tigris|domestica|melongena)\b/g, '<span class="lw3-tc-epithet">$1</span>')
    .replace(/\bSpecies\b/g, '<span class="lw3-tc-species">Species</span>');
}
function pick(a) { return a[Math.floor(Math.random() * a.length)]; }

/* ---------------- teacher face (redrawn from generated reference) ---------------- */
var FACE_SVG = '<svg id="lw3-face-svg" class="lw-face-svg lw-teacher expr-neutral" viewBox="0 0 200 200" preserveAspectRatio="xMidYMax meet" aria-hidden="true"><ellipse cx="100" cy="195" rx="60" ry="4.5" fill="rgba(10,18,14,.28)"/><path d="M42 200 L48 134 Q100 116 152 134 L158 200 Z" fill="#26583e"/><path d="M100 122 Q132 126 152 134 L158 200 L120 200 Q112 158 100 122 Z" fill="rgba(0,0,0,.10)"/><ellipse cx="74" cy="170" rx="24" ry="28" fill="rgba(255,255,255,.06)"/><path d="M89 94 L111 94 L112 122 Q100 128 88 122 Z" fill="#e89a5e"/><ellipse cx="100" cy="112" rx="9" ry="4" fill="#d98a4e" opacity=".5"/><path d="M83 116 L100 138 L117 116 L112 110 L100 122 L88 110 Z" fill="#f2ede0"/><path d="M83 116 L100 138 L95 143 L79 121 Z" fill="#e3dac6"/><path d="M117 116 L100 138 L105 143 L121 121 Z" fill="#e3dac6"/><g class="lw-arm-wave"><path d="M56 130 Q38 120 29 97 L44 88 Q52 105 63 117 Z" fill="#26583e"/><path d="M44 88 L29 97 L26 89 L41 80 Z" fill="#1d4630"/><ellipse cx="34" cy="79" rx="8" ry="9" fill="#f0aa73" transform="rotate(-10 34 79)"/><ellipse cx="26.5" cy="68" rx="2.7" ry="6.8" fill="#f0aa73" transform="rotate(-18 26.5 68)"/><ellipse cx="32.5" cy="63.5" rx="2.7" ry="7.2" fill="#f0aa73" transform="rotate(-6 32.5 63.5)"/><ellipse cx="38.5" cy="63.5" rx="2.7" ry="7.2" fill="#f0aa73" transform="rotate(6 38.5 63.5)"/><ellipse cx="44" cy="67" rx="2.7" ry="6.8" fill="#f0aa73" transform="rotate(17 44 67)"/><ellipse cx="23.5" cy="81" rx="2.5" ry="5.2" fill="#f0aa73" transform="rotate(-40 23.5 81)"/></g><g class="lw-arm-stick"><path d="M144 130 Q162 120 171 99 L156 90 Q148 106 137 117 Z" fill="#26583e"/><path d="M156 90 L171 99 L174 91 L159 82 Z" fill="#1d4630"/><line x1="169" y1="97" x2="197" y2="22" stroke="#c99a63" stroke-width="5" stroke-linecap="round"/><line x1="167" y1="93" x2="192" y2="30" stroke="#dcb183" stroke-width="1.6" stroke-linecap="round" opacity=".75"/><circle cx="167" cy="92" r="8.5" fill="#f0aa73"/><path d="M160 88 Q167 84 173 89" stroke="#cf8550" stroke-width="1.8" fill="none" stroke-linecap="round"/></g><g transform="translate(33,2) scale(1.34)"><g class="lw-teacher-head"><ellipse cx="23" cy="50" rx="5" ry="7" fill="#eda76f"/><ellipse cx="77" cy="50" rx="5" ry="7" fill="#eda76f"/><path d="M23 47 Q22 50 23 53.5" stroke="#cf8550" stroke-width="1.7" fill="none" stroke-linecap="round"/><path d="M77 47 Q78 50 77 53.5" stroke="#cf8550" stroke-width="1.7" fill="none" stroke-linecap="round"/><ellipse cx="50" cy="47" rx="26" ry="27.5" fill="#f0aa73"/><path class="lw-beard" d="M24 46 Q25 76 50 80.5 Q75 76 76 46 Q73 63 66 69 Q58 75 50 75 Q42 75 34 69 Q27 63 24 46 Z" fill="#38281b"/><ellipse class="lw-soulpatch" cx="50" cy="74.8" rx="3.8" ry="2.2" fill="#38281b"/><path class="lw-moustache" d="M38 62.5 Q44 59.5 50 61.5 Q56 59.5 62 62.5 Q57 66 50 65 Q43 66 38 62.5 Z" fill="#38281b"/><path d="M41 66.5 Q50 70.5 59 66.5 Q50 68.4 41 66.5 Z" id="lw3-mouth" fill="#9c3d2e"/><ellipse id="lw3-tongue" cx="50" cy="70.5" rx="5" ry="2" fill="#e2746b" opacity="0"/><path id="lw3-teeth" d="M43.5 66.8 Q50 69.6 56.5 66.8 L55.5 69.6 Q50 71.4 44.5 69.6 Z" fill="#ffffff" opacity="0"/><path d="M22 54 Q17 20 40 10 Q56 3 69 11 Q82 19 79 50 Q77 30 65 23 Q50 15 35 24 Q25 31 22 54 Z" fill="#39291a"/><path d="M30 35 Q42 22 59 22" stroke="#5a4230" stroke-width="2.2" fill="none" stroke-linecap="round" opacity=".8"/><path d="M28 45 Q41 31 61 30" stroke="#5a4230" stroke-width="2.2" fill="none" stroke-linecap="round" opacity=".7"/><path d="M64 17 Q72 27 73 40" stroke="#5a4230" stroke-width="2.2" fill="none" stroke-linecap="round" opacity=".7"/><path class="lw-brow lw-brow-l" d="M32 40.5 Q39 37 46.5 39.5" stroke="#2a1d12" stroke-width="3.8" fill="none" stroke-linecap="round"/><path class="lw-brow lw-brow-r" d="M53.5 39.5 Q61 37 68 40.5" stroke="#2a1d12" stroke-width="3.8" fill="none" stroke-linecap="round"/><ellipse class="lw-eye" cx="39.5" cy="48" rx="5" ry="4.2" fill="#ffffff"/><ellipse class="lw-eye" cx="60.5" cy="48" rx="5" ry="4.2" fill="#ffffff"/><g class="lw-pupils"><circle cx="39.5" cy="48.3" r="2.4" fill="#2b2119"/><circle cx="60.5" cy="48.3" r="2.4" fill="#2b2119"/><circle cx="40.4" cy="47.3" r="0.9" fill="#ffffff" opacity=".9"/><circle cx="61.4" cy="47.3" r="0.9" fill="#ffffff" opacity=".9"/></g><g fill="none" stroke="#191919" stroke-width="2.6"><circle cx="39.5" cy="48" r="9.4"/><circle cx="60.5" cy="48" r="9.4"/><path d="M48.9 46.5 L51.1 46.5"/><path d="M30.1 45 L23.5 43.5"/><path d="M69.9 45 L76.5 43.5"/></g><path d="M50 52 Q52.5 58 49 60.5" stroke="#cf8550" stroke-width="2.4" fill="none" stroke-linecap="round"/><ellipse class="lw-cheek" cx="33.5" cy="59.5" rx="4.8" ry="2.9" fill="#e88ca0" opacity="0"/><ellipse class="lw-cheek" cx="66.5" cy="59.5" rx="4.8" ry="2.9" fill="#e88ca0" opacity="0"/></g></g></svg>';
var MOUTHS = {
  closed: 'M41 66.5 Q50 70.5 59 66.5 Q50 68.4 41 66.5 Z',
  flat: 'M43 68.5 Q50 69.6 57 68.5 Q50 70.6 43 68.5 Z',
  grin: 'M39 64.8 Q50 70 61 64.8 Q59.5 74.5 50 74.5 Q40.5 74.5 39 64.8 Z',
  small: 'M43 66 Q50 69.5 57 66 Q55.5 73 50 73.2 Q44.5 73 43 66 Z',
  wide: 'M40 65.5 Q50 70 60 65.5 Q57.5 76 50 76 Q42.5 76 40 65.5 Z',
  oo: 'M45.5 65.5 Q50 62.8 54.5 65.5 Q54.8 73.5 50 74 Q45.2 73.5 45.5 65.5 Z'
};
var EXPR_MOUTH = { neutral: 'closed', happy: 'grin', excited: 'wide', surprised: 'oo', thinking: 'flat', encourage: 'closed' };
var LW_NOTES_URL = 'https://ncert.nic.in/ncerts/l/kebo101.pdf';

/* ---------------- diagrams ---------------- */
function diaTitle(txt, fs) {
  return '<text x="6" y="20" class="ltr" font-size="' + (fs || 16) + '" font-weight="700" fill="#1d4e89">' + txt + '</text><path class="dr dr-t" pathLength="100" style="animation-delay:.15s" d="M6 28 Q85 34 175 28"/>';
}
function diaDiversity() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Diversity tree">';
  s += diaTitle('Diversity — bade numbers');
  s += '<g class="rays"><circle class="dr dr-o" pathLength="100" style="animation-delay:.25s" cx="264" cy="40" r="11"/><path class="dr dr-o thin" pathLength="100" style="animation-delay:.4s" d="M264 18v-6 M264 62v6 M242 40h-6 M286 40h6 M249 25l-5-5 M279 25l5-5 M249 55l-5 5 M279 55l5 5"/></g>';
  s += '<g class="bob"><path class="dr dr-d thin" pathLength="100" style="animation-delay:1s" d="M196 56 q6-6 12 0 q6-6 12 0"/><path class="dr dr-d thin" pathLength="100" style="animation-delay:1.15s" d="M228 72 q5-5 10 0 q5-5 10 0"/></g>';
  s += '<path class="dr" pathLength="100" style="animation-delay:.3s;animation-duration:1.3s" d="M92 170 C90 142 92 122 96 102 M97 120 C84 110 74 102 66 90 M98 114 C111 104 121 98 129 86"/>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.8s" cx="68" cy="74" r="23"/>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.95s" cx="118" cy="68" r="25"/>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:1.1s" cx="94" cy="50" r="21"/>';
  s += '<g class="idle-sway">';
  s += '<ellipse class="flf pp" style="animation-delay:1.25s" cx="56" cy="62" rx="7" ry="4.5" fill="#059669"/>';
  s += '<ellipse class="flf pp" style="animation-delay:1.35s" cx="134" cy="58" rx="7" ry="4.5" fill="#059669"/>';
  s += '<ellipse class="flf pp" style="animation-delay:1.45s" cx="94" cy="38" rx="7" ry="4.5" fill="#34d399"/>';
  s += '<ellipse class="flf pp" style="animation-delay:1.55s" cx="76" cy="88" rx="6" ry="4" fill="#34d399"/>';
  s += '<ellipse class="flf pp" style="animation-delay:1.65s" cx="122" cy="86" rx="6" ry="4" fill="#059669"/>';
  s += '</g>';
  s += '<path class="dr dr-d" pathLength="100" style="animation-delay:.45s" d="M14 172 Q150 180 288 172"/>';
  s += '<path class="dr dr-g thin" pathLength="100" style="animation-delay:1.5s" d="M38 170 q2-9 7-12 M46 170 q-2-8-6-11 M150 173 q2-8 6-11"/>';
  s += '<text x="158" y="112" class="ltr" font-size="28" font-weight="700" fill="#047857"><tspan data-count="8.7">0.0</tspan><tspan font-size="16">M</tspan></text>';
  s += '<text x="160" y="130" class="ltr fl" style="animation-delay:1.3s" font-size="12.5" fill="#475569">estimated species</text>';
  s += '<text x="158" y="156" class="ltr" font-size="24" font-weight="700" fill="#b91c1c"><tspan data-count="1.7">0.0</tspan><tspan font-size="14">M</tspan></text>';
  s += '<text x="160" y="172" class="ltr fl" style="animation-delay:1.5s" font-size="12.5" fill="#475569">described so far</text>';
  s += '<rect class="dr dr-d thin" pathLength="100" x="160" y="180" width="118" height="7" rx="3.5"/>';
  s += '<rect class="flf barfill" x="160" y="180" width="118" height="7" rx="3.5" fill="#14b8a6"/>';
  s += '<text x="6" y="198" class="ltr fl" style="animation-delay:1.7s" font-size="12.5" fill="#475569">Sirf ~20% mile — baaki abhi unknown!</text>';
  s += '<text x="6" y="212" class="ltr fl" style="animation-delay:1.85s" font-size="11.5" fill="#0f766e">Plants · Animals · Fungi · Microbes</text>';
  s += '</svg></div>';
  return s;
}
function diaGrowth() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 206" role="img" aria-label="Growth intrinsic extrinsic">';
  s += diaTitle('Growth — andar ya bahar se?');
  s += '<path class="dr" pathLength="100" style="animation-delay:.25s;animation-duration:1.2s" d="M16 158 L68 66 L80 88 L90 74 L138 158"/>';
  s += '<path class="flf pp" style="animation-delay:.9s" d="M68 66 L80 88 L73 82 L68 90 L62 80 Z" fill="#e0f2fe"/>';
  s += '<polygon class="dr dr-t" pathLength="100" style="animation-delay:.6s" points="158,116 172,138 158,162 144,138"/>';
  s += '<path class="dr dr-t thin" pathLength="100" style="animation-delay:.85s" d="M144 138 H172 M158 116 V162"/>';
  s += '<path class="dr dr-d" pathLength="100" style="animation-delay:.35s" d="M200 164 Q246 170 292 164"/>';
  s += '<path class="dr dr-g" pathLength="100" style="animation-delay:.55s" d="M246 164 C244 142 246 126 248 110"/>';
  s += '<path class="flf pp" style="animation-delay:1s" d="M248 122 C230 118 220 104 220 90 C236 92 246 104 248 122 Z" fill="#059669"/>';
  s += '<path class="flf pp" style="animation-delay:1.15s" d="M248 122 C266 118 276 104 276 90 C260 92 250 104 248 122 Z" fill="#059669"/>';
  s += '<ellipse class="flf pp" style="animation-delay:1.3s" cx="248" cy="100" rx="5" ry="8" fill="#34d399"/>';
  s += '<text x="10" y="184" class="ltr fl" style="animation-delay:1.2s" font-size="12" fill="#b91c1c">Pahaad · crystal — extrinsic ✗</text>';
  s += '<text x="184" y="184" class="ltr fl" style="animation-delay:1.35s" font-size="12" fill="#047857">Plant — intrinsic ✓</text>';
  s += '<text x="6" y="202" class="ltr fl" style="animation-delay:1.55s" font-size="11.5" fill="#475569">Mule + worker honeybee sterile — phir bhi living!</text>';
  s += '</svg></div>';
  return s;
}
function diaTrio() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Defining trio icons">';
  s += diaTitle('Defining Trio — bina exception');
  s += '<ellipse class="dr dr-t" pathLength="100" style="animation-delay:.2s" cx="50" cy="95" rx="34" ry="12" transform="rotate(0 50 95)"/>';
  s += '<ellipse class="dr dr-t" pathLength="100" style="animation-delay:.34s" cx="50" cy="95" rx="34" ry="12" transform="rotate(60 50 95)"/>';
  s += '<ellipse class="dr dr-t" pathLength="100" style="animation-delay:.48s" cx="50" cy="95" rx="34" ry="12" transform="rotate(120 50 95)"/>';
  s += '<circle class="flf pp" style="animation-delay:.65s" cx="50" cy="95" r="7" fill="#0d9488"/>';
  s += '<circle class="dr" pathLength="100" style="animation-delay:.3s" cx="150" cy="95" r="34"/>';
  s += '<circle class="flf pp" style="animation-delay:.8s" cx="146" cy="92" r="11" fill="#2563eb"/>';
  s += '<path class="dr thin" pathLength="100" style="animation-delay:.95s" d="M126 112 q12-12 24-5 q12 7 24-4 q10-8 20-2"/>';
  s += '<path class="dr dr-p" pathLength="100" style="animation-delay:.3s" d="M216 95 Q250 60 284 95 Q250 130 216 95"/>';
  s += '<circle class="dr dr-p" pathLength="100" style="animation-delay:.65s" cx="250" cy="95" r="11"/>';
  s += '<circle class="flf pp" style="animation-delay:.9s" cx="250" cy="95" r="4.5" fill="#7c3aed"/>';
  s += '<text x="50" y="142" class="ltr fl" style="animation-delay:.85s" font-size="13" font-weight="700" fill="#0f766e" text-anchor="middle">Metabolism</text>';
  s += '<text x="50" y="158" class="ltr fl" style="animation-delay:.95s" font-size="10.5" fill="#64748b" text-anchor="middle">saari reactions</text>';
  s += '<text x="150" y="142" class="ltr fl" style="animation-delay:.95s" font-size="12.5" font-weight="700" fill="#1d4e89" text-anchor="middle">Cellular organisation</text>';
  s += '<text x="150" y="158" class="ltr fl" style="animation-delay:1.05s" font-size="10.5" fill="#64748b" text-anchor="middle">ek ya zyada cells</text>';
  s += '<text x="250" y="142" class="ltr fl" style="animation-delay:1.05s" font-size="13" font-weight="700" fill="#7c3aed" text-anchor="middle">Consciousness</text>';
  s += '<text x="250" y="158" class="ltr fl" style="animation-delay:1.15s" font-size="10.5" fill="#64748b" text-anchor="middle">feel + respond</text>';
  s += '<path class="dr dr-g" pathLength="100" style="animation-delay:1.2s;stroke-width:4" d="M8 176 l7 8 l15-18"/>';
  s += '<text x="34" y="184" class="ltr fl" style="animation-delay:1.35s" font-size="12" fill="#065f46">Teeno har living thing mein — bina exception</text>';
  s += '<text x="150" y="206" class="ltr fl" style="animation-delay:1.55s" font-size="12" font-weight="700" fill="#92400e" text-anchor="middle">🧠 Trick: M-C-C yaad — Metabolism · Cellular · Consciousness</text>';
  s += '</svg></div>';
  return s;
}
function diaTaxonomy() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 210" role="img" aria-label="Taxonomy four steps">';
  s += diaTitle('Taxonomy ke 4 steps');
  s += '<path class="dr" pathLength="100" style="animation-delay:.25s;animation-duration:1.5s" d="M26 62 C80 34 118 88 168 60 C212 36 238 74 270 58"/>';
  var steps = [['1', 'Characterise', 34, 58, .55], ['2', 'Identify', 110, 64, .85], ['3', 'Classify', 190, 54, 1.15], ['4', 'Name', 262, 60, 1.45]];
  steps.forEach(function (st) {
    s += '<circle class="flf pp" style="animation-delay:' + st[4].toFixed(2) + 's" cx="' + st[2] + '" cy="' + st[3] + '" r="12.5" fill="#0d9488"/>';
    s += '<text class="ltr fl" style="animation-delay:' + (st[4] + 0.18).toFixed(2) + 's" x="' + st[2] + '" y="' + (st[3] + 5) + '" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">' + st[0] + '</text>';
    s += '<text class="ltr fl" style="animation-delay:' + (st[4] + 0.1).toFixed(2) + 's" x="' + st[2] + '" y="104" font-size="12" fill="#1d4e89" text-anchor="middle">' + st[1] + '</text>';
  });
  s += '<text x="6" y="150" class="ltr fl" style="animation-delay:1.9s" font-size="13" fill="#0f766e">+ Systematics = taxonomy + evolution</text>';
  s += '<text x="6" y="174" class="ltr fl" style="animation-delay:2.1s" font-size="12.5" fill="#475569">Carolus Linnaeus — father of taxonomy</text>';
  s += '<text x="6" y="198" class="ltr fl" style="animation-delay:2.3s" font-size="10.5" font-weight="700" fill="#92400e">🧠 Trick: C-I-C-N — Characterise, Identify, Classify, Name!</text>';
  s += '</svg></div>';
  return s;
}
function diaBinomial() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 208" role="img" aria-label="Binomial name tag">';
  s += diaTitle('Binomial naam ki anatomy', 15);
  s += '<g transform="rotate(-3 150 100)">';
  s += '<rect class="dr" pathLength="100" style="animation-delay:.25s;animation-duration:1.1s" x="68" y="60" width="164" height="66" rx="14"/>';
  s += '<circle class="dr dr-d thin" pathLength="100" style="animation-delay:.55s" cx="92" cy="93" r="7"/>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:.7s" d="M92 93 C72 72 62 60 46 50"/>';
  s += '<text class="ltr fl" style="animation-delay:.85s" x="166" y="94" font-size="24" font-weight="700" fill="#1d4e89" text-anchor="middle">Mangifera</text>';
  s += '<text class="ltr fl" style="animation-delay:1s" x="166" y="121" font-size="20" font-style="italic" fill="#b91c1c" text-anchor="middle">indica</text>';
  s += '<path class="dr dr-r" pathLength="100" style="animation-delay:1.25s" d="M138 129 q14 5 28 0 q14-5 28 0"/>';
  s += '</g>';
  s += '<text x="100" y="156" class="ltr fl" style="animation-delay:1.4s" font-size="12" fill="#1d4e89" text-anchor="middle">Genus = Capital</text>';
  s += '<text x="210" y="156" class="ltr fl" style="animation-delay:1.55s" font-size="12" fill="#b91c1c" text-anchor="middle">species = chhota</text>';
  s += '<text x="6" y="182" class="ltr fl" style="animation-delay:1.7s" font-size="12" fill="#334155">Print = italics · Haath se = alag underline</text>';
  s += '<text x="6" y="200" class="ltr fl" style="animation-delay:1.85s" font-size="12" fill="#065f46">Homo sapiens · Pisum sativum · ICBN / ICZN</text>';
  s += '</svg></div>';
  return s;
}
function diaKey() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Key decision tree">';
  s += diaTitle('Key — couplet se pehchan tak', 15);
  s += '<circle class="dr" pathLength="100" style="animation-delay:.25s" cx="150" cy="56" r="17"/>';
  s += '<text class="ltr fl" style="animation-delay:.6s" x="150" y="63" font-size="19" font-weight="700" fill="#1d4e89" text-anchor="middle">?</text>';
  s += '<text class="ltr fl" style="animation-delay:.7s" x="176" y="60" font-size="12.5" fill="#475569">Character hai?</text>';
  s += '<path class="dr dr-g" pathLength="100" style="animation-delay:.5s" d="M139 69 C122 92 104 104 86 117"/>';
  s += '<path class="dr dr-r" pathLength="100" style="animation-delay:.65s" d="M161 69 C178 92 196 104 214 117"/>';
  s += '<circle class="dr dr-g" pathLength="100" style="animation-delay:.9s" cx="76" cy="131" r="15"/>';
  s += '<path class="dr dr-g" pathLength="100" style="animation-delay:1.15s;stroke-width:3.5" d="M69 131 l5 5 l10-11"/>';
  s += '<circle class="dr dr-r" pathLength="100" style="animation-delay:1.05s" cx="224" cy="131" r="15"/>';
  s += '<path class="dr dr-r" pathLength="100" style="animation-delay:1.3s;stroke-width:3.5" d="M218 125 l12 12 M230 125 l-12 12"/>';
  s += '<text x="150" y="112" class="ltr fl" style="animation-delay:1.1s" font-size="11.5" fill="#64748b" text-anchor="middle">har category ke liye alag key</text>';
  s += '<text x="76" y="162" class="ltr fl" style="animation-delay:1.35s" font-size="12.5" font-weight="700" fill="#047857" text-anchor="middle">Lead A ✓ accept</text>';
  s += '<text x="224" y="162" class="ltr fl" style="animation-delay:1.5s" font-size="12.5" font-weight="700" fill="#b91c1c" text-anchor="middle">Lead B ✗ reject</text>';
  s += '<path class="dr" pathLength="100" style="animation-delay:1.6s" d="M86 146 C112 166 188 166 214 146"/>';
  s += '<path class="flf pp" style="animation-delay:1.85s" d="M150 166 l5 11 l12 1 -9 8 3 12 -11-6 -11 6 3-12 -9-8 12-1 Z" fill="#f59e0b"/>';
  s += '<text x="172" y="188" class="ltr fl" style="animation-delay:2s" font-size="12.5" font-weight="700" fill="#92400e">Sahi pehchan!</text>';
  s += '<text x="6" y="210" class="ltr fl" style="animation-delay:2.1s" font-size="12" fill="#475569">Flora · Manual · Monograph · Catalogue</text>';
  s += '</svg></div>';
  return s;
}

function diaTable(title, head, rows, foot, small) {
  var h = '<div class="lw3-dia lw3-twrap"><div class="lw3-dia-t">' + title + '</div><table class="lw3-ttable' + (small ? ' small' : '') + '"><thead><tr>';
  head.forEach(function (c) { h += '<th>' + c + '</th>'; });
  h += '</tr></thead><tbody>';
  rows.forEach(function (r) { h += '<tr>'; r.forEach(function (c) { h += '<td>' + c + '</td>'; }); h += '</tr>'; });
  h += '</tbody></table>';
  if (foot) h += '<p class="lw3-tfoot">' + foot + '</p>';
  return h + '</div>';
}
function diaReproTable() {
  return diaTable('Asexual vs Sexual — reproduction', ['Point', 'Asexual', 'Sexual'], [['Parents', 'Ek hi parent', 'Do parents (mother + father)'], ['Offspring', 'Identical — clones', 'Parents se thode alag (variations)'], ['Gametes', 'Fusion nahi hota', 'Gametes fuse hote hain'], ['Examples', 'Fungi spores · yeast/hydra budding', 'Zyadatar animals aur plants']], 'Planaria: true regeneration bhi asexual mein aata hai');
}
function diaDefTable() {
  return diaTable('Defining vs Characteristic — master table', ['Feature', 'Defining?', 'Kyun?'], [['Growth', '✗ Nahi', 'Pahaad, crystal bhi badhte hain (extrinsic)'], ['Reproduction', '✗ Nahi', 'Mule, worker bee sterile hain'], ['Metabolism', '✓ Haan', 'Bina exception — har living mein'], ['Cellular organisation', '✓ Haan', 'Sab organisms cells se bane'], ['Consciousness', '✓ Haan', 'Awareness; self-consciousness sirf insaan mein']], '🧠 Trick: M-C-C — Metabolism · Cellular · Consciousness (bina exception!)', true);
}
function diaTaxTable() {
  return diaTable('Taxonomy vs Systematics', ['Basis', 'Taxonomy', 'Systematics'], [['Scope', 'Identification + nomenclature + classification', 'Teeno + evolutionary relationships'], ['Evolution', 'Discuss nahi karta', 'Phylogeny shamil hai'], ['Origin', 'Pehchan ka science', 'Latin systema = systematic arrangement']]);
}
function diaLadder() {
  var rows = [['Species', 'sapiens · leo', 'sabse zyada common characters'], ['Genus', 'Panthera · Homo · Solanum', '↑'], ['Family', 'Felidae · Canidae', '↑'], ['Order', 'Carnivora · Sapindales', '↑'], ['Class', 'Mammalia · Dicotyledonae', '↑'], ['Phylum / Division', 'Chordata · Angiospermae', '↑'], ['Kingdom', 'Animalia · Plantae', 'sabse zyada organisms']];
  var h = '<div class="lw3-dia lw3-twrap"><div class="lw3-dia-t">Hierarchy — seedhi table mein</div><table class="lw3-ttable small"><thead><tr><th>Category</th><th>Example</th><th>Trend</th></tr></thead><tbody>';
  rows.forEach(function (r, i) {
    h += '<tr><td style="padding-left:' + (i * 13 + 8) + 'px"><b>' + r[0] + '</b></td><td>' + r[1] + '</td><td>' + r[2] + '</td></tr>';
  });
  return h + '</tbody></table><p class="lw3-tfoot">Neeche common characters zyada · Upar organisms zyada</p><div class="lw3-trickstrip">🧠 <b>King Philip Came Over For Good Spaghetti</b><br>K→Kingdom · P→Phylum · C→Class · O→Order · F→Family · G→Genus · S→Species<br><span>Ulta trick (PDF): <b>Small Gardens Feed Our Calm, Peaceful Kingdom</b> = Species → Kingdom</span></div></div>';
}
function diaBinTable() {
  return diaTable('Binomial — Sahi ✓ vs Galat ✗ (PDF table)', ['Rule', '✓ Sahi', '✗ Galat'], [['Language', '<i>Mangifera indica</i> — Latin', 'Mango indica'], ['Capital', 'Mangifera (Genus capital)', 'Mangifera Indica'], ['Haath likhai', 'Dono alag underline', 'Ek lambi line dono ke neeche'], ['Author', 'Linn. — Roman, italic nahi', 'Linn. italic mein'], ['Naam', 'Ek organism = ek hi naam', 'Har jagah alag naam']], '🧠 Trick: Bada Raja = Genus, chhota sipahi = species! · Codes: ICBN, ICZN', true);
}
function diaAidsTable() {
  return diaTable('Taxonomical aids — preserved ya living?', ['Aid', 'Type', 'Kya hota hai'], [['Herbarium', 'Preserved', 'Dried, pressed sheets + labels'], ['Botanical Garden', 'Living', 'Labelled living plants · Kew, Howrah'], ['Museum', 'Preserved', 'Jars, dry specimens, stuffed, skeletons'], ['Zoological Park', 'Living', 'Natural jaise protected mahol']], 'Golden rule: herbarium + museum preserved · garden + zoo living');
}
function diaToolsTable() {
  return diaTable('Identification tools', ['Tool', 'Kya batata hai'], [['Key', 'Contrasting characters (couplet-lead) se pehchan'], ['Flora', 'Area ke plants — habitat + distribution'], ['Manual', 'Area ki species identify karne ki jaankari'], ['Monograph', 'Ek taxon ki detailed study'], ['Catalogue', 'Area ki described species ki list']]);
}
function diaSummaryTable() {
  return diaTable('One-page revision — poora chapter (PDF style)', ['Topic', 'Ek line mein yaad'], [['Living?', 'Trio defining; growth/reproduction exceptions'], ['Taxonomy', '4 steps; + evolution = systematics'], ['Hierarchy', 'Species → Kingdom — King Philip…'], ['Binomial', 'Genus Capital, species small, Linn.'], ['Aids', 'Preserved vs living golden rule'], ['Virus', 'Host ke bahar inert, andar replicate'], ['Short tricks 🧠', 'MCC · MRS GREN · C-I-C-N · King Philip'], ['PDF Table 1.1 📋', 'Man · Housefly · Mango · Wheat']], 'Aage: Exam Traps table — galat options pehchano! 🪤', true);
}
function diaSpecies() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 196" role="img" aria-label="Species concept Venn diagram">';
  s += diaTitle('Species — Mayr ka concept', 15);
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.3s" cx="105" cy="102" r="52"/>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.5s" cx="195" cy="102" r="52"/>';
  s += '<path class="dr dr-g thin" pathLength="100" style="animation-delay:1s" d="M126 78 C142 64 158 64 174 78"/>';
  s += '<path class="dr dr-g thin" pathLength="100" style="animation-delay:1.15s" d="M174 126 C158 140 142 140 126 126"/>';
  s += '<text x="80" y="98" class="ltr fl" style="animation-delay:.9s" font-size="12" fill="#1d4e89" text-anchor="middle">Interbreed</text>';
  s += '<text x="80" y="114" class="ltr fl" style="animation-delay:1s" font-size="12" fill="#1d4e89" text-anchor="middle">karne wale</text>';
  s += '<text x="220" y="98" class="ltr fl" style="animation-delay:1.05s" font-size="12" fill="#1d4e89" text-anchor="middle">Interbreed</text>';
  s += '<text x="220" y="114" class="ltr fl" style="animation-delay:1.15s" font-size="12" fill="#1d4e89" text-anchor="middle">karne wale</text>';
  s += '<text x="150" y="99" class="ltr fl" style="animation-delay:1.3s" font-size="12" font-weight="700" fill="#047857" text-anchor="middle">gene flow</text>';
  s += '<path class="bar-dash fl" style="animation-delay:1.45s" d="M46 112 a104 66 0 0 1 208 0"/>';
  s += '<text x="150" y="44" class="ltr fl" style="animation-delay:1.6s" font-size="11" fill="#b91c1c" text-anchor="middle">reproductively isolated ✗</text>';
  s += '<text x="150" y="188" class="ltr fl" style="animation-delay:1.75s" font-size="11.5" fill="#475569" text-anchor="middle">Problems: asexual · fossils · hybrids</text>';
  s += '</svg></div>';
  return s;
}
function diaLinn() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 172" role="img" aria-label="Author name badge">';
  s += diaTitle('Linn. = author signature', 15);
  s += '<rect class="dr" pathLength="100" style="animation-delay:.3s;animation-duration:1.1s" x="40" y="60" width="220" height="64" rx="14"/>';
  s += '<text class="ltr fl" style="animation-delay:.9s" x="150" y="92" font-size="21" font-weight="700" fill="#1d4e89" text-anchor="middle">Mangifera indica</text>';
  s += '<text class="ltr fl" style="animation-delay:1.05s" x="150" y="114" font-size="12" fill="#64748b" text-anchor="middle">genus + species</text>';
  s += '<circle class="flf pp" style="animation-delay:1.25s" cx="238" cy="118" r="17" fill="#059669"/>';
  s += '<text class="ltr fl" style="animation-delay:1.4s" x="238" y="123" font-size="11" font-weight="700" fill="#ffffff" text-anchor="middle">Linn.</text>';
  s += '<path class="dr dr-g" pathLength="100" style="animation-delay:1.55s;stroke-width:4" d="M262 132 l6 6 l12-13"/>';
  s += '<text x="150" y="162" class="ltr fl" style="animation-delay:1.75s" font-size="12" fill="#065f46" text-anchor="middle">Linn. = pehli baar describe karne wala scientist</text>';
  s += '</svg></div>';
  return s;
}

/* ---- v5: tables, graphics & short tricks from popular PDFs ---- */
function diaMrsGren() {
  var items = [['M','Movement'],['R','Respiration'],['S','Sensation'],['G','Growth'],['R','Reproduction'],['E','Excretion'],['N','Nutrition']];
  var h = '<div class="lw3-dia lw3-twrap"><div class="lw3-dia-t">🧠 Short Trick — MRS GREN (PDF mnemonic)</div><div class="lw3-trickgrid">';
  items.forEach(function (it) { h += '<div class="lw3-tchip"><b>' + it[0] + '</b><span>' + it[1] + '</span></div>'; });
  h += '<div class="lw3-tchip"><b>🧠</b><span>Mrs Gren!</span></div></div>';
  h += '<p class="lw3-tfoot">Trick: “Mrs Gren” — living ki general characteristics ek saath yaad! Par defining trio alag hai: Metabolism · Cells · Consciousness</p></div>';
  return h;
}
function diaFlameTable() {
  return diaTable('🔥 Candle flame vs Living — PDF table', ['Feature', 'Flame / Pahaad', 'Living'], [['Growth', 'Bahar se material jama (wax, layers)', 'Andar se — cell division (intrinsic)'], ['Metabolism', 'Apni chemical reactions nahi', 'Saari reactions = metabolism ✓'], ['Cells', 'Koi cell nahi', 'Ek ya zyada cells ✓'], ['Consciousness', 'Feel / respond nahi karta', 'Surroundings sense karta hai ✓']], 'Trick: Flame badhe, phir bhi living nahi — cells + metabolism + consciousness missing!', true);
}
function diaReproTrick() {
  return diaTable('🧠 Trick — Reproduce nahi, phir bhi living!', ['Exception', 'Kyun zinda hai?'], [['Mule', 'Sterile hybrid — phir bhi cells + metabolism ✓'], ['Worker honeybee', 'Sterile, par colony ke liye jeevit ✓'], ['Infertile couple', 'Reproduction fail, living hai ✓']], 'Yaad rakho: Reproduction = characteristic, defining NAHI!', true);
}
function diaTable11() {
  var head = ['Category', '👤 Man', '🪰 Housefly', '🥭 Mango', '🌾 Wheat'];
  var rows = [['Kingdom','Animalia','Animalia','Plantae','Plantae'],['Phylum / Division','Chordata','Arthropoda','Angiospermae','Angiospermae'],['Class','Mammalia','Insecta','Dicotyledonae','Monocotyledonae'],['Order','Primata','Diptera','Sapindales','Poales'],['Family','Hominidae','Muscidae','Anacardiaceae','Poaceae'],['Genus','Homo','Musca','Mangifera','Triticum'],['Species','sapiens','domestica','indica','aestivum']];
  var h = '<div class="lw3-dia lw3-twrap"><div class="lw3-dia-t">📋 NCERT Table 1.1 — PDF wali poori table</div><table class="lw3-ttable tiny"><thead><tr>';
  head.forEach(function (c) { h += '<th>' + c + '</th>'; });
  h += '</tr></thead><tbody>';
  rows.forEach(function (r) { h += '<tr><td><b>' + r[0] + '</b></td><td>' + r[1] + '</td><td>' + r[2] + '</td><td>' + r[3] + '</td><td>' + r[4] + '</td></tr>'; });
  return h + '</tbody></table><p class="lw3-tfoot">🧠 Trick: Mango + Wheat dono Angiospermae, phir Class mein alag — Dicot vs Mono!</p></div>';
}
function diaSpeciesTrick() {
  return diaTable('🧠 Trick — Species problems yaad karo: A-F-H', ['Problem', 'Mayr ka test kyun fail?'], [['A — Asexual', 'Interbreed hi nahi karte'], ['F — Fossils', 'Dead organisms ka breeding test impossible'], ['H — Hybrids', 'Hybridising plants mein boundaries dhundli']], 'A-F-H yaad = Mayr concept ki 3 limits pakki!', true);
}
function diaTrapTable() {
  return diaTable('🪤 Exam Traps — PDF wale jaal!', ['⚠️ Trap (galat)', '✓ Sach'], [['Mangifera Indica', 'indica chhota — Capital sirf Genus ko'], ['Ek line dono shabd ke neeche', 'Haath se alag-alag underline'], ['Linn. italic mein', 'Author Roman mein, italic NAHI'], ['Taxonomy mein evolution', 'Evolution = Systematics mein'], ['Lion + cat alag family?', 'Panthera + Felis dono Felidae'], ['Mango ka Phylum', 'Plants mein Division — Angiospermae']], 'Har trap pehchano = ek mark pakka! 🧠', true);
}
function diaAidsGraphic() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 200" role="img" aria-label="Aids preserved versus living graphic">';
  s += diaTitle('Aids — graphic: preserved ya living?', 15);
  s += '<rect class="dr" pathLength="100" style="animation-delay:.3s" x="14" y="52" width="48" height="62" rx="4"/>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:.55s" d="M22 70h32 M22 82h32 M22 94h24"/>';
  s += '<ellipse class="flf pp" style="animation-delay:.8s" cx="50" cy="102" rx="6" ry="3.5" fill="#059669" transform="rotate(-30 50 102)"/>';
  s += '<rect class="dr dr-p" pathLength="100" style="animation-delay:.4s" x="88" y="58" width="48" height="56" rx="8"/>';
  s += '<path class="dr dr-p thin" pathLength="100" style="animation-delay:.6s" d="M96 58v-9h32v9"/>';
  s += '<ellipse class="flf pp" style="animation-delay:.85s" cx="112" cy="90" rx="10" ry="14" fill="#94a3b8"/>';
  s += '<path class="dr dr-g" pathLength="100" style="animation-delay:.45s;animation-duration:1s" d="M188 114 C188 94 187 82 188 68"/>';
  s += '<circle class="flf pp" style="animation-delay:.7s" cx="188" cy="48" r="8" fill="#f472b6"/>';
  s += '<circle class="flf pp" style="animation-delay:.8s" cx="174" cy="56" r="6.5" fill="#f9a8d4"/>';
  s += '<circle class="flf pp" style="animation-delay:.9s" cx="202" cy="56" r="6.5" fill="#f9a8d4"/>';
  s += '<circle class="flf pp" style="animation-delay:1s" cx="188" cy="48" r="4" fill="#f59e0b"/>';
  s += '<path class="flf pp" style="animation-delay:1.1s" d="M188 92 C176 88 170 80 170 72 C182 74 188 82 188 92 Z" fill="#059669"/>';
  s += '<ellipse class="flf pp" style="animation-delay:.7s" cx="262" cy="88" rx="16" ry="13" fill="#d97706"/>';
  s += '<circle class="flf pp" style="animation-delay:.85s" cx="238" cy="66" r="6" fill="#d97706"/>';
  s += '<circle class="flf pp" style="animation-delay:.95s" cx="254" cy="58" r="6" fill="#d97706"/>';
  s += '<circle class="flf pp" style="animation-delay:1.05s" cx="270" cy="58" r="6" fill="#d97706"/>';
  s += '<circle class="flf pp" style="animation-delay:1.15s" cx="284" cy="68" r="5.5" fill="#d97706"/>';
  var labs = [['Herbarium',38,'#b91c1c','P','preserved',.9],['Museum',112,'#b91c1c','P','preserved',1],['Garden',188,'#047857','L','living',1.1],['Zoo',262,'#047857','L','living',1.2]];
  labs.forEach(function (L) {
    s += '<text x="' + L[1] + '" y="132" class="ltr fl" style="animation-delay:' + L[5] + 's" font-size="11.5" font-weight="700" fill="#1d4e89" text-anchor="middle">' + L[0] + '</text>';
    s += '<circle class="flf pp" style="animation-delay:' + (L[5] + .15) + 's" cx="' + L[1] + '" cy="148" r="9" fill="' + L[2] + '"/>';
    s += '<text x="' + L[1] + '" y="152.5" class="ltr fl" style="animation-delay:' + (L[5] + .25) + 's" font-size="10" font-weight="700" fill="#ffffff" text-anchor="middle">' + L[3] + '</text>';
    s += '<text x="' + L[1] + '" y="170" class="ltr fl" style="animation-delay:' + (L[5] + .2) + 's" font-size="10" fill="#475569" text-anchor="middle">' + L[4] + '</text>';
  });
  s += '<text x="150" y="192" class="ltr fl" style="animation-delay:1.7s" font-size="11.5" font-weight="700" fill="#92400e" text-anchor="middle">Golden rule: Herbarium+Museum=P · Garden+Zoo=Living</text>';
  return s + '</svg></div>';
}
/* ---------------- lecture data (fresh v4) ---------------- */
var DUR4 = [79.8, 72.3, 71.0, 78.0, 75.8, 78.1, 72.4, 70.1, 71.8, 72.8, 58.8, 79.9];
var LECTURE = {
  id: 'living-world-v4', title: 'The Living World', sub: 'Biology · Class XI · Chapter 1 · NCERT + Popular PDFs + Allen PYQ',
  scenes: [
    { t: 'Diversity — Earth Ka Jeevan Kitna Zyada Hai?', dur: DUR4[0], cues: [0, .045, .259, .33, .525, .726, .813],
      lines: ['Biology = **science of life forms** aur living processes', 'Described species: **1.7–1.8 million** (NCERT)', 'Total estimate ≈ **8.7 million**', 'Biodiversity = organisms ki **number aur types**', 'Local naam har jagah alag — **confusion!**', 'Standard naam: **nomenclature** + identification', 'Classification = characters par **grouping**'],
      diagram: { at: 0.18, html: diaDiversity(), cap: 'Diversity ke bade numbers — NCERT lines' },
      diagram2: { at: 0.78, html: diaMrsGren(), cap: 'Short trick — MRS GREN (PDF mnemonic)' },
      points: ['Biology = science of life forms aur living processes', 'Described species: **1.7–1.8 million** (NCERT)', 'Total estimate ≈ **8.7 million** — baaki abhi unknown', 'Biodiversity = number aur types of organisms', 'Local names place-to-place badalte hain — confusion', 'Standard naam = **nomenclature**; pehchan = identification', 'Classification = characters par grouping', 'Sab organisms past se related — **conservation movements** isi se aaye', 'Layman view: living = move, grow, reproduce jaise dikhna', '**Anthropocentric view** se biology ki progress limited rahi', 'Early man ne wind, sea, fire ko bhi **devta** mana tha', 'Har jagah jeev — lakes, mountains, hot springs, forests, deserts', 'Similarities **horizontal + vertical** dono directions mein share hote hain', '🧠 **PDF Trick — MRS GREN:** Movement · Respiration · Sensation · Growth · Reproduction · Excretion · Nutrition'] },
    { t: 'Growth — Andar Se Ya Bahar Se?', dur: DUR4[1], cues: [0, .074, .226, .375, .503, .761, .906],
      lines: ['**Growth:** size / mass badhna', 'Pahaad, barf, crystal bhi **badhte hain** ⚠️', 'Living growth = **intrinsic**, irreversible', 'Non-living = **extrinsic** (reversible, bahar se)', 'Plants: **indeterminate** (meristems life-long)', 'Animals: certain age tak · Unicellular: **cell division**', 'Dead organism grow nahi karta — NOT defining'],
      diagram: { at: 0.12, html: diaGrowth(), cap: 'Intrinsic vs extrinsic growth' },
      diagram2: { at: 0.74, html: diaFlameTable(), cap: 'Candle flame vs Living — PDF table' },
      points: ['Growth = mass/size increase', 'Living = **intrinsic** (andar se banta hai); non-living = **extrinsic**', 'Crystal layers jama karke badhta hai — accretion', 'Plants: **indeterminate** — meristems life-long active', 'Animals: certain age tak hi; baad mein cell division sirf replacement', 'Unicellular: **cell division** se hi growth', 'Dead organism grow nahi karta', 'Growth = characteristic, **NOT defining**', '**Intrinsic** growth irreversible; **extrinsic** reversible hota hai', 'Unicellular mein growth + reproduction **saath-saath** (cell division)', 'Sand mounds, boulders bhi accumulation se badhte hain', '🔥 **PDF Table — Flame vs Living:** flame badhta hai phir bhi living nahi (cells, metabolism, consciousness nahi)'] },
    { t: 'Reproduction — Asexual vs Sexual', dur: DUR4[2], cues: [0, .07, .238, .363, .545, .663, .895],
      lines: ['**Reproduction** = naye jeev banana', 'Exceptions: **mule, worker bee** sterile ⚠️', 'Phir bhi living — reproduction NOT defining', 'Asexual: **ek parent** · Fungi spores · Budding', '**Planaria:** true regeneration', 'Sexual: **do parents** · gamete fusion', 'Asexual = **clones** · Sexual = **variation**'],
      diagram: { at: 0.4, html: diaReproTable(), cap: 'Asexual vs Sexual — table' },
      diagram2: { at: 0.78, html: diaReproTrick(), cap: 'Trick — reproduce nahi, phir bhi living' },
      points: ['Reproduction = naye jeev banana', 'Exceptions: **mule** (sterile cross), **worker bee**, infertile couples', 'Reproduction = characteristic, **NOT defining**', 'Asexual: **ek parent** — fungi ke millions spores, yeast/hydra budding, Planaria regeneration', 'Asexual offspring identical = **clones**', 'Sexual: gamete **fusion** → variations', 'Variations hi **evolution** ka raw material hain', 'Reproduction = progeny with features **more or less similar** to parents', 'Asexual fission: Amoeba mein binary fission', '🧠 **Trick yaad rakho:** mule, worker bee, infertile couple reproduce nahi karte phir bhi living hain'] },
    { t: 'Metabolism, Cells & Consciousness', dur: DUR4[3], cues: [0, .069, .246, .416, .588, .759, .903],
      lines: ['**Metabolism:** saari reactions ka total', '**Anabolism** banna · **Catabolism** tootna', 'Test-tube reactions = metabolism **NAHI**', '**Cellular organisation:** sab cells se bane', '**Consciousness:** surroundings sense karna', '**Photoperiod** → seasonal breeders', '**Self-consciousness** sirf insaanon mein'],
      diagram: { at: 0.1, html: diaTrio(), cap: 'Defining trio — bina exception' },
      diagram2: { at: 0.78, html: diaDefTable(), cap: 'Master table: defining vs characteristic' },
      points: ['Metabolism = living body ki **saari reactions** ka total', '**Anabolism** (banna) + **Catabolism** (tootna)', 'Test tube (in vitro) reactions = living reactions, living things **nahi**', 'Cellular organisation = **defining** — sab cells se bane', 'Consciousness = surroundings sense karna', '**Photoperiod** → seasonal breeders affected', '**Self-consciousness** sirf insaanon mein', 'Teeno trio = **bina exception** defining', '**Defining feature** = exclusively sab living organisms mein', '**Characteristic** = living + non-living mein bhi, ya exceptions ke saath', 'In **vivo** = body ke andar = metabolism; in **vitro** = test tube', 'Stimuli ke te types: **physical, chemical, biological**', 'Homeostasis aur adaptability bhi shared traits hain', 'Locomotion bhi characteristic hai — defining nahi', 'Consciousness = sabse obvious aur technically complex feature', '🧠 **Trick — M-C-C:** Metabolism · Cellular organisation · Consciousness'] },
    { t: 'Taxonomy vs Systematics', dur: DUR4[4], cues: [0, .08, .234, .332, .512, .704, .908],
      lines: ['**Taxonomy** = pehchan + naam + vargikaran', '4 steps: **characterise → identify**', '**→ classify → name**', '**Systematics** = taxonomy + evolution', 'Latin **systema** = systematic arrangement', 'Linnaeus: **Systema Naturae**', 'Systematics bada hai — **synonyms NAHI!**'],
      diagram: { at: 0.2, html: diaTaxonomy(), cap: 'Taxonomy ke chaar steps' },
      diagram2: { at: 0.66, html: diaTaxTable(), cap: 'Taxonomy vs Systematics — table' },
      points: ['Taxonomy = identification + nomenclature + classification', 'Characters = morphological, anatomical, physiological', '4 processes: characterisation → identification → classification → nomenclature', '**Systematics** = taxonomy + evolutionary relationships (phylogeny)', 'Latin **systema** = systematic arrangement', 'Linnaeus: **Systema Naturae** — father of taxonomy', 'Trap: taxonomy ≠ systematics (synonyms nahi)', '**Characterisation** = naye organism ke features ka study (pehla step)', 'Identification = features ko known organisms se relate karna', '**First step in taxonomy = characterisation** (PYQ favourite)', 'Taxonomy word **A.P. de Candolle (1813)** ne introduce kiya', 'Neo-systematics concept **Julian Huxley (1940)** ka hai', '🧠 **Trick — C-I-C-N:** Characterise → Identify → Classify → Name (pehla step characterisation)'] },
    { t: 'Hierarchy Ki Seedhi', dur: DUR4[5], cues: [0, .141, .218, .346, .497, .687, .874],
      lines: ['Seedhi: **Species → … → Kingdom**', 'Har step = **category** · har unit = **taxon**', 'Genus **Panthera:** lion · tiger · leopard', 'Family **Felidae** · Order **Carnivora**', 'Class **Mammalia** · Phylum **Chordata**', 'Plants mein phylum = **division**', 'Neeche common zyada · upar **organisms zyada**'],
      diagram: { at: 0.12, html: diaLadder(), cap: 'Hierarchy ladder — table form' },
      diagram2: { at: 0.68, html: diaTable11(), cap: 'NCERT Table 1.1 — Man/Housefly/Mango/Wheat (PDF table)' },
      points: ['Seedhi ascending: Species → Genus → Family → Order → Class → Phylum/Division → Kingdom', 'Har step = **category/rank** · har unit = **taxon**', 'Species: fundamental similarities (sapiens)', 'Genus Panthera: leo, tigris, pardus · Solanum: tuberosum, melongena', 'Family Felidae (Panthera+Felis) · Canidae alag', 'Order Carnivora (Felidae+Canidae) · Polymoniales (Solanaceae+Convolvulaceae)', 'Class Mammalia (Primata + Carnivora)', 'Phylum **Chordata**: notochord + dorsal hollow neural system', 'Plants mein phylum = **division** · sub-categories bhi use hote hain', 'Golden rule: neeche common zyada, upar organisms zyada', 'Mnemonic: **King Philip Came Over For Good Spaghetti**', 'Man: Homo → Hominidae → Primata → Mammalia → **Chordata**', 'Mango: Mangifera → Anacardiaceae → Sapindales → **Angiospermae**', 'Housefly: Musca domestica → Muscidae → Diptera → Insecta → Arthropoda', '📋 **PDF Table 1.1 pakki karo:** Man · Housefly · Mango · Wheat ki poori hierarchy (Kingdom se Species tak)', '🧠 **Ulta trick (PDF):** Small Gardens Feed Our Calm, Peaceful Kingdom = Species → Kingdom'] },
    { t: 'Binomial Nomenclature — Naam Ke Rules', dur: DUR4[6], cues: [0, .167, .268, .353, .443, .611, .836],
      lines: ['Binomial = **do shabd** (Linnaeus, 1753)', 'Pehla: **Genus** — Capital letter', 'Dusra: **species** — chhota letter', 'Print: **italics** · Haath se: **underline**', 'Aakhir mein **author** — Linn.', 'Codes: **ICBN** plants · **ICZN** animals', 'Ek organism = **ek hi naam**'],
      diagram: { at: 0.15, html: diaBinomial(), cap: 'Binomial naam ki anatomy' },
      diagram2: { at: 0.62, html: diaBinTable(), cap: 'Binomial rules — table' },
      points: ['Binomial by **Carolus Linnaeus** — Species Plantarum 1753', 'Do hisse: **genus** (Capital) + **specific epithet** (chhota)', 'Language: **Latin** / Latinised', 'Print: **italics** · Haath se: **separately underlined**', 'Author ka abbreviated naam aakhir mein — **Linn.**', 'Ek organism = **ek hi correct naam**', 'Codes: **ICBN** (plants) · **ICZN** (animals) · ICVN (viruses) · ICNB (bacteria)', 'Examples: Mangifera indica · Pisum sativum · Homo sapiens', 'Naam **chhota aur bolne mein asaan** hona chahiye (rule 7)', 'Two-word format duniya mein **convenient** mana gaya (NCERT)', 'Author short form bhi milta hai — Mangifera indica **L.**', '🧠 **Trick:** Bada Raja = Genus (Capital), chhota sipahi = species (small letter)', '📋 **Sahi vs Galat table:** Mangifera indica ✓ sahi · Mangifera Indica ✗ galat'] },
    { t: 'Species — Mayr Ka Concept', dur: DUR4[7], cues: [0, .175, .282, .416, .592, .683, .885],
      lines: ['**Species:** fundamental similarities wala group', 'Concept by **Ernst Mayr**', '**Interbreeding** natural populations', '**Reproductively isolated** dusri species se', 'Problem 1: **asexual** organisms', 'Problem 2: **fossils** · Problem 3: **hybrids**', 'Mayr = **Darwin of 20th century**'],
      diagram: { at: 0.3, html: diaSpecies(), cap: 'Species — interbreeding + isolation' },
      diagram2: { at: 0.78, html: diaSpeciesTrick(), cap: 'Trick — A-F-H species problems' },
      points: ['Species = fundamental similarities + distinct morphological differences', '**Mayr** biological species concept', 'Species = **interbreeding** natural populations', 'Dusri species se **reproductively isolated**', 'Problem 1: **asexual** organisms interbreed nahi karte', 'Problem 2: **fossils** — breeding test impossible', 'Problem 3: **hybridising plants** — boundaries dhundli', 'Mayr = **Darwin of the 20th century**', 'Mayr box: born **1904** Germany · Harvard join **1953**', 'Mayr ne **species diversity** ko evolutionary biology ka central question banaya', '🧠 **Trick — A-F-H:** Asexual · Fossils · Hybrids = Mayr concept ki 3 problems'] },
    { t: 'Taxonomical Aids I — Herbarium, Garden, Museum, Zoo', dur: DUR4[8], cues: [0, .083, .23, .392, .557, .639, .828],
      lines: ['**Taxonomical aids** = specimens ka store', '**Herbarium:** dried, pressed sheets', 'Label: date · jagah · naam · collector', '**Botanical Garden:** living plants (**Kew**)', 'India: **Howrah** Indian Botanic Garden', '**Museum:** preserved specimens (jars)', '**Zoo:** living animals, natural mahol'],
      diagram: { at: 0.15, html: diaAidsTable(), cap: 'Aids — preserved vs living table' },
      diagram2: { at: 0.72, html: diaAidsGraphic(), cap: 'Aids graphic — preserved vs living icons' },
      points: ['Aids = specimens ka store/reference', 'Herbarium: **dried, pressed, preserved** sheets', 'Label: date · place · local/botanical naam · family · collector', 'Sheets **universal classification** se arranged — quick reference', 'Botanical Garden: **living**, labelled · **Kew** (London) · **Howrah** (India)', 'Museum: **preserved** — jars, dry specimens, insect boxes, stuffed, skeletons', 'Zoological Park: **living** wild animals, natural-like protected conditions', 'Golden rule: preserved = herbarium+museum · living = garden+zoo', 'Herbarium technique: collect → dry/press → **poison** → mount → label', 'Insects **pinned** karke insect boxes mein preserved hote hain', 'Kew = **botanical capital of world**, duniya ka sabse bada garden', 'Aids **industry, forestry, agriculture** mein bhi help karte hain', '🎨 **Graphic:** Herbarium sheet + Museum jar = Preserved (P) · Garden flower + Zoo paw = Living (L)'] },
    { t: 'Taxonomical Aids II — Key Aur Tools', dur: DUR4[9], cues: [0, .098, .292, .472, .55, .665, .832],
      lines: ['**Key:** contrasting characters ke pairs', 'Pair = **couplet** · Statement = **lead**', 'Ek accept → dusra **reject**', '**Flora:** area ke plants — habitat+distribution', '**Manual:** species pehchan mein madad', '**Catalogue:** described species ki list', '**Monograph:** ek taxon ki gehri study'],
      diagram: { at: 0.18, html: diaKey(), cap: 'Key ka flowchart — couplet se pehchan tak' },
      diagram2: { at: 0.6, html: diaToolsTable(), cap: 'Identification tools — table' },
      points: ['Key = contrasting characters ke pairs', 'Pair = **couplet** · har statement = **lead**', 'Ek lead accept → dusri **reject**', 'Har category ke liye **alag key**', 'Flora = area ke plants ka account (habitat + distribution)', 'Manual = area ki species identify karne mein madad', 'Monograph = **ek taxon** ki detailed study', 'Catalogue = described species ki systematic list', 'Key ek **dichotomous** analytical tool hai', 'Flora habitat + distribution deta hai; manual pehchan asaan banata hai'] },
    { t: 'PYQ Poll — Linn. Ka Matlab?', dur: DUR4[10], cues: [0, .087, .206, .306, .533, .782],
      poll: { at: 0.206, pre: 2, ans: 2, src: 'Allen Ex-1 · DL0014',
        q: 'Mangifera indica Linn. — "Linn." refers to?',
        opts: ['A) Mango ki ek variety ka naam', 'B) Wo taxonomist jisne Linnaeus ke samman mein ye naam rakha', 'C) Wo scientist jisne pehli baar mango plant describe kiya', 'D) Wo scientist jisne Linnaeus ka diya naam badla'],
        why: '<b>Sahi jawab: C.</b> Species ke baad <b>abbreviated author naam</b> batata hai ki us species ko <b>pehli baar kisne describe kiya</b>. Linn. matlab Carolus Linnaeus ne mango ko pehli baar describe kiya tha. Variety wala option (A) aur naam badalne wala (D) — dono galat hain.' },
      diagram2: { at: 0.55, html: diaLinn(), cap: 'Linn. = first describer badge' },
      lines: ['**PYQ Poll 🗳️** — Linn. ka matlab kya hai?', 'Options neeche hain — pehle socho!', 'Sahi jawab: **C — first describer**', 'Author naam = **pehli baar describe** karne wala', '**Mangifera** = genus · **indica** = species', '**Linn.** = Carolus Linnaeus'],
      points: ['Sahi jawab **C**: pehli baar describe karne wala scientist', 'Author naam = species ke baad **abbreviated** form', 'Mangifera = genus · indica = species · Linn. = Linnaeus', 'Variety (A) aur naam badalne wala (D) — dono traps hain', 'Binomial rule: author naam valid naam ke saath aata hai', 'Short form bhi valid: Mangifera indica **L.**'] },
    { t: 'Rapid Revision — Poora Chapter Ek Nazar Mein', dur: DUR4[11], cues: [0, .093, .218, .357, .586, .681, .786],
      lines: ['⚡ **60-second revision** — poora chapter!', 'Defining: **Metabolism · Cell · Consciousness**', 'Taxonomy + **evolution** = Systematics', '**King Philip Came Over For Good Spaghetti**', 'Binomial: **Capital/small · italics/underline**', 'Preserved: herbarium, museum · **Living: garden, zoo**', 'Virus border par — **host ke andar hi replicate**'],
      diagram: { at: 0.12, html: diaSummaryTable(), cap: 'One-page revision table' },
      diagram2: { at: 0.68, html: diaTrapTable(), cap: 'Exam traps — PDF wale jaal' },
      points: ['Defining trio: **Metabolism · Cellular organisation · Consciousness**', 'Growth/Reproduction = sirf characteristics (exceptions yaad rakho)', 'Taxonomy 4 steps + evolution = **Systematics**', 'Hierarchy mnemonic: **King Philip Came Over For Good Spaghetti**', 'Binomial: Capital/small · italics/underline · **Linn.**', 'Aids golden rule: preserved (herbarium, museum) vs living (garden, zoo)', 'Key = couplet-lead · Flora/Manual/Monograph/Catalogue definitions pakke', '**Virus** border par: host ke bahar inert, andar replicate', 'Species concept (Mayr) + 3 problems: asexual, fossils, hybrids', '**Defining vs Characteristic** ki definitions pakki kar lo', 'Taxonomy ka **first step = characterisation** (PYQ point)', '🧠 **Saari short tricks:** MCC · MRS GREN · C-I-C-N · King Philip Came Over For Good Spaghetti · Small Gardens…', '🪤 **Exam traps:** Indica capital ✗ · Linn. italic ✗ · Mango ka Phylum ✗ (Division hai) · Taxonomy mein evolution ✗'] }
  ]
};


/* ---------------- state ---------------- */
var LSP = 'ep_lw4_', AP = 'living-world-v4', NSC = 12, CURCH = 'Diversity in the Living World';
var S = { lec: null, idx: 0, playing: false, wantPlay: false, audio: null, audioOK: false,
  timer: null, words: [], wordShown: 0, speed: 1, capOn: true, autoplay: true, loop: false, capSize: 2, ab: null,
  pollGate: false, pollDone: false, gatePaused: false, timedElapsed: 0, timedBase: 0, timedT0: null,
  captionText: null, captionSents: [], capIdx: -1, transCache: {}, pendingSeek: null, doneSet: {}, expr: 'neutral' };
var CAP_KEY = LSP+'cap_v1', DONE_KEY = LSP+'done_v1', PROG_KEY3 = LSP+'progress_v1';
try { S.capOn = localStorage.getItem(CAP_KEY) !== '0'; } catch (e) {}
try { var _sp = parseFloat(localStorage.getItem(LSP+'speed_v1')); if (_sp >= 0.5 && _sp <= 2) S.speed = _sp; } catch (e) {}
try { S.loop = localStorage.getItem(LSP+'loop_v1') === '1'; } catch (e) {}
try { S.capSize = parseInt(localStorage.getItem(LSP+'capv1') || '2', 10) || 2; if (S.capSize < 1 || S.capSize > 3) S.capSize = 2; } catch (e) {}
try { S.doneSet = JSON.parse(localStorage.getItem(DONE_KEY) || '{}') || {}; } catch (e) { S.doneSet = {}; }
function audioUrl(i) { return 'audio/lectures/' + AP + '-' + pad2(i + 1) + '.mp3'; }
function txtUrl(i) { return 'audio/lectures/' + AP + '-' + pad2(i + 1) + '.txt'; }
function saveDone() {
  try { localStorage.setItem(DONE_KEY, JSON.stringify(S.doneSet)); } catch (e) {}
  syncDashBadge();
  try {
    if (Object.keys(S.doneSet || {}).length >= NSC && typeof userProgress !== 'undefined' && userProgress && typeof saveToLocalStorage === 'function') {
      var _ch = CURCH;
      if (!userProgress[_ch] || !userProgress[_ch].completed) { userProgress[_ch] = Object.assign({}, userProgress[_ch] || {}, { completed: true, score: Math.max(100, (userProgress[_ch] && userProgress[_ch].score) || 0) }); saveToLocalStorage(); }
    }
  } catch (e) {}
}
function saveProg3() { try { localStorage.setItem(PROG_KEY3, String(S.idx)); } catch (e) {} }
function stopTimers() { if (S.timer) { clearInterval(S.timer); S.timer = null; } }

/* ---------------- face ---------------- */
function setMouth(shape) {
  var m = $('lw3-mouth'); if (!m) return;
  var d = MOUTHS[shape] || MOUTHS.closed;
  if (m.getAttribute('d') !== d) m.setAttribute('d', d);
  var teeth = $('lw3-teeth'), tongue = $('lw3-tongue');
  if (teeth) teeth.setAttribute('opacity', shape === 'grin' ? '1' : '0');
  if (tongue) tongue.setAttribute('opacity', shape === 'wide' ? '1' : (shape === 'small' ? '0.55' : '0'));
}
function faceIdle() {
  var fw = $('lw3-facewrap'); if (fw) fw.classList.remove('talking');
  setMouth(EXPR_MOUTH[S.expr] || 'closed');
}
function setExpression(name) {
  S.expr = name;
  var fw = $('lw3-facewrap'), svg = $('lw3-face-svg');
  if (fw) { fw.setAttribute('data-expr', name); fw.classList.remove('talking'); }
  if (svg) svg.setAttribute('class', 'lw-face-svg lw-teacher expr-' + name);
  try { if (window.__t3dExpr) window.__t3dExpr(name); } catch (e) {}
  if (!(S.playing && !S.gatePaused)) setMouth(EXPR_MOUTH[name] || 'closed');
}
var faceTimer = null;
function faceLoopTick() {
  var sc = S.lec && S.lec.scenes[S.idx];
  if (!sc) { stopFaceLoop(); return; }
  if (S.audioOnly) { var fwz = $('lw3-facewrap'); if (fwz) fwz.style.transform = ''; return; }
  var talking = S.playing && !S.gatePaused && !(sc.poll && S.pollGate && !S.pollDone);
  if (!talking) { stopFaceLoop(); faceIdle(); return; }
  var sec = currentFrac() * (sc.dur || 45);
  var slot = Math.floor(sec * 7);
  var h = Math.abs(Math.sin(slot * 12.9898 + 78.233) * 43758.5453) % 1;
  setMouth(h < 0.22 ? 'closed' : h < 0.55 ? 'small' : h < 0.82 ? 'wide' : 'oo');
  var fw = $('lw3-facewrap');
  if (fw) {
    fw.classList.add('talking');
    fw.style.transform = 'rotate(' + (Math.sin(sec * 0.9) * 1.6).toFixed(2) + 'deg) translateY(' + (Math.sin(sec * 2.3) * 1.2).toFixed(2) + 'px)';
  }
}
function startFaceLoop() { if (!faceTimer) { faceTimer = setInterval(faceLoopTick, 90); faceLoopTick(); } }
function stopFaceLoop() {
  if (faceTimer) { clearInterval(faceTimer); faceTimer = null; }
  var fw = $('lw3-facewrap'); if (fw) fw.style.transform = '';
  faceIdle();
}

/* ---------------- board writing ---------------- */
function lineWordsHtml(line) {
  var out = '', segs = line.split(/(\*\*[^*]+\*\*)/), si;
  for (si = 0; si < segs.length; si++) {
    var seg = segs[si]; if (!seg) continue;
    var bold = seg.slice(0, 2) === '**';
    var inner = bold ? seg.slice(2, -2) : seg;
    var parts = inner.split(/(\s+)/);
    for (var pi = 0; pi < parts.length; pi++) {
      var part = parts[pi]; if (!part) continue;
      if (/^\s+$/.test(part)) out += ' ';
      else out += '<span class="lw3-word' + (bold ? ' lw3-hl' : '') + '">' + esc(part) + '</span>';
    }
  }
  return out;
}

/* ---------------- captions ---------------- */
function splitSents(text) {
  var parts = String(text || '').match(/[^.!?\n]+[.!?]+["']?\s*|[^.!?\n]+\s*$/g) || [];
  var out = [], acc = 0;
  parts.forEach(function (s) { var st = text.indexOf(s, acc); if (st < 0) st = acc; out.push({ text: s.trim(), start: st, end: st + s.length }); acc = st + s.length; });
  return out.filter(function (s) { return s.text.length > 1; });
}
function loadCaptionText(i) {
  var url = txtUrl(i);
  var apply = function (txt) {
    if (S.idx !== i) return;
    S.captionText = txt; S.captionSents = splitSents(txt); S.capIdx = -1;
    renderCaptions(currentFrac()); renderTranscript();
  };
  if (S.transCache[url]) { apply(S.transCache[url]); return; }
  fetch(url).then(function (r) { if (!r.ok) throw new Error('nf'); return r.text(); }).then(function (txt) { S.transCache[url] = txt; apply(txt); }).catch(function () { S.captionText = ''; S.captionSents = []; });
}
function renderCaptions(f) {
  var box = $('lw3-caption'); if (!box || !S.capOn) return;
  if (!S.captionSents || !S.captionSents.length) { box.textContent = (S.captionText === null || S.captionText === undefined) ? '🎧 Captions load ho rahe hain…' : '🎧 Captions is scene ke liye available nahi hain'; return; }
  var _cdur = (S.lec && S.lec.scenes[S.idx]) ? S.lec.scenes[S.idx].dur : 0;
  var pos = Math.min(0.999, Math.max(0, f || 0)) * (S.captionText.length || 1) + ((S.capOffSec || 0) / (_cdur || 1)) * (S.captionText.length || 1);
  pos = Math.max(0, Math.min((S.captionText.length || 1) - 1, pos));
  var idx = 0;
  for (var i = 0; i < S.captionSents.length; i++) if (pos >= S.captionSents[i].start) idx = i;
  if (idx !== S.capIdx || box.dataset.done !== '1') {
    S.capIdx = idx;
    var cur = S.captionSents[idx], prev = S.captionSents[idx - 1], nxt = S.captionSents[idx + 1];
    box.innerHTML = (prev ? '<span class="lw3-cap-dim">' + esc(prev.text) + '</span> ' : '') + '<span class="lw3-cap-cur">' + karaokeHtml(cur, pos) + '</span>' + (nxt ? ' <span class="lw3-cap-dim">' + esc(nxt.text) + '</span>' : '') + '<span class="lw3-capbar"><i id="lw3-cap-fill"></i></span>';
    box.dataset.done = '1';
  }
  var fill = $('lw3-cap-fill'), cur2 = S.captionSents[idx];
  if (fill && cur2) fill.style.width = Math.min(100, Math.max(0, (pos - cur2.start) / Math.max(1, cur2.end - cur2.start) * 100)) + '%';
  var _kws = box.querySelectorAll('.lw3-capw');
  for (var _ki2 = 0; _ki2 < _kws.length; _ki2++) _kws[_ki2].classList.toggle('on', (+_kws[_ki2].getAttribute('data-cp') || 0) <= pos);
}
var GLOSSARY_DATA = [
  ['Taxon', 'Kisi bhi rank ka organism group — Homo, Mammalia, Plantae sab taxa hain.'],
  ['Species', 'Sabse neeche ka category: fundamental similarities wale organisms (Mayr: interbreeding populations).'],
  ['Genus', 'Related species ka group — Panthera (leo, tigris, pardus).'],
  ['Family', 'Related genera ka group — Felidae (Panthera + Felis), Solanaceae.'],
  ['Order', 'Related families ka group — Carnivora, Primata, Polymoniales.'],
  ['Class', 'Related orders ka group — Mammalia.'],
  ['Phylum / Division', 'Related classes ka group. Animals me Phylum (Chordata), plants me Division (Angiospermae).'],
  ['Taxonomy', 'Characterisation → identification → classification → nomenclature. Term: de Candolle (1813).'],
  ['Systematics', 'Taxonomy + evolutionary relationships. Latin systema = systematic arrangement.'],
  ['Metabolism', 'Living body ki saari chemical reactions ka total = anabolism + catabolism.'],
  ['Binomial', 'Do-shabd naam: Genus (Capital) + species (small). Linnaeus — Species Plantarum (1753).'],
  ['Couplet / Lead', 'Key me contrasting characters ki jodi (couplet); har statement ek lead hai.'],
  ['Herbarium', 'Dried, pressed, labelled plant specimens ka storehouse — sheets par preserved.'],
  ['Flora', 'Kisi area ke plants ka account — habitat + distribution.'],
  ['Manual', 'Kisi area ki species identify karne me madad karne wali jaankari.'],
  ['Monograph', 'Ek hi taxon ki gehri, detailed study.']
];
function renderGlossary() {
  var box = $('lw3-glossary-chips'), def = $('lw3-glossary-def');
  if (!box || !def) return;
  box.innerHTML = GLOSSARY_DATA.map(function (g, i) { return '<button type="button" class="lw3-gloss-chip" data-g="' + i + '">' + esc(g[0]) + '</button>'; }).join('');
  var chips = box.querySelectorAll('.lw3-gloss-chip');
  for (var i = 0; i < chips.length; i++) chips[i].onclick = (function (k) {
    return function () {
      def.hidden = false;
      def.innerHTML = '<b>' + esc(GLOSSARY_DATA[k][0]) + '</b> — ' + esc(GLOSSARY_DATA[k][1]) + (GLOSSARY_HI[k] ? '<span class="lw3-gloss-hi">🇮🇳 ' + esc(GLOSSARY_HI[k]) + '</span>' : '');
      revSpeak({ front: GLOSSARY_DATA[k][0], back: '' });
      var cs = box.querySelectorAll('.lw3-gloss-chip.on');
      for (var j = 0; j < cs.length; j++) cs[j].classList.remove('on');
      chips[k].classList.add('on');
    };
  })(i);
}

/* ---------------- quick-check quiz + revision queue (p59) ---------------- */
var QUIZZES = [
  { q: 'Earth par ab tak discover hui species lagbhag kitni hain?', opts: ['1.7–1.8 million', '8.7 million', '108 crore se zyada', 'Sirf 5000'], ans: 0, why: 'Discover ho chuki hain sirf 1.7–1.8 million. 8.7 million to estimated total hai — wo species abhi mili hi nahi hain!' },
  { q: 'Metabolism "in vivo" matlab kya hota hai?', opts: ['Test-tube ke andar hone wali reactions', 'Living body ke andar hone wali chemical reactions', 'Sirf ped-paudhon mein hone wali reactions', 'Marne ke baad hone wali reactions'], ans: 1, why: 'Body ke andar jo chemical reactions chalti hain wahi in-vivo metabolism hai. Marne ke baad metabolism ruk jata hai — isiliye mare hue jeev mein ye nahi hota.' },
  { q: 'Reproduction ko living organism ka defining feature kyun NAHI mana jata?', opts: ['Kyunki ped-paudhe reproduce nahi karte', 'Kyunki mule aur worker honeybees jaise living jeev reproduce nahi karte', 'Kyunki bacteria sirf clone banate hain', 'Kyunki reproduction bahut slow hota hai'], ans: 1, why: 'Mule (khachchar) aur worker honeybees kabhi reproduce nahi karti, phir bhi wo living hain — isiliye reproduction ko defining feature nahi mana gaya.' },
  { q: 'NCERT ke hisaab se living world ka sabse zyada defining feature kaun sa hai?', opts: ['Growth (badna)', 'Reproduction', 'Metabolism', 'Consciousness (chetna)'], ans: 3, why: 'Humans mein self-consciousness sabse saaf dikhti hai — isiliye consciousness ko sabse zyada defining mana gaya hai.' },
  { q: 'Taxonomy ke chaar steps ka sahi order kaun sa hai?', opts: ['Classification → Identification → Nomenclature → Characterization', 'Characterization → Identification → Nomenclature → Classification', 'Identification → Classification → Characterization → Nomenclature', 'Nomenclature → Identification → Classification → Characterization'], ans: 1, why: 'Pehle features note karo (characterization), phir pehchano (identification), naam do (nomenclature), aur aakhir mein group karo (classification).' },
  { q: 'Homo sapiens ki hierarchy mein Species ke turant upar ka rank kaun sa hai?', opts: ['Family', 'Genus', 'Order', 'Class'], ans: 1, why: 'Species → Genus (Homo) → Family (Hominidae) → Order (Primates) → Class (Mammalia) → Phylum → Kingdom.' },
  { q: '"Mangifera indica" mein "indica" kya darshata hai?', opts: ['Genus', 'Family', 'Specific epithet', 'Kingdom'], ans: 2, why: 'Pehla word genus hai (Mangifera = aam ka genus), dusra word species ka specific epithet hai (indica).' },
  { q: '"Taxon" shabd ka matlab kya hai?', opts: ['Koi bhi ek species', 'Kisi bhi rank ka taxonomic group', 'Sirf Kingdom', 'Sirf Genus'], ans: 1, why: 'Taxon = kisi bhi rank par rakha gaya taxonomic group. Species bhi taxon hai, genus bhi, family bhi, kingdom bhi.' },
  { q: 'Kaunsa taxonomic aid living specimens ko jiyant avastha mein rakhta hai?', opts: ['Herbarium sheet', 'Botanical garden / Zoological park', 'Museum mein rakha preserved specimen', 'Photograph'], ans: 1, why: 'Herbarium aur museum mein sookhe/preserved specimens hote hain; botanical garden aur zoo mein living (jiyant) specimens rakhe jate hain.' },
  { q: 'Kisi khaas area ki sabhi paudha-species ki soochi ko kya kehte hain?', opts: ['Monograph', 'Manual', 'Flora', 'Catalogue'], ans: 2, why: 'Flora = ek area ki plants ki list. Manual identification ke liye keys deta hai, aur Monograph ek hi group ki poori jankari hota hai.' },
  { q: 'Binomial naam likhne ka sahi tareeka kaun sa hai?', opts: ['indica Mangifera', 'Mangifera indica', 'Mangifera Indica', 'MANGIFERA INDICA'], ans: 1, why: 'Genus hamesha capital letter se shuru hota hai, species (specific epithet) chhote letter se — aur dono naam italic ya underlined hote hain.' },
  { q: 'Virus ko living kyun nahi mana jata?', opts: ['Kyunki wo bahut chhota hota hai', 'Kyunki host ke bahar usme koi metabolism nahi hota', 'Kyunki usme nucleus nahi hota', 'Kyunki wo bacteria jaisa dikhta hai'], ans: 1, why: 'Host ke bahar virus bilkul inert hota hai — na metabolism, na growth. Host cell ke andar jaakar hi wo replicate karta hai, isiliye wo living aur non-living ke beech borderline case hai.' }
];
function quizRecord() { try { return JSON.parse(localStorage.getItem(LSP+'quiz_v1') || '{}') || {}; } catch (e) { return {}; } }
function quizFor(idx) {
  var q = QUIZZES[idx]; if (!q) return null;
  var m = QUIZ_META[idx] || {};
  return { q: q.q, opts: q.opts, ans: q.ans, why: q.why, hint: m.hint || '', recall: m.recall || '', at: (m.at != null ? m.at : 0.5) };
}
function showQuiz(idx, mode) {
  if (!S.lec) return;
  if (!BANK_CACHE.ex1) loadBank('ex1');
  var _pool = quizPool(idx);
  var _att = (quizRecord()[idx] || {}).n || 0;
  var qz = _pool[_att % _pool.length];
  if (!qz) return;
  S._quizQz = qz; S._quizConf = null;
  var sc = S.lec.scenes[idx];
  if (sc && sc.poll && S.pollGate && !S.pollDone) { var st0 = $('lw3-status'); if (st0) st0.textContent = '🤔 Pehle is scene ka poll solve karo, phir Quick Check!'; announce('🤔 Pehle is scene ka poll solve karo, phir Quick Check!'); return; }
  var box = $('lw3-quiz'); if (!box) return;
  S._quizIdx = idx; S._quizMode = mode || 'manual'; S._quizWasPlaying = !!S.playing;
  pauseLecture();
  box.innerHTML = '<div class="lw3-quiz-card">' +
    '<div class="lw3-quiz-tag">❓ Quick Check · Scene ' + (idx + 1) + (sc ? ' — ' + esc(sc.t || '') : '') + '</div>' +
    '<div class="lw3-quiz-q">' + esc(qz.q) + '</div>' +
    '<div class="lw3-quiz-recall" id="lw3-quiz-recall"' + (qz.recall ? '' : ' hidden') + '><div class="lw3-quiz-recall-t">🧠 Pehle khud socho:<br>' + esc(qz.recall) + '</div><button type="button" class="lw3-quiz-showopts">Options dikhao ▶</button></div>' +
    '<div class="lw3-quiz-conf" id="lw3-quiz-conf"><span>Kitna sure ho?</span>' + ['😎 Sure', '😐 Half', '🤔 Guess'].map(function (cn, ci) { return '<button type="button" class="lw3-quiz-conf-b" data-conf="' + ['sure', 'half', 'guess'][ci] + '">' + cn + '</button>'; }).join('') + '</div>' +
    (qz.hint ? '<div class="lw3-quiz-hint" id="lw3-quiz-hint" hidden>💡 ' + esc(qz.hint) + '</div>' : '') +
    '<div class="lw3-quiz-opts"' + (qz.recall ? ' hidden' : '') + '>' + qz.opts.map(function (o, i) { return '<button type="button" class="lw3-quiz-opt" data-qi="' + i + '"><span class="lw3-quiz-badge">' + 'ABCD'[i] + '</span><span>' + esc(o) + '</span></button>'; }).join('') + '</div>' +
    '<div class="lw3-quiz-why" hidden></div>' +
    '<div class="lw3-quiz-row">' + (qz.hint ? '<button type="button" class="lw3-quiz-hintb">💡 Hint</button>' : '') + '<button type="button" class="lw3-quiz-skip">Skip ⏭</button><button type="button" class="lw3-quiz-go" hidden>' + (mode === 'end' ? 'Aage badho ▶' : 'Wapas lecture ▶') + '</button></div></div>';
  box.hidden = false;
  var opts = box.querySelectorAll('.lw3-quiz-opt');
  for (var i = 0; i < opts.length; i++) opts[i].onclick = (function (k) { return function () { answerQuiz(k); }; })(i);
  var sk = box.querySelector('.lw3-quiz-skip'); if (sk) sk.onclick = function () { closeQuiz(); };
  var so = box.querySelector('.lw3-quiz-showopts'); if (so) so.onclick = function () { var o = box.querySelector('.lw3-quiz-opts'), rr = box.querySelector('.lw3-quiz-recall'); if (o) o.hidden = false; if (rr) rr.hidden = true; };
  var cbs = box.querySelectorAll('.lw3-quiz-conf-b');
  for (var ci2 = 0; ci2 < cbs.length; ci2++) cbs[ci2].onclick = (function (k) { return function () { S._quizConf = cbs[k].getAttribute('data-conf'); for (var m2 = 0; m2 < cbs.length; m2++) cbs[m2].classList.toggle('on', m2 === k); }; })(ci2);
  var hb = box.querySelector('.lw3-quiz-hintb'); if (hb) hb.onclick = function () { var h = box.querySelector('.lw3-quiz-hint'); if (h) h.hidden = !h.hidden; };
}
function answerQuiz(i) {
  var idx = S._quizIdx, qz = S._quizQz || quizFor(idx), box = $('lw3-quiz');
  if (!qz || !box || box.hidden) return;
  var ok = (i === qz.ans);
  var opts = box.querySelectorAll('.lw3-quiz-opt');
  for (var b = 0; b < opts.length; b++) {
    opts[b].disabled = true;
    if (b === qz.ans) opts[b].classList.add('lw3-quiz-correct');
    else if (b === i) opts[b].classList.add('lw3-quiz-wrong');
    else opts[b].classList.add('lw3-quiz-dim');
  }
  var why = box.querySelector('.lw3-quiz-why');
  if (why) { why.hidden = false; why.innerHTML = (ok ? '✅ <b>Sahi jawab!</b> ' : '❌ <b>Galat!</b> Sahi jawab hai <b>' + 'ABCD'[qz.ans] + '</b>. ') + esc(qz.why) + (!ok ? ' <button type="button" class="lw3-quiz-rejump">▶ Wahan se dobara dekho</button>' : ''); var rj = why.querySelector('.lw3-quiz-rejump'); if (rj) rj.onclick = function () { var ri = idx, ra = (qz.at != null ? qz.at : 0.5); clearNextCount(); S._quizMode = 'manual'; S._quizWasPlaying = true; closeQuiz(); seekTo(ri, ra, true); }; }
  try { var rec = quizRecord(); rec[idx] = { done: true, ok: ok, t: Date.now(), n: ((rec[idx] || {}).n || 0) + 1, conf: S._quizConf || 'guess' }; localStorage.setItem(LSP+'quiz_v1', JSON.stringify(rec)); } catch (e) {}
  logStudy('quiz');
  announce(ok ? 'Sahi jawab!' : 'Galat jawab. Sahi hai option ' + 'ABCD'[qz.ans]);
  setExpression(ok ? 'happy' : 'encourage');
  try { if (window.__t3dReact) window.__t3dReact(ok ? 'laughing' : 'confused', ok ? 'celebrate' : 'shake', ok ? 1800 : 1500); } catch (e) {}
  try { updateNavBadge(); } catch (e) {}
  if (!ok) addFlag(idx, 0.9, 'Quiz galat — ' + ((S.lec.scenes[idx] && S.lec.scenes[idx].t) || ''));
  else renderFlags();
  var go = box.querySelector('.lw3-quiz-go');
  if (go) { go.hidden = false; go.onclick = function () { closeQuiz(); }; }
  var sk = box.querySelector('.lw3-quiz-skip'); if (sk) sk.hidden = true;
}
function closeQuiz() {
  var box = $('lw3-quiz'); if (box) { box.hidden = true; box.innerHTML = ''; }
  if (S._quizMode === 'end') {
    if (S.idx >= S.lec.scenes.length - 1) {
      pauseLecture(); setExpression('excited');
      try { if (window.__t3dReact) window.__t3dReact('laughing', 'celebrate', 2800); } catch (e) {}
      var st = $('lw3-status'); if (st) st.textContent = '🏆 Lecture complete! Quick-check score side panel mein hai — galat wale scenes Revision queue se dobara dekho.'; announce('🏆 Lecture complete! Quick-check score side panel mein hai — galat wale scenes Revision queue se dobara dekho.');
    } else scheduleNext();
  } else if (S._quizWasPlaying) playLecture();
  S._quizMode = null;
}
function loadFlags() { try { return JSON.parse(localStorage.getItem(LSP+'flags_v1') || '[]') || []; } catch (e) { return []; } }
function saveFlags(fl) { try { localStorage.setItem(LSP+'flags_v1', JSON.stringify(fl.slice(0, 50))); } catch (e) {} }
function updateFlagBtn() {
  var b = $('lw3-flagbtn'); if (!b) return;
  var fl = loadFlags(), cf = currentFrac(), here = false;
  for (var i = 0; i < fl.length; i++) if (fl[i].idx === S.idx && Math.abs((fl[i].f || 0) - cf) < 0.03) here = true;
  b.textContent = fl.length ? ('🚩 Flag · ' + fl.length) : '🚩 Flag';
  b.classList.toggle('on', here);
}
function addFlag(idx, f, label) {
  var fl = loadFlags(), i, removed = false;
  for (i = 0; i < fl.length; i++) { if (fl[i].idx === idx && Math.abs((fl[i].f || 0) - f) < 0.03) { fl.splice(i, 1); removed = true; break; } }
  if (!removed) fl.unshift({ idx: idx, f: f, t: label || '' });
  if (fl.length > 50) fl = fl.slice(0, 50);
  saveFlags(fl); renderFlags(); updateFlagBtn();
  var st = $('lw3-status');
  if (st) st.textContent = removed ? '🚩 Flag hata diya — revision queue saaf!' : '🚩 Flag save! Ye moment Revision queue mein add ho gaya — side panel dekho.'; announce(removed ? '🚩 Flag hata diya — revision queue saaf!' : '🚩 Flag save! Ye moment Revision queue mein add ho gaya — side panel dekho.');
  return !removed;
}
function toggleFlag() {
  if (!S.lec) return;
  var sc = S.lec.scenes[S.idx]; if (!sc) return;
  addFlag(S.idx, Math.round(currentFrac() * 1000) / 1000, sc.t);
}
function renderFlags() {
  var box = $('lw3-flags'); if (!box || !S.lec) return;
  var fl = loadFlags(), rec = quizRecord(), done = 0, ok = 0, qk;
  for (qk in rec) { if (rec[qk] && rec[qk].done) { done++; if (rec[qk].ok) ok++; } }
  var score = '<div class="lw3-notes-h">❓ Quick-check score: ' + ok + '/' + QUIZZES.length + ' sahi' + (done ? ' · ' + done + ' khele' : '') + '</div>' +
    '<div class="lw3-rev-btns"><button type="button" class="lw3-pill" id="lw3-rev-open">🔁 Aaj ka revision (<span id="lw3-rev-due">0</span> due)</button><button type="button" class="lw3-pill" id="lw3-eve-open">⚡ Exam-eve</button><button type="button" class="lw3-pill" id="lw3-practice-open">📝 Allen Practice</button><button type="button" class="lw3-pill" id="lw3-blitz-open">⚡ Rapid-fire</button></div>';
  if (!fl.length) {
    box.innerHTML = score + '<div class="lw3-notes-h">🔁 Revision queue (0)</div><div class="lw3-flags-empty">🚩 Abhi koi confusing moment flag nahi — lecture ke beech mein <b>🚩 Flag</b> dabao (key: G), ya quiz galat hone par scene auto-flag ho jayega.</div>' + weakHtml(); wireRevBtns();
    return;
  }
  box.innerHTML = score + '<div class="lw3-notes-h">🔁 Revision queue (' + fl.length + ')</div>' + fl.map(function (mk, i) {
    var d = S.lec.scenes[mk.idx] ? S.lec.scenes[mk.idx].dur : 0;
    return '<div class="lw3-mark-row lw3-flag-row"><button type="button" class="lw3-mark-go" data-fl="' + i + '">🚩 Scene ' + (mk.idx + 1) + ' · ' + fmtT((mk.f || 0) * d) + ' — ' + esc(mk.t || '') + '</button><button type="button" class="lw3-mark-del" data-fl="' + i + '" aria-label="Flag hatao">✕</button></div>';
  }).join('');
  box.innerHTML += weakHtml(); wireRevBtns();
  var gos = box.querySelectorAll('.lw3-mark-go'), dels = box.querySelectorAll('.lw3-mark-del');
  for (var i2 = 0; i2 < gos.length; i2++) gos[i2].onclick = (function (k) { return function () { var mm = loadFlags(); if (mm[k]) seekTo(mm[k].idx, mm[k].f, true); }; })(i2);
  for (var j2 = 0; j2 < dels.length; j2++) dels[j2].onclick = (function (k) { return function () { var mm = loadFlags(); mm.splice(k, 1); saveFlags(mm); renderFlags(); updateFlagBtn(); }; })(j2);
}
function buildNotesText() {
  var out = ['📚 EduPulse Lecture Notes — ' + (S.lec ? S.lec.title : 'Lecture') + ' (Class XI Biology)', 'NCERT + Popular PDFs + Allen PYQ · ' + (S.lec ? S.lec.scenes.length : 12) + ' scenes', ''];
  if (S.lec) S.lec.scenes.forEach(function (sc, i) {
    out.push('▶ Scene ' + (i + 1) + ': ' + (sc.t || ''));
    var pts = (sc.points && sc.points.length) ? sc.points : (sc.lines || []).map(function (l) { return String(l).replace(/<[^>]+>/g, '').replace(/\*\*/g, ''); });
    pts.forEach(function (p2) { out.push('  • ' + String(p2).replace(/<[^>]+>/g, '').replace(/\*\*/g, '').trim()); });
    var qz = quizFor(i);
    if (qz) out.push('  ❓ Quick-check: ' + qz.q + '  →  Sahi jawab: ' + 'ABCD'[qz.ans] + ') ' + qz.opts[qz.ans]);
    out.push('');
  });
  var fl = loadFlags();
  if (fl.length) {
    out.push('🔁 REVISION QUEUE — ye confusing moments dobara dekho:');
    fl.forEach(function (m) { var sc2 = S.lec && S.lec.scenes[m.idx]; out.push('  • Scene ' + (m.idx + 1) + ' @ ' + fmtT((m.f || 0) * (sc2 ? sc2.dur : 0)) + ' — ' + (m.t || '')); });
    out.push('');
  }
  var mk = loadMarks();
  if (mk.length) {
    out.push('🔖 BOOKMARKS:');
    mk.forEach(function (m) { var sc2 = S.lec && S.lec.scenes[m.idx]; out.push('  • Scene ' + (m.idx + 1) + ' @ ' + fmtT((m.f || 0) * (sc2 ? sc2.dur : 0)) + ' — ' + (m.t || '')); });
    out.push('');
  }
  var rec = quizRecord(), ok = 0, kk;
  for (kk in rec) if (rec[kk] && rec[kk].ok) ok++;
  out.push('❓ Quick-check score: ' + ok + '/' + QUIZZES.length);
  return out.join('\n');
}
function fallbackCopy(txt) {
  try {
    var ta = D.createElement('textarea'); ta.value = txt; ta.style.position = 'fixed'; ta.style.opacity = '0';
    D.body.appendChild(ta); ta.select();
    if (D.execCommand) D.execCommand('copy');
    ta.remove();
  } catch (e) {}
}
function copyAllNotes() {
  var txt = buildNotesText(), done = function () { var st = $('lw3-status'); if (st) st.textContent = '📋 Poore notes copy ho gaye — kahin bhi paste kar do ✍️'; announce('📋 Poore notes copy ho gaye — kahin bhi paste kar do ✍️'); setExpression('happy'); };
  try {
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(done, function () { fallbackCopy(txt); done(); });
    else { fallbackCopy(txt); done(); }
  } catch (e) { fallbackCopy(txt); done(); }
}
function downloadNotes() {
  try {
    if (!URL.createObjectURL) return;
    var blob = new Blob([buildNotesText()], { type: 'text/plain;charset=utf-8' });
    var url = URL.createObjectURL(blob);
    var a = D.createElement('a'); a.href = url; a.download = (LSP === 'ep_bc_' ? 'biological-classification-notes.txt' : (LSP === 'ep_pk_' ? 'plant-kingdom-notes.txt' : 'living-world-lecture-notes.txt'));
    D.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { try { URL.revokeObjectURL(url); } catch (e) {} }, 1500);
    var st = $('lw3-status'); if (st) st.textContent = '⬇ Notes file download ho gayi!'; announce('⬇ Notes file download ho gayi!');
  } catch (e) {}
}

/* ---------------- p60 polish: audio-only, mini, speed helpers, scrub caption ---------------- */
function sentAtFrac(fr) {
  if (!S.captionSents || !S.captionSents.length || !S.captionText) return '';
  var pos = fr * S.captionText.length, best = null;
  for (var i = 0; i < S.captionSents.length; i++) if (S.captionSents[i].start <= pos) best = S.captionSents[i];
  return best ? best.text : '';
}
function setSpeedVal(v, persist) {
  S.speed = v;
  var b = $('lw3-speed'); if (b) b.textContent = v + '×';
  if (S.audio) S.audio.playbackRate = v;
  if (persist) { try { localStorage.setItem(LSP+'speed_v1', String(v)); } catch (e) {} }
  if (persist && S.lec) { try { var _sm = JSON.parse(localStorage.getItem(LSP+'speeds_v1') || '{}'); _sm[S.idx] = v; localStorage.setItem(LSP+'speeds_v1', JSON.stringify(_sm)); } catch (e) {} }
  S.timedBase = S.timedElapsed; S.timedT0 = Date.now();
}
function cycleSpeedDir(dir) {
  var seq = [0.5, 0.75, 1, 1.25, 1.5, 1.75, 2], k = seq.indexOf(S.speed);
  if (k < 0) k = 2;
  k = Math.min(seq.length - 1, Math.max(0, k + dir));
  setSpeedVal(seq[k], true);
}
function tempSpeed(on) {
  if (on) {
    if (S._tempSpeed != null) return;
    S._tempSpeed = S.speed;
    setSpeedVal(2, false);
    flashText('2× ⏩');
  } else {
    if (S._tempSpeed == null) return;
    var v = S._tempSpeed; S._tempSpeed = null;
    setSpeedVal(v, false);
  }
}
function applyAudioOnly() {
  var scr = $('lw3-screen'); if (!scr) return;
  scr.classList.toggle('lw3-audioonly', !!S.audioOnly);
  var b = $('lw3-audiobtn'); if (b) { b.classList.toggle('on', !!S.audioOnly); b.setAttribute('aria-pressed', S.audioOnly ? 'true' : 'false'); }
}
function applyMute() {
  if (S.audio) { try { S.audio.muted = !!S.muted; } catch (e) {} }
  var b = $('lw3-mutebtn');
  if (b) { b.setAttribute('aria-pressed', S.muted ? 'true' : 'false'); b.innerHTML = S.muted ? '<i class="fa-solid fa-volume-xmark"></i>' : '<i class="fa-solid fa-volume-high"></i>'; b.classList.toggle('on', !!S.muted); }
}
function toggleMute() {
  S.muted = !S.muted;
  try { localStorage.setItem(LSP+'muted_v1', S.muted ? '1' : '0'); } catch (e) {}
  applyMute();
  var st = $('lw3-status'); if (st) st.textContent = S.muted ? '🔇 Muted — awaaz band hai' : '🔊 Awaaz ON';
  announce(S.muted ? '🔇 Muted' : '🔊 Awaaz ON');
}
function toggleAudioOnly() {
  S.audioOnly = !S.audioOnly;
  try { localStorage.setItem(LSP+'audioonly_v1', S.audioOnly ? '1' : '0'); } catch (e) {}
  applyAudioOnly();
  var st = $('lw3-status'); if (st) st.textContent = S.audioOnly ? '🎧 Audio-only ON — board chhupa hai, sirf awaaz + face + captions' : '🎧 Audio-only OFF — board wapas aa gaya'; announce(S.audioOnly ? '🎧 Audio-only ON — board chhupa hai, sirf awaaz + face + captions' : '🎧 Audio-only OFF — board wapas aa gaya');
}
function toggleMini() {
  var w = $('lw3-wrap'); if (!w) return;
  var on = w.classList.toggle('lw3-mini');
  var b = $('lw3-minibtn'); if (b) b.classList.toggle('on', on);
  var st = $('lw3-status'); if (st) st.textContent = on ? '⤓ Mini player ON — player corner me chipak gaya, baaki app scroll karo' : '⤓ Mini player OFF'; announce(on ? '⤓ Mini player ON — player corner me chipak gaya, baaki app scroll karo' : '⤓ Mini player OFF');
}

/* ---------------- p61: revision engine (Leitner SRS + weak scenes + exam-eve) ---------------- */
var MNEMO_CARDS = [
  { front: 'MRS GREN — har letter ka matlab?', back: 'M = Movement, R = Respiration, S = Sensitivity, G = Growth, R = Reproduction, E = Excretion, N = Nutrition — living organisms ke features.' },
  { front: '"King Philip Came Over For Good Soup" — hierarchy order?', back: 'Kingdom → Phylum → Class → Order → Family → Genus → Species. Upar se neeche: bada group, chhota group.' },
  { front: 'Binomial naam ka trick — genus aur species me fark kaise yaad rakhe?', back: '"Bada Raja, Chhota Mantri": Genus Bade (capital) akshar se shuru, Species chhote akshar se. Jaise Homo (genus) sapiens (species).' }
];
var PAIR_CARDS = [
  { front: 'Flora vs Manual — fark?', back: 'Flora = kisi khaas area ki sabhi plants ki soochi. Manual = identification ke liye keys aur guide.' },
  { front: 'Herbarium vs Museum — fark?', back: 'Herbarium: sookhe, dabaye hue plant specimens sheets par chipkaye. Museum: preserved specimens jars/shows me.' },
  { front: 'Taxonomy vs Systematics — fark?', back: 'Systematics zyada broad hai: taxonomy (classification) + evolutionary relationships ka study.' },
  { front: 'In-vivo vs In-vitro metabolism — fark?', back: 'In-vivo = living body ke andar hone wali reactions. In-vitro = test-tube ke andar — wo living ka proof nahi.' }
];
function todayKey() { var d = new Date(); return d.getFullYear() + '-' + pad2(d.getMonth() + 1) + '-' + pad2(d.getDate()); }
function logStudy(kind) { try { var all = JSON.parse(localStorage.getItem(LSP+'days_v1') || '{}'); var t = todayKey(); all[t] = all[t] || {}; all[t][kind] = (all[t][kind] || 0) + 1; localStorage.setItem(LSP+'days_v1', JSON.stringify(all)); } catch (e) {} }
function durOf(i) { var sc = S.lec && S.lec.scenes[i]; return sc ? sc.dur : (DUR4[i] || 0); }
var REV_BOX_DAYS = [0, 1, 3, 7, 14, 28];
function revState() { try { return JSON.parse(localStorage.getItem(LSP+'rev_v1') || '{}') || {}; } catch (e) { return {}; } }
function revEntry(id) { var st = revState(); return st[id] || null; }
function revGrade(id, good) {
  var st = revState(), e = st[id] || { box: 0, due: 0, seen: 0, ok: 0, last: 0 };
  e.box = good ? Math.min(5, (e.box || 0) + 1) : 0;
  e.due = Date.now() + REV_BOX_DAYS[e.box] * 86400000;
  e.seen = (e.seen || 0) + 1; if (good) e.ok = (e.ok || 0) + 1; e.last = Date.now();
  st[id] = e;
  try { localStorage.setItem(LSP+'rev_v1', JSON.stringify(st)); } catch (err) {}
  return e;
}
function retentionPct(e) {
  if (!e || !e.last) return 100;
  var days = (Date.now() - e.last) / 86400000;
  return Math.max(5, Math.round(100 * Math.exp(-days / 9)));
}
function revCards() {
  var out = [];
  (GLOSSARY_DATA || []).forEach(function (g, gi) { out.push({ id: 'gl' + gi, kind: '📖 Glossary', front: '"' + g[0] + '" ka matlab kya hai?', back: g[1], speak: g[0] }); });
  MNEMO_CARDS.forEach(function (m, mi) { out.push({ id: 'mn' + mi, kind: '🧠 Mnemonic trick', front: m.front, back: m.back }); });
  PAIR_CARDS.forEach(function (m, mi) { out.push({ id: 'pr' + mi, kind: '⚖️ Fark samjho', front: m.front, back: m.back }); });
  loadFlags().forEach(function (f) { out.push({ id: 'fl' + f.idx + '_' + Math.round((f.f || 0) * 100), kind: '🚩 Confusing moment', front: 'Scene ' + (f.idx + 1) + ' @ ' + fmtT((f.f || 0) * durOf(f.idx)) + ' par kya samjhaya gaya tha?', back: f.t || 'Wahi moment dobara dekho — scene par jao button dabao.', seek: { idx: f.idx, f: f.f } }); });
  var rec = quizRecord();
  Object.keys(rec).forEach(function (k) {
    var qz = QUIZZES[+k];
    if (rec[k] && !rec[k].ok && qz) out.push({ id: 'qz' + k, kind: '❓ Galat quiz', front: qz.q, back: 'ABCD'[qz.ans] + ') ' + qz.opts[qz.ans] + ' — ' + qz.why, seek: { idx: +k, f: 0.85 } });
  });
  if (S.lec) S.lec.scenes.forEach(function (sc, si) {
    var pts = (sc.points || []).map(function (pt) { return String(pt).replace(/<[^>]+>/g, '').replace(/\*\*/g, '').trim(); }).filter(Boolean);
    for (var pi = 0; pi < pts.length; pi++) {
      var words = pts[pi].match(/[A-Za-z]{7,}/g);
      if (!words) continue;
      var w = words.sort(function (a, b) { return b.length - a.length; })[0];
      out.push({ id: 'cz' + si, kind: '✍️ Khali jagah bharo', front: pts[pi].replace(w, '______') + '\n\n(Scene ' + (si + 1) + ' ka point)', back: pts[pi] + '\nJawab: ' + w });
      break;
    }
  });
  return out;
}
function dueCards() {
  var st = revState(), now = Date.now(), out = [];
  revCards().forEach(function (c) { var e = st[c.id]; if (!e || !e.due || e.due <= now) out.push(c); });
  return out;
}
function updateNavBadge() {
  var n = 0;
  try { n = dueCards().length; } catch (e) {}
  var b = $('lw3-navbadge'); if (b) { b.hidden = !n; b.textContent = n > 9 ? '9+' : String(n); }
  var d = $('lw3-rev-due'); if (d) d.textContent = n;
}
function weakHtml() {
  if (!S.lec) return '';
  var rec = quizRecord(), fl = loadFlags(), rows = [];
  S.lec.scenes.forEach(function (sc, i) {
    var r = rec[i], nf = 0;
    fl.forEach(function (f) { if (f.idx === i) nf++; });
    if (!((r && !r.ok) || nf > 0)) return;
    var mastery = Math.max(5, Math.min(95, (S.doneSet[i] ? 45 : 0) + (r && r.ok ? 40 : (r ? 15 : 0)) + (nf ? -10 * nf : 0) + 15));
    rows.push('<div class="lw3-mark-row lw3-weak-row"><button type="button" class="lw3-weak-go" data-weak="' + i + '">🎯 Scene ' + (i + 1) + ' — ' + esc(sc.t) + '<span class="lw3-weak-meta">' + (r && !r.ok ? 'quiz galat' : 'quiz sahi') + (nf ? ' · 🚩×' + nf : '') + ' · mastery ~' + mastery + '%</span></button></div>');
  });
  if (!rows.length) return '<div class="lw3-notes-h">🎯 Kamzor scenes</div><div class="lw3-flags-empty">Abhi koi kamzor scene nahi — quiz galat hoga ya moment flag karoge to yahan dikhega.</div>';
  return '<div class="lw3-notes-h">🎯 Kamzor scenes (' + rows.length + ')</div>' + rows.join('');
}
function wireRevBtns() {
  var rb = $('lw3-rev-open'); if (rb) rb.onclick = function () { openRevision(); };
  var eb = $('lw3-eve-open'); if (eb) eb.onclick = function () { startEve(); };
  var po = $('lw3-practice-open'); if (po) po.onclick = function () { openPracticePicker(); };
  var bo = $('lw3-blitz-open'); if (bo) bo.onclick = function () { openBlitz(); };
  var wks = D.querySelectorAll('.lw3-weak-go');
  for (var i = 0; i < wks.length; i++) wks[i].onclick = (function (k) { return function () { seekTo(+wks[k].getAttribute('data-weak'), 0.05, true); }; })(i);
  updateNavBadge();
}
function startEve() {
  S.eveQueue = [11, 2, 7].filter(function (i) { return S.lec && S.lec.scenes[i]; });
  if (!S.eveQueue.length) return;
  var t = S.eveQueue.shift();
  buildScene(t, true);
  var st = $('lw3-status'); if (st) st.textContent = '⚡ Exam-eve mode — sirf summary + trap scenes (Scene ' + (t + 1) + ' se shuru)'; announce('⚡ Exam-eve mode — sirf summary + trap scenes (Scene ' + (t + 1) + ' se shuru)');
}
function openRevision() {
  var box = $('lw3-rev'); if (!box) return;
  S._revWasPlaying = !!S.playing;
  pauseLecture();
  var due = dueCards();
  for (var i = due.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = due[i]; due[i] = due[j]; due[j] = t; }
  S._revQueue = due.slice(0, NSC); S._revTotal = due.length; S._revDone = 0;
  box.hidden = false;
  revShowNext();
}
function revShowNext() {
  var box = $('lw3-rev'); if (!box) return;
  if (!S._revQueue || !S._revQueue.length) {
    var st = revState(), nextDue = null, kk;
    for (kk in st) if (st[kk] && st[kk].due && (!nextDue || st[kk].due < nextDue)) nextDue = st[kk].due;
    box.innerHTML = '<div class="lw3-rev-card"><div class="lw3-rev-tag">🔁 Revision</div><div class="lw3-rev-q">' + (S._revDone ? '🎉 Aaj ka revision complete! Bahut badhiya.' : 'Abhi koi card due nahi hai — pehle lecture dekho ya quiz khelo!') + '</div>' + (nextDue ? '<div class="lw3-rev-ret">⏰ Agla due: ' + new Date(nextDue).toLocaleDateString('en-IN') + '</div>' : '') + '<div class="lw3-rev-row"><button type="button" class="lw3-rev-go" id="lw3-rev-close">Band karo ✕</button></div></div>';
    $('lw3-rev-close').onclick = function () { closeRevision(); };
    updateNavBadge();
    return;
  }
  var c = S._revQueue[0], e = revEntry(c.id);
  var ret = (e && e.last) ? '<div class="lw3-rev-ret">🧠 Yaad rehne ka andaza: ~' + retentionPct(e) + '% (last review ' + Math.max(0, Math.round((Date.now() - e.last) / 86400000)) + ' din pehle)</div>' : '';
  box.innerHTML = '<div class="lw3-rev-card">' +
    '<div class="lw3-rev-tag">🔁 ' + esc(c.kind) + ' · Card ' + (S._revDone + 1) + ' · Aaj ' + S._revQueue.length + ' bache (total due ' + S._revTotal + ')</div>' +
    '<div class="lw3-rev-q">' + esc(c.front) + '</div>' + ret +
    '<textarea class="lw3-rev-ta" id="lw3-rev-ta" rows="2" placeholder="✍️ Pehle khud likho (Feynman) — phir jawab dikhao" hidden></textarea>' +
    '<div class="lw3-rev-back" id="lw3-rev-back" hidden>' + esc(c.back) + '</div>' +
    '<div class="lw3-rev-row">' +
    '<button type="button" class="lw3-rev-sub" id="lw3-rev-write">✍️ Khud likho</button>' +
    '<button type="button" class="lw3-rev-sub" id="lw3-rev-speak">🔊 Sunao</button>' +
    (c.seek ? '<button type="button" class="lw3-rev-sub" id="lw3-rev-jump">▶ Scene par jao</button>' : '') +
    '<button type="button" class="lw3-rev-go" id="lw3-rev-reveal">Jawab dikhao 👁</button></div>' +
    '<div class="lw3-rev-row" id="lw3-rev-grade" hidden>' +
    '<button type="button" class="lw3-rev-bad" id="lw3-rev-bad">😖 Bhool gaya</button>' +
    '<button type="button" class="lw3-rev-good" id="lw3-rev-good">😎 Yaad tha</button></div>' +
    '<button type="button" class="lw3-rev-x" id="lw3-rev-x" aria-label="Band karo">✕</button></div>';
  $('lw3-rev-x').onclick = function () { closeRevision(); };
  $('lw3-rev-write').onclick = function () { var t = $('lw3-rev-ta'); if (t) t.hidden = !t.hidden; };
  $('lw3-rev-speak').onclick = function () { revSpeak(c); };
  var cj = $('lw3-rev-jump'); if (cj) cj.onclick = function () { closeRevision(true); seekTo(c.seek.idx, c.seek.f, true); };
  $('lw3-rev-reveal').onclick = function () { $('lw3-rev-back').hidden = false; $('lw3-rev-reveal').hidden = true; $('lw3-rev-grade').hidden = false; };
  $('lw3-rev-bad').onclick = function () { revGradeUI(false); };
  $('lw3-rev-good').onclick = function () { revGradeUI(true); };
}
function revGradeUI(good) {
  var c = S._revQueue && S._revQueue[0]; if (!c) return;
  revGrade(c.id, good);
  logStudy('rev');
  S._revQueue.shift(); S._revDone++;
  revShowNext();
}
function revSpeak(c) {
  try {
    if (typeof window === 'undefined' || !window.speechSynthesis) return;
    speechSynthesis.cancel();
    var u = new SpeechSynthesisUtterance(c.front + '. ' + c.back);
    u.lang = 'hi-IN';
    speechSynthesis.speak(u);
  } catch (e) {}
}
function closeRevision(silent) {
  var box = $('lw3-rev'); if (box) { box.hidden = true; box.innerHTML = ''; }
  S._revQueue = null;
  if (!silent && S._revWasPlaying) playLecture();
  S._revWasPlaying = false;
  updateNavBadge();
}

/* ---------------- p62: Allen practice sets, rapid-fire blitz, cloze ---------------- */
var QUIZ_META = [
  { hint: 'Million me socho — "discovered" aur "estimated total" ka fark yaad karo.', recall: 'Earth par ab tak discover hui species ki sankhya (million me) bina dekhe yaad karo.', at: 0.25 },
  { hint: 'Marne ke baad jo ruk jata hai, wahi socho.', recall: 'In-vivo metabolism matlab — body ke andar, ya body ke bahar?', at: 0.3 },
  { hint: 'Kuch living jeev kabhi reproduce karte hi nahi — jaise khachchar (mule)...', recall: 'Do living organisms ke naam socho jo reproduce NAHI karte.', at: 0.45 },
  { hint: 'Humans ki wo khaasiyat jo baaki sabse alag hai...', recall: 'Growth, reproduction, metabolism se aage badho — sabse zyada defining feature?', at: 0.55 },
  { hint: 'Pehle pehchano, phir naam do, aakhir me group karo — hmm beech me ek step aur hai.', recall: 'Taxonomy ke chaar steps sahi order me yaad karo.', at: 0.35 },
  { hint: 'Mnemonic chalao: "King Philip Came Over..." — Species ke turant upar?', recall: 'Homo sapiens me Species ke turant upar ka rank aur uska example yaad karo.', at: 0.3 },
  { hint: 'Pehla word bada, dusra chhota — chhota wala kya kehlata hai?', recall: 'Mangifera indica me dusra word (indica) kya darshata hai?', at: 0.3 },
  { hint: 'Species bhi, genus bhi, kingdom bhi — sab ko ek hi naam se kehte hain...', recall: 'Taxon shabda ka matlab ek line me batao.', at: 0.35 },
  { hint: 'Sookha specimen sheet par = herbarium. Zinda (living) rakhe to kahan?', recall: 'Living specimens kis aid me rakhe jate hain?', at: 0.4 },
  { hint: 'Ek area ki saari plants ki soochi — iska ek-shabd naam socho.', recall: 'Kisi khaas area ki paudha-species ki soochi ko kya kehte hain?', at: 0.35 },
  { hint: '"Bada Raja, Chhota Mantri" — capital akshar kisse shuru hota hai?', recall: 'Binomial naam likhne ka sahi format yaad karo.', at: 0.3 },
  { hint: 'Host ke bahar virus bilkul sust/inert pada rehta hai...', recall: 'Virus host ke bahar kaisa hota hai? Isiliye living kyun nahi?', at: 0.45 }
];
var BANK_KW = [
  ['million', 'discovered', 'estimated'],
  ['metabolism', 'in vivo', 'growth'],
  ['reproduction', 'mule', 'worker', 'exception'],
  ['consciousness', 'defining', 'characteristics of living'],
  ['characterization', 'nomenclature', 'identification'],
  ['hierarchy', 'kingdom', 'phylum'],
  ['binomial', 'mangifera', 'indica', 'specific epithet'],
  ['taxon', 'mayr', 'species plantarum'],
  ['herbarium', 'botanical garden', 'zoological', 'museum'],
  ['flora', 'manual', 'couplet', 'monograph', 'catalogue'],
  ['linnaeus', 'systema natura', 'father of taxonomy'],
  ['virus', 'living', 'inert']
];
var BANK_FILES = { ex1: 'data/biology-diversity-in-the-living-world-allen-ex1.json', ex2: 'data/biology-diversity-in-the-living-world-allen-ex2.json', ex3: 'data/biology-diversity-in-the-living-world-allen-ex3.json' };
var BANK_CACHE = {};
function loadBank(sec) {
  if (BANK_CACHE[sec]) return Promise.resolve(BANK_CACHE[sec]);
  return fetch(BANK_FILES[sec]).then(function (r) { if (!r.ok) throw new Error('nf'); return r.json(); }).then(function (j) { var _qs = (j && j.qs) || []; if (!_qs.length && j && j.questions) _qs = j.questions.map(function (q) { return { q: q.q, o: q.o, a: q.a, s: q.s }; }); BANK_CACHE[sec] = _qs; return BANK_CACHE[sec]; }).catch(function () { BANK_CACHE[sec] = []; return []; });
}
function cleanWhy(s) { return String(s || '').replace(/\*\*/g, '').trim().slice(0, 280); }
function quizPool(idx) {
  var base = [];
  var mine = quizFor(idx);
  if (mine) base.push(mine);
  var bank = BANK_CACHE.ex1 || [], kw = BANK_KW[idx] || [], hits = [];
  for (var i = 0; i < bank.length && hits.length < 4; i++) {
    var bq = bank[i];
    var hay = ((bq.q || '') + ' ' + (bq.o || []).join(' ')).toLowerCase(), hit = false;
    for (var k = 0; k < kw.length; k++) if (hay.indexOf(kw[k]) > -1) { hit = true; break; }
    if (hit) hits.push({ q: bq.q, opts: bq.o, ans: bq.a, why: cleanWhy(bq.s), bank: true, hint: '', recall: '', at: 0.5 });
  }
  return base.concat(hits);
}
function practiceBest() { try { return JSON.parse(localStorage.getItem(LSP+'practice_v1') || '{}') || {}; } catch (e) { return {}; } }
function openPracticePicker() {
  var box = $('lw3-practice'); if (!box) return;
  S._pracWasPlaying = !!S.playing;
  pauseLecture();
  var best = practiceBest();
  box.hidden = false;
  box.innerHTML = '<div class="lw3-prac-card"><button type="button" class="lw3-rev-x" id="lw3-prac-x" aria-label="Band karo">✕</button>' +
    '<div class="lw3-rev-tag">📝 ' + (LSP === 'ep_bc_' ? 'Practice — Biological Classification' : (LSP === 'ep_pk_' ? 'Practice — Plant Kingdom' : 'Allen Practice — Diversity in the Living World')) + '</div>' +
    '<div class="lw3-rev-q">Section chuno — 20 sawal ka set, turant feedback ke saath.</div>' +
    '<div class="lw3-prac-opts">' +
    (LSP !== 'ep_lw4_' ? [['ex1', 'Ex-1 · 14 sawal']] : [['ex1', 'Ex-1 · 245 sawal'], ['ex2', 'Ex-2 · 121 sawal'], ['ex3', 'Ex-3 · 60 sawal']]).map(function (s) { return '<button type="button" class="lw3-prac-sec" data-sec="' + s[0] + '">' + s[1] + (best[s[0]] ? ' <span class="lw3-prac-best">best: ' + best[s[0]].best + '/' + best[s[0]].of + '</span>' : '') + '</button>'; }).join('') +
    '</div></div>';
  $('lw3-prac-x').onclick = function () { closePractice(); };
  var secs = box.querySelectorAll('.lw3-prac-sec');
  for (var i = 0; i < secs.length; i++) secs[i].onclick = (function (k) { return function () { startPractice(secs[k].getAttribute('data-sec')); }; })(i);
}
function startPractice(sec) {
  loadBank(sec).then(function (qs) {
    if (!qs.length) { var b = $('lw3-practice'); if (b) b.innerHTML = '<div class="lw3-prac-card"><div class="lw3-rev-q">⚠️ Bank load nahi hua — connection check karo.</div><div class="lw3-rev-row"><button type="button" class="lw3-rev-go" id="lw3-prac-close2">Band karo</button></div></div>'; var c2 = $('lw3-prac-close2'); if (c2) c2.onclick = function () { closePractice(); }; return; }
    var pool = qs.slice();
    for (var i = pool.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = pool[i]; pool[i] = pool[j]; pool[j] = t; }
    S._prac = { sec: sec, qs: pool.slice(0, 20), pos: 0, score: 0, wrong: [] };
    pracShow();
  });
}
function pracShow() {
  var box = $('lw3-practice'); if (!box || !S._prac) return;
  var P = S._prac;
  if (P.pos >= P.qs.length) { pracFinish(); return; }
  var q = P.qs[P.pos];
  box.innerHTML = '<div class="lw3-prac-card">' +
    '<div class="lw3-rev-tag">📝 ' + esc(P.sec.toUpperCase()) + ' · Sawal ' + (P.pos + 1) + '/' + P.qs.length + ' · Score ' + P.score + '</div>' +
    '<div class="lw3-prac-q">' + esc(q.q || '') + '</div>' +
    '<div class="lw3-quiz-opts">' + (q.o || []).map(function (o, i) { return '<button type="button" class="lw3-quiz-opt" data-po="' + i + '"><span class="lw3-quiz-badge">' + 'ABCD'[i] + '</span><span>' + esc(String(o)) + '</span></button>'; }).join('') + '</div>' +
    '<div class="lw3-quiz-why" id="lw3-prac-why" hidden></div>' +
    '<div class="lw3-rev-row"><button type="button" class="lw3-rev-sub" id="lw3-prac-quit">Chhodo ✕</button><button type="button" class="lw3-rev-go" id="lw3-prac-next" hidden>Aage ▶</button></div></div>';
  var opts = box.querySelectorAll('.lw3-quiz-opt');
  for (var i = 0; i < opts.length; i++) opts[i].onclick = (function (k) { return function () { pracAnswer(k); }; })(i);
  $('lw3-prac-quit').onclick = function () { closePractice(); };
  $('lw3-prac-next').onclick = function () { S._prac.pos++; pracShow(); };
}
function pracAnswer(i) {
  var P = S._prac; if (!P) return;
  var q = P.qs[P.pos], ok = (i === q.a);
  if (ok) P.score++; else P.wrong.push(q);
  var opts = D.querySelectorAll('#lw3-practice .lw3-quiz-opt');
  for (var b = 0; b < opts.length; b++) { opts[b].disabled = true; if (b === q.a) opts[b].classList.add('lw3-quiz-correct'); else if (b === i) opts[b].classList.add('lw3-quiz-wrong'); else opts[b].classList.add('lw3-quiz-dim'); }
  var why = $('lw3-prac-why');
  if (why) { why.hidden = false; why.innerHTML = (ok ? '✅ <b>Sahi!</b> ' : '❌ <b>Galat!</b> Sahi jawab: <b>' + 'ABCD'[q.a] + '</b>. ') + esc(cleanWhy(q.s)); }
  var nx = $('lw3-prac-next'); if (nx) nx.hidden = false;
}
function pracFinish() {
  var P = S._prac, box = $('lw3-practice'); if (!box || !P) return;
  var total = P.qs.length;
  try { var all = practiceBest(); var cur = all[P.sec] || { best: 0, of: total }; cur.best = Math.max(cur.best || 0, P.score); cur.of = total; cur.last = P.score; all[P.sec] = cur; localStorage.setItem(LSP+'practice_v1', JSON.stringify(all)); } catch (e) {}
  logStudy('practice');
  var msg = P.score === total ? '🏆 Perfect! Sab sahi!' : (P.score >= total * 0.7 ? '🎉 Bahut badhiya!' : '💪 Practice jaari rakho — galat wale dobara khelo.');
  box.innerHTML = '<div class="lw3-prac-card"><div class="lw3-rev-tag">📝 Practice result · ' + esc(P.sec.toUpperCase()) + '</div>' +
    '<div class="lw3-rev-q">' + msg + '</div><div class="lw3-rev-ret">Score: <b>' + P.score + '/' + total + '</b> · Galat: ' + P.wrong.length + '</div>' +
    '<div class="lw3-rev-row">' + (P.wrong.length ? '<button type="button" class="lw3-rev-go" id="lw3-prac-retry">Galat wale dobara (' + P.wrong.length + ') 🔁</button>' : '') + '<button type="button" class="lw3-rev-sub" id="lw3-prac-done">Band karo ✕</button></div></div>';
  var rt = $('lw3-prac-retry'); if (rt) rt.onclick = function () { var w = P.wrong.slice(); S._prac = { sec: P.sec, qs: w, pos: 0, score: 0, wrong: [] }; pracShow(); };
  $('lw3-prac-done').onclick = function () { closePractice(); };
}
function closePractice(silent) {
  var box = $('lw3-practice'); if (box) { box.hidden = true; box.innerHTML = ''; }
  S._prac = null;
  if (!silent && S._pracWasPlaying) playLecture();
  S._pracWasPlaying = false;
}
function openBlitz() {
  var box = $('lw3-blitz'); if (!box) return;
  S._blitzWasPlaying = !!S.playing;
  pauseLecture();
  var idxs = QUIZZES.map(function (_, i) { return i; });
  for (var i = idxs.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = idxs[i]; idxs[i] = idxs[j]; idxs[j] = t; }
  S._blitz = { idxs: idxs, pos: 0, score: 0, left: 60 };
  box.hidden = false;
  blitzShow();
  clearInterval(S._blitzInt);
  S._blitzInt = setInterval(function () {
    if (!S._blitz) { clearInterval(S._blitzInt); S._blitzInt = null; return; }
    S._blitz.left -= 0.25;
    var bar = $('lw3-blitz-fill'); if (bar) bar.style.width = Math.max(0, S._blitz.left / 60 * 100) + '%';
    var tm = $('lw3-blitz-time'); if (tm) tm.textContent = Math.max(0, Math.ceil(S._blitz.left)) + 's';
    if (S._blitz.left <= 0) blitzFinish();
  }, 250);
}
function blitzShow() {
  var box = $('lw3-blitz'); if (!box || !S._blitz) return;
  var B = S._blitz;
  if (B.pos >= B.idxs.length) { blitzFinish(); return; }
  var qz = QUIZZES[B.idxs[B.pos]];
  box.innerHTML = '<div class="lw3-prac-card">' +
    '<div class="lw3-blitz-top"><span class="lw3-rev-tag">⚡ Rapid-fire · Score ' + B.score + '</span><span class="lw3-blitz-time" id="lw3-blitz-time">60s</span></div>' +
    '<div class="lw3-blitz-bar"><i id="lw3-blitz-fill"></i></div>' +
    '<div class="lw3-prac-q">' + esc(qz.q) + '</div>' +
    '<div class="lw3-quiz-opts">' + qz.opts.map(function (o, i) { return '<button type="button" class="lw3-quiz-opt" data-bo="' + i + '"><span class="lw3-quiz-badge">' + 'ABCD'[i] + '</span><span>' + esc(o) + '</span></button>'; }).join('') + '</div>' +
    '<div class="lw3-rev-row"><button type="button" class="lw3-rev-sub" id="lw3-blitz-stop">Stop ✕</button></div></div>';
  var opts = box.querySelectorAll('.lw3-quiz-opt');
  for (var i = 0; i < opts.length; i++) opts[i].onclick = (function (k) { return function () { blitzAnswer(k); }; })(i);
  $('lw3-blitz-stop').onclick = function () { blitzFinish(); };
}
function blitzAnswer(i) {
  var B = S._blitz; if (!B) return;
  var qz = QUIZZES[B.idxs[B.pos]];
  if (i === qz.ans) B.score++;
  B.pos++;
  blitzShow();
}
function blitzFinish() {
  var box = $('lw3-blitz'); if (!box) return;
  clearInterval(S._blitzInt); S._blitzInt = null;
  var B = S._blitz || { score: 0, pos: 0 };
  box.innerHTML = '<div class="lw3-prac-card"><div class="lw3-rev-tag">⚡ Rapid-fire result</div><div class="lw3-rev-q">Score: ' + B.score + ' · Khele: ' + Math.min(B.pos, NSC) + '/' + NSC + '</div><div class="lw3-rev-ret">' + (B.score >= 9 ? '🏆 Blitz champion!' : '💪 Ek aur round?') + '</div><div class="lw3-rev-row"><button type="button" class="lw3-rev-go" id="lw3-blitz-again">Phir khelo 🔁</button><button type="button" class="lw3-rev-sub" id="lw3-blitz-close">Band karo ✕</button></div></div>';
  S._blitz = null;
  $('lw3-blitz-again').onclick = function () { openBlitz(); };
  $('lw3-blitz-close').onclick = function () { closeBlitz(); };
  logStudy('blitz');
}
function closeBlitz(silent) {
  var box = $('lw3-blitz'); if (box) { box.hidden = true; box.innerHTML = ''; }
  clearInterval(S._blitzInt); S._blitzInt = null; S._blitz = null;
  if (!silent && S._blitzWasPlaying) playLecture();
  S._blitzWasPlaying = false;
}
var PREDICTS = { 1: 'Reproduction hamesha hota hai kya? Socho...', 3: 'Sabse zyada defining feature kaun sa hoga?', 6: 'Mangifera indica — "indica" kya hai?', 10: 'Linnaeus kaun si nayi cheez laaye?' };

/* ---------------- p63: habits & analytics (streak, XP, badges, heatmap, hotspots) ---------------- */
function loadDays() { try { return JSON.parse(localStorage.getItem(LSP+'days_v1') || '{}') || {}; } catch (e) { return {}; } }
function dayOK(d) { return !!(d && (d.scene >= 1 || d.rev >= 3 || d.quiz >= 1 || d.practice >= 1 || d.blitz >= 1)); }
function dayAct(d) { if (!d) return 0; return (d.scene || 0) + (d.quiz || 0) + (d.rev || 0) + (d.practice || 0) * 2 + (d.blitz || 0); }
function computeStreak() {
  var ds = loadDays(), streak = 0, freezes = 0;
  var day = new Date(); day.setHours(0, 0, 0, 0);
  if (!dayOK(ds[todayKey()])) day.setDate(day.getDate() - 1);
  for (var guard = 0; guard < 400; guard++) {
    var k = day.getFullYear() + '-' + pad2(day.getMonth() + 1) + '-' + pad2(day.getDate());
    if (dayOK(ds[k])) streak++;
    else if (freezes < 1) freezes++;
    else break;
    day.setDate(day.getDate() - 1);
  }
  return { streak: streak, freezeUsed: freezes };
}
function computeXP() {
  var ds = loadDays(), xp = 0, k;
  for (k in ds) { var d = ds[k]; xp += (d.scene || 0) * 10 + (d.quiz || 0) * 5 + (d.rev || 0) * 3 + (d.practice || 0) * 20 + (d.blitz || 0) * 15; }
  var rec = quizRecord(); for (k in rec) if (rec[k] && rec[k].ok) xp += 10;
  return xp;
}
function xpLevel(xp) {
  var LV = [[0, '🌱 Beginner'], [100, '📚 Learner'], [300, '🎓 Scholar'], [700, '🏅 Achiever'], [1500, '🏆 Master']];
  var cur = LV[0], next = null;
  for (var i = 0; i < LV.length; i++) if (xp >= LV[i][0]) { cur = LV[i]; next = LV[i + 1] || null; }
  return { name: cur[1], curAt: cur[0], nextAt: next ? next[0] : null };
}
function computeBadges(streak) {
  var rec = quizRecord(), done = 0, k3;
  for (k3 in (S.doneSet || {})) done++;
  var perfect = QUIZZES.every(function (_, i) { return rec[i] && rec[i].ok; });
  var revSeen = 0, rs = revState(); for (k3 in rs) if (rs[k3].seen) revSeen++;
  var prac = practiceBest();
  return [
    { icon: '🏁', name: 'Pehla scene complete', got: done >= 1 },
    { icon: '📖', name: 'Poora lecture khatam', got: S.lec ? done >= S.lec.scenes.length : false },
    { icon: '🔥', name: '3-day streak', got: streak >= 3 },
    { icon: '🎯', name: 'Quiz perfect ' + NSC + '/' + NSC, got: perfect },
    { icon: '🔁', name: '50 revision cards', got: revSeen >= 50 },
    { icon: '📝', name: 'Practice me 15+', got: !!(prac.ex1 && prac.ex1.best >= 15) }
  ];
}
function bumpHot(idx, frac, kind) {
  try {
    var all = JSON.parse(localStorage.getItem(LSP+'hot_v1') || '{}');
    var b = Math.min(11, Math.floor(Math.max(0, Math.min(1, frac || 0)) * 12));
    var key = idx + ':' + b + (kind === 'pause' ? ':p' : '');
    all[key] = (all[key] || 0) + 1;
    if (Object.keys(all).length > 400) return;
    localStorage.setItem(LSP+'hot_v1', JSON.stringify(all));
  } catch (e) {}
}
function topHotspot() {
  try {
    var all = JSON.parse(localStorage.getItem(LSP+'hot_v1') || '{}');
    var best = null, bestN = 0, k;
    for (k in all) if (all[k] > bestN) { bestN = all[k]; best = k; }
    if (!best || bestN < 2) return null;
    var parts = best.split(':');
    return { idx: +parts[0], bucket: +parts[1], pause: parts[2] === 'p', n: bestN };
  } catch (e) { return null; }
}
function heatLevel(a) { return a <= 0 ? 0 : a <= 2 ? 1 : a <= 5 ? 2 : a <= 9 ? 3 : 4; }
function copyAllText(txt, msg) {
  var done = function () { var st = $('lw3-status'); if (st) st.textContent = msg; announce(msg); };
  try {
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(done, function () { fallbackCopy(txt); done(); });
    else { fallbackCopy(txt); done(); }
  } catch (e) { fallbackCopy(txt); done(); }
}
function renderHabits() {
  var box = $('lw3-habits'); if (!box || !S.lec) return;
  var ds = loadDays();
  var st = computeStreak(), streak = st.streak;
  var goal = 7;
  try { goal = parseInt(localStorage.getItem(LSP+'goal_v1') || '7', 10) || 7; } catch (e) {}
  var weekScenes = 0, summary = { scene: 0, quiz: 0, rev: 0, practice: 0, blitz: 0 };
  var d7 = new Date(); d7.setHours(0, 0, 0, 0);
  for (var w = 0; w < 7; w++) {
    var wk = d7.getFullYear() + '-' + pad2(d7.getMonth() + 1) + '-' + pad2(d7.getDate());
    var wd = ds[wk];
    if (wd) { weekScenes += (wd.scene || 0); for (var kk in summary) summary[kk] += (wd[kk] || 0); }
    d7.setDate(d7.getDate() - 1);
  }
  var xp = computeXP(), lv = xpLevel(xp);
  var xpPct = lv.nextAt ? Math.min(100, Math.round((xp - lv.curAt) / (lv.nextAt - lv.curAt) * 100)) : 100;
  var badges = computeBadges(streak).map(function (b) { return '<span class="lw3-badge' + (b.got ? ' got' : '') + '" title="' + esc(b.name) + '">' + b.icon + (b.got ? '' : ' 🔒') + '</span>'; }).join('');
  var heat = '', hd = new Date(); hd.setHours(0, 0, 0, 0); hd.setDate(hd.getDate() - 69);
  for (var h = 0; h < 70; h++) {
    var hk = hd.getFullYear() + '-' + pad2(hd.getMonth() + 1) + '-' + pad2(hd.getDate());
    heat += '<i class="lw3-heat-c lv' + heatLevel(dayAct(ds[hk])) + '" title="' + hk + '"></i>';
    hd.setDate(hd.getDate() + 1);
  }
  var mx = 1, sd = new Date(); sd.setHours(0, 0, 0, 0); sd.setDate(sd.getDate() - 13);
  var pts = [];
  for (var s2 = 0; s2 < 14; s2++) { var sk2 = sd.getFullYear() + '-' + pad2(sd.getMonth() + 1) + '-' + pad2(sd.getDate()); var av = dayAct(ds[sk2]); if (av > mx) mx = av; pts.push(av); sd.setDate(sd.getDate() + 1); }
  var sp = '<svg class="lw3-spark" viewBox="0 0 140 36" preserveAspectRatio="none"><polyline fill="none" stroke="#2dd4bf" stroke-width="2" points="' + pts.map(function (v, i) { return (i * 10 + 2) + ',' + (33 - (v / mx) * 29); }).join(' ') + '"/></svg>';
  var hot = topHotspot();
  var hotLine = hot ? '<div class="lw3-hab-line">🔁 Sabse zyada confuse: Scene ' + (hot.idx + 1) + ' @ ' + fmtT((hot.bucket + 0.5) / NSC * durOf(hot.idx)) + ' (' + hot.n + '× ' + (hot.pause ? 'pause' : 'rewind') + ')</div>' : '';
  var posLine = '';
  try {
    var rp = JSON.parse(localStorage.getItem(LSP+'pos_v1') || 'null');
    if (rp && S.lec.scenes[rp.idx]) posLine = '<div class="lw3-hab-line">↩ Pichla session: Scene ' + (rp.idx + 1) + ' — ' + esc(S.lec.scenes[rp.idx].t) + ' @ ' + fmtT(rp.f * durOf(rp.idx)) + ' <button type="button" class="lw3-pill" id="lw3-hab-resume">▶ Wahi se chalao</button></div>';
  } catch (e) {}
  var examLine = '';
  try {
    var ex = localStorage.getItem(LSP+'exam_v1');
    if (ex) { var daysLeft = Math.ceil((new Date(ex + 'T00:00:00') - Date.now()) / 86400000); examLine = '<div class="lw3-hab-line">🎯 Exam me ' + Math.max(0, daysLeft) + ' din bache · Is lecture ka progress: ' + Math.round(Object.keys(S.doneSet || {}).length / Math.max(1, S.lec.scenes.length) * 100) + '%</div>'; }
  } catch (e) {}
  var doneN = Object.keys(S.doneSet || {}).length;
  var restart = (streak === 0 && Object.keys(ds).length) ? '<div class="lw3-hab-line">🌅 Nayi shuruaat karo — aaj sirf 1 scene kaafi hai!</div>' : '';
  box.innerHTML =
    '<div class="lw3-notes-h">🔥 Meri progress</div>' + posLine +
    '<div class="lw3-hab-top"><div class="lw3-hab-streak">🔥 ' + streak + ' din<span class="lw3-hab-sub">streak' + (st.freezeUsed ? ' · ek din freeze se bacha' : '') + '</span></div>' +
    '<div class="lw3-ring" style="background:conic-gradient(#f59e0b ' + Math.min(100, Math.round(weekScenes / goal * 100)) + '%, rgba(255,255,255,.12) 0)"><span>' + weekScenes + '/' + goal + '</span></div>' +
    '<div class="lw3-hab-week">Is hafte<br>scenes <button type="button" class="lw3-pill lw3-hab-goalbtn" id="lw3-hab-goal" title="Weekly goal badlo">🎯 ' + goal + '/hafta</button></div></div>' +
    '<div class="lw3-hab-xp">⭐ ' + xp + ' XP · ' + esc(lv.name) + (lv.nextAt ? ' <span class="lw3-hab-sub">(agla level ' + lv.nextAt + ' XP)</span>' : '') + '</div>' +
    '<div class="lw3-xpbar"><i style="width:' + xpPct + '%"></i></div>' +
    '<div class="lw3-badges">' + badges + '</div>' +
    '<div class="lw3-hab-line">📅 Is hafte: ' + summary.scene + ' scenes · ' + summary.quiz + ' quiz · ' + summary.rev + ' revision' + (summary.practice ? ' · ' + summary.practice + ' practice' : '') + '</div>' +
    sp +
    '<div class="lw3-notes-h">🗓️ Pichle 70 din</div><div class="lw3-heat">' + heat + '</div>' +
    hotLine + examLine + restart +
    '<div class="lw3-rev-btns"><button type="button" class="lw3-pill" id="lw3-hab-exam">📅 Exam date</button><button type="button" class="lw3-pill" id="lw3-hab-export">⬇ Progress JSON</button><button type="button" class="lw3-pill" id="lw3-hab-share">↗ Progress share</button><button type="button" class="lw3-pill" id="lw3-hab-remind">🔔 Yaad dilao</button></div>';
  var rb2 = $('lw3-hab-resume'); if (rb2) rb2.onclick = function () { try { var rp2 = JSON.parse(localStorage.getItem(LSP+'pos_v1') || 'null'); if (rp2) seekTo(rp2.idx, rp2.f, true); } catch (e) {} };
  var gb = $('lw3-hab-goal'); if (gb) gb.onclick = function () {
    var seq = [3, 5, 7, 10], cur = 7;
    try { cur = parseInt(localStorage.getItem(LSP+'goal_v1') || '7', 10) || 7; } catch (e) {}
    var nx = seq[(seq.indexOf(cur) + 1) % seq.length] || 3;
    try { localStorage.setItem(LSP+'goal_v1', String(nx)); } catch (e) {}
    renderHabits();
  };
  var eb2 = $('lw3-hab-exam'); if (eb2) eb2.onclick = function () {
    var cur2 = ''; try { cur2 = localStorage.getItem(LSP+'exam_v1') || ''; } catch (e) {}
    var v = null;
    try { v = prompt('Exam ki date likho (YYYY-MM-DD):', cur2); } catch (e) {}
    if (v && /^\d{4}-\d{2}-\d{2}$/.test(v.trim())) { try { localStorage.setItem(LSP+'exam_v1', v.trim()); } catch (e) {} renderHabits(); }
  };
  var xb = $('lw3-hab-export'); if (xb) xb.onclick = function () {
    var dump = {}, i2;
    for (i2 = 0; i2 < localStorage.length; i2++) { var lk = localStorage.key(i2); if (lk && (lk.indexOf('ep_lw4_') === 0 || lk.indexOf('ep_bc_') === 0 || lk.indexOf('ep_pk_') === 0)) { try { dump[lk] = JSON.parse(localStorage.getItem(lk)); } catch (e) { dump[lk] = localStorage.getItem(lk); } } }
    copyAllText(JSON.stringify(dump, null, 1), '⬇ Progress JSON copy ho gaya — backup ke liye save karo');
  };
  var sb = $('lw3-hab-share'); if (sb) sb.onclick = function () {
    var rec = quizRecord(), ok = 0, kk; for (kk in rec) if (rec[kk] && rec[kk].ok) ok++;
    var txt = '🔥 EduPulse progress — ' + streak + '-din streak · ⭐ ' + xp + ' XP (' + lv.name + ') · ❓ Quiz ' + ok + '/' + QUIZZES.length + ' sahi · 📖 ' + doneN + '/' + (S.lec ? S.lec.scenes.length : 12) + ' scenes\n"Consciousness is the defining feature of living organisms." — aaj ka lecture wala line!';
    copyAllText(txt, '↗ Progress card copy ho gaya — doston ko bhejo!');
  };
  var rmb = $('lw3-hab-remind'); if (rmb) rmb.onclick = function () {
    var st5 = $('lw3-status');
    try {
      if (typeof Notification === 'undefined') { if (st5) st5.textContent = '🔔 Is browser par notifications nahi hain — roz aakar streak bacha lo!'; announce('🔔 Is browser par notifications nahi hain — roz aakar streak bacha lo!'); return; }
      Notification.requestPermission().then(function (pm) { if (st5) st5.textContent = pm === 'granted' ? '🔔 Reminder on! Ab app roz yaad dilayega.' : '🔔 Reminder band hai — koi baat nahi, streak card yahin dikhega.'; announce(pm === 'granted' ? '🔔 Reminder on! Ab app roz yaad dilayega.' : '🔔 Reminder band hai — koi baat nahi, streak card yahin dikhega.'); });
    } catch (e) { if (st5) st5.textContent = '🔔 Reminder is device par available nahi.'; announce('🔔 Reminder is device par available nahi.'); }
  };
}

/* ---------------- p64: polish/a11y — settings, karaoke, pins, palette, find ---------------- */
var PRIO = { 0: 2, 2: 2, 4: 3, 5: 3, 6: 3, 7: 2, 9: 2, 11: 3 };
var HOOKS = [
  'Earth par jeev kitne hain — ginati shuru se shuru karo.',
  'Badna aur khana pakana — living ka pehla nishaan.',
  'Bacche kaise aate hain? Reproduction ki kahani.',
  'Zinda hone ka matlab kya hai — teen pehchaan.',
  'Naam dena aur group banana — taxonomy ka kaam.',
  'Seedhi upar chadho — Species se Kingdom tak.',
  'Har jeev ka ek scientific naam — binomial.',
  'Ek species, ek taxon — groups ko naam do.',
  'Sookhe ped sheet par, zinda ped bagh me.',
  'Pehchano — keys, flora aur manual ka istemal.',
  'Linnaeus — naam dene wala vaigyanik.',
  'Virus kahan khada hai — living ya non-living?'
];
var NEXTLINK = { 0: 'Ye diversity ka khayal Evolution aur Biodiversity chapters me wapas aayega.', 2: 'Reproduction ke exceptions NEET me baar-baar pooche jate hain.', 3: 'Consciousness wala point NCERT Exemplar me bhi aata hai.', 5: 'Ye hierarchy Animal Kingdom chapter ki neev hai.', 6: 'Binomial ke rules Nomenclature ki tables me detail me milenge.', 8: 'Herbarium banane ki technique practicals me bhi poochhi jati hai.', 9: 'Keys ka istemal Animal Kingdom ke classification me hoga.', 11: 'Virus wala borderline case aage Microbiology me deep hoga.' };
var TRAPS = [
  '❌ Trap: Reproduction defining feature NAHI — mule aur worker honeybees living hain bina reproduce kiye.',
  '❌ Trap: 8.7 million species "discovered" nahi hain — sirf estimated total hai. Discovered = 1.7–1.8 million.',
  '❌ Trap: Virus host ke bahar inert hota hai (metabolism zero) — isiliye living nahi mana gaya.',
  '❌ Trap: Taxon sirf species nahi hota — kisi bhi rank ka group (genus, family, kingdom) taxon hai.',
  '❌ Trap: In-vitro metabolism (test-tube) living ka saboot nahi — in-vivo (body ke andar) matter karta hai.',
  '❌ Trap: Binomial me Genus capital se, species chhote se — "Mangifera Indica" galat hai.'
];
var GLOSSARY_HI = [
  'वर्गक — किसी भी स्तर का जीव-समूह (Homo, Mammalia sab taxon hain)',
  'प्रजाति — सबसे निचली श्रेणी; अंतःप्रजनन करने वाली आबादी (Mayr)',
  'वंश — पास की प्रजातियों का समूह',
  'कुल — संबंधित वंशों का समूह',
  'गण — संबंधित कुलों का समूह',
  'वर्ग — संबंधित गणों का समूह',
  'संघ / विभाग — जंतुओं का Phylum, पौधों का Division',
  'वर्गिकी — वर्गीकरण का विज्ञान',
  'प्रणालीिकी — विकास संबंधों सहित वर्गीकरण',
  'उपापचय — शरीर के अंदर की रासायनिक क्रियाएँ',
  'द्विपद नामकरण — दो शब्दों वाला वैज्ञानिक नाम',
  'कपलेट / लीड — पहचान-कुंजी का एक जोड़ा कथन',
  'शाकीय संग्रहालय — दबाकर सुखाए पौधों की शीट',
  'क्षेत्रीय वनस्पति — एक क्षेत्र के सब पौधों की सूची',
  'पुस्तिका — पहचान के लिए मार्गदर्शिका',
  'एकलवर्णन — एक ही समूह की पूरी जानकारी'
];
function announce(msg) { var el = $('lw3-live'); if (el) { el.textContent = ''; setTimeout(function () { try { el.textContent = msg; } catch (e) {} }, 40); } var st = $('lw3-status'); if (st) { st.textContent = msg; st.classList.remove('lw3-hide'); if (window.__lw3StatusT) clearTimeout(window.__lw3StatusT); window.__lw3StatusT = setTimeout(function () { try { st.classList.add('lw3-hide'); } catch (e) {} }, 3400); } }
function karaokeHtml(sent, pos) {
  var words = String(sent.text).split(/\s+/).filter(Boolean), off = sent.start, out = '';
  for (var i = 0; i < words.length; i++) {
    out += '<span class="lw3-capw' + (off <= pos ? ' on' : '') + '" data-cp="' + off + '">' + esc(words[i]) + '</span> ';
    off += words[i].length + 1;
  }
  return out;
}
function applyCapSettings() {
  var scr = $('lw3-screen'), wrap = $('lw3-wrap');
  var get = function (k, d) { try { var v = localStorage.getItem(k); return v == null ? d : v; } catch (e) { return d; } };
  if (scr) {
    scr.classList.toggle('lw3-cappos-top', get(LSP+'cappos_v1', 'bottom') === 'top');
    var th = get(LSP+'captheme_v1', '0');
    scr.classList.toggle('lw3-capth1', th === '1'); scr.classList.toggle('lw3-capth2', th === '2');
    scr.classList.toggle('lw3-dys', get(LSP+'dys_v1', '0') === '1');
    var bd = get(LSP+'board_v1', 'chalk');
    scr.classList.toggle('lw3-board-light', bd === 'light'); scr.classList.toggle('lw3-board-contrast', bd === 'contrast');
  }
  if (wrap) wrap.classList.toggle('lw3-xl', get(LSP+'xl_v1', '0') === '1');
  try { S.capOffSec = parseFloat(get(LSP+'capoff_v1', '0')) || 0; } catch (e) { S.capOffSec = 0; }
  var offEl = $('lw3-set-capoff-v'); if (offEl) offEl.textContent = (S.capOffSec > 0 ? '+' : '') + S.capOffSec.toFixed(1) + 's';
}
function capSettingToggle(key, vals) {
  var cur = null; try { cur = localStorage.getItem(key); } catch (e) {}
  var _ci = vals.indexOf(cur); if (_ci < 0) _ci = 0;
  var nx = vals[(_ci + 1) % vals.length] || vals[0];
  try { localStorage.setItem(key, nx); } catch (e) {}
  applyCapSettings();
  return nx;
}
function renderPins() {
  var box = $('lw3-pins');
  if (!box || !S.lec) return;
  var n = S.lec.scenes.length;
  box.innerHTML = loadMarks().map(function (m) {
    var pct = ((m.idx + (m.f || 0)) / n * 100).toFixed(2);
    return '<button type="button" class="lw3-pin" style="left:' + pct + '%" data-pin="' + m.idx + ':' + (m.f || 0) + '" title="🔖 Scene ' + (m.idx + 1) + ' @ ' + fmtT((m.f || 0) * durOf(m.idx)) + ' — ' + esc(m.n || m.t || '') + '"></button>';
  }).join('');
  var pins = box.querySelectorAll('.lw3-pin');
  for (var i = 0; i < pins.length; i++) {
    pins[i].addEventListener('pointerdown', function (ev) { ev.stopPropagation(); });
    pins[i].onclick = (function (k) { return function (ev) { ev.stopPropagation(); var parts = pins[k].getAttribute('data-pin').split(':'); seekTo(+parts[0], parseFloat(parts[1]) || 0, true); }; })(i);
  }
}
function buildNotesMd() {
  var lines = ['# 📚 ' + (S.lec ? S.lec.title : 'Lecture') + ' — Lecture Notes (EduPulse)', ''];
  if (S.lec) S.lec.scenes.forEach(function (sc, i) {
    lines.push('## Scene ' + (i + 1) + ': ' + (sc.t || ''));
    var pts = (sc.points && sc.points.length) ? sc.points : (sc.lines || []);
    pts.forEach(function (pt) { lines.push('- ' + String(pt).replace(/<[^>]+>/g, '').replace(/\*\*/g, '').trim()); });
    lines.push('');
  });
  return lines.join('\n');
}
function shareMoment() {
  var sc = S.lec && S.lec.scenes[S.idx];
  var url = location.href.split('#')[0] + '#scene=' + (S.idx + 1) + '&t=' + fmtT(currentFrac() * curDur());
  var txt = '🎬 EduPulse Lecture — Scene ' + (S.idx + 1) + ': ' + (sc ? sc.t : '') + ' @ ' + fmtT(currentFrac() * curDur()) + '\n' + url;
  try {
    if (navigator.share) { navigator.share({ title: 'EduPulse Lecture', text: txt }).catch(function () {}); return; }
  } catch (e) {}
  copyAllText(txt, '↗ Scene link copy ho gaya — doston ko bhejo!');
}
function downloadSheet() {
  try {
    var html = '<!doctype html><meta charset="utf-8"><title>' + (S.lec ? S.lec.title : 'Lecture') + ' — Revision Sheet</title><style>body{font-family:Georgia,serif;max-width:760px;margin:32px auto;padding:0 18px;color:#1f2937;line-height:1.65}pre{white-space:pre-wrap;font-family:inherit;font-size:15px}</style><h1>📚 ' + (S.lec ? S.lec.title : 'Lecture') + ' — Revision Sheet</h1><pre>' + esc(buildNotesText()) + '</pre>';
    var blob = new Blob([html], { type: 'text/html;charset=utf-8' });
    var url = URL.createObjectURL(blob);
    var w = null; try { w = window.open(url, '_blank'); } catch (e) {}
    if (!w) { var a = D.createElement('a'); a.href = url; a.download = (LSP === 'ep_bc_' ? 'biological-classification-revision-sheet.html' : (LSP === 'ep_pk_' ? 'plant-kingdom-revision-sheet.html' : 'living-world-revision-sheet.html')); D.body.appendChild(a); a.click(); a.remove(); }
    setTimeout(function () { try { URL.revokeObjectURL(url); } catch (e) {} }, 4000);
    var st = $('lw3-status'); if (st) st.textContent = '🖨 Revision sheet khul gayi — wahan se print/PDF kar lo'; announce('🖨 Revision sheet khul gayi — wahan se print/PDF kar lo');
  } catch (e) {}
}
function findAll(q) {
  var s = (q || '').trim().toLowerCase(), out = [];
  if (s.length < 3 || !S.lec) return out;
  S.lec.scenes.forEach(function (sc, i) {
    var pts = (sc.points && sc.points.length) ? sc.points : (sc.lines || []);
    pts.forEach(function (pt, pi) {
      if (out.length >= 9) return;
      var clean = String(pt).replace(/<[^>]+>/g, '').replace(/\*\*/g, '').trim();
      if (clean.toLowerCase().indexOf(s) > -1) out.push({ idx: i, f: pts.length > 1 ? 0.25 + 0.65 * (pi / (pts.length - 1)) : 0.1, label: 'Scene ' + (i + 1) + ' · ' + clean.slice(0, 90) });
    });
  });
  loadMarks().forEach(function (m) { if (out.length < 9 && (((m.t || '') + ' ' + (m.n || '')).toLowerCase().indexOf(s) > -1)) out.push({ idx: m.idx, f: m.f || 0, label: '🔖 Scene ' + (m.idx + 1) + ' @ ' + fmtT((m.f || 0) * durOf(m.idx)) + ' — ' + (m.n || m.t || '') }); });
  return out;
}
function startBatch() {
  if (!S.lec) return;
  S.eveQueue = [];
  for (var i = S.idx + 1; i < S.lec.scenes.length; i++) S.eveQueue.push(i);
  buildScene(S.idx, true);
  var st = $('lw3-status'); if (st) st.textContent = '▶ Batch play — is scene se saare scenes chalenge'; announce('▶ Batch play — is scene se saare scenes chalenge');
}
function openPalette() {
  var box = $('lw3-palette'); if (!box) return;
  box.hidden = false;
  var inp = $('lw3-pal-q');
  if (inp) { inp.value = ''; setTimeout(function () { try { inp.focus(); } catch (e) {} }, 30); }
  palRender('');
}
function closePalette() { var box = $('lw3-palette'); if (box) box.hidden = true; }
function palRender(q) {
  var list = $('lw3-pal-list'); if (!list) return;
  var s = (q || '').toLowerCase(), items = [];
  if (S.lec) S.lec.scenes.forEach(function (sc, i) { if (!s || sc.t.toLowerCase().indexOf(s) > -1) items.push({ label: '🎬 Scene ' + (i + 1) + ' — ' + sc.t, run: (function (k) { return function () { seekTo(k, 0, true); }; })(i) }); });
  (GLOSSARY_DATA || []).forEach(function (g, gi) { if (!s || g[0].toLowerCase().indexOf(s) > -1 || g[1].toLowerCase().indexOf(s) > -1) items.push({ label: '📖 ' + g[0] + ' — glossary', run: (function (k) { return function () { var ch = D.querySelector('.lw3-gloss-chip[data-g="' + k + '"]'); if (ch) { ch.scrollIntoView(); ch.click(); } }; })(gi) }); });
  loadMarks().forEach(function (m) { var lb = '🔖 Scene ' + (m.idx + 1) + ' @ ' + fmtT((m.f || 0) * durOf(m.idx)); if (!s || lb.toLowerCase().indexOf(s) > -1 || (m.t || '').toLowerCase().indexOf(s) > -1) items.push({ label: lb + ' — ' + (m.t || ''), run: (function (mm) { return function () { seekTo(mm.idx, mm.f || 0, true); }; })(m) }); });
  var cmds = [
    ['🔁 Aaj ka revision kholo', function () { openRevision(); }],
    ['⚡ Exam-eve mode chalao', function () { startEve(); }],
    ['📝 Allen Practice kholo', function () { openPracticePicker(); }],
    ['🎧 Audio-only toggle karo', function () { toggleAudioOnly(); }],
    ['▶ Is scene se saare scenes play karo (batch)', function () { startBatch(); }]
  ];
  cmds.forEach(function (c) { if (!s || c[0].toLowerCase().indexOf(s) > -1) items.push({ label: c[0], run: c[1] }); });
  items = items.slice(0, 9);
  list.innerHTML = items.map(function (it, i) { return '<button type="button" class="lw3-pal-item" data-pi="' + i + '">' + esc(it.label) + '</button>'; }).join('') || '<div class="lw3-pal-item">Kuch nahi mila 🤷</div>';
  var btns = list.querySelectorAll('.lw3-pal-item[data-pi]');
  for (var i2 = 0; i2 < btns.length; i2++) btns[i2].onclick = (function (k) { return function () { closePalette(); items[k].run(); }; })(i2);
  S._palItems = items;
}
function replaySentence() {
  if (!S.captionSents || !S.captionSents.length || !S.captionText) return;
  var pos = currentFrac() * S.captionText.length, best = S.captionSents[0];
  for (var i = 0; i < S.captionSents.length; i++) if (S.captionSents[i].start <= pos) best = S.captionSents[i];
  seekTo(S.idx, best.start / S.captionText.length, true);
  flashText('🔁 Line replay');
}
function setupMediaSession() {
  try {
    if (!('mediaSession' in navigator)) return;
    var sc = S.lec && S.lec.scenes[S.idx];
    navigator.mediaSession.metadata = new MediaMetadata({ title: sc ? ('Scene ' + (S.idx + 1) + ' — ' + sc.t) : 'EduPulse Lecture', artist: 'Marker Sir · ' + (S.lec ? S.lec.title : 'EduPulse'), album: 'EduPulse NCERT Lectures' });
    navigator.mediaSession.setActionHandler('play', function () { playLecture(); });
    navigator.mediaSession.setActionHandler('pause', function () { pauseLecture(); });
    navigator.mediaSession.setActionHandler('previoustrack', function () { advanceManual(-1); });
    navigator.mediaSession.setActionHandler('nexttrack', function () { advanceManual(1); });
    navigator.mediaSession.setActionHandler('seekbackward', function () { seekBy(-10); });
    navigator.mediaSession.setActionHandler('seekforward', function () { seekBy(10); });
  } catch (e) {}
}

/* ---------------- p65: dashboard linking + page polish ---------------- */
function lw4DoneCount() { try { return Object.keys(JSON.parse(localStorage.getItem(LSP+'done_v1') || '{}')).length; } catch (e) { return 0; } }
function lw4Streak() {
  var days = {}; try { days = JSON.parse(localStorage.getItem(LSP+'days_v1') || '{}'); } catch (e) {}
  var ok = function (d) { var r = days[d]; return r && (r.scene >= 1 || r.rev >= 3 || r.quiz >= 1 || r.practice >= 1 || r.blitz >= 1); };
  var fmt = function (d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
  var cur = new Date(); if (!ok(fmt(cur))) cur.setDate(cur.getDate() - 1);
  var n = 0;
  while (n < 365 && ok(fmt(cur))) { n++; cur.setDate(cur.getDate() - 1); }
  return n;
}
function syncDashBadge() { var b = $('lw-nav-badge'); if (b) { var n = lw4DoneCount(); b.textContent = n > 0 ? n + '/' + NSC : '▶ ' + NSC; } }
function lectureCardHtmlPk() {
  var _svLsp = LSP; LSP = 'ep_pk_';
  var done = lw4DoneCount(), pct = Math.round(done / NSC * 100);
  var pos = null; try { pos = JSON.parse(localStorage.getItem(LSP+'pos_v1') || 'null'); } catch (e) {}
  var quizOk = 0; try { var qz = JSON.parse(localStorage.getItem(LSP+'quiz_v1') || '{}'); for (var k in qz) if (qz[k] && qz[k].ok) quizOk++; } catch (e) {}
  var streak = lw4Streak(), line, cta;
  if (done >= NSC) { line = 'Poora lecture complete 🏆 · Quiz ' + quizOk + '/' + NSC + ' sahi · Dobara revision chalao'; cta = '▶ Dobara dekho'; }
  else if (done > 0 || (pos && pos.idx > 0)) { line = 'Scene ' + ((pos ? pos.idx : 0) + 1) + ' par ruke the · ' + done + '/' + NSC + ' scenes done' + (streak ? ' · 🔥 ' + streak + '-din streak' : ''); cta = '▶ Wahi se chalao'; }
  else { line = NSC + ' scenes · ~16 min · Marker Sir ke saath concepts, diagrams aur PYQ poll'; cta = '▶ Lecture shuru karo'; }
  LSP = _svLsp;
  return '<section class="lw3-dash-card" aria-label="Plant Kingdom lecture">'
    + '<div class="lw3-dash-main"><div class="lw3-dash-ico">🎬</div><div class="lw3-dash-tx"><b>Plant Kingdom — Lecture</b><small>' + esc(line) + '</small>'
    + '<span class="lw3-dash-bar"><i style="width:' + pct + '%"></i></span></div></div>'
    + '<div class="lw3-dash-cta"><button type="button" class="lw3-dash-go" onclick="window.openLectures&&openLectures(\'pk\')">' + cta + '</button>'
    + '<button type="button" class="lw3-dash-alt" onclick="typeof switchTab===\'function\'?switchTab(\'learn\'):0">Practice</button></div></section>';
}
function lectureCardHtml(_bc) {
  var _svLsp = LSP; LSP = _bc ? 'ep_bc_' : 'ep_lw4_';
  var done = lw4DoneCount(), pct = Math.round(done / NSC * 100);
  var pos = null; try { pos = JSON.parse(localStorage.getItem(LSP+'pos_v1') || 'null'); } catch (e) {}
  var quizOk = 0; try { var qz = JSON.parse(localStorage.getItem(LSP+'quiz_v1') || '{}'); for (var k in qz) if (qz[k] && qz[k].ok) quizOk++; } catch (e) {}
  var streak = lw4Streak(), line, cta;
  if (done >= NSC) { line = 'Poora lecture complete 🏆 · Quiz ' + quizOk + '/' + NSC + ' sahi · Dobara revision chalao'; cta = '▶ Dobara dekho'; }
  else if (done > 0 || (pos && pos.idx > 0)) { line = 'Scene ' + ((pos ? pos.idx : 0) + 1) + ' par ruke the · ' + done + '/' + NSC + ' scenes done' + (streak ? ' · 🔥 ' + streak + '-din streak' : ''); cta = '▶ Wahi se chalao'; }
  else { line = NSC + ' scenes · ~' + (_bc ? '19' : '15') + ' min · Marker Sir ke saath concepts, diagrams aur PYQ poll'; cta = '▶ Lecture shuru karo'; }
  LSP = _svLsp;
  return '<section class="lw3-dash-card" aria-label="' + (_bc ? 'Biological Classification lecture' : 'The Living World lecture') + '">'
    + '<div class="lw3-dash-main"><div class="lw3-dash-ico">🎬</div><div class="lw3-dash-tx"><b>' + (_bc ? 'Biological Classification — Lecture' : 'The Living World — Lecture') + '</b><small>' + esc(line) + '</small>'
    + '<span class="lw3-dash-bar"><i style="width:' + pct + '%"></i></span></div></div>'
    + '<div class="lw3-dash-cta"><button type="button" class="lw3-dash-go" onclick="window.openLectures&&openLectures(' + (_bc ? "'bc'" : "") + ')">' + cta + '</button>'
    + '<button type="button" class="lw3-dash-alt" onclick="typeof switchTab===\'function\'?switchTab(\'learn\'):0">Practice</button></div></section>';
}
(function () {
  try {
    var _od = window.buildDashboardV2;
    if (typeof _od === 'function' && !_od.__lw4) {
      var _wd = function () { var h = _od.apply(this, arguments); try { h = h.replace('</section>', function (m) { return m + lectureCardHtml() + lectureCardHtml(true) + lectureCardHtmlPk(); }); } catch (e) {} return h; };
      _wd.__lw4 = true; window.buildDashboardV2 = _wd;
    }
  } catch (e) {}
  try {
    var _ol = window.openChapterLecture;
    if (typeof _ol === 'function' && !_ol.__lw4) {
      var _wol = function (subj, ch) {
        if (typeof ch === 'string' && /living\s*world/i.test(ch)) { if (window.openLectures) window.openLectures(); return; }
        if (typeof ch === 'string' && /biological\s*classification/i.test(ch)) { if (window.openLectures) window.openLectures('bc'); return; }
        if (typeof ch === 'string' && /plant\s*kingdom/i.test(ch)) { if (window.openLectures) window.openLectures('pk'); return; }
        return _ol.apply(this, arguments);
      };
      _wol.__lw4 = true; window.openChapterLecture = _wol;
    }
  } catch (e) {}
})();
var _lwCoreSwitch = null; try { _lwCoreSwitch = window.switchTab; } catch (e) {}
window.openLectures = function (_lecId) {
  loadCfg(_lecId === 'bc' ? BC4 : (_lecId === 'pk' ? PK4 : LW4));
  try { if (_lwCoreSwitch && _lwCoreSwitch !== window.switchTab) _lwCoreSwitch('lectures'); else if (typeof window.switchTab === 'function') window.switchTab('lectures'); } catch (e) {}
  try { renderLectures(); } catch (e) {}
};
window.openLectureHub = function () { if (typeof window.switchTab === 'function') window.switchTab('lectures'); };
window.epGoDashboard = function () { try { stopLecture(); } catch (e) {} if (typeof window.switchTab === 'function') window.switchTab('dashboard'); };
syncDashBadge();

/* ---------------- p68: lectures hub tab page ---------------- */
function hubStats() {
  var xp = 0, lvl = '', badGot = 0, badTot = 6;
  try { xp = computeXP(); lvl = xpLevel(xp).name; } catch (e) {}
  try { var _pl = S.lec; S.lec = LECTURE; var bb = computeBadges(lw4Streak()); badTot = bb.length; badGot = bb.filter(function (b) { return b.got; }).length; S.lec = _pl; } catch (e) {}
  return { xp: xp, lvl: lvl, badGot: badGot, badTot: badTot };
}
function renderLectureHub() {
  try { stopLecture(); } catch (e) {}
  var main = $('main-container'); if (!main) return;
  var _svLSP2 = LSP, _svLec2 = LECTURE; LSP = 'ep_lw4_'; NSC = 12; LECTURE = LW4.lec;
  var done = lw4DoneCount(), pct = Math.round(done / NSC * 100);
  var pos = null; try { pos = JSON.parse(localStorage.getItem(LSP + 'pos_v1') || 'null'); } catch (e) {}
  var quizOk = 0; try { var qz = JSON.parse(localStorage.getItem(LSP + 'quiz_v1') || '{}'); for (var k in qz) if (qz[k] && qz[k].ok) quizOk++; } catch (e) {}
  var streak = lw4Streak(), st = hubStats();
  var cta = done >= NSC ? '▶ Dobara dekho' : (done > 0 || (pos && pos.idx > 0)) ? '▶ Wahi se chalao' : '▶ Lecture shuru karo';
  var resumeLine = done >= NSC ? 'Poora lecture complete 🏆 — revision ke liye dobara chalao' : (pos && (done > 0 || pos.idx > 0) ? 'Scene ' + (pos.idx + 1) + ' par ruke the · ' + done + '/' + NSC + ' scenes done' : 'Abhi shuru nahi kiya — pehla scene sirf ~1.5 minute ka hai');
  LSP = 'ep_bc_';
  var doneBC = lw4DoneCount(), pctBC = Math.round(doneBC / NSC * 100);
  var posBC = null; try { posBC = JSON.parse(localStorage.getItem(LSP + 'pos_v1') || 'null'); } catch (e) {}
  var quizBC = 0; try { var qzB = JSON.parse(localStorage.getItem(LSP + 'quiz_v1') || '{}'); for (var kB in qzB) if (qzB[kB] && qzB[kB].ok) quizBC++; } catch (e) {}
  var ctaBC = doneBC >= NSC ? '▶ Dobara dekho' : (doneBC > 0 || (posBC && posBC.idx > 0)) ? '▶ Wahi se chalao' : '▶ Lecture shuru karo';
  var resumeBC = doneBC >= NSC ? 'Poora lecture complete 🏆 — revision ke liye dobara chalao' : (posBC && (doneBC > 0 || posBC.idx > 0) ? 'Scene ' + (posBC.idx + 1) + ' par ruke the · ' + doneBC + '/' + NSC + ' scenes done' : 'Abhi shuru nahi kiya — pehla scene sirf ~1.5 minute ka hai');
  LSP = 'ep_pk_';
  var donePK = lw4DoneCount(), pctPK = Math.round(donePK / NSC * 100);
  var posPK = null; try { posPK = JSON.parse(localStorage.getItem(LSP + 'pos_v1') || 'null'); } catch (e) {}
  var ctaPK = donePK >= NSC ? '▶ Dobara dekho' : (donePK > 0 || (posPK && posPK.idx > 0)) ? '▶ Wahi se chalao' : '▶ Lecture shuru karo';
  var resumePK = donePK >= NSC ? 'Poora lecture complete 🏆 — revision ke liye dobara chalao' : (posPK && (donePK > 0 || posPK.idx > 0) ? 'Scene ' + (posPK.idx + 1) + ' par ruke the · ' + donePK + '/' + NSC + ' scenes done' : 'Whiteboard par pehla scene — algae ki duniya se shuruaat karo');
  LSP = _svLSP2; LECTURE = _svLec2;
  var soon = ['Animal Kingdom', 'Cell: The Unit of Life', 'Biomolecules', 'Cell Cycle and Cell Division', 'Photosynthesis in Plants', 'Human Reproduction'];
  main.innerHTML =
    '<div class="lw3-wrap" id="lw3-hub">' +
      '<div class="lw3-hub-head">' +
        '<button type="button" class="lw3-backbtn" onclick="window.epGoDashboard&&epGoDashboard()"><i class="fa-solid fa-arrow-left"></i> Dashboard</button>' +
        '<div class="lw3-hub-headtx"><h1>Lectures</h1><p>Marker Sir ke saath NCERT concepts — board, diagrams, quizzes aur PYQ polls</p></div>' +
      '</div>' +
      '<section class="lw3-hub-feat">' +
        '<div class="lw3-hub-cover"><span class="lw3-hub-cover-ico">🎬</span><b>The Living World</b><small>Class XI Biology · Chapter 1</small><span class="lw3-hub-cover-chips"><i>' + NSC + ' scenes</i><i>~15 min</i><i>Hinglish</i></span></div>' +
        '<div class="lw3-hub-body">' +
          '<div class="lw3-hub-kicker">FEATURED LECTURE</div>' +
          '<h2>Diversity in the Living World</h2>' +
          '<p class="lw3-hub-desc">Species ginati se binomial naam tak — poora chapter board par, saath mein Allen practice, rapid-fire blitz aur exam-eve revision.</p>' +
          '<div class="lw3-hub-prog"><span class="lw3-pl-bar"><i style="width:' + pct + '%"></i></span><small>' + esc(resumeLine) + '</small></div>' +
          '<div class="lw3-hub-btns">' +
            '<button type="button" class="lw3-hub-go" onclick="window.openLectures&&openLectures()">' + cta + '</button>' +
            '<button type="button" class="lw3-pill" onclick="typeof openPracticeSetup===\'function\'&&openPracticeSetup(\'Biology\',\'Diversity in the Living World\')">⚡ Practice</button>' +
            '<button type="button" class="lw3-pill" onclick="typeof epOpenNcert===\'function\'?epOpenNcert():0">📖 NCERT Reader</button>' +
          '</div>' +
        '</div>' +
      '</section>' +
      '<section class="lw3-hub-feat">' +
        '<div class="lw3-hub-cover"><span class="lw3-hub-cover-ico">🦠</span><b>Biological Classification</b><small>Class XI Biology · Chapter 2</small><span class="lw3-hub-cover-chips"><i>' + NSC + ' scenes</i><i>~19 min</i><i>Hinglish</i></span></div>' +
        '<div class="lw3-hub-body">' +
          '<div class="lw3-hub-kicker">NEW LECTURE</div>' +
          '<h2>Biological Classification</h2>' +
          '<p class="lw3-hub-desc">Aristotle se Whittaker tak — paanch kingdoms, bacteria ki chaar shapes, fungi ke chaar classes, aur viruses se lichens tak poora chapter board par.</p>' +
          '<div class="lw3-hub-prog"><span class="lw3-pl-bar"><i style="width:' + pctBC + '%"></i></span><small>' + esc(resumeBC) + '</small></div>' +
          '<div class="lw3-hub-btns">' +
            '<button type="button" class="lw3-hub-go" onclick="window.openLectures&&openLectures(\'bc\')">' + ctaBC + '</button>' +
            '<button type="button" class="lw3-pill" onclick="typeof openPracticeSetup===\'function\'&&openPracticeSetup(\'Biology\',\'Biological Classification\')">⚡ Practice</button>' +
            '<button type="button" class="lw3-pill" onclick="typeof epOpenNcert===\'function\'?epOpenNcert():0">📖 NCERT Reader</button>' +
          '</div>' +
        '</div>' +
            '</section>' +
      '<section class="lw3-hub-feat">' +
        '<div class="lw3-hub-cover"><span class="lw3-hub-cover-ico">🌿</span><b>Plant Kingdom</b><small>Class XI Biology · Chapter 3</small><span class="lw3-hub-cover-chips"><i>' + NSC + ' scenes</i><i>~16 min</i><i>Hinglish</i></span></div>' +
        '<div class="lw3-hub-body">' +
          '<div class="lw3-hub-kicker">NEW · WHITEBOARD LECTURE</div>' +
          '<h2>Plant Kingdom</h2>' +
          '<p class="lw3-hub-desc">Algae ki teen classes, bryophytes ke amphibians, ferns, nange-beej gymnosperms aur phool wale angiosperms — har NCERT figure aur Table 3.1 ke saath, whiteboard par.</p>' +
          '<div class="lw3-hub-prog"><span class="lw3-pl-bar"><i style="width:' + pctPK + '%"></i></span><small>' + esc(resumePK) + '</small></div>' +
          '<div class="lw3-hub-btns">' +
            '<button type="button" class="lw3-hub-go" onclick="window.openLectures&&openLectures(\'pk\')">' + ctaPK + '</button>' +
            '<button type="button" class="lw3-pill" onclick="typeof openPracticeSetup===\'function\'&&openPracticeSetup(\'Biology\',\'Plant Kingdom\')">⚡ Practice</button>' +
            '<button type="button" class="lw3-pill" onclick="typeof epOpenNcert===\'function\'?epOpenNcert():0">📖 NCERT Reader</button>' +
          '</div>' +
        '</div>' +
      '</section>' +
      '<section class="lw3-hub-stats">' +
        '<div class="lw3-hub-stat"><b>🔥 ' + streak + ' din</b><small>Study streak</small></div>' +
        '<div class="lw3-hub-stat"><b>⭐ ' + st.xp + ' XP</b><small>' + esc(st.lvl) + '</small></div>' +
        '<div class="lw3-hub-stat"><b>🎯 ' + quizOk + '/' + NSC + '</b><small>Scene quizzes sahi</small></div>' +
        '<div class="lw3-hub-stat"><b>🏅 ' + st.badGot + '/' + st.badTot + '</b><small>Badges earned</small></div>' +
      '</section>' +
      '<div class="lw3-sec-h">Aur lectures jald aa rahe hain</div>' +
      '<section class="lw3-hub-soon">' +
        soon.map(function (ch) {
          return '<div class="lw3-hub-sooncard"><span class="lw3-hub-soon-ico">🎬</span><b>' + esc(ch) + '</b><small>Class XI Biology</small><span class="lw3-hub-soon-tag">Jald aa raha hai</span><button type="button" class="lw3-pill" onclick="typeof openChapterLecture===\'function\'&&openChapterLecture(\'Biology\',\'' + esc(ch).replace(/'/g, "\\'") + '\')">▶ One-shot dekho</button></div>';
        }).join('') +
      '</section>' +
      '<footer class="lw3-pagefoot"><button type="button" class="lw3-pill" onclick="window.epGoDashboard&&epGoDashboard()"><i class="fa-solid fa-house"></i> Dashboard</button><span class="lw3-pagefoot-meta">🎬 EduPulse Lectures · NCERT Class XI Biology</span></footer>' +
    '</div>';
  syncDashBadge();
}
function renderTranscript() {
  renderPins(); applyCapSettings();
  var ul = $('lw3-transcript-list'); if (!ul || !S.lec) return;
  var sc = S.lec.scenes[S.idx]; if (!sc) return;
  ul.innerHTML = (S.captionSents || []).map(function (sn) {
    var fr = S.captionText ? sn.start / S.captionText.length : 0;
    return '<li><button type="button" class="lw3-tx-line" data-frac="' + fr.toFixed(4) + '"><span>' + fmtT(fr * sc.dur) + '</span>' + esc(sn.text) + '</button></li>';
  }).join('') || '<li class="lw3-tx-empty">Transcript is scene ke liye load nahi hua</li>';
  var btns = ul.querySelectorAll('.lw3-tx-line');
  for (var i = 0; i < btns.length; i++) btns[i].onclick = (function (k) { return function () { seekTo(S.idx, parseFloat(btns[k].getAttribute('data-frac')) || 0, true); }; })(i);
  var q = $('lw3-transcript-q'); if (q) q.value = '';
}
function loadMarks() { try { return JSON.parse(localStorage.getItem(LSP+'marks_v1') || '[]') || []; } catch (e) { return []; } }
function saveMarks(m) { try { localStorage.setItem(LSP+'marks_v1', JSON.stringify(m)); } catch (e) {} }
function renderMarks() {
  var box = $('lw3-marks'); if (!box || !S.lec) return;
  var m = loadMarks();
  box.classList.toggle('lw3-is-hidden', !m.length);
  if (!m.length) { box.innerHTML = ''; return; }
  box.innerHTML = '<div class="lw3-notes-h">🔖 Mere bookmarks (' + m.length + ')</div>' + m.map(function (mk, i) {
    var d = S.lec.scenes[mk.idx] ? S.lec.scenes[mk.idx].dur : 0;
    return '<div class="lw3-mark-row"><button type="button" class="lw3-mark-go" data-mk="' + i + '">🔖 Scene ' + (mk.idx + 1) + ' · ' + fmtT((mk.f || 0) * d) + ' — ' + esc(mk.t || '') + (mk.n ? ' · 📝 ' + esc(mk.n) : '') + '</button><button type="button" class="lw3-mark-del" data-mk="' + i + '" aria-label="Bookmark hatao">✕</button></div>';
  }).join('');
  var gos = box.querySelectorAll('.lw3-mark-go'), dels = box.querySelectorAll('.lw3-mark-del');
  for (var i = 0; i < gos.length; i++) gos[i].onclick = (function (k) { return function () { var mm = loadMarks(); if (mm[k]) seekTo(mm[k].idx, mm[k].f, true); }; })(i);
  for (var j = 0; j < dels.length; j++) dels[j].onclick = (function (k) { return function () { var mm = loadMarks(); mm.splice(k, 1); saveMarks(mm); renderMarks(); }; })(j);
  renderPins();
}
function addBookmark() {
  if (!S.lec) return;
  var sc = S.lec.scenes[S.idx]; if (!sc) return;
  var f = currentFrac(), m = loadMarks(), i;
  for (i = 0; i < m.length; i++) {
    if (m[i].idx === S.idx && Math.abs((m[i].f || 0) - f) < 0.02) {
      var st0 = $('lw3-status'); if (st0) st0.textContent = '🔖 Ye moment pehle se bookmarked hai!'; announce('🔖 Ye moment pehle se bookmarked hai!');
      return;
    }
  }
  var _note = '';
  try { _note = (prompt('Is bookmark ke liye note (optional):', '') || '').trim(); } catch (e) {}
  m.push({ idx: S.idx, f: Math.round(f * 1000) / 1000, t: sc.t, n: _note });
  if (m.length > 50) m = m.slice(m.length - 50);
  saveMarks(m); renderMarks();
  var st = $('lw3-status');
  if (st) st.textContent = '🔖 Bookmark save! Scene ' + (S.idx + 1) + ' · ' + fmtT(f * sc.dur) + ' — side panel me milega.'; announce('🔖 Bookmark save! Scene ' + (S.idx + 1) + ' · ' + fmtT(f * sc.dur) + ' — side panel me milega.');
  setExpression('happy');
}
function applyCapSize() {
  var scr = $('lw3-screen'); if (!scr) return;
  scr.classList.remove('lw3-capv1', 'lw3-capv2', 'lw3-capv3');
  scr.classList.add('lw3-capv' + (S.capSize || 2));
  var b = $('lw3-capsize'); if (b) b.textContent = (S.capSize === 1 ? 'A−' : (S.capSize === 3 ? 'A+' : 'A'));
}
function toggleCaptions() {
  S.capOn = !S.capOn;
  try { localStorage.setItem(CAP_KEY, S.capOn ? '1' : '0'); } catch (e) {}
  var box = $('lw3-caption'); if (box) box.hidden = !S.capOn;
  var b = $('lw3-cap'); if (b) { b.classList.toggle('on', S.capOn); b.setAttribute('aria-pressed', S.capOn ? 'true' : 'false'); }
  if (S.capOn) renderCaptions(currentFrac());
}

/* ---------------- core apply/play ---------------- */
function currentFrac() {
  var sc = S.lec && S.lec.scenes[S.idx]; if (!sc) return 0;
  if (S.audioOK && S.audio && S.audio.duration) return Math.min(1, S.audio.currentTime / S.audio.duration);
  return sc.dur ? Math.min(1, S.timedElapsed / sc.dur) : 0;
}
function diaJustShown(dia) {
  var els = dia.querySelectorAll('[data-count]');
  for (var i = 0; i < els.length; i++) {
    (function (el) {
      var target = parseFloat(el.getAttribute('data-count')) || 0, t0 = null;
      var step = function (ts) {
        if (!t0) t0 = ts;
        var pp = Math.min(1, (ts - t0) / 950);
        el.textContent = (target * (1 - Math.pow(1 - pp, 3))).toFixed(1);
        if (pp < 1 && D.contains(el)) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    })(els[i]);
  }
}
function applyFraction(f) {
  var sc = S.lec && S.lec.scenes[S.idx]; if (!sc) return;
  f = Math.min(1, Math.max(0, f));
  var cap = (sc.poll && !S.pollDone) ? sc.poll.pre : 999;
  var last = null, i;
  if (S.words) {
    for (i = 0; i < S.words.length; i++) {
      var wd = S.words[i];
      var on = wd.at <= f + 0.001 && wd.line < cap;
      wd.el.classList.toggle('on', on);
      if (on) last = wd;
    }
    S.wordShown = last ? S.words.indexOf(last) + 1 : 0;
    if (S._wcur && S._wcur !== (last ? last.el : null)) S._wcur.classList.remove('lw3-wcur');
    if (last) last.el.classList.add('lw3-wcur');
    S._wcur = last ? last.el : null;
  }
  var els = D.querySelectorAll('#lw3-lines .lw3-line');
  for (i = 0; i < els.length; i++) els[i].classList.toggle('lw3-hide', !(f >= (sc.cues[i] || 0) - 0.001 && i < cap));
  var pts = D.querySelectorAll('#lw3-notes-list .lw3-point');
  for (i = 0; i < pts.length; i++) {
    var th = pts.length === 1 ? 0.35 : 0.25 + 0.6 * (i / (pts.length - 1));
    pts[i].classList.toggle('lw3-hide', f < th);
  }
  var dia = $('lw3-diagram');
  if (dia) {
    var want = null;
    if (sc.diagram && f >= sc.diagram.at - 0.001) want = 'd1';
    if (sc.diagram2 && f >= sc.diagram2.at - 0.001 && (!sc.poll || S.pollDone)) want = 'd2';
    var showD = !!want;
    if (showD && dia.dataset.mode !== want) {
      dia.innerHTML = want === 'd2' ? sc.diagram2.html : sc.diagram.html;
      dia.dataset.mode = want;
      dia.dataset.shown = '';
    }
    if (showD && dia.dataset.shown !== '1') {
      dia.dataset.shown = '1';
      dia.classList.remove('show'); void dia.offsetWidth;
      diaJustShown(dia);
    } else if (!showD && dia.dataset.shown === '1') dia.dataset.shown = '';
    dia.hidden = !showD;
    dia.classList.toggle('show', !!showD);
    var _fwP = $('lw3-facewrap'); if (_fwP) _fwP.classList.toggle('pointing', !!showD);
    var scrSpot = $('lw3-screen'); if (scrSpot) scrSpot.classList.toggle('lw3-spot', !!(showD && want === 'd2'));
    if (showD && dia.dataset.mode) {
      var _st0 = want === 'd2' && sc.diagram2 ? sc.diagram2.at : (sc.diagram ? sc.diagram.at : 0);
      var _kids = dia.children;
      if (_kids.length) {
        var _ki3 = Math.min(_kids.length - 1, Math.max(0, Math.floor(((f - _st0) / Math.max(0.05, 1 - _st0)) * _kids.length)));
        for (var _kj = 0; _kj < _kids.length; _kj++) _kids[_kj].classList.toggle('lw3-cue-on', _kj === _ki3);
      }
    }
  }
  renderCaptions(f);
  updateSegments(f);
  var _si2 = $('lw3-skipintro'); if (_si2 && f > 0.085) _si2.hidden = true;
  setTime(fmtT(f * sc.dur) + ' / ' + fmtT(sc.dur));
  var _pct = Math.round(f * 100);
  if (S._posPct !== _pct && f > 0 && f < 1) { S._posPct = _pct; try { localStorage.setItem(LSP+'pos_v1', JSON.stringify({ idx: S.idx, f: f })); } catch (e) {} }
  if (S.ab && S.ab.on && !S.gatePaused && !S.scrubbing && S.playing && f >= S.ab.b) { seekTo(S.idx, S.ab.a, true); return; }
  if (sc.poll && !S.pollDone && !S.pollGate && f >= sc.poll.at) openGate();
}
function updateSegments(f) {
  var segs = D.querySelectorAll('#lw3-segs .lw3-seg em');
  for (var i = 0; i < segs.length; i++) segs[i].style.width = (i < S.idx ? 100 : i > S.idx ? 0 : Math.round((f || 0) * 100)) + '%';
  var mf = $('lw3-minibar-fill');
  if (mf && S.lec) mf.style.width = (((S.idx + (f || 0)) / S.lec.scenes.length) * 100) + '%';
  var sb2 = $('lw3-segs');
  if (sb2 && S.lec) {
    var _ap = Math.round(((S.idx + (f || 0)) / S.lec.scenes.length) * 100);
    if (S._ariaPct !== _ap) { S._ariaPct = _ap; sb2.setAttribute('aria-valuenow', String(_ap)); sb2.setAttribute('aria-valuetext', 'Scene ' + (S.idx + 1) + ' of ' + S.lec.scenes.length + ', ' + _ap + '%'); }
  }
}
function setTime(t) { var el = $('lw3-time'); if (el) el.textContent = t; }
function setPlayIcon() {
  var b = $('lw3-play'); if (!b) return;
  b.innerHTML = S.playing ? '<i class="fa-solid fa-pause"></i>' : '<i class="fa-solid fa-play"></i>';
  b.setAttribute('aria-label', S.playing ? 'Pause' : 'Play');
  var big = $('lw3-bigplay');
  if (big) big.classList.toggle('show', !S.playing && !S.gatePaused);
  var scrP = $('lw3-screen'); if (scrP) scrP.classList.toggle('lw3-paused', !S.playing);
}
function startTimed() {
  stopTimers();
  S.timedBase = S.timedElapsed || 0; S.timedT0 = Date.now();
  S.timer = setInterval(function () {
    if (S.gatePaused) { S.timedBase = S.timedElapsed; S.timedT0 = Date.now(); return; }
    if (!S.playing || S.audioOK) return;
    var sc = S.lec && S.lec.scenes[S.idx]; if (!sc) return;
    S.timedElapsed = (S.timedBase || 0) + (S.timedT0 ? (Date.now() - S.timedT0) / 1000 * S.speed : 0);
    var f = sc.dur ? S.timedElapsed / sc.dur : 1;
    if (f >= 1) {
      S.timedElapsed = sc.dur;
      applyFraction(1);
      if (sc.poll && !S.pollDone) return;
      stopTimers();
      onSceneEnded();
      return;
    }
    applyFraction(f);
  }, 200);
}
var chromeTimer = null;
function lw3ChromeShow() { var s = $('lw3-screen'); if (s) s.classList.remove('chrome-hide'); if (chromeTimer) { clearTimeout(chromeTimer); chromeTimer = null; } }
function lw3ChromeSched() {
  lw3ChromeShow();
  chromeTimer = setTimeout(function () { var s = $('lw3-screen'); if (s && S.playing && !S.gatePaused && !S.scrubbing) s.classList.add('chrome-hide'); chromeTimer = null; }, 2600);
}
function flashText(txt) {
  var f = $('lw3-flash'); if (!f) return;
  f.textContent = txt;
  f.classList.remove('go'); void f.offsetWidth; f.classList.add('go');
}
function flashPlayIcon() {
  var f = $('lw3-flash'); if (!f) return;
  f.innerHTML = (S.playing && !S.gatePaused) ? '<i class="fa-solid fa-pause"></i>' : '<i class="fa-solid fa-play"></i>';
  f.classList.remove('go'); void f.offsetWidth; f.classList.add('go');
}
function playLecture() {
  var sc = S.lec && S.lec.scenes[S.idx];
  if (sc && sc.poll && S.pollGate && !S.pollDone) { nudgePoll(); return; }
  var pwhy = $('lw3-poll-why'), pcard = $('lw3-poll');
  if (sc && sc.poll && S.pollDone && S.gatePaused && pcard && !pcard.hidden && pwhy && !pwhy.hidden) { S.playing = true; resumeAfterPoll(); return; }
  S.playing = true; S.wantPlay = true; setPlayIcon(); startFaceLoop(); lw3ChromeSched(); wakeLock(true);
  var a = S.audio;
  if (a) {
    var p = null;
    try { p = a.play(); } catch (e) { p = null; }
    if (p && p.catch) p.catch(function () { startTimed(); });
    if (!S.audioOK) startTimed();
  } else startTimed();
}
function pauseLecture() {
  S.playing = false; S.wantPlay = false; stopTimers(); stopFaceLoop(); lw3ChromeShow();
  wakeLock(false);
  try { localStorage.setItem(LSP+'pos_v1', JSON.stringify({ idx: S.idx, f: currentFrac() })); } catch (e) {}
  try { bumpHot(S.idx, currentFrac(), 'pause'); } catch (e) {}
  if (S.audio) { try { S.audio.pause(); } catch (e) {} }
  setPlayIcon();
}
function stopLecture() {
  try { if (window.__t3dStop) window.__t3dStop(); } catch (e) {}
  S.playing = false; S.wantPlay = false; S.gatePaused = false; stopTimers(); stopFaceLoop(); stopPollTimer(); clearNextCount();
  tempSpeed(false); S.eveQueue = null; closeRevision(true); closePractice(true); closeBlitz(true);
  var _mw = $('lw3-wrap'); if (_mw) { _mw.classList.remove('lw3-mini'); var _mb = $('lw3-minibtn'); if (_mb) _mb.classList.remove('on'); }
  if (S.audio) { try { S.audio.pause(); } catch (e) {} }
  setPlayIcon();
}
function curDur() { var sc = S.lec && S.lec.scenes[S.idx]; return sc ? sc.dur : 0; }
function updateAbBtn() {
  var b = $('lw3-abloop'); if (!b) return;
  var ab = S.ab || {};
  b.textContent = ab.on ? ('AB ↺ ' + fmtT(ab.a * curDur()) + '–' + fmtT(ab.b * curDur())) : (ab.a !== null && ab.a !== undefined ? ('A ✓ ' + fmtT(ab.a * curDur())) : 'AB Loop');
  b.classList.toggle('on', !!ab.on);
}
function setAbPoint() {
  var f = currentFrac();
  if (!S.ab) S.ab = { a: null, b: null, on: false };
  if (S.ab.a === null) S.ab.a = f;
  else if (S.ab.b === null) { if (f > S.ab.a + 0.01) { S.ab.b = f; S.ab.on = true; } else S.ab.a = f; }
  else S.ab = { a: f, b: null, on: false };
  updateAbBtn();
}
function clearAb() { S.ab = { a: null, b: null, on: false }; updateAbBtn(); }
function wakeLock(on) {
  try {
    if (on) {
      if (navigator.wakeLock && !S._wl) navigator.wakeLock.request('screen').then(function (w) { S._wl = w; w.addEventListener('release', function () { S._wl = null; }); }).catch(function () {});
    } else if (S._wl) { S._wl.release(); S._wl = null; }
  } catch (e) {}
}
var nextTimer = null, nextInt = null;
function clearNextCount() {
  if (nextTimer) { clearTimeout(nextTimer); nextTimer = null; }
  if (nextInt) { clearInterval(nextInt); nextInt = null; }
  var c = $('lw3-nextcount'); if (c) c.hidden = true;
}
function scheduleNext() {
  if (S.autoplay === false) { pauseLecture(); return; }
  var chip = $('lw3-nextcount'), num = $('lw3-nextcount-n');
  if (!chip) { buildScene(S.idx + 1, true); return; }
  chip.hidden = false;
  var left = 3;
  if (num) num.textContent = left;
  nextInt = setInterval(function () { left--; if (num) num.textContent = Math.max(0, left); }, 1000);
  nextTimer = setTimeout(function () { clearNextCount(); buildScene(S.idx + 1, true); }, 3000);
}
function onSceneEnded() {
  var sc = S.lec.scenes[S.idx];
  S.doneSet[S.idx] = 1; saveDone(); updateChapters(); updateTopProgress();
  logStudy('scene');
  if (S.loop) { buildScene(S.idx, true); return; }
  if (S.eveQueue && S.eveQueue.length) { buildScene(S.eveQueue.shift(), true); return; }
  var _qr = quizRecord();
  if (quizFor(S.idx) && !(_qr[S.idx] && _qr[S.idx].done)) { showQuiz(S.idx, 'end'); return; }
  if (S.idx >= S.lec.scenes.length - 1) {
    pauseLecture(); setExpression('excited');
      try { if (window.__t3dReact) window.__t3dReact('laughing', 'celebrate', 2800); } catch (e) {}
    var st = $('lw3-status'); if (st) st.textContent = '🏆 Lecture complete! Ab practice set lagao — NCERT line hi PYQ line hai.'; announce('🏆 Lecture complete! Ab practice set lagao — NCERT line hi PYQ line hai.');
    return;
  }
  if (S.autoplay === false) { pauseLecture(); return; }
  scheduleNext();
}
function advanceManual(dir) {
  var n = S.idx + dir;
  if (n < 0 || n > S.lec.scenes.length - 1) return;
  buildScene(n, S.playing);
}
function seekTo(idx, frac, resume) {
  var sc0 = S.lec && S.lec.scenes[idx]; if (!sc0) return;
  frac = Math.min(0.999, Math.max(0, frac || 0));
  var was = (resume === undefined || resume === null) ? (S.playing && !S.gatePaused) : !!resume;
  try { var _cf0 = currentFrac(); if (idx === S.idx && frac < _cf0 - 0.02) bumpHot(idx, frac); } catch (e) {}
  if (idx !== S.idx) buildScene(idx, false);
  var sc = S.lec.scenes[idx];
  if (S.pollDone) closePollOverlay();
  S.timedElapsed = frac * sc.dur; S.timedBase = S.timedElapsed; S.timedT0 = Date.now();
  S.pendingSeek = frac;
  var a = S.audio;
  if (a && S.audioOK && isFinite(a.duration) && a.duration > 0) {
    try { a.currentTime = frac * a.duration; } catch (e) {}
    S.pendingSeek = null;
  }
  applyFraction(frac);
  if (was && !S.gatePaused) playLecture();
}
function seekBy(sec) {
  var sc = S.lec && S.lec.scenes[S.idx]; if (!sc || !sc.dur) return;
  seekTo(S.idx, currentFrac() + sec / sc.dur, S.playing && !S.gatePaused);
}

/* ---------------- poll ---------------- */
function pollHtml(sc) {
  var p = sc.poll;
  return '<div class="lw3-poll lw3-poll-overlay" id="lw3-poll" hidden>' +
    '<div class="lw3-poll-top"><span class="lw3-poll-qmark">?</span><div class="lw3-poll-q">' + esc(p.q) + '</div><span class="lw3-poll-timer" id="lw3-poll-timer">⏱ 0:15</span></div>' +
    '<div class="lw3-poll-bar"><i id="lw3-poll-timerbar"></i></div>' +
    '<div class="lw3-poll-h">🗳️ PYQ Poll <small>' + esc(p.src) + '</small></div>' +
    '<div class="lw3-opts">' + p.opts.map(function (o, i) { return '<button type="button" class="lw3-opt" data-poll="' + i + '" disabled><span class="lw3-opt-letter">' + 'ABCD'.charAt(i) + '</span><span>' + esc(o.replace(/^[A-D]\)\s*/, '')) + '</span></button>'; }).join('') + '</div>' +
    '<div class="lw3-poll-status wait" id="lw3-poll-status">🎧 Audio suno… sahi time par poll khulega!</div>' +
    '<div class="lw3-why" id="lw3-poll-why" hidden>' + p.why + '</div>' +
    '<button type="button" class="lw3-poll-skip" id="lw3-poll-skip" hidden>⏭ Bina jawab aage badhao</button>' +
    '<button type="button" class="lw3-poll-continue" id="lw3-poll-continue" hidden>Continue ▶ Audio aage badhao</button></div>';
}
function openGate() {
  var sc = S.lec.scenes[S.idx];
  if (!sc || !sc.poll || S.pollGate || S.pollDone) return;
  S.pollGate = true; S.gatePaused = true;
  pauseLecture(); setExpression('excited');
  try { if (window.__t3dReact) window.__t3dReact('surprised', 'present', 1600); } catch (e) {}
  applyFraction(sc.poll.at);
  if (S.audioOK && S.audio) { try { S.audio.pause(); } catch (e) {} }
  var card = $('lw3-poll');
  if (card) {
    card.hidden = false;
    card.classList.add('ready');
    var btns = card.querySelectorAll('.lw3-opt');
    for (var i = 0; i < btns.length; i++) btns[i].disabled = false;
    var skip = $('lw3-poll-skip'); if (skip) skip.hidden = false;
    var cont = $('lw3-poll-continue'); if (cont) cont.hidden = true;
  }
  lw3ChromeShow();
  announce('PYQ poll khul gaya hai — jawab do!');
  startPollTimer();
  var st = $('lw3-poll-status');
  if (st) { st.className = 'lw3-poll-status'; st.textContent = '🗳️ Ab tumhari baari! Jawab choose karo — audio ruk gaya hai.'; }
}
function nudgePoll() {
  var card = $('lw3-poll'); if (!card) return;
  if (card.hidden) card.hidden = false;
  card.classList.remove('nudge'); void card.offsetWidth; card.classList.add('nudge');
  lw3ChromeShow();
  var st = $('lw3-poll-status');
  if (st) st.textContent = '👇 Pehle poll ka jawab do — phir audio aage badhega!'; announce('👇 Pehle poll ka jawab do — phir audio aage badhega!');
}
function markPoll(picked, revealOnly, isTimeout) {
  var sc = S.lec.scenes[S.idx];
  if (!sc || !sc.poll || S.pollDone) return;
  S.pollDone = true; S.pollGate = false; stopPollTimer(); /* gatePaused true rahega — explanation padh ke Continue dabane par resume hoga */
  var card = $('lw3-poll');
  if (card) {
    card.classList.remove('ready'); card.classList.add('answered');
    var btns = card.querySelectorAll('.lw3-opt');
    for (var i = 0; i < btns.length; i++) {
      btns[i].disabled = true;
      if (i === sc.poll.ans) btns[i].classList.add('correct');
      else if (i === picked) btns[i].classList.add('wrong');
    }
  }
  var why = $('lw3-poll-why'); if (why) why.hidden = false;
  var skip = $('lw3-poll-skip'); if (skip) skip.hidden = true;
  var cont = $('lw3-poll-continue'); if (cont) cont.hidden = false;
  var st = $('lw3-poll-status');
  var okP = picked === sc.poll.ans;
  if (st) {
    st.className = 'lw3-poll-status';
    st.textContent = isTimeout ? '⏰ Time up! Sahi jawab green mein hai — neeche explanation padho.' : (revealOnly ? '👀 Sahi jawab green mein hai — explanation padh ke Continue dabao.' : (okP ? '✅ Bilkul sahi! Neeche explanation padho, phir Continue karo.' : '❌ Galat — sahi jawab green mein hai. Explanation padho!'));
  }
  setExpression(okP ? 'happy' : 'encourage');
  try { if (window.__t3dReact) window.__t3dReact(okP ? (S.idx % 2 ? 'wink' : 'laughing') : 'confused', okP ? (S.idx % 2 ? 'thumbsup' : 'celebrate') : 'shake', okP ? 1700 : 1500); } catch (e) {}
  applyFraction(currentFrac());
  /* Audio auto-resume NAHI hoga — Continue button (ya Play press) explanation band karke aage badhayega */
}
var pollTimerInt = null;
function startPollTimer() {
  stopPollTimer();
  var total = 15, left = total;
  var tEl = $('lw3-poll-timer'), bar = $('lw3-poll-timerbar');
  var paint = function () {
    if (tEl) tEl.textContent = '⏱ 0:' + pad2(left);
    if (bar) bar.style.width = Math.round(left / total * 100) + '%';
  };
  paint();
  pollTimerInt = setInterval(function () {
    var sc = S.lec && S.lec.scenes[S.idx];
    if (!sc || !sc.poll || S.pollDone) { stopPollTimer(); return; }
    left--; paint();
    if (left <= 0) { stopPollTimer(); markPoll(-1, true, true); }
  }, 1000);
}
function stopPollTimer() { if (pollTimerInt) { clearInterval(pollTimerInt); pollTimerInt = null; } }
function closePollOverlay() {
  var card = $('lw3-poll'); if (card) card.hidden = true;
  stopPollTimer();
  if (S.pollDone) S.gatePaused = false;
}
function resumeAfterPoll() {
  closePollOverlay();
  S.playing = true; S.wantPlay = true; setPlayIcon(); lw3ChromeSched();
  startFaceLoop();
  var a = S.audio;
  if (a) {
    var p = null; try { p = a.play(); } catch (e) { p = null; }
    if (p && p.catch) p.catch(function () { startTimed(); });
    if (!S.audioOK) startTimed();
  } else startTimed();
}
function wirePoll() {
  var card = $('lw3-poll'); if (!card) return;
  var btns = card.querySelectorAll('.lw3-opt');
  for (var i = 0; i < btns.length; i++) btns[i].onclick = (function (k) { return function () { markPoll(k, false); }; })(i);
  var skip = $('lw3-poll-skip');
  if (skip) skip.onclick = function () { markPoll(-1, true); };
  var cont = $('lw3-poll-continue');
  if (cont) cont.onclick = function () { resumeAfterPoll(); };
}

/* ---------------- scene builder ---------------- */
function updateChapters() {
  var btns = D.querySelectorAll('#lw3-chapters .lw3-ch-row');
  for (var i = 0; i < btns.length; i++) {
    btns[i].classList.toggle('cur', i === S.idx);
    btns[i].classList.toggle('done', !!S.doneSet[i]);
  }
}
function updateTopProgress() {
  var el = $('lw3-prog-text'); if (!el || !S.lec) return;
  var d = Object.keys(S.doneSet).length;
  el.textContent = d + ' / ' + S.lec.scenes.length + ' scenes done';
  var bar = $('lw3-prog-fill'); if (bar) bar.style.width = Math.round(d / S.lec.scenes.length * 100) + '%';
  var hp = $('lw3-hero-prog'); if (hp) hp.textContent = d + '/' + S.lec.scenes.length + ' done';
  var pc = $('lw3-pl-count');
  if (pc) {
    var leftSec = 0, li3;
    for (li3 = 0; li3 < S.lec.scenes.length; li3++) if (!S.doneSet[li3]) leftSec += S.lec.scenes[li3].dur || 0;
    pc.textContent = d + '/' + S.lec.scenes.length + ' scenes done' + (leftSec > 0 ? ' · ~' + Math.max(1, Math.round(leftSec / 60)) + ' min left' : ' · Complete 🏆');
  }
  var pf = $('lw3-pl-fill'); if (pf) pf.style.width = Math.round(d / S.lec.scenes.length * 100) + '%';
}
function buildScene(i, autoplay) {
  try { if (window.__t3dWave) window.__t3dWave(); } catch (e) {}
  stopTimers(); stopFaceLoop(); stopPollTimer(); clearNextCount();
  if (S.audio) { try { S.audio.pause(); S.audio.src = ''; } catch (e) {} S.audio = null; }
  S.idx = i; S.audioOK = false; S.pollGate = false; S.pollDone = false; S.gatePaused = false;
  S.timedElapsed = 0; S.timedBase = 0; S.timedT0 = null; S.pendingSeek = null; S.wordShown = 0;
  var sc = S.lec.scenes[i];
  saveProg3();
  var board = $('lw3-board'); if (!board) return;
  board.innerHTML = '<div class="lw3-title">' + esc(sc.t) + '</div>' +
    '<div id="lw3-lines">' + sc.lines.map(function (l) { return '<div class="lw3-line lw3-hide">' + lineWordsHtml(l) + '</div>'; }).join('') + '</div>' +
    '<div class="lw3-board-foot">NCERT Class XI · ' + esc(S.lec.title || 'Lecture') + '</div>';
  /* word map with cue timings */
  S.words = [];
  var lineElsNow = board.querySelectorAll('.lw3-line'), li;
  for (li = 0; li < lineElsNow.length; li++) {
    var wEls = lineElsNow[li].querySelectorAll('.lw3-word');
    var wStart = sc.cues[li] || 0;
    var wEnd = (li + 1 < sc.cues.length ? sc.cues[li + 1] : 1);
    for (var wi = 0; wi < wEls.length; wi++) {
      S.words.push({ el: wEls[wi], line: li, at: wStart + (wEnd - wStart) * (wi / Math.max(1, wEls.length)) * 0.88 });
    }
    var _bw = null, _bl = 0;
    for (var wi2 = 0; wi2 < wEls.length; wi2++) { var _wt = (wEls[wi2].textContent || '').trim(); if (_wt.length > _bl) { _bl = _wt.length; _bw = wEls[wi2]; } }
    if (_bw && _bl >= 7) _bw.classList.add('lw3-keyw');
  }
  var dia = $('lw3-diagram');
  if (dia) { dia.innerHTML = sc.diagram ? sc.diagram.html : (sc.diagram2 ? sc.diagram2.html : ''); dia.hidden = true; dia.classList.remove('show'); dia.dataset.shown = ''; dia.dataset.mode = ''; }
  var scrEl = $('lw3-screen');
  if (scrEl) scrEl.classList.toggle('has-dia', !!(sc.diagram || sc.diagram2));
  if (scrEl) scrEl.classList.toggle('lw3-white', !!LW3_WB);
  var pollSlot = $('lw3-poll-slot');
  if (pollSlot) pollSlot.innerHTML = sc.poll ? pollHtml(sc) : '';
  if (sc.poll) wirePoll();
  /* notes panel */
  var notes = $('lw3-notes-list');
  if (notes) {
    notes.innerHTML = (sc.points || []).map(function (pt) { return '<li class="lw3-point lw3-hide">' + fmtLine(pt) + '</li>'; }).join('');
    var sumEl = $('lw3-notes-sum');
    if (sumEl) sumEl.innerHTML = (sc.points && sc.points.length) ? '<b>📌 Summary:</b> ' + sc.points.slice(0, 3).map(function (pt) { return fmtLine(pt); }).join(' · ') : '';
  }
  var capT = $('lw3-notes-cap');
  if (capT) capT.textContent = sc.diagram ? sc.diagram.cap : 'Board ke saare points dhyaan se likho ✍️';
  if (capT && PRIO[i]) capT.textContent += ' ' + '★'.repeat(PRIO[i]);
  var nlEl = $('lw3-nextlink');
  if (nlEl) { if (NEXTLINK[i]) { nlEl.hidden = false; nlEl.textContent = '🔗 ' + NEXTLINK[i]; } else nlEl.hidden = true; }
  var txl = $('lw3-transcript-list'); if (txl) txl.innerHTML = '<li class="lw3-tx-empty">🎧 Transcript load ho raha hai…</li>';
  renderMarks(); renderFlags(); updateFlagBtn(); renderHabits();
  S.ab = { a: null, b: null, on: false }; updateAbBtn();
  var st = $('lw3-status');
  var _smsg = 'Scene ' + (i + 1) + ' — ' + sc.t;
  if (PREDICTS[i] && !S.doneSet[i]) _smsg += ' · 🔮 ' + PREDICTS[i];
  if (HOOKS[i] && !S.doneSet[i]) _smsg = '📖 ' + HOOKS[i] + ' · ' + _smsg;
  if (S.doneSet[i] && !PREDICTS[i]) _smsg += ' · 🔁 Dobara dekh rahe ho — Q se seedha quiz test karo';
  if (st) st.textContent = _smsg;
  announce(_smsg);
  var _si = $('lw3-skipintro'); if (_si) _si.hidden = !S.doneSet[i];
  setupMediaSession();
  var ttl = $('lw3-scene-title'); if (ttl) ttl.textContent = sc.t;
  var tsc = $('lw3-top-scene'); if (tsc) tsc.textContent = 'Scene ' + (i + 1) + ' / ' + S.lec.scenes.length;
  var cnt = $('lw3-count'); if (cnt) cnt.textContent = 'Scene ' + (i + 1) + ' / ' + S.lec.scenes.length;
  /* captions reset + load */
  S.captionText = null; S.captionSents = []; S.capIdx = -1;
  var capBox = $('lw3-caption');
  if (capBox) { capBox.hidden = !S.capOn; capBox.dataset.done = ''; capBox.textContent = '🎧 Captions load ho rahe hain…'; }
  loadCaptionText(i);
  stopFaceLoop();
  setExpression(sc.poll ? 'thinking' : (i === 1 ? 'surprised' : 'neutral'));
  if (i !== S._builtIdx) { S._builtIdx = i; try { if (window.__t3dReact) window.__t3dReact(i === 1 ? 'surprised' : (sc.poll ? '' : null), i === 1 ? 'present' : (sc.poll ? '' : 'nod'), i === 1 ? 1500 : 900); } catch (e) {} }
  updateChapters(); updateTopProgress(); updateSegments(0);
  setTime('0:00 / ' + fmtT(sc.dur));
  /* audio */
  try { var _sv = JSON.parse(localStorage.getItem(LSP+'speeds_v1') || '{}'); if (_sv[i] && _sv[i] !== S.speed) setSpeedVal(_sv[i], false); } catch (e) {}
  var a = new Audio(); a.preload = 'metadata'; a.muted = !!S.muted; a.playbackRate = S.speed; a.src = audioUrl(i);
  S.audio = a;
  a.addEventListener('loadedmetadata', function () {
    if (S.audio !== a) return;
    setTime('0:00 / ' + fmtT(a.duration || sc.dur));
    if (S.pendingSeek !== null && S.pendingSeek !== undefined) {
      var fr = S.pendingSeek; S.pendingSeek = null;
      try { a.currentTime = fr * (a.duration || sc.dur); } catch (e) {}
      applyFraction(fr);
    }
  });
  a.addEventListener('playing', function () { if (S.audio === a) { S.audioOK = true; stopTimers(); } });
  a.addEventListener('timeupdate', function () {
    if (S.audio !== a || !S.playing || S.gatePaused) return;
    var fr2 = a.duration ? a.currentTime / a.duration : 0;
    applyFraction(fr2);
    setTime(fmtT(a.currentTime) + ' / ' + fmtT(a.duration || sc.dur));
  });
  a.addEventListener('ended', function () {
    if (S.audio !== a) return;
    if (sc.poll && !S.pollDone) { applyFraction(1); openGate(); return; }
    applyFraction(1);
    onSceneEnded();
  });
  a.addEventListener('error', function () { if (S.audio === a) { S.audioOK = false; if (S.wantPlay) startTimed(); } });
  if (autoplay) playLecture(); else setPlayIcon();
}

/* ---------------- page render ---------------- */
function renderLectures() {
  var main = $('main-container'); if (!main) return;
  stopLecture();
  S.lec = LECTURE;
  var lec = LECTURE;
  var totalDur = 0; lec.scenes.forEach(function (s) { totalDur += s.dur; });
  main.innerHTML =
    '<div class="lw3-wrap" id="lw3-wrap">' +
      '<header class="lw3-topbar">' +
        '<button type="button" class="lw3-backbtn" onclick="window.epGoDashboard&&epGoDashboard()" aria-label="Dashboard par wapas"><i class="fa-solid fa-arrow-left"></i> Dashboard</button>' +
        '<div class="lw3-brand"><span class="lw3-logo"><i class="fa-solid fa-chalkboard-user"></i></span><div><b class="lw3-top-title">' + esc(lec.title) + '</b><small><button type="button" class="lw3-crumb" onclick="window.epGoDashboard&&epGoDashboard()">Dashboard</button> › <button type="button" class="lw3-crumb" onclick="window.openLectureHub&&openLectureHub()">Lectures</button> › Class XI Biology</small></div></div>' +
        '<div class="lw3-top-right"><span class="lw3-progwrap"><span class="lw3-progbar"><i id="lw3-prog-fill"></i></span><span id="lw3-prog-text">0 / ' + lec.scenes.length + ' scenes done</span></span></div>' +
      '</header>' +
      '<div class="lw3-layout">' +
        '<main class="lw3-main">' +
          '<section class="lw3-screen" id="lw3-screen">' +
            '<div class="lw3-board" id="lw3-board"></div>' +
            '<div class="lw3-diagram" id="lw3-diagram" hidden></div>' +
            '<div class="lw3-facewrap" id="lw3-facewrap" data-expr="neutral" aria-hidden="true"><div class="lw3-facecircle"><div class="lw3-teacher3d" aria-hidden="true"></div>' + FACE_SVG + '</div><span class="lw3-facename">Marker Sir 🎓</span></div>' +
            '<button type="button" class="lw3-bigplay" id="lw3-bigplay" aria-label="Play"><i class="fa-solid fa-play"></i></button>' +
            '<div class="lw3-flash" id="lw3-flash" aria-hidden="true"></div>' +
            '<div class="lw3-caption" id="lw3-caption" aria-hidden="true">🎧 Captions load ho rahe hain…</div>' +
            '<div class="lw3-live" id="lw3-live" aria-live="polite" aria-atomic="true"></div>' +
            '<button type="button" class="lw3-skipintro" id="lw3-skipintro" hidden>⏭ Intro skip</button>' +
            '<div class="lw3-help" id="lw3-help" hidden><div class="lw3-help-card"><div class="lw3-help-h">⌨️ Keyboard Shortcuts <button type="button" id="lw3-help-close" aria-label="Band karo">✕</button></div><table class="lw3-help-t">' +
            '<tr><td><kbd>Space</kbd> / <kbd>K</kbd></td><td>Play / Pause</td></tr>' +
            '<tr><td><kbd>J</kbd> / <kbd>L</kbd></td><td>−10s / +10s seek</td></tr>' +
            '<tr><td><kbd>←</kbd> <kbd>→</kbd></td><td>Pichhla / agla scene</td></tr>' +
            '<tr><td><kbd>R</kbd></td><td>Scene replay</td></tr>' +
            '<tr><td><kbd>C</kbd></td><td>Captions on/off</td></tr>' +
            '<tr><td><kbd>F</kbd></td><td>Fullscreen (landscape)</td></tr>' +
            '<tr><td><kbd>B</kbd></td><td>Is moment ko bookmark karo</td></tr>' +
            '<tr><td><kbd>?</kbd></td><td>Ye shortcuts help</td></tr>' +
            '<tr><td><kbd>Q</kbd></td><td>Quick Check quiz (is scene ka)</td></tr>' +
            '<tr><td><kbd>G</kbd></td><td>Confusing moment flag karo</td></tr>' +
            '<tr><td><kbd>0</kbd>–<kbd>9</kbd></td><td>Scene ke % par seek</td></tr>' +
            '<tr><td><kbd>[</kbd> <kbd>]</kbd></td><td>A–B loop points set karo</td></tr>' +
            '<tr><td><kbd>&lt;</kbd> <kbd>&gt;</kbd></td><td>Speed kam / zyada</td></tr>' +
            '<tr><td>Hold <kbd>L</kbd></td><td>2× jab tak dabakar rakho</td></tr>' +
            '<tr><td><kbd>V</kbd></td><td>Aaj ka revision (due cards)</td></tr>' +
            '<tr><td><kbd>P</kbd></td><td>Allen Practice set</td></tr>' +
            '<tr><td><kbd>Ctrl</kbd>+<kbd>K</kbd> / <kbd>/</kbd></td><td>Jump palette — scene, shabd ya bookmark</td></tr>' +
            '<tr><td><kbd>T</kbd></td><td>Examiner trap yaad dilao</td></tr>' +
            '<tr><td><kbd>N</kbd></td><td>Agla scene</td></tr>' +
            '</table><p class="lw3-help-note">📱 Touch: screen tap = play/pause · double-tap = fullscreen · timeline drag = scrub · J/L = ±10s</p></div></div>' +
            '<button type="button" class="lw3-nextcount" id="lw3-nextcount" hidden>⏭ Agla scene… <span id="lw3-nextcount-n">3</span> · ruko ✕</button>' +
            '<div class="lw3-practice" id="lw3-practice" hidden></div>' +
            '<div class="lw3-blitz" id="lw3-blitz" hidden></div>' +
            '<div class="lw3-palette" id="lw3-palette" hidden role="dialog" aria-label="Quick jump palette"><div class="lw3-pal-card"><div class="lw3-pal-h"><span>⌘ Jump — scene, shabd ya bookmark</span><input id="lw3-pal-q" class="lw3-pal-input" type="text" placeholder="Type karo… (Esc band)" aria-label="Palette search"><button type="button" class="lw3-pill" id="lw3-pal-close">✕</button></div><div class="lw3-pal-list" id="lw3-pal-list"></div></div></div>' +
            '<div class="lw3-rev" id="lw3-rev" hidden></div>' +
            '<div class="lw3-quiz" id="lw3-quiz" hidden></div>' +
            '<div class="lw3-screen-top" id="lw3-screen-top"><span class="lw3-live-dot"></span><span class="lw3-top-title">▶ ' + esc(lec.title) + '</span><span class="lw3-top-scene" id="lw3-top-scene"></span></div>' +
            '<div id="lw3-poll-slot" class="lw3-poll-slot"></div>' +
            '<div class="lw3-status" id="lw3-status" role="status"></div>' +
            '<div class="lw3-controls">' +
              '<div class="lw3-segs" id="lw3-segs">' + lec.scenes.map(function (sc, si) { return '<button type="button" class="lw3-seg" data-scene="' + si + '" title="' + esc(sc.t) + '"><i><em></em></i></button>'; }).join('') + '<div id="lw3-pins"></div><div class="lw3-seek-tip" id="lw3-seek-tip" hidden></div></div>' +
              '<div class="lw3-crow">' +
                '<button type="button" class="lw3-cbtn" id="lw3-prev" aria-label="Pichhla scene"><i class="fa-solid fa-backward-step"></i></button>' +
                '<button type="button" class="lw3-play" id="lw3-play" aria-label="Play"><i class="fa-solid fa-play"></i></button>' +
                '<button type="button" class="lw3-cbtn" id="lw3-next" aria-label="Agla scene"><i class="fa-solid fa-forward-step"></i></button>' +
                '<button type="button" class="lw3-cbtn" id="lw3-replay" title="Scene replay (R)" aria-label="Replay scene"><i class="fa-solid fa-rotate-left"></i></button>' +
                '<span class="lw3-count" id="lw3-count"></span><span class="lw3-time" id="lw3-time">--:--</span>' +
                '<span class="lw3-sp"></span>' +
                '<button type="button" class="lw3-pill" id="lw3-auto" aria-pressed="true" title="Agla scene auto-play">⏭ Auto</button>' +
                '<button type="button" class="lw3-pill on" id="lw3-cap" aria-pressed="true" title="Captions (C)">CC</button>' +
                '<button type="button" class="lw3-pill" id="lw3-speed" aria-label="Playback speed" title="Speed — tap karke badhao (0.5x se 2x)">1×</button>' +
                '<button type="button" class="lw3-cbtn" id="lw3-mutebtn" aria-pressed="false" title="Mute / unmute awaaz" aria-label="Mute"><i class="fa-solid fa-volume-high"></i></button>' +
                '<button type="button" class="lw3-cbtn" id="lw3-fs" title="Fullscreen (F)" aria-label="Fullscreen"><i class="fa-solid fa-expand"></i></button>' +
                '<button type="button" class="lw3-cbtn" id="lw3-audiobtn" aria-pressed="false" title="Audio-only mode" aria-label="Audio only"><i class="fa-solid fa-headphones"></i></button>' +
                '<button type="button" class="lw3-cbtn" id="lw3-minibtn" aria-pressed="false" title="Mini player" aria-label="Mini player"><i class="fa-solid fa-window-minimize"></i></button>' +
              '</div>' +
            '</div>' +
            '<div class="lw3-minibar" id="lw3-minibar"><i id="lw3-minibar-fill"></i></div>' +
          '</section>' +
        '</main>' +
        '<aside class="lw3-side">' +
          '<div class="lw3-pl-head"><b>' + esc(lec.title || 'Lecture playlist') + '</b><small id="lw3-pl-count">0/' + lec.scenes.length + ' scenes done</small><span class="lw3-pl-bar"><i id="lw3-pl-fill"></i></span></div>' +
          '<div class="lw3-tabs"><button type="button" class="lw3-tab on" id="lw3-tab-ch">🎬 Scenes</button><button type="button" class="lw3-tab" id="lw3-tab-notes">📝 Notes</button></div>' +
          '<div class="lw3-chapters" id="lw3-chapters">' + lec.scenes.map(function (sc, si) {
            return '<button type="button" class="lw3-ch-row" data-scene="' + si + '"><span class="lw3-ch-thumb"><b class="lw3-ch-num">' + (si + 1) + '</b><i class="fa-solid fa-play"></i></span><span class="lw3-ch-tx"><b>' + esc(sc.t) + '</b><small>' + fmtT(sc.dur) + ' · Scene ' + (si + 1) + '</small></span><span class="lw3-ch-state"><i class="fa-solid fa-circle-check"></i></span></button>';
          }).join('') + '</div>' +
          '<div class="lw3-notes-panel" id="lw3-notes-panel" hidden><ul class="lw3-notes-list" id="lw3-notes-list"></ul><div class="lw3-notes-sum" id="lw3-notes-sum"></div></div>' +
          '<div class="lw3-pl-foot"><a class="lw3-pl-footbtn" href="' + LW_NOTES_URL + '" target="_blank" rel="noopener"><i class="fa-solid fa-download"></i> NCERT PDF</a><button type="button" class="lw3-pl-footbtn" onclick="window.openLectureHub&&openLectureHub()"><i class="fa-solid fa-list-check"></i> Course Overview</button><button type="button" class="lw3-pl-footbtn" id="lw3-report">🐛 Report slide</button></div>' +
'</aside>' +
      '</div>' +
    '</div>';
  wireControls();
  try { t3dEnsure(); } catch (e) {}
  buildScene(0, false);
  try {
    var _rp = JSON.parse(localStorage.getItem(LSP+'pos_v1') || 'null');
    if (_rp && S.lec.scenes[_rp.idx] && (_rp.f || 0) > 0.04 && (_rp.f || 0) < 0.98) {
      if (_rp.idx !== 0) buildScene(_rp.idx, false);
      S.timedElapsed = _rp.f * S.lec.scenes[_rp.idx].dur; S.timedBase = S.timedElapsed; S.timedT0 = Date.now();
      S.pendingSeek = _rp.f; applyFraction(_rp.f);
      var _rst = $('lw3-status');
      if (_rst) _rst.textContent = '↩ Pichli position se resume — Scene ' + (_rp.idx + 1) + ' · ' + fmtT(_rp.f * S.lec.scenes[_rp.idx].dur) + ' · Play dabao!'; announce('↩ Pichli position se resume — Scene ' + (_rp.idx + 1) + ' · ' + fmtT(_rp.f * S.lec.scenes[_rp.idx].dur) + ' · Play dabao!');
    }
  } catch (e) {}
  renderMarks(); renderFlags(); updateFlagBtn(); renderHabits();
  updateTopProgress();
  var st = $('main-container'); if (st) st.scrollTop = 0;
}
function wireControls() {
  var play = $('lw3-play'), prev = $('lw3-prev'), next = $('lw3-next'), replay = $('lw3-replay'),
    speed = $('lw3-speed'), autoB = $('lw3-auto'), capB = $('lw3-cap'), fsB = $('lw3-fs'),
    big = $('lw3-bigplay'), copyB = $('lw3-copy'), markB = $('lw3-mark'), loopB = $('lw3-loop'), theatreB = $('lw3-theatre'), capSizeB = $('lw3-capsize'), helpB = $('lw3-helpbtn'), abB = $('lw3-abloop'), flagB = $('lw3-flagbtn'), quizB = $('lw3-quizbtn'), copyAllB = $('lw3-copy-all'), dlNotesB = $('lw3-dl-notes'), audioB = $('lw3-audiobtn'), miniB = $('lw3-minibtn'), revB = $('lw3-revbtn'), clozeB = $('lw3-cloze-btn'), palB = $('lw3-palette-open'), shareB = $('lw3-share-open'), mdB = $('lw3-md-open'), sheetB = $('lw3-sheet-open'), siB = $('lw3-skipintro'), muteB = $('lw3-mutebtn'), repB = $('lw3-report');
  var togglePlay = function () { if (S.playing && !S.gatePaused) pauseLecture(); else playLecture(); };
  if (play) play.onclick = togglePlay;
  if (big) big.onclick = function () { playLecture(); };
  if (prev) prev.onclick = function () { advanceManual(-1); };
  if (next) next.onclick = function () { advanceManual(1); };
  if (replay) replay.onclick = function () { buildScene(S.idx, true); };
  if (speed) speed.onclick = function () {
    var seq = [1, 1.25, 1.5, 1.75, 2, 0.5, 0.75], k = seq.indexOf(S.speed);
    setSpeedVal(seq[(k + 1) % seq.length], true);
  };
  if (autoB) autoB.onclick = function () {
    S.autoplay = S.autoplay === false ? true : false;
    autoB.classList.toggle('on', S.autoplay);
    autoB.setAttribute('aria-pressed', S.autoplay ? 'true' : 'false');
  };
  autoB.classList.toggle('on', S.autoplay !== false);
  if (speed) speed.textContent = S.speed + '×';
  if (capB) { capB.classList.toggle('on', !!S.capOn); capB.setAttribute('aria-pressed', S.capOn ? 'true' : 'false'); capB.onclick = function () { toggleCaptions(); }; }
  if (fsB) fsB.onclick = toggleFs;
  if (markB) markB.onclick = function () { addBookmark(); };
  if (loopB) {
    loopB.classList.toggle('on', !!S.loop); loopB.setAttribute('aria-pressed', !!S.loop);
    loopB.onclick = function () {
      S.loop = !S.loop;
      try { localStorage.setItem(LSP+'loop_v1', S.loop ? '1' : '0'); } catch (e) {}
      loopB.classList.toggle('on', S.loop); loopB.setAttribute('aria-pressed', S.loop);
      var st3 = $('lw3-status'); if (st3) st3.textContent = S.loop ? '🔁 Loop ON — ye scene baar-baar chalega' : '🔁 Loop OFF'; announce(S.loop ? '🔁 Loop ON — ye scene baar-baar chalega' : '🔁 Loop OFF');
    };
  }
  if (theatreB) theatreB.onclick = function () {
    var wpx = $('lw3-wrap'); if (!wpx) return;
    var on = wpx.classList.toggle('lw3-theatre');
    theatreB.classList.toggle('on', on); theatreB.setAttribute('aria-pressed', on);
  };
  if (abB) abB.onclick = function () { if (S.ab && S.ab.on) clearAb(); else setAbPoint(); };
  if (flagB) flagB.onclick = function () { toggleFlag(); };
  if (quizB) quizB.onclick = function () { showQuiz(S.idx, 'manual'); };
  if (copyAllB) copyAllB.onclick = function () { copyAllNotes(); };
  if (dlNotesB) dlNotesB.onclick = function () { downloadNotes(); };
  if (audioB) audioB.onclick = function () { toggleAudioOnly(); };
  if (muteB) muteB.onclick = function () { toggleMute(); };
  if (repB) repB.onclick = function () {
    var scR = S.lec.scenes[S.idx];
    var txtR = 'EduPulse lecture report\nLecture: ' + (S.lec.title || '') + ' (' + (S.lec.id || S.lec.key || 'lw') + ')\nScene: ' + (S.idx + 1) + '/' + S.lec.scenes.length + ' — ' + (scR.t || '') + '\nTime: ' + fmtT(currentFrac() * scR.dur) + ' / ' + fmtT(scR.dur) + ' (' + Math.round(currentFrac() * 100) + '%)';
    copyAllText(txtR, '🐛 Report copy ho gaya — jahan bhejna hai wahan paste karo');
  };
  if (miniB) miniB.onclick = function () { toggleMini(); };
  if (revB) revB.onclick = function () { openRevision(); };
  if (palB) palB.onclick = function () { openPalette(); };
  if (shareB) shareB.onclick = function () { shareMoment(); };
  if (mdB) mdB.onclick = function () { copyAllText(buildNotesMd(), '⬇ Markdown notes copy ho gaye — Notion/Docs me paste karo'); };
  if (sheetB) sheetB.onclick = function () { downloadSheet(); };
  if (siB) siB.onclick = function () { seekTo(S.idx, 0.1, true); };
  var palQ2 = $('lw3-pal-q');
  if (palQ2) {
    palQ2.oninput = function () { palRender(palQ2.value); };
    palQ2.onkeydown = function (ev) { if (ev.key === 'Escape') { closePalette(); palQ2.blur(); } else if (ev.key === 'Enter' && S._palItems && S._palItems[0]) { closePalette(); S._palItems[0].run(); } };
  }
  var palClose = $('lw3-pal-close'); if (palClose) palClose.onclick = function () { closePalette(); };
  var findQ2 = $('lw3-find-q'), findRes2 = $('lw3-find-res');
  if (findQ2 && findRes2) findQ2.oninput = function () {
    clearTimeout(S._findT);
    S._findT = setTimeout(function () {
      var hits = findAll(findQ2.value);
      findRes2.innerHTML = hits.map(function (h, hi) { return '<button type="button" class="lw3-find-hit" data-fi="' + hi + '">' + esc(h.label) + '</button>'; }).join('') || (findQ2.value.trim().length >= 3 ? '<div class="lw3-find-none">Koi result nahi mila 🤷</div>' : '');
      var hb2 = findRes2.querySelectorAll('.lw3-find-hit');
      for (var hi3 = 0; hi3 < hb2.length; hi3++) hb2[hi3].onclick = (function (hh) { return function () { seekTo(hh.idx, hh.f, true); }; })(hits[hi3]);
    }, 200);
  };
  var setPosB = $('lw3-set-cappos'); if (setPosB) setPosB.onclick = function () { capSettingToggle(LSP+'cappos_v1', ['bottom', 'top']); };
  var setThB = $('lw3-set-capth'); if (setThB) setThB.onclick = function () { capSettingToggle(LSP+'captheme_v1', ['0', '1', '2']); };
  var setDysB = $('lw3-set-dys'); if (setDysB) setDysB.onclick = function () { capSettingToggle(LSP+'dys_v1', ['0', '1']); };
  var setBdB = $('lw3-set-board'); if (setBdB) setBdB.onclick = function () { capSettingToggle(LSP+'board_v1', ['chalk', 'light', 'contrast']); };
  var setXlB = $('lw3-set-xl'); if (setXlB) setXlB.onclick = function () { capSettingToggle(LSP+'xl_v1', ['0', '1']); };
  var offMB = $('lw3-set-capoff-m'), offPB = $('lw3-set-capoff-p');
  if (offMB) offMB.onclick = function () { S.capOffSec = Math.max(-2, (S.capOffSec || 0) - 0.5); try { localStorage.setItem(LSP+'capoff_v1', String(S.capOffSec)); } catch (e) {} applyCapSettings(); };
  if (offPB) offPB.onclick = function () { S.capOffSec = Math.min(2, (S.capOffSec || 0) + 0.5); try { localStorage.setItem(LSP+'capoff_v1', String(S.capOffSec)); } catch (e) {} applyCapSettings(); };
  applyCapSettings();
  if (clozeB) clozeB.onclick = function () {
    var scr = $('lw3-screen'); if (!scr) return;
    var on = scr.classList.toggle('lw3-cloze');
    clozeB.classList.toggle('on', on); clozeB.setAttribute('aria-pressed', on ? 'true' : 'false');
    var st4 = $('lw3-status'); if (st4) st4.textContent = on ? '✍️ Cloze mode ON — lambe shabd gayab hain, tap karke reveal karo!' : '✍️ Cloze mode OFF'; announce(on ? '✍️ Cloze mode ON — lambe shabd gayab hain, tap karke reveal karo!' : '✍️ Cloze mode OFF');
  };
  try { S.audioOnly = localStorage.getItem(LSP+'audioonly_v1') === '1'; } catch (e) {}
  applyAudioOnly();
  try { S.muted = localStorage.getItem(LSP+'muted_v1') === '1'; } catch (e) {}
  applyMute();
  updateFlagBtn();
  updateAbBtn();
  var nc = $('lw3-nextcount');
  if (nc) nc.onclick = function (ev) { ev.stopPropagation(); clearNextCount(); pauseLecture(); };
  if (capSizeB) {
    applyCapSize();
    capSizeB.onclick = function () {
      S.capSize = S.capSize >= 3 ? 1 : S.capSize + 1;
      try { localStorage.setItem(LSP+'capv1', String(S.capSize)); } catch (e) {}
      applyCapSize();
    };
  }
  var helpEl = $('lw3-help'), helpClose = $('lw3-help-close');
  var toggleHelp = function (force) { if (!helpEl) return; helpEl.hidden = (force !== undefined ? force : !helpEl.hidden); if (!helpEl.hidden) lw3ChromeShow(); };
  if (helpB) helpB.onclick = function () { toggleHelp(); };
  if (helpClose) helpClose.onclick = function () { toggleHelp(true); };
  if (helpEl) helpEl.addEventListener('click', function (ev) { if (ev.target === helpEl) toggleHelp(true); });
  W._lw3ToggleHelp = toggleHelp;
  var txq = $('lw3-transcript-q');
  if (txq) txq.addEventListener('input', function () {
    var qv = (txq.value || '').toLowerCase();
    var lis = D.querySelectorAll('#lw3-transcript-list li');
    for (var i = 0; i < lis.length; i++) lis[i].style.display = (!qv || lis[i].textContent.toLowerCase().indexOf(qv) > -1) ? '' : 'none';
  });
  renderGlossary();
  if (copyB) copyB.onclick = function () {
    var sc = S.lec.scenes[S.idx];
    var txt = sc.t + '\n' + (sc.points || []).join('\n');
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(function () {}, function () {});
    } catch (e) {}
    var st2 = $('lw3-status'); if (st2) st2.textContent = '📋 Points copy ho gaye — notes mein paste kar do ✍️'; announce('📋 Points copy ho gaye — notes mein paste kar do ✍️');
    setExpression('happy');
  };
  var segs = D.querySelectorAll('#lw3-segs .lw3-seg');
  for (var i = 0; i < segs.length; i++) {
    segs[i].onclick = (function (k) {
      return function (ev) {
        var rect = null, fr = 0;
        try { rect = segs[k].getBoundingClientRect(); if (rect.width) fr = Math.min(0.98, Math.max(0, (ev.clientX - rect.left) / rect.width)); } catch (e) {}
        seekTo(k, fr);
      };
    })(i);
  }
  var rows = D.querySelectorAll('#lw3-chapters .lw3-ch-row');
  for (var r = 0; r < rows.length; r++) rows[r].onclick = (function (k) { return function () { buildScene(k, false); }; })(r);
  var tabCh = $('lw3-tab-ch'), tabNotes = $('lw3-tab-notes');
  var setTab = function (notesOn) {
    if (tabCh) tabCh.classList.toggle('on', !notesOn);
    if (tabNotes) tabNotes.classList.toggle('on', notesOn);
    var ch = $('lw3-chapters'), nt = $('lw3-notes-panel');
    if (ch) ch.hidden = notesOn;
    if (nt) nt.hidden = !notesOn;
  };
  if (tabCh) tabCh.onclick = function () { setTab(false); };
  if (tabNotes) tabNotes.onclick = function () { setTab(true); };
  /* ---- YouTube-style screen interactions ---- */
  var screenEl = $('lw3-screen');
  if (screenEl) {
    screenEl.addEventListener('pointermove', function () { if (!S.scrubbing) lw3ChromeSched(); });
    screenEl.addEventListener('pointerdown', function () { lw3ChromeShow(); });
    screenEl.addEventListener('click', function (ev) {
      var t = ev.target;
      if (t && t.closest && t.closest('button, a, .lw3-controls, .lw3-diagram, .lw3-caption, .lw3-poll, .lw3-screen-top, .lw3-help, .lw3-quiz, .lw3-rev, .lw3-practice, .lw3-blitz')) return;
      if (S.scrubbing) return;
      if (S._swipeAt && Date.now() - S._swipeAt < 350) return;
      if (S._holdAt && Date.now() - S._holdAt < 450) return;
      if (t && t.closest && t.closest('.lw3-cloze .lw3-keyw')) { t.classList.add('lw3-shown'); return; }
      flashPlayIcon();
      togglePlay();
    });
    screenEl.addEventListener('dblclick', function (ev) {
      var t = ev.target;
      if (t && t.closest && t.closest('button, a, .lw3-controls, .lw3-diagram, .lw3-caption, .lw3-poll, .lw3-screen-top, .lw3-help, .lw3-quiz, .lw3-rev, .lw3-practice, .lw3-blitz')) return;
      if (t && t.closest && t.closest('#lw3-facewrap')) { toggleAudioOnly(); return; }
      var r = screenEl.getBoundingClientRect();
      var fx = r.width ? (ev.clientX - r.left) / r.width : 0.5;
      if (fx < 0.35) { seekBy(-10); flashText('−10s'); }
      else if (fx > 0.65) { seekBy(10); flashText('+10s'); }
      else toggleFs();
    });
    var swX = null, swY = null, swT = 0;
    screenEl.addEventListener('pointerdown', function (ev) {
      var t = ev.target;
      if (t && t.closest && t.closest('button, a, .lw3-controls, .lw3-diagram, .lw3-caption, .lw3-poll, .lw3-help, .lw3-quiz, .lw3-rev, .lw3-practice, .lw3-blitz')) return;
      swX = ev.clientX; swY = ev.clientY; swT = Date.now();
      if (S._holdT) { clearTimeout(S._holdT); S._holdT = null; }
      var _hr = screenEl.getBoundingClientRect();
      if (_hr.width && (ev.clientX - _hr.left) / _hr.width > 0.65) {
        S._holdT = setTimeout(function () { S._holdT = null; S._holdAt = Date.now(); tempSpeed(true); }, 450);
      }
    });
    screenEl.addEventListener('pointerup', function (ev) {
      if (S._holdT) { clearTimeout(S._holdT); S._holdT = null; }
      tempSpeed(false);
      if (swX === null) return;
      var dx = ev.clientX - swX, dy = ev.clientY - swY, dt = Date.now() - swT;
      swX = null;
      if (Math.abs(dx) > 70 && Math.abs(dy) < 50 && dt < 600) {
        S._swipeAt = Date.now();
        advanceManual(dx < 0 ? 1 : -1);
      }
    });
  }
  var segsBox = $('lw3-segs'), seekTip = $('lw3-seek-tip');
  function segAt(clientX) {
    if (!segsBox || !S.lec) return null;
    var r = segsBox.getBoundingClientRect(); if (!r.width) return null;
    var total = Math.min(0.9999, Math.max(0, (clientX - r.left) / r.width));
    var n = S.lec.scenes.length;
    var idx = Math.min(n - 1, Math.floor(total * n));
    return { idx: idx, f: total * n - idx, x: clientX - r.left, w: r.width };
  }
  function showTip(t) {
    if (!seekTip) return;
    seekTip.hidden = false;
    var cap = (t.idx === S.idx) ? sentAtFrac(t.f) : '';
    seekTip.innerHTML = '<span class="lw3-seektip-t">Scene ' + (t.idx + 1) + ' · ' + fmtT(t.f * S.lec.scenes[t.idx].dur) + ' / ' + fmtT(S.lec.scenes[t.idx].dur) + '</span>' + (cap ? '<span class="lw3-seektip-c">🎧 ' + esc(cap) + '</span>' : '');
    seekTip.style.left = Math.min(95, Math.max(4, (t.x / t.w) * 100)) + '%';
  }
  function hideTip() { if (seekTip) seekTip.hidden = true; }
  if (segsBox) {
    segsBox.addEventListener('pointerdown', function (ev) {
      var t = segAt(ev.clientX); if (!t) return;
      ev.preventDefault();
      S.scrubbing = true;
      S.scrubWasPlaying = !!(S.playing && !S.gatePaused);
      if (S.playing) pauseLecture();
      try { segsBox.setPointerCapture(ev.pointerId); } catch (e) {}
      if (t.idx !== S.idx) buildScene(t.idx, false);
      S.scrubF = t.f;
      applyFraction(t.f);
      showTip(t);
      lw3ChromeShow();
    });
    segsBox.addEventListener('pointermove', function (ev) {
      var t = segAt(ev.clientX); if (!t) return;
      if (S.scrubbing) {
        if (t.idx !== S.idx) buildScene(t.idx, false);
        S.scrubF = t.f;
        applyFraction(t.f);
      }
      showTip(t);
    });
    var endScrub = function (ev) {
      if (!S.scrubbing) { hideTip(); return; }
      var t = (ev && ev.clientX != null) ? segAt(ev.clientX) : null;
      var idx = t ? t.idx : S.idx, fr = t ? t.f : (S.scrubF || 0);
      S.scrubbing = false;
      hideTip();
      seekTo(idx, fr, S.scrubWasPlaying);
      lw3ChromeSched();
    };
    segsBox.addEventListener('pointerup', endScrub);
    segsBox.addEventListener('pointercancel', endScrub);
    segsBox.addEventListener('pointerleave', function () { if (!S.scrubbing) hideTip(); });
  }
}
function lw3FakeOn(el) { el.classList.add('lw3-fsfake'); D.documentElement.classList.add('lw3-fson'); lw3ChromeShow(); lw3ChromeSched(); }
function lw3FakeOff(el) { el.classList.remove('lw3-fsfake'); D.documentElement.classList.remove('lw3-fson'); }
function toggleFs() {
  var el = $('lw3-screen'); if (!el) return;
  if (window.innerHeight > window.innerWidth) { var _st6 = $('lw3-status'); if (_st6) _st6.textContent = '📱 Phone landscape ghumao — full screen me board bada dikhega!'; announce('📱 Phone landscape ghumao — full screen me board bada dikhega!'); }
  if (el.classList.contains('lw3-fsfake')) { lw3FakeOff(el); lw3ChromeShow(); return; }
  var fsEl = D.fullscreenElement || D.webkitFullscreenElement || D.mozFullScreenElement || null;
  if (fsEl) { try { (D.exitFullscreen || D.webkitExitFullscreen || D.mozCancelFullScreen).call(D); } catch (e) {} return; }
  var req = el.requestFullscreen || el.webkitRequestFullscreen || el.mozRequestFullScreen || el.msRequestFullscreen || null;
  if (!req) { lw3FakeOn(el); return; }
  el._fsPending = true;
  var fail = function () { if (el._fsPending) { el._fsPending = false; lw3FakeOn(el); } };
  try {
    var pr = null;
    try { pr = req.call(el, { navigationUI: 'show' }); }
    catch (e1) { pr = req.call(el); }
    if (pr && typeof pr.then === 'function') pr.then(function () { lw3Orient(true); }, fail);
  } catch (e) { fail(); }
  setTimeout(function () { if (el._fsPending && !D.fullscreenElement && !D.webkitFullscreenElement) fail(); }, 800);
}
function lw3Orient(landscape) {
  try {
    if (!screen || !screen.orientation) return;
    if (landscape) {
      if (!D.fullscreenElement && !D.webkitFullscreenElement) return;
      if (!(W.matchMedia && W.matchMedia('(pointer: coarse)').matches)) return;
      if (!screen.orientation.lock) return;
      var pr = screen.orientation.lock('landscape');
      if (pr && pr.catch) pr.catch(function () {});
    } else if (screen.orientation.unlock) screen.orientation.unlock();
  } catch (e) {}
}
var lw3FsEnter = function () {
  var el = $('lw3-screen'); if (el) { el._fsPending = false; lw3FakeOff(el); }
  lw3ChromeShow(); lw3ChromeSched();
  if (D.fullscreenElement || D.webkitFullscreenElement) lw3Orient(true); else lw3Orient(false);
};
D.addEventListener('fullscreenchange', lw3FsEnter);
D.addEventListener('webkitfullscreenchange', lw3FsEnter);
D.addEventListener('mozfullscreenchange', lw3FsEnter);
D.addEventListener('fullscreenerror', function () { var el = $('lw3-screen'); if (el && el._fsPending) { el._fsPending = false; lw3FakeOn(el); } });
D.addEventListener('keydown', function (e) {
  if (!$('lw3-wrap') || !S.lec) return;
  var tg = e.target, tag = tg && tg.tagName;
  if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;
  var k = e.key;
  if (k === ' ') { if (tag === 'BUTTON') return; e.preventDefault(); if (S.playing && !S.gatePaused) pauseLecture(); else playLecture(); }
  else if (k === 'ArrowRight') { advanceManual(1); }
  else if (k === 'ArrowLeft') { advanceManual(-1); }
  else if (k === 'r' || k === 'R') { buildScene(S.idx, true); }
  else if (k === 'c' || k === 'C') { toggleCaptions(); }
  else if (k === 'b' || k === 'B') { addBookmark(); }
  else if (k === 'q' || k === 'Q') { showQuiz(S.idx, 'manual'); }
  else if (k === 'g' || k === 'G') { toggleFlag(); }
  else if (k === 'v' || k === 'V') { openRevision(); }
  else if (k === 'p' || k === 'P') { openPracticePicker(); }
  else if ((e.ctrlKey || e.metaKey) && (k === 'k' || k === 'K')) { e.preventDefault(); openPalette(); }
  else if (k === 't' || k === 'T') { var _tr2 = TRAPS[Math.floor(Math.random() * TRAPS.length)]; var _st8 = $('lw3-status'); if (_st8) _st8.textContent = _tr2; announce(_tr2); announce(_tr2); }
  else if (k === 'n' || k === 'N') { advanceManual(1); }
  else if (k === '/') { openPalette(); }
  else if (k === '?') { if (W._lw3ToggleHelp) W._lw3ToggleHelp(); }
  else if (k >= '0' && k <= '9') { seekTo(S.idx, (k.charCodeAt(0) - 48) / 10); }
  else if (k === '[' || k === ']') { setAbPoint(); }
  else if (k === '\\') { clearAb(); }
  else if (k === ',' || k === '<') { cycleSpeedDir(-1); }
  else if (k === '.' || k === '>') { cycleSpeedDir(1); }
  else if (k === 'f' || k === 'F') { toggleFs(); }
  else if (k === 'j' || k === 'J') { seekBy(-10); }
  else if (k === 'l' || k === 'L') { if (e.repeat) tempSpeed(true); else seekBy(10); }
  else if (k === 'k' || k === 'K') { flashPlayIcon(); if (S.playing && !S.gatePaused) pauseLecture(); else playLecture(); }
  else if (k === 'Escape') { var fsx = $('lw3-screen'); if (fsx) lw3FakeOff(fsx); }
});
D.addEventListener('keyup', function (e) { if (e.key === 'l' || e.key === 'L') tempSpeed(false); });
D.addEventListener('visibilitychange', function () { if (D.hidden && S.playing && !S.gatePaused) pauseLecture(); });

/* ---------------- nav + tab wiring ---------------- */
function injectNav() {
  var anchor = $('nav-ncertlib') || $('nav-ncert');
  if (anchor && !$('nav-lectures')) {
    var b = D.createElement('button'); b.id = 'nav-lectures';
    b.setAttribute('onclick', "switchTab('lectures')");
    b.innerHTML = '<i class="fa-solid fa-chalkboard-user w-5 text-teal-500"></i> Lectures<span class="lw3-navbadge" id="lw3-navbadge" hidden>0</span>';
    anchor.after(b);
  } else {
    var ex = $('nav-lectures');
    if (ex && !$('lw3-navbadge')) {
      var sp2 = D.createElement('span'); sp2.className = 'lw3-navbadge'; sp2.id = 'lw3-navbadge'; sp2.hidden = true; sp2.textContent = '0';
      ex.appendChild(sp2);
      var _lwb = $('lw-nav-badge'); if (_lwb) _lwb.title = 'Lecture progress';
    }
  }
  var bn = $('bottom-nav');
  if (bn && !bn.querySelector('[data-tab="lectures"]')) {
    var i = D.createElement('button'); i.type = 'button'; i.className = 'bn-item'; i.dataset.tab = 'lectures';
    i.setAttribute('onclick', "switchTab('lectures')");
    i.innerHTML = '<i class="fa-solid fa-chalkboard-user"></i><span>Lectures</span>';
    bn.appendChild(i);
  }
}
if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', function () { injectNav(); setTimeout(injectNav, 900); });
else { injectNav(); setTimeout(injectNav, 900); }

var origSwitch = W.switchTab;
if (typeof origSwitch === 'function' && !origSwitch.__lec) {
  var lecWrap = function (tab) {
    if (tab !== 'lectures') stopLecture();
    var r = origSwitch.apply(this, arguments);
    if (tab === 'lectures') renderLectureHub();
    return r;
  };
  lecWrap.__lec = 1; W.switchTab = lecWrap;
}

/* ---------------- p78: Biological Classification lecture ---------------- */

function diaBcIntro() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Species count">';
  s += diaTitle('Kitne jeev? Bade numbers');
  s += '<path class="dr" pathLength="100" style="animation-delay:.4s" d="M70 196 C68 160 70 140 76 118 M78 142 C64 132 54 122 46 108 M80 134 C94 124 104 116 112 104"/>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.7s" cx="46" cy="90" r="22"/>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.85s" cx="96" cy="82" r="26"/>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:1s" cx="72" cy="60" r="20"/>';
  s += '<g class="idle-sway"><ellipse class="flf pp" style="animation-delay:1.2s" cx="40" cy="78" rx="7" ry="4.5" fill="#059669"/><ellipse class="flf pp" style="animation-delay:1.3s" cx="104" cy="74" rx="7" ry="4.5" fill="#34d399"/><ellipse class="flf pp" style="animation-delay:1.4s" cx="72" cy="52" rx="6" ry="4" fill="#059669"/></g>';
  s += '<path class="dr dr-d" pathLength="100" style="animation-delay:.5s" d="M12 200 Q150 208 290 200"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:1.1s" d="M166 58 h12 M166 104 h12 M166 150 h12"/>';
  s += '<circle class="dr dr-o" pathLength="100" style="animation-delay:1.3s" cx="160" cy="58" r="5"/><circle class="dr dr-o" pathLength="100" style="animation-delay:1.45s" cx="160" cy="104" r="5"/><circle class="dr dr-o" pathLength="100" style="animation-delay:1.6s" cx="160" cy="150" r="5"/>';
  s += '<text class="ltr fl" x="182" y="63" style="animation-delay:1.4s">Described: 1.7–1.8M</text>';
  s += '<text class="ltr fl" x="182" y="109" style="animation-delay:1.55s">Estimate: ~8.7M</text>';
  s += '<text class="ltr fl" x="182" y="155" style="animation-delay:1.7s">Naam? Har jagah!</text>';
  s += '</svg></div>';
  return s;
}
function diaBcTimeline() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Classification timeline">';
  s += diaTitle('Classification ki kahani');
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.3s" d="M16 118 Q150 132 288 112"/>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.5s" cx="34" cy="116" r="10"/>';
  s += '<circle class="dr dr-o" pathLength="100" style="animation-delay:.8s" cx="108" cy="122" r="10"/>';
  s += '<circle class="dr dr-o" pathLength="100" style="animation-delay:1.1s" cx="184" cy="120" r="10"/>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:1.4s" cx="262" cy="114" r="12"/>';
  s += '<g class="bob"><path class="dr dr-d thin" pathLength="100" style="animation-delay:1.6s" d="M262 92v-8 M252 96l-5-6 M272 96l5-6"/></g>';
  s += '<text class="ltr fl" x="16" y="152" style="animation-delay:.7s">Aristotle</text>';
  s += '<text class="ltr fl" x="16" y="168" font-size="10" style="animation-delay:.7s">384 BCE · trees·shrubs·herbs</text>';
  s += '<text class="ltr fl" x="86" y="152" style="animation-delay:1s">Linnaeus</text>';
  s += '<text class="ltr fl" x="86" y="168" font-size="10" style="animation-delay:1s">1707–78 · 2 kingdoms</text>';
  s += '<text class="ltr fl" x="162" y="152" style="animation-delay:1.3s">Haeckel 1866</text>';
  s += '<text class="ltr fl" x="162" y="168" style="animation-delay:1.3s">+ Protista</text>';
  s += '<text class="ltr fl" x="228" y="152" style="animation-delay:1.6s">Whittaker 1969</text>';
  s += '<text class="ltr fl" x="228" y="168" style="animation-delay:1.6s">5 kingdoms!</text>';
  s += '<text class="ltr fl" x="86" y="96" style="animation-delay:1s">Plantae | Animalia</text>';
  s += '<path class="dr dr-d" pathLength="100" style="animation-delay:1.9s" d="M20 196 Q150 206 284 194"/>';
  s += '<text class="ltr fl" x="70" y="190" style="animation-delay:2s">Copeland 1956: Monera alag</text>';
  s += '</svg></div>';
  return s;
}
function diaBcFive() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Five kingdoms">';
  s += diaTitle('Whittaker (1969) — 5 Kingdoms');
  var names = [['Monera','bacteria'],['Protista','ek-cell eukaryote'],['Fungi','chitin wall'],['Plantae','cellulose wall'],['Animalia','no wall · holozoic']];
  for (var i = 0; i < 5; i++) {
    var x = 8 + i * 59, dl = (0.4 + i * 0.22).toFixed(2);
    s += '<rect class="dr ' + (i % 2 ? 'dr-o' : 'dr-t') + '" pathLength="100" style="animation-delay:' + dl + 's" x="' + x + '" y="52" width="52" height="64" rx="8"/>';
    s += '<text class="ltr fl" x="' + (x + 26) + '" y="76" text-anchor="middle" style="animation-delay:' + (+dl + .25) + 's">' + names[i][0] + '</text>';
    var words = names[i][1].split(' ');
    for (var w = 0; w < words.length; w++) s += '<text class="ltr fl" x="' + (x + 26) + '" y="' + (94 + w * 13) + '" text-anchor="middle" font-size="10" style="animation-delay:' + (+dl + .4 + w * .12) + 's">' + words[w] + '</text>';
  }
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:1.8s" cx="37" cy="140" r="9"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:1.9s" d="M96 148 q10-10 20 0 q10 10 20 0 M106 140 q4-6 10-6"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:2s" d="M172 132 q-4 18 8 26 q14 8 24-2 q10-10 2-24 q-14-14-34 0z M189 158 v10"/>';
  s += '<ellipse class="flf pp" style="animation-delay:2.2s" cx="238" cy="146" rx="12" ry="7" fill="#059669"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:2.3s" d="M280 138 l4 8 9 1 -6 6 1 9 -8-4 -8 4 1-9 -6-6 9-1z"/>';
  s += '<text class="ltr fl" x="14" y="196" style="animation-delay:2.4s">NCERT Table 2.1 — ratta pakka rakho!</text>';
  s += '</svg></div>';
  return s;
}
function diaBcCriteria() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Whittaker criteria">';
  s += diaTitle('Whittaker ke 5 criteria');
  var items = ['Cell structure','Body organisation','Mode of nutrition','Reproduction','Phylogenetic relationships'];
  for (var i = 0; i < 5; i++) {
    var y = 62 + i * 30, dl = (0.4 + i * 0.25).toFixed(2);
    s += '<path class="dr dr-o" pathLength="100" style="animation-delay:' + dl + 's" d="M22 ' + (y - 4) + ' l6 7 l12-14"/>';
    s += '<text class="ltr fl" x="52" y="' + y + '" style="animation-delay:' + (+dl + .3) + 's">' + items[i] + '</text>';
    s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:' + (+dl + .15) + 's" d="M52 ' + (y + 8) + ' H' + (52 + items[i].length * 6.4) + '"/>';
  }
  s += '<text class="ltr fl" x="16" y="202" style="animation-delay:2s">Dikhna hi nahi — vansh (evolution) bhi dekho!</text>';
  s += '</svg></div>';
  return s;
}
function diaBcShapes() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Bacteria shapes">';
  s += diaTitle('Bacteria ki 4 shapes');
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.4s" cx="48" cy="86" r="17"/><circle class="dr dr-t thin" pathLength="100" style="animation-delay:.55s" cx="66" cy="70" r="10"/><circle class="dr dr-t thin" pathLength="100" style="animation-delay:.65s" cx="34" cy="66" r="8"/>';
  s += '<rect class="dr dr-o" pathLength="100" style="animation-delay:.8s" x="108" y="74" width="58" height="24" rx="12"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:1s" d="M216 66 q26 6 20 28 q-5 18 -24 14 q14 -4 10 -16 q-3 -9 -14 -8"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:1.2s" d="M248 116 q30 -18 34 2 q3 16 -16 22 q-20 6 -28 -8 q-6 -12 10 -20"/>';
  s += '<text class="ltr fl" x="48" y="132" text-anchor="middle" style="animation-delay:.9s">Coccus</text>';
  s += '<text class="ltr fl" x="48" y="148" text-anchor="middle" font-size="10" style="animation-delay:.9s">gola</text>';
  s += '<text class="ltr fl" x="137" y="116" text-anchor="middle" style="animation-delay:1.3s">Bacillus</text>';
  s += '<text class="ltr fl" x="137" y="132" text-anchor="middle" font-size="10" style="animation-delay:1.3s">rod / dandi</text>';
  s += '<text class="ltr fl" x="224" y="132" text-anchor="middle" style="animation-delay:1.5s">Vibrium</text>';
  s += '<text class="ltr fl" x="224" y="148" text-anchor="middle" font-size="10" style="animation-delay:1.5s">comma</text>';
  s += '<text class="ltr fl" x="262" y="172" text-anchor="middle" style="animation-delay:1.7s">Spirillum</text>';
  s += '<text class="ltr fl" x="262" y="188" text-anchor="middle" font-size="10" style="animation-delay:1.7s">spiral / coil</text>';
  s += '</svg></div>';
  return s;
}
function diaBcBacterium() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Bacterium cell">';
  s += diaTitle('Ek bacterium — andar kya hai?');
  s += '<rect class="dr dr-t" pathLength="100" style="animation-delay:.4s" x="60" y="62" width="150" height="66" rx="33"/>';
  s += '<rect class="dr dr-d thin" pathLength="100" style="animation-delay:.6s" x="70" y="72" width="130" height="46" rx="23"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.9s" d="M96 96 q14-12 26 0 q10 10 22 2 q12-8 20 2"/>';
  s += '<g class="bob"><circle class="dr dr-o thin" pathLength="100" style="animation-delay:1.1s" cx="104" cy="112" r="3"/><circle class="dr dr-o thin" pathLength="100" style="animation-delay:1.2s" cx="132" cy="82" r="3"/><circle class="dr dr-o thin" pathLength="100" style="animation-delay:1.3s" cx="168" cy="110" r="3"/></g>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:1s" d="M210 95 q40 -6 56 12 q-24 4 -30 14 q-6 12 -26 4"/>';
  s += '<text class="ltr fl" x="224" y="70" style="animation-delay:1.4s">Cell wall</text>';
  s += '<text class="ltr fl" x="224" y="98" style="animation-delay:1.5s">Membrane</text>';
  s += '<text class="ltr fl" x="36" y="150" style="animation-delay:1.6s">DNA — nucleus nahi!</text>';
  s += '<text class="ltr fl" x="120" y="150" style="animation-delay:1.7s">Cytoplasm</text>';
  s += '<text class="ltr fl" x="212" y="140" style="animation-delay:1.8s">Flagellum</text>';
  s += '</svg></div>';
  return s;
}
function diaBcExtreme() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Archaebacteria habitats">';
  s += diaTitle('Extreme ghar — phir bhi khush!');
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.4s" d="M38 70 l12 14 -12 14 -12-14z M66 58 l10 12 -10 12 -10-12z M62 96 l9 11 -9 11 -9-11z"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.8s" d="M120 116 q10-14 20 0 q10 14 20 0 q10-14 20 0 M120 132 q10-14 20 0 q10 14 20 0 q10-14 20 0"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:1s" d="M214 84 v34 M204 92 q10 -8 20 0 M204 106 q10 -8 20 0 M236 92 v26 M228 100 q8 -6 16 0"/>';
  s += '<path class="dr dr-d" pathLength="100" style="animation-delay:1.2s" d="M196 124 q10 22 44 22 q34 0 44-22"/>';
  s += '<g class="bob"><circle class="dr dr-o thin" pathLength="100" style="animation-delay:1.4s" cx="222" cy="138" r="4"/><circle class="dr dr-o thin" pathLength="100" style="animation-delay:1.55s" cx="244" cy="142" r="3"/></g>';
  s += '<text class="ltr fl" x="52" y="136" text-anchor="middle" style="animation-delay:1.3s">Halophiles</text>';
  s += '<text class="ltr fl" x="52" y="152" text-anchor="middle" font-size="10" style="animation-delay:1.3s">khaara = namak</text>';
  s += '<text class="ltr fl" x="150" y="152" text-anchor="middle" style="animation-delay:1.5s">Thermoacidophiles</text>';
  s += '<text class="ltr fl" x="150" y="168" text-anchor="middle" font-size="10" style="animation-delay:1.5s">garam paani</text>';
  s += '<text class="ltr fl" x="240" y="164" text-anchor="middle" style="animation-delay:1.7s">Methanogens</text>';
  s += '<text class="ltr fl" x="240" y="180" text-anchor="middle" font-size="10" style="animation-delay:1.7s">keechad + gut</text>';
  s += '<text class="ltr fl" x="16" y="206" style="animation-delay:1.9s">Secret = alag cell wall structure!</text>';
  s += '</svg></div>';
  return s;
}
function diaBcCyano() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Cyanobacteria filament">';
  s += diaTitle('Cyanobacteria — neeli-hari algae');
  for (var i = 0; i < 7; i++) {
    var cx = 44 + i * 24, big = (i === 4);
    s += '<circle class="dr ' + (big ? 'dr-o' : 'dr-t') + '" pathLength="100" style="animation-delay:' + (0.4 + i * 0.15).toFixed(2) + 's" cx="' + cx + '" cy="96" r="' + (big ? 16 : 11) + '"/>';
    if (big) s += '<circle class="dr dr-o thin" pathLength="100" style="animation-delay:1.5s" cx="' + cx + '" cy="96" r="8"/>';
  }
  s += '<path class="dr dr-d" pathLength="100" style="animation-delay:1.2s" d="M28 76 q120 -26 216 -4"/>';
  s += '<text class="ltr fl" x="28" y="66" style="animation-delay:1.5s">gelatinous sheath</text>';
  s += '<text class="ltr fl" x="132" y="140" style="animation-delay:1.7s">Heterocyst = N₂ fix!</text>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:1.8s" d="M140 118 v18 M134 128 h12"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:1.4s" d="M24 168 q16-12 32 0 q16 12 32 0 M104 168 q16-12 32 0 q16 12 32 0 M208 168 q16-12 32 0 q16 12 32 0"/>';
  s += '<text class="ltr fl" x="16" y="200" style="animation-delay:2s">Chlorophyll a · polluted water me blooms!</text>';
  s += '</svg></div>';
  return s;
}
function diaBcFission() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Bacteria reproduction">';
  s += diaTitle('Bacteria reproduction');
  s += '<rect class="dr dr-t" pathLength="100" style="animation-delay:.4s" x="18" y="80" width="64" height="28" rx="14"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.7s" d="M92 94 h18 M104 87 l8 7 -8 7"/>';
  s += '<rect class="dr dr-t" pathLength="100" style="animation-delay:.9s" x="122" y="80" width="64" height="28" rx="14"/>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:1.1s" d="M154 82 v24"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:1.3s" d="M196 94 h18 M208 87 l8 7 -8 7"/>';
  s += '<rect class="dr dr-t" pathLength="100" style="animation-delay:1.5s" x="226" y="86" width="30" height="16" rx="8"/><rect class="dr dr-t" pathLength="100" style="animation-delay:1.6s" x="226" y="104" width="30" height="16" rx="8"/>';
  s += '<text class="ltr fl" x="50" y="134" text-anchor="middle" style="animation-delay:1s">Fission (main tareeka)</text>';
  s += '<text class="ltr fl" x="154" y="134" text-anchor="middle" style="animation-delay:1.5s">beech se pinch</text>';
  s += '<text class="ltr fl" x="241" y="146" text-anchor="middle" style="animation-delay:1.9s">do bacche!</text>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:2s" d="M30 176 q30 -16 60 0 q30 16 60 0 q30 -16 60 0"/>';
  s += '<text class="ltr fl" x="16" y="202" style="animation-delay:2.2s">Bad time: spores · primitive DNA transfer bhi!</text>';
  s += '</svg></div>';
  return s;
}
function diaBcDiatom() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Diatom soap box">';
  s += diaTitle('Diatom — silica soap-box');
  s += '<rect class="dr dr-t" pathLength="100" style="animation-delay:.4s" x="70" y="60" width="160" height="74" rx="6"/>';
  s += '<rect class="dr dr-d" pathLength="100" style="animation-delay:.7s" x="82" y="72" width="136" height="50" rx="4"/>';
  s += '<g class="bob"><path class="dr dr-o thin" pathLength="100" style="animation-delay:1s" d="M96 84 h10 M120 84 h10 M144 84 h10 M96 110 h10 M120 110 h10 M144 110 h10"/></g>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:1.2s" d="M70 60 L56 46 M230 60 L244 46 M70 134 L56 148 M230 134 L244 148"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:1.4s" d="M110 176 q20 -14 40 0 q20 14 40 0 q16 -10 30 -2"/>';
  s += '<text class="ltr fl" x="150" y="96" text-anchor="middle" style="animation-delay:1.5s">2 overlapping shells</text>';
  s += '<text class="ltr fl" x="150" y="200" text-anchor="middle" style="animation-delay:1.7s">Silica wall indestructible → diatomaceous earth</text>';
  s += '</svg></div>';
  return s;
}
function diaBcProtistaGroups() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Protista groups">';
  s += diaTitle('Protista ke 5 groups');
  var g = ['Chrysophytes — diatoms','Dinoflagellates','Euglenoids','Slime moulds','Protozoans'];
  for (var i = 0; i < 5; i++) {
    var y = 60 + i * 28, dl = (0.4 + i * 0.22).toFixed(2);
    s += '<rect class="dr ' + (i % 2 ? 'dr-o' : 'dr-t') + '" pathLength="100" style="animation-delay:' + dl + 's" x="30" y="' + (y - 14) + '" width="206" height="22" rx="11"/>';
    s += '<circle class="dr dr-o thin" pathLength="100" style="animation-delay:' + (+dl + .2) + 's" cx="46" cy="' + (y - 3) + '" r="5"/>';
    s += '<text class="ltr fl" x="62" y="' + y + '" style="animation-delay:' + (+dl + .3) + 's">' + g[i] + '</text>';
  }
  s += '<text class="ltr fl" x="16" y="206" style="animation-delay:1.9s">Link kingdom: plants–animals–fungi!</text>';
  s += '</svg></div>';
  return s;
}
function diaBcDino() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Dinoflagellate">';
  s += diaTitle('Dinoflagellate — kavach wala');
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.4s" d="M150 44 q44 6 48 44 q3 30 -22 48 q-26 16 -52 4 q-26 -12 -28 -44 q-2 -34 54-52z"/>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:.7s" d="M110 76 q20 -14 40 -12 M104 104 q22 -12 44 -10 M120 132 q22 -8 40 -2"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.9s" d="M198 92 q34 10 30 38 q-2 16 -18 22"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:1.1s" d="M122 138 q-18 26 -6 44"/>';
  s += '<g class="bob"><circle class="flf pp" style="animation-delay:1.3s" cx="66" cy="168" r="6" fill="#dc2626"/><circle class="flf pp" style="animation-delay:1.45s" cx="96" cy="178" r="5" fill="#dc2626"/><circle class="flf pp" style="animation-delay:1.6s" cx="210" cy="176" r="6" fill="#dc2626"/><circle class="flf pp" style="animation-delay:1.75s" cx="238" cy="166" r="5" fill="#dc2626"/></g>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:1.2s" d="M30 196 q30 -12 60 0 q30 12 60 0 q30 -12 60 0 q30 12 60 0"/>';
  s += '<text class="ltr fl" x="16" y="66" style="animation-delay:1.5s">cellulose plates</text>';
  s += '<text class="ltr fl" x="196" y="80" style="animation-delay:1.6s">2 flagella</text>';
  s += '<text class="ltr fl" x="90" y="216" style="animation-delay:1.9s" font-size="12">Gonyaulax → RED TIDE!</text>';
  s += '</svg></div>';
  return s;
}
function diaBcEuglena() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Euglena">';
  s += diaTitle('Euglena — dono duniyaon ka ustaad');
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.4s" d="M56 118 q26 -44 84 -40 q70 4 96 34 q-24 40 -84 42 q-66 2 -96-36z"/>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:.7s" d="M78 104 q60 -26 116 -14 M82 130 q58 20 116 4"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.9s" d="M66 96 q-26 -20 -44 -12"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:1.05s" d="M74 86 q-16 -28 -36 -30"/>';
  s += '<circle class="dr dr-o" pathLength="100" style="animation-delay:1.2s" cx="108" cy="98" r="7"/>';
  s += '<circle class="flf pp" style="animation-delay:1.4s" cx="108" cy="98" r="3.5" fill="#dc2626"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:1.3s" d="M196 116 q18 -26 40 -20 q-12 14 -8 30"/>';
  s += '<text class="ltr fl" x="16" y="64" style="animation-delay:1.5s">pellicle = protein layer</text>';
  s += '<text class="ltr fl" x="206" y="170" style="animation-delay:1.7s">Roshni: photosynthesis</text>';
  s += '<text class="ltr fl" x="16" y="196" style="animation-delay:1.9s">Andhera: shikaar (heterotroph)!</text>';
  s += '</svg></div>';
  return s;
}
function diaBcProto() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Protozoan groups">';
  s += diaTitle('Protozoans — 4 shikari groups');
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.4s" d="M44 66 q4 -18 20 -14 q16 -8 24 4 q16 2 16 16 q10 10 2 20 q-6 12 -22 8 q-18 8 -28 -2 q-16 -4 -14 -18 q-6 -6 2 -14z"/>';
  s += '<text class="ltr fl" x="74" y="136" text-anchor="middle" style="animation-delay:.8s">Amoeboid</text>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.7s" d="M150 58 q22 -6 32 12 q8 16 -2 30 q-12 14 -30 10 q-18 -4 -18 -24 q0 -18 18 -28z"/>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:.9s" d="M136 66 l-6 -8 M150 60 v-10 M166 64 l4 -9 M180 78 l8 -6 M182 96 l9 2 M172 110 l7 7"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:1.1s" d="M156 92 q6 8 14 6"/>';
  s += '<text class="ltr fl" x="158" y="136" text-anchor="middle" style="animation-delay:1.3s">Ciliated</text>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:1.2s" d="M226 62 q16 14 8 32 q-6 14 -22 16 q-18 -2 -22 -18 q-2 -14 8 -24 q14 -12 28 -6z M206 86 q-14 4 -20 16"/>';
  s += '<text class="ltr fl" x="210" y="136" text-anchor="middle" style="animation-delay:1.6s">Flagellated</text>';
  s += '<circle class="dr dr-o" pathLength="100" style="animation-delay:1.4s" cx="74" cy="176" r="14"/>';
  s += '<text class="ltr fl" x="100" y="182" style="animation-delay:1.8s">Sporozoan — Plasmodium (malaria!)</text>';
  s += '<text class="ltr fl" x="150" y="206" style="animation-delay:2s">Sab heterotrophs — predator ya parasite</text>';
  s += '</svg></div>';
  return s;
}
function diaBcSlime() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Slime mould plasmodium">';
  s += diaTitle('Slime mould — failne wala jaal');
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.4s" d="M20 176 q60 -14 120 -6 q70 8 140 -4"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.7s" d="M40 160 q30 -30 80 -26 q50 4 84 22 q30 16 66 10 q-20 26 -70 28 q-70 3 -118 -12 q-30 -10 -42 -22z"/>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:1s" d="M70 156 q30 -12 60 -4 M130 150 q30 10 66 4 M90 176 q40 10 90 2"/>';
  s += '<path class="dr dr-t thin" pathLength="100" style="animation-delay:1.2s" d="M170 150 v-24 M166 126 h8 M200 156 v-22 M196 134 h8 M230 152 v-20 M226 132 h8"/>';
  s += '<g class="bob"><circle class="flf pp" style="animation-delay:1.5s" cx="170" cy="122" r="4" fill="#059669"/><circle class="flf pp" style="animation-delay:1.65s" cx="200" cy="130" r="4" fill="#059669"/><circle class="flf pp" style="animation-delay:1.8s" cx="230" cy="128" r="4" fill="#059669"/></g>';
  s += '<text class="ltr fl" x="16" y="72" style="animation-delay:1.6s">Plasmodium — feet tak failta hai!</text>';
  s += '<text class="ltr fl" x="150" y="206" style="animation-delay:1.9s">Bad time → fruiting bodies + resistant spores</text>';
  s += '</svg></div>';
  return s;
}
function diaBcFungiA() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Hyphae and mycelium">';
  s += diaTitle('Fungi body — hyphae ka jaal');
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.3s" d="M150 200 q6 -50 -6 -84 q-10 -28 -34 -44 M150 200 q-4 -44 14 -76 q14 -24 36 -34 M144 116 q-26 -8 -44 -26 M158 124 q24 -6 40 -24"/>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:.7s" d="M136 160 l10 4 M142 136 l10 2 M164 150 l8 -6 M128 96 l9 5"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.9s" d="M110 72 q-22 -16 -44 -10 M200 90 q24 -12 42 -4"/>';
  s += '<g class="bob"><ellipse class="flf pp" style="animation-delay:1.1s" cx="62" cy="58" rx="8" ry="5" fill="#059669"/><ellipse class="flf pp" style="animation-delay:1.25s" cx="246" cy="82" rx="8" ry="5" fill="#059669"/></g>';
  s += '<text class="ltr fl" x="16" y="52" style="animation-delay:1.3s">Hyphae (dhadhe)</text>';
  s += '<text class="ltr fl" x="16" y="216" style="animation-delay:1.5s" font-size="12">Jaal = mycelium · wall = chitin!</text>';
  s += '<text class="ltr fl" x="196" y="140" style="animation-delay:1.4s">septa = cross walls</text>';
  s += '</svg></div>';
  return s;
}
function diaBcPhycoAsco() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Mucor and ascus">';
  s += diaTitle('Phyco vs Asco — ek jhalak');
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.4s" d="M56 178 q-4 -52 4 -88"/>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.7s" cx="64" cy="72" r="22"/>';
  s += '<g class="bob"><circle class="flf pp" style="animation-delay:1s" cx="56" cy="64" r="3.5" fill="#059669"/><circle class="flf pp" style="animation-delay:1.1s" cx="72" cy="72" r="3.5" fill="#059669"/><circle class="flf pp" style="animation-delay:1.2s" cx="62" cy="82" r="3.5" fill="#059669"/></g>';
  s += '<text class="ltr fl" x="64" y="132" text-anchor="middle" style="animation-delay:1.3s">Mucor (phyco)</text>';
  s += '<text class="ltr fl" x="64" y="148" text-anchor="middle" font-size="10" style="animation-delay:1.3s">sporangium + spores</text>';
  s += '<ellipse class="dr dr-o" pathLength="100" style="animation-delay:1s" cx="212" cy="96" rx="30" ry="44"/>';
  s += '<g class="bob"><circle class="flf pp" style="animation-delay:1.4s" cx="200" cy="76" r="4" fill="#dc2626"/><circle class="flf pp" style="animation-delay:1.5s" cx="224" cy="76" r="4" fill="#dc2626"/><circle class="flf pp" style="animation-delay:1.6s" cx="200" cy="98" r="4" fill="#dc2626"/><circle class="flf pp" style="animation-delay:1.7s" cx="224" cy="98" r="4" fill="#dc2626"/><circle class="flf pp" style="animation-delay:1.8s" cx="212" cy="118" r="4" fill="#dc2626"/></g>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:1.3s" d="M212 140 q-2 22 -8 36"/>';
  s += '<text class="ltr fl" x="212" y="196" text-anchor="middle" style="animation-delay:1.9s">Ascus (asco) — andar ascospores</text>';
  s += '</svg></div>';
  return s;
}
function diaBcFungiB() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Mushroom and basidium">';
  s += diaTitle('Basidiomycetes — mushroom duniya');
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.4s" d="M60 96 q44 -44 92 0 q-46 12 -92 0z"/>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:.7s" d="M106 100 v30 M84 102 q6 16 4 28 M128 102 q-6 16 -4 28"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.6s" d="M98 128 q8 30 0 52 M114 128 q-8 30 0 52 M98 180 h16"/>';
  s += '<text class="ltr fl" x="106" y="200" text-anchor="middle" style="animation-delay:1.2s">Agaricus (mushroom)</text>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.9s" d="M224 84 q16 2 18 20 q1 16 -10 26 l-4 22 M242 104 q14 -2 18 12"/>';
  s += '<g class="bob"><circle class="dr dr-o thin" pathLength="100" style="animation-delay:1.3s" cx="220" cy="74" r="5"/><circle class="dr dr-o thin" pathLength="100" style="animation-delay:1.45s" cx="242" cy="70" r="5"/><circle class="dr dr-o thin" pathLength="100" style="animation-delay:1.6s" cx="256" cy="82" r="5"/><circle class="dr dr-o thin" pathLength="100" style="animation-delay:1.75s" cx="212" cy="88" r="5"/></g>';
  s += '<path class="dr dr-t thin" pathLength="100" style="animation-delay:1.2s" d="M224 82 l-4 -8 M244 80 l-2 -10 M256 90 l4 -8 M216 94 l-6 -5"/>';
  s += '<text class="ltr fl" x="234" y="172" text-anchor="middle" style="animation-delay:1.9s">Basidium → 4 spores</text>';
  s += '<text class="ltr fl" x="234" y="188" text-anchor="middle" font-size="10" style="animation-delay:2s">(bahar bante hain!)</text>';
  s += '</svg></div>';
  return s;
}
function diaBcFungiTable() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Fungal classes recap">';
  s += diaTitle('Fungi classes — quick recap');
  var rows = [['Phycomycetes','Mucor · Rhizopus'],['Ascomycetes','Penicillium · Neurospora'],['Basidiomycetes','Agaricus · Puccinia'],['Deuteromycetes','Trichoderma · Alternaria']];
  for (var i = 0; i < 4; i++) {
    var y = 56 + i * 38, dl = (0.35 + i * 0.25).toFixed(2);
    s += '<rect class="dr ' + (i % 2 ? 'dr-o' : 'dr-t') + '" pathLength="100" style="animation-delay:' + dl + 's" x="18" y="' + y + '" width="264" height="30" rx="8"/>';
    s += '<text class="ltr fl" x="30" y="' + (y + 20) + '" style="animation-delay:' + (+dl + .25) + 's">' + rows[i][0] + '</text>';
    s += '<text class="ltr fl" x="276" y="' + (y + 20) + '" text-anchor="end" font-size="11" style="animation-delay:' + (+dl + .35) + 's">' + rows[i][1] + '</text>';
  }
  s += '</svg></div>';
  return s;
}
function diaBcVirus() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Virus structures">';
  s += diaTitle('Virus — bina cell ke!');
  s += '<rect class="dr dr-t" pathLength="100" style="animation-delay:.4s" x="26" y="76" width="150" height="30" rx="15"/>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:.7s" d="M40 91 h122 M52 79 v24 M76 79 v24 M100 79 v24 M124 79 v24 M148 79 v24"/>';
  s += '<text class="ltr fl" x="100" y="130" text-anchor="middle" style="animation-delay:1s">TMV — capsid (capsomeres)</text>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.8s" d="M232 52 l22 12 22 -12 v28 l-22 12 -22 -12z"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:1s" d="M246 92 v34 M258 92 v34 M240 126 h36 M246 126 l-6 16 M270 126 l6 16 M258 126 v18"/>';
  s += '<text class="ltr fl" x="252" y="168" text-anchor="middle" style="animation-delay:1.4s">Bacteriophage</text>';
  s += '<text class="ltr fl" x="252" y="184" text-anchor="middle" font-size="10" style="animation-delay:1.5s">dsDNA virus</text>';
  s += '<text class="ltr fl" x="16" y="206" style="animation-delay:1.7s">RNA ya DNA — dono kabhi nahi!</text>';
  s += '</svg></div>';
  return s;
}
function diaBcLichen() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Lichen symbiosis">';
  s += diaTitle('Lichen — do jeev, ek ghar');
  s += '<rect class="dr dr-t" pathLength="100" style="animation-delay:.4s" x="50" y="66" width="200" height="34" rx="10"/>';
  s += '<g class="bob"><ellipse class="flf pp" style="animation-delay:.8s" cx="86" cy="83" rx="9" ry="6" fill="#059669"/><ellipse class="flf pp" style="animation-delay:.95s" cx="130" cy="83" rx="9" ry="6" fill="#34d399"/><ellipse class="flf pp" style="animation-delay:1.1s" cx="174" cy="83" rx="9" ry="6" fill="#059669"/><ellipse class="flf pp" style="animation-delay:1.25s" cx="218" cy="83" rx="9" ry="6" fill="#34d399"/></g>';
  s += '<rect class="dr dr-o" pathLength="100" style="animation-delay:1s" x="50" y="112" width="200" height="34" rx="10"/>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:1.3s" d="M66 130 q30 -14 60 0 q30 14 60 0 q26 -12 48 -2 M80 118 q24 18 48 6 M170 120 q28 12 52 -2"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:1.5s" d="M132 100 v8 M168 100 v8 M150 146 v-8"/>';
  s += '<text class="ltr fl" x="258" y="88" style="animation-delay:1.6s">Algae (phycobiont)</text>';
  s += '<text class="ltr fl" x="252" y="134" style="animation-delay:1.7s">Fungi (mycobiont)</text>';
  s += '<text class="ltr fl" x="16" y="186" style="animation-delay:1.9s">Khana algae deta, shelter fungi!</text>';
  s += '<text class="ltr fl" x="16" y="204" style="animation-delay:2.1s">Pollution indicator — saaf hawa ka dost</text>';
  s += '</svg></div>';
  return s;
}

var DUR_BC = [80.5, 86.0, 95.7, 89.0, 71.2, 91.5, 78.0, 78.9, 92.2, 96.1, 133.5, 158.0];
var LECTURE_BC = {
  id: 'biological-classification-v1', title: 'Biological Classification', sub: 'Biology · Class XI · Chapter 2 · NCERT + Whittaker + NEET PYQ',
  scenes: [
    { t: "Itne Saare Jeev — Pehchan Kaise Hogi?", dur: DUR_BC[0], cues: [0.0, 0.22, 0.341, 0.473, 0.612, 0.752, 0.87],
      lines: ["**1.7–1.8 million** species ab tak describe ho chuki hain", "Total estimate ≈ **8.7 million** — baaki abhi mila hi nahi", "**Classification** = similar characters par grouping", "Local naam har jagah alag — **confusion pakka!**", "Purane zamane me grouping = **use** — khana, ghar, kapda", "Aaj ki kahani: **Aristotle se Whittaker tak**", "Monera · Protista · Fungi · Plantae · Animalia"],
      diagram: { at: 0.18, html: diaBcIntro(), cap: "Diversity ke numbers — NCERT ke hisaab se" },
      points: ["Chapter 2: Biological Classification — Class XI Biology", "Ab tak described species: **1.7–1.8 million** (NCERT)", "Total estimated species ≈ **8.7 million**", "Itne saare jeevon ki pehchan classification se hi hogi", "Classification = similar characters par convenient grouping", "Local naam jagah-jagah badalte hain — confusion ka root", "Sabse purani grouping = use-based (food, timber, fibre)", "Aage ki journey: Aristotle → Linnaeus → Whittaker", "Whittaker ke 5 kingdoms: Monera, Protista, Fungi, Plantae, Animalia", "Is chapter me Monera, Protista, Fungi detail me; Plantae-Animalia brief", "End me acellular jeev: viruses, viroids, prions + lichens"] },
    { t: "Aristotle Aur Linnaeus — Pehle Do Kingdoms", dur: DUR_BC[1], cues: [0.0, 0.143, 0.248, 0.355, 0.509, 0.623, 0.763, 0.882],
      lines: ["**Aristotle (384 BCE)** = biology ke father — dikhne par grouping", "Plants: **trees, shrubs, herbs** (morphology)", "Animals: **red blood** wale / bina red blood ke", "**Linnaeus (1707–1778)** ka Two Kingdom system: Plantae + Animalia", "Problem 1: prokaryote + eukaryote **ek saath**", "Problem 2: unicellular + multicellular **ek saath**", "Problem 3: fungi (non-photo) **plants me** fas gaye", "Fark ye tha: fungi wall = **chitin**, plants = **cellulose**"],
      diagram: { at: 0.15, html: diaBcTimeline(), cap: "Aristotle → Linnaeus → Whittaker ki journey" },
      points: ["**Aristotle (384–322 BCE)** — biology ke father; pehla scientific attempt", "Plants ki grouping: trees, shrubs, herbs (morphology)", "Animals ki grouping: red blood wale / bina red blood ke", "**Carolus Linnaeus (1707–1778)** — Two Kingdom system: Plantae + Animalia", "Galti 1: eukaryotes + prokaryotes ek hi kingdom me", "Galti 2: unicellular + multicellular ek hi kingdom me", "Galti 3: photosynthetic plants + non-photosynthetic fungi ek saath", "Asli fark baad me samjha: chitin wall (fungi) vs cellulose wall (plants)", "Classification systems time ke saath badalte rahenge", "Naye characters: cell structure, wall nature, nutrition, habitat, reproduction, evolution"] },
    { t: "Whittaker 1969 — Paanch Kingdom Ka System", dur: DUR_BC[2], cues: [0.0, 0.174, 0.262, 0.36, 0.475, 0.588, 0.721, 0.848],
      lines: ["**R. H. Whittaker (1969)** — Five Kingdom Classification", "Kingdoms: **Monera · Protista · Fungi · Plantae · Animalia**", "5 criteria: cell structure, body organisation", "nutrition, reproduction, **phylogeny**", "Fungi alag kyun? **chitin wall** vs cellulose wall", "**Protista** = unicellular eukaryotes — naya ghar!", "Chlamydomonas + Paramecium **ek saath** ab", "Aur ek baat: **six kingdom** system bhi propose hua"],
      diagram: { at: 0.14, html: diaBcFive(), cap: "Whittaker ke paanch kingdoms" },
      diagram2: { at: 0.74, html: diaBcCriteria(), cap: "Whittaker ke 5 criteria" },
      poll: { at: 0.52, pre: 2, ans: 2, src: "NCERT Table 2.1 · Concept check", q: "Fungi ko plants se alag kingdom kyun banaya gaya?", opts: ["A) Fungi paudho se bade hote hain", "B) Fungi me nucleus nahi hota", "C) Cell wall: fungi = chitin, plants = cellulose", "D) Fungi saans nahi lete"], why: "<b>Sahi jawab: C.</b> Fungi ki cell wall <b>chitin</b> ki bani hoti hai, plants ki <b>cellulose</b> ki. Yehi ek bada character change hua aur fungi ko alag Kingdom Fungi me rakha gaya." },
      points: ["**R. H. Whittaker (1969)** — Five Kingdom Classification", "Pehle ke steps: **Haeckel (1866)** → Protista · **Copeland (1956)** → Monera alag", "Kingdoms: Monera, Protista, Fungi, Plantae, Animalia", "5 criteria: cell structure, body organisation, mode of nutrition, reproduction, phylogenetic relationships", "**Monera** = saare prokaryotic organisms (bacteria)", "**Protista** = saare unicellular eukaryotic organisms", "Fungi separate kyun? Cell wall — chitin (fungi) vs cellulose (plants)", "Protista ne misfit jeevon ko joda: Chlamydomonas + Chlorella (pehle algae/plants), Paramecium + Amoeba (pehle animals)", "Three-domain system: Monera 2 domains me, bachi eukaryotic kingdoms 1 domain me → six kingdom idea", "Plantae + Animalia detail me Chapter 3 aur 4 me padhenge", "NCERT Table 2.1 — five kingdoms ke characteristic ki table yaad kar lo"] },
    { t: "Kingdom Monera — Har Jagah Bacteria!", dur: DUR_BC[3], cues: [0.0, 0.115, 0.234, 0.367, 0.486, 0.613, 0.72, 0.847],
      lines: ["Monera ke **sole members = Bacteria**", "Sabse zyada abundant microorganisms", "Hot spring, desert, snow, deep ocean — **har jagah!**", "4 shapes: **coccus** (gola), **bacillus** (rod)", "**vibrium** (comma), **spirillum** (spiral)", "Structure simple, behaviour **bahut complex**", "Metabolic diversity — sabse **extensive** group", "Autotrophs bhi, **heterotrophs bhi** (zyada yahi)"],
      diagram: { at: 0.16, html: diaBcShapes(), cap: "Bacteria ki chaar shapes (NCERT Fig 2.1)" },
      diagram2: { at: 0.76, html: diaBcBacterium(), cap: "Ek typical bacterium ke hisse" },
      points: ["Kingdom Monera ke **sole members = Bacteria**", "Bacteria = most abundant microorganisms; handful of soil me saikdon bacteria", "Extreme habitats me bhi rehte hain: hot springs, deserts, snow, deep oceans", "Kai bacteria dusre organisms par/in me parasites ki tarah rehte hain", "4 shapes: **Coccus** (spherical), **Bacillus** (rod), **Vibrium** (comma), **Spirillum** (spiral)", "Structure simple, behaviour complex", "**Most extensive metabolic diversity** — poore jeev-jagat me bacteria group ka record", "Autotrophic bacteria: photosynthetic ya chemosynthetic", "Vishal majority = heterotrophs (dusron/mare organic matter par dependent)"] },
    { t: "Archaebacteria — Sabse Pakke Jeev", dur: DUR_BC[4], cues: [0.0, 0.129, 0.268, 0.401, 0.513, 0.646, 0.756, 0.874],
      lines: ["Archaebacteria = **extreme habitat** specialists", "**Halophiles** — extreme salty areas", "**Thermoacidophiles** — hot springs", "**Methanogens** — marshy areas", "Secret: **alag cell wall structure**", "Isi liye harsh conditions **survive** karte hain", "Methanogens:cow–buffalo **gut** me rehte hain", "Dung se **methane (biogas)** yahi banate hain"],
      diagram: { at: 0.18, html: diaBcExtreme(), cap: "Archaebacteria ke teen special groups" },
      points: ["Archaebacteria — harsh/extreme habitats ke bacteria", "**Halophiles** = extreme salty areas", "**Thermoacidophiles** = hot springs", "**Methanogens** = marshy areas", "Dusre bacteria se fark: **different cell wall structure**", "Yehi feature extreme conditions me survival karata hai", "Methanogens ruminant animals (cow, buffalo) ki **gut** me milte hain", "Dung se **methane (biogas)** production ke responsible yahi hain", "Name-trick: halo = salt, thermo = heat, methano = methane"] },
    { t: "Eubacteria — Asli Bacteria Ke Karnama", dur: DUR_BC[5], cues: [0.0, 0.109, 0.204, 0.326, 0.474, 0.595, 0.726, 0.876],
      lines: ["Eubacteria = **true bacteria** — rigid cell wall", "Motile ho toh **flagellum** pakka", "**Cyanobacteria** = blue-green algae (chl a)", "Polluted water me **blooms** banate hain", "**Heterocyst** (Nostoc, Anabaena) — nitrogen fix", "Chemosynthetic: nitrates/nitrites/ammonia → **ATP**", "Kaam: **curd, antibiotics, nitrogen fixing**", "Bimaariyaan: cholera, typhoid, tetanus, citrus canker"],
      diagram: { at: 0.14, html: diaBcCyano(), cap: "Cyanobacteria filament + heterocyst" },
      diagram2: { at: 0.78, html: diaBcFission(), cap: "Bacteria reproduction ke tareeke" },
      points: ["Eubacteria = true bacteria — **rigid cell wall**, motile ho toh flagellum", "**Cyanobacteria** (blue-green algae): chlorophyll a, photosynthetic autotrophs", "Unicellular / colonial / filamentous; freshwater, marine, terrestrial", "Colonies par gelatinous sheath; polluted water me **blooms**", "**Heterocysts** = nitrogen-fixing specialised cells (Nostoc, Anabaena)", "Chemosynthetic autotrophs: nitrates, nitrites, ammonia oxidise karke ATP banate hain", "Nutrient recycling me bada role: nitrogen, phosphorus, iron, sulphur", "Heterotrophs sabse abundant; majority important decomposers", "Faayde: curd banana, antibiotics, legume roots me nitrogen fixation", "Bimaariyaan: **cholera, typhoid, tetanus, citrus canker**", "Reproduction: mainly **fission**; unfavourable me spores; primitive DNA-transfer sexual reproduction", "**Mycoplasma**: completely no cell wall, smallest living cells, bina oxygen survive karte hain"] },
    { t: "Kingdom Protista — Ek-Cell Wale Eukaryotes", dur: DUR_BC[6], cues: [0.0, 0.119, 0.263, 0.386, 0.531, 0.649, 0.751, 0.872],
      lines: ["Protista = saare **single-celled eukaryotes**", "Boundaries **well-defined nahi** hain", "Well-defined **nucleus** + membrane organelles", "Kuch me **flagella/cilia** bhi hote hain", "Reproduction: asexual + **sexual (fusion, zygote)**", "Plants-animals-fungi ko **jodne wala link** kingdom", "5 groups: chrysophytes, dinoflagellates…", "euglenoids, slime moulds, protozoans"],
      diagram: { at: 0.55, html: diaBcDiatom(), cap: "Diatom ki silica soap-box wall" },
      diagram2: { at: 0.16, html: diaBcProtistaGroups(), cap: "Protista ke paanch groups" },
      points: ["**Protista** = all single-celled eukaryotes", "Boundaries well-defined nahi — ek ko protistan, dusre ko plant lag sakta hai", "Members primarily aquatic; plants/animals/fungi se link jodne wala kingdom", "Well-defined nucleus + membrane-bound organelles (Monera se aage)", "Kuch me flagella ya cilia", "Reproduction: asexual + sexual (cell fusion + zygote formation)", "NCERT ke 5 groups: Chrysophytes, Dinoflagellates, Euglenoids, Slime moulds, Protozoans", "**Chrysophytes**: diatoms + golden algae (desmids); freshwater + marine; microscopic plankton; mostly photosynthetic", "Diatoms: cell walls = **two thin overlapping silica shells** (soap-box fit), walls indestructible", "Diatom cell-wall deposits = **diatomaceous earth** (billions of years se जमा)", "Diatomaceous earth ke uses: polishing, filtration of oils and syrups", "Diatoms = oceans ke **chief producers**"] },
    { t: "Dinoflagellates Aur Euglenoids — Rang-Birange Protists", dur: DUR_BC[7], cues: [0.0, 0.108, 0.233, 0.347, 0.459, 0.587, 0.708, 0.849],
      lines: ["Dinoflagellates: mostly **marine**, photosynthetic", "Rang: yellow, green, brown, blue, **red**!", "Cellulose plates ka **armour** (stiff plates)", "2 flagella: **longitudinal + transverse**", "**Gonyaulax** → samundar **laal! Red tide**", "Toxins se **machhliyaan mar** sakti hain", "Euglenoids: **pellicle** (protein layer), no wall", "Light me photosynthesis, andhere me **shikari!**"],
      diagram: { at: 0.14, html: diaBcDino(), cap: "Dinoflagellate — plates aur flagella" },
      diagram2: { at: 0.72, html: diaBcEuglena(), cap: "Euglena — pellicle aur do flagella" },
      points: ["**Dinoflagellates**: mostly marine + photosynthetic", "Pigments ke hisaab se rang: yellow, green, brown, blue, red", "Cell wall par **stiff cellulose plates** (outer surface)", "2 flagella: ek longitudinal, ek transverse (furrow me)", "**Red dinoflagellates (Gonyaulax)** ki rapid multiplication → **red tides**", "Toxins badi sankhya me machhliyon jaise marine animals ko maar sakte hain", "**Euglenoids**: mostly freshwater, stagnant water", "Cell wall nahi — protein-rich **pellicle** layer body ko flexible banati hai", "2 flagella: ek short, ek long", "Sunlight me photosynthetic; deprived ho toh heterotroph (chhote organisms ka shikaar)", "Euglenoids ke pigments higher plants ke identical hain"] },
    { t: "Slime Moulds Aur Protozoans — Shikari Protists", dur: DUR_BC[8], cues: [0.0, 0.101, 0.222, 0.308, 0.43, 0.546, 0.678, 0.858],
      lines: ["Slime moulds = **saprophytic protists**", "Sadi hui tehni-pattiyon par **organic material** khaate", "Aggregation = **plasmodium** — feet tak fail sakta!", "Bad time → **fruiting bodies**, resistant spores", "Protozoans: sab **heterotrophs** — predator/parasite", "Amoeboid (Amoeba) · Flagellated (sleeping sickness)", "Ciliated (**Paramecium**) — hazaron cilia", "Sporozoans (**Plasmodium**) — **malaria!**"],
      diagram: { at: 0.5, html: diaBcProto(), cap: "Protozoans ke chaar groups" },
      diagram2: { at: 0.16, html: diaBcSlime(), cap: "Slime mould ka plasmodium failaav" },
      points: ["**Slime moulds** = saprophytic protists", "Decaying twigs/leaves par organic material engulf karte hain", "Suitable conditions: aggregation = **plasmodium**, several feet tak grow/spread", "Unfavourable: plasmodium → fruiting bodies (spore tips par)", "Spores par true walls — extremely resistant, saalon survive; air currents se spread", "**Protozoans**: sab heterotrophs; predators ya parasites; animals ke primitive relatives", "**Amoeboid**: pseudopodia (false feet) — Amoeba; marine forms silica shells; Entamoeba parasite", "**Flagellated**: flagella; parasitic forms → sleeping sickness", "**Ciliated**: hazaron cilia + gullet cavity — Paramecium; coordinated cilia food ko gullet me steer karte hain", "**Sporozoans**: infectious spore-like stage; sabse notorious **Plasmodium (malarial parasite)** — malaria"] },
    { t: "Kingdom Fungi — Chitin Wali Duniya", dur: DUR_BC[9], cues: [0.0, 0.09, 0.216, 0.384, 0.525, 0.633, 0.736, 0.829],
      lines: ["Fungi = unique **heterotrophic** kingdom", "Moist bread, rotten fruit, **mushroom, yeast**", "Yeast → **bread aur beer**; Penicillium → antibiotic", "Puccinia → **wheat rust** (gehoon ka rog)", "Body = **hyphae** ka network = **mycelium**", "Coenocytic (bina septa) vs **septate** hyphae", "Cell wall = **chitin** + polysaccharides", "Saprophyte · Parasite · Symbiont (lichen, mycorrhiza)"],
      diagram: { at: 0.2, html: diaBcFungiA(), cap: "Hyphae aur mycelium ka jaal" },
      diagram2: { at: 0.68, html: diaBcPhycoAsco(), cap: "Mucor ka sporangium · Ascus me ascospores" },
      points: ["**Fungi** = unique heterotrophic kingdom; huge diversity (morphology + habitat)", "Examples roz dekhe: moist bread, rotten fruits, mushroom, toadstool; mustard leaves par white spots = parasitic fungus", "Yeast (unicellular) → bread + beer; **Penicillium** → antibiotics (**Fleming, 1928** — penicillin); **Puccinia** → wheat rust", "Cosmopolitan: air, water, soil, animals, plants; warm + humid pasand (isliye fridge!)", "Yeast chhod fungi filamentous: **hyphae** (thread-like) → network = **mycelium**", "**Coenocytic hyphae** = continuous tubes, multinucleated cytoplasm | Dusre septate (cross walls)", "Cell wall = **chitin + polysaccharides**", "Nutrition: saprophytes (dead substrates se absorb), parasites (living par), symbionts", "Symbionts: algae ke saath **lichens**, higher plant roots ke saath **mycorrhiza**", "Reproduction: vegetative (fragmentation, fission, budding); asexual spores — conidia/sporangiospores/zoospores; sexual — oospores/ascospores/basidiospores", "Sexual cycle 3 steps: **plasmogamy → karyogamy → meiosis** in zygote", "Ascomycetes + Basidiomycetes me beech me **dikaryon (n+n)** stage"] },
    { t: "Phycomycetes, Asco, Basidio, Deutero — Chaar Classes", dur: DUR_BC[10], cues: [0.0, 0.076, 0.156, 0.255, 0.35, 0.457, 0.54, 0.661, 0.777, 0.881],
      lines: ["**Phycomycetes**: aseptate, coenocytic mycelium", "Mucor · Rhizopus (bread mould) · Albugo", "**Ascomycetes** = sac-fungi; ascus me ascospores", "Conidia **bahar**, ascospores **andar** (asci me)", "Neurospora = genetic lab rat; morels-truffles delicacy", "Sex organs **nahi** — plasmogamy somatic cells se", "**Basidiomycetes**: basidium par **4 basidiospores**", "Agaricus · Puccinia (rust) · Ustilago (smut)", "**Deuteromycetes** = imperfect fungi (sirf asexual)", "Trichoderma — **biocontrol** star"],
      diagram: { at: 0.14, html: diaBcFungiB(), cap: "Mushroom aur basidium ke chaar spores" },
      diagram2: { at: 0.8, html: diaBcFungiTable(), cap: "Fungi ke chaar classes ek nazar me" },
      poll: { at: 0.8, pre: 2, ans: 1, src: "NCERT · Deuteromycetes", q: "Deuteromycetes ko \"imperfect fungi\" kyun kehte hain?", opts: ["A) Ye aadhe mare hue hote hain", "B) Inka sirf asexual phase jaana jaata hai", "C) Ye pedon par nahi ugte", "D) Inme cell wall nahi hoti"], why: "<b>Sahi jawab: B.</b> Deuteromycetes me keval <b>asexual/vegetative phase</b> hi known tha. Jab sexual stage discover hua, inhe sahi classes (ascomycetes/basidiomycetes) me bhej diya gaya." },
      points: ["Classes ka basis: mycelium morphology + spore formation + fruiting bodies", "**Phycomycetes**: aquatic/decaying wood/moist places ya obligate plant parasites; mycelium aseptate + coenocytic", "Phycomycetes asexual: zoospores (motile) / aplanospores (non-motile), sporangium me endogenous; sexual: zygospore (isogamous/anisogamous/oogamous)", "Examples: **Mucor, Rhizopus (bread mould), Albugo** (mustard parasite)", "**Ascomycetes** (sac-fungi): mostly multicellular (Penicillium), rarely unicellular (yeast); saprophytic/decomposer/parasitic/coprophilous; mycelium branched + septate", "Ascomycetes: asexual conidia exogenous (conidiophores par); sexual ascospores endogenous in **asci**; asci → **ascocarps**", "Examples: Aspergillus, Claviceps, **Neurospora** (genetic/biochemical work); morels + truffles edible delicacies", "**Basidiomycetes**: mushrooms, bracket fungi, puffballs; soil/logs/stumps ya parasites (rusts, smuts); mycelium branched + septate", "Basidiomycetes: asexual spores generally absent; fragmentation common; sex organs absent — plasmogamy somatic cells se; basidium me karyogamy + meiosis → **4 basidiospores exogenous**; basidia → **basidiocarps**", "Examples: **Agaricus** (mushroom), **Ustilago** (smut), **Puccinia** (rust)", "**Deuteromycetes** (imperfect fungi): sirf asexual/vegetative phase known; sexual stage mila toh sahi class me shift", "Deuteromycetes: sirf asexual **conidia**; mycelium septate + branched; examples Alternaria, Colletotrichum, **Trichoderma** (decomposer, mineral cycling)"] },
    { t: "Viruses Se Lichens Tak — Kingdom Se Bahar", dur: DUR_BC[11], cues: [0.0, 0.064, 0.134, 0.223, 0.336, 0.414, 0.498, 0.569, 0.649, 0.743, 0.85],
      lines: ["Whittaker me **n**ahi: viruses, viroids, prions, lichens", "Virus = acellular — **truly living nahi**", "Andar ghuskar **host hijack** karke replication!", "Ivanowsky 1892 · Beijerinek 1898 · Stanley 1935", "Sirf **RNA ya DNA** — dono kabhi nahi!", "Plant virus = **ssRNA** · Phage = **dsDNA**", "Capsid = **capsomeres** (helical/polyhedral)", "Diseases: mumps, smallpox, herpes, influenza, AIDS", "Viroid: sirf **free RNA**, protein coat nahi", "Prion = galat-fold **protein** (mad cow!)", "**Lichen** = algae + fungi — **pollution indicator**"],
      diagram: { at: 0.2, html: diaBcVirus(), cap: "TMV aur bacteriophage" },
      diagram2: { at: 0.82, html: diaBcLichen(), cap: "Lichen — algae + fungi ka saath" },
      points: ["Five kingdom system me lichens + acellular organisms (viruses, viroids, prions) ka zikr nahi", "Virus = venom/poisonous fluid; truly living nahi (no cell structure); non-cellular", "Living cell ke bahar **inert crystalline** structure; andar ghuskar host machinery hijack, host ko maar deta hai", "Timeline: **Dmitri Ivanowsky 1892** (tobacco mosaic, bacteria-proof filter pass) · **Martinus Beijerinck 1898** (Contagium vivum fluidum) · **Wendell M. Stanley 1935** (crystallised, mostly protein)", "Viruses = **obligate parasites**; nucleoprotein; genetic material infectious", "Sirf **RNA ya DNA** (dono nahi!) — plant viruses ssRNA; animal viruses ssRNA/dsRNA/dsDNA; bacteriophage dsDNA", "**Capsid** = capsomeres subunits, helical/polyhedral arrangement", "Viral diseases: **mumps, small pox, herpes, influenza, AIDS**; plant symptoms — mosaic, leaf rolling/curling, yellowing/vein clearing, dwarfing", "**Viroids**: Theodor O. Diener, 1971; potato spindle tuber; free RNA, **no protein coat**, low molecular weight", "**Prions**: abnormally folded protein; cattle me **mad cow disease (BSE)**, humans me **CJD**", "**Lichens**: algae + fungi symbiosis; algae = **phycobiont** (autotrophic, khana banata hai); fungi = **mycobiont** (heterotrophic, shelter + minerals + water)", "Lichens = **pollution indicators** — polluted areas me nahi ugte", "Plantae brief: eukaryotic chlorophyll wale; insectivorous plants (Bladderwort, Venus flytrap), parasite Cuscuta; alternation of generation — Ch 3", "Animalia brief: heterotrophic eukaryotic multicellular, no cell wall, holozoic; glycogen/fat storage — Ch 4"] }
  ]
};
var QUIZZES_BC = [{"q": "Ab tak earth par describe ho chuki species ki sankhya lagbhag kitni hai?", "opts": ["1.7–1.8 million", "8.7 million", "Sirf 5000", "108 crore se zyada"], "ans": 0, "why": "Describe ho chuki hain sirf 1.7–1.8 million. 8.7 million toh estimated total hai — wo species abhi mili hi nahi hain!"}, {"q": "Aristotle ne plants ko kin characters ke basis par baanta tha?", "opts": ["Cell structure", "Simple morphological characters (trees, shrubs, herbs)", "DNA sequence", "Mode of nutrition"], "ans": 1, "why": "Aristotle ne simple morphological characters use kiye — trees, shrubs aur herbs. Animals ko red blood ke basis par baanta tha. (Aristotle: 384 BCE; Linnaeus ka Two Kingdom system uske lagbhag 2 hazaar saal baad aaya.)"}, {"q": "Whittaker ke five-kingdom system me fungi ko alag kingdom kyun kiya gaya?", "opts": ["Fungi me nucleus nahi hota", "Fungi photosynthetic hain", "Fungi ki wall chitin ki, plants ki cellulose ki", "Fungi multicellular nahi hote"], "ans": 2, "why": "Cell wall ka fark decisive tha — fungi: chitin, plants: cellulose. Isi liye fungi ko separate Kingdom Fungi banaya gaya."}, {"q": "Bacillus bacteria ki shape kaisi hoti hai?", "opts": ["Spherical (gola)", "Comma-shaped", "Rod-shaped (dandi jaisi)", "Spiral (coil jaisi)"], "ans": 2, "why": "Bacillus = rod-shaped. Coccus gola, vibrium comma, spirillum spiral — chaar shapes NCERT Fig 2.1 me di hain."}, {"q": "Methanogens kahan rehte hain, aur inka mashhoor kaam kya hai?", "opts": ["Hot springs me; geothermal energy banate hain", "Ruminant animals ki gut me; dung se methane (biogas) banate hain", "Samundar ki gehrai me; namak banate hain", "Barf me; paani ko thanda rakhte hain"], "ans": 1, "why": "Methanogens gaay-bhains jaise ruminants ki gut me rehte hain aur dung se methane — biogas — production ke responsible hain."}, {"q": "Nostoc aur Anabaena me atmospheric nitrogen fixation kin cells me hoti hai?", "opts": ["Flagella me", "Heterocysts me", "Capsomeres me", "Spores me"], "ans": 1, "why": "Cyanobacteria ki specialised heterocyst cells nitrogen fix karti hain. Nostoc aur Anabaena iske classic examples hain."}, {"q": "Diatomaceous earth kis cheez ke deposits se banta hai?", "opts": ["Diatoms ki silica cell walls (indestructible, billions saal जमा)", "Samundari ret", "Jwalamukhi raakh", "Fungi ke spores"], "ans": 0, "why": "Diatom ki silica-embedded walls indestructible hoti hain. Unke deposits billions saalon me जमा hokar diatomaceous earth banta hai — polishing aur filtration me use hota hai."}, {"q": "Euglenoids me cell wall ki jagah body ko kya flexible banata hai?", "opts": ["Silica shell", "Cellulose plates", "Protein-rich pellicle layer", "Chitin ki wall"], "ans": 2, "why": "Euglenoids me cell wall nahi hoti — protein-rich pellicle body ko flexible banati hai. Ye light me photosynthetic aur andhere me heterotroph hain."}, {"q": "Malarial parasite Plasmodium protozoans ke kis group me aata hai?", "opts": ["Amoeboid", "Flagellated", "Ciliated", "Sporozoans"], "ans": 3, "why": "Plasmodium sporozoan hai — is group ki life cycle me infectious spore-like stage hoti hai. Yehi malaria failata hai."}, {"q": "Ascomycetes me sexual spores (ascospores) kahan bante hain?", "opts": ["Conidiophores par bahar", "Sac-like asci ke andar (endogenous)", "Basidium par chaar", "Zygospore me"], "ans": 1, "why": "Ascospores sac-like asci ke andar endogenous bante hain — isliye naam sac-fungi. Jabki asexual conidia conidiophores par exogenous bante hain."}, {"q": "Basidiomycetes ke basidium se kitne basidiospores bante hain, aur kahan?", "opts": ["8, asci ke andar", "4, basidium par exogenous", "2, zygospore me", "Anant, hawa me"], "ans": 1, "why": "Karyogamy aur meiosis ke baad basidium 4 haploid basidiospores deta hai — ye exogenous bante hain, basidiocarps me arranged basidia par."}, {"q": "Viroid, virus se kis baat me alag hai?", "opts": ["Viroid DNA se banta hai", "Viroid me protein coat nahi — sirf free RNA hai", "Viroid cell wall wala hai", "Viroid hamesha bada hota hai"], "ans": 1, "why": "Viroid (Diener, 1971) sirf low-molecular-weight free RNA hai — protein coat bilkul nahi. Isi liye naam viroid, potato spindle tuber disease failata hai."}];
var QUIZ_META_BC = [{"hint": "Million me socho — \"discovered\" aur \"estimated total\" ka fark yaad karo.", "recall": "Ab tak describe hui species (million me) bina dekhe yaad karo.", "at": 0.3}, {"hint": "Aristotle = dikhna. Morphology matlab?", "recall": "Trees, shrubs, herbs — teenon groups ke naam yaad karo.", "at": 0.3}, {"hint": "Wall wala fark — chitin ya cellulose?", "recall": "Fungi aur plants ki cell wall ke material yaad karo.", "at": 0.35}, {"hint": "Chaaron shapes socho — gola, rod, comma, spiral.", "recall": "Bacillus ki shape ek shabd me yaad karo.", "at": 0.3}, {"hint": "Gaay-bhains ke pet se...", "recall": "Methanogen ka habitat aur uska gas-product yaad karo.", "at": 0.4}, {"hint": "Nitrogen fix karne wali super-special cell ka naam?", "recall": "Nostoc-Anabaena ki nitrogen-fixing cell ka naam yaad karo.", "at": 0.35}, {"hint": "Soap-box wali wall kis cheez ki bani thi?", "recall": "Diatomaceous earth kin walls ke deposits se banta hai?", "at": 0.6}, {"hint": "Wall hai hi nahi... toh body flexible kaise?", "recall": "Euglena ki protein layer ka naam yaad karo.", "at": 0.75}, {"hint": "Malaria wala parasite? Uska group \"spore\" se shuru hota hai.", "recall": "Plasmodium kis protozoan group me hai — ek shabd me.", "at": 0.85}, {"hint": "Sac-fungi — sac ka naam kya hai?", "recall": "Ascospores kahan aur kaise bante hain — ek line me.", "at": 0.5}, {"hint": "Basidium par kitne? Ginti yaad karo...", "recall": "Basidiospores ki sankhya aur position (endo/exo) yaad karo.", "at": 0.65}, {"hint": "Bina coat ke sirf...", "recall": "Viroid me kya hota hai aur kya nahi — dono yaad karo.", "at": 0.8}];
var HOOKS_BC = ["Earth par jeev kitne hain — pehchan ki kahani yahan se shuru.", "Pehle scientist ne jeevon ko dikhne par baanta — galtiyan bhi hui!", "1969 me ek scientist ne poora system palat diya. Kaise?", "Ek handful mitti me saikdon jeev — bacteria ki duniya!", "Barf, namak aur garam paani me bhi jeev? Sach me!", "Asli bacteria ke karnama — curd se bimaari tak sab kuch.", "Ek-cell wala jeev jiske paas proper nucleus hai — Protista!", "Samundar laal kyun ho jata hai kabhi-kabhi? Rang ki kahani.", "Pedon par rengne wala aur malaria failane wala — dono isi scene me.", "Chitin wali wall — fungi ki pehchan yahi se pakdo.", "Mushroom se lekar imperfect fungi tak — chaar classes, chaar mazedaar kahaniyan.", "Bina cell ke jeev? Virus, viroid, prion — aur do jeevon wala lichen."];
var PREDICTS_BC = {"2": "Fungi ko plants se alag kyun kiya hoga? Socho...", "4": "Barf aur garam paani me bhi jeev kaise zinda rehte hain?", "7": "Samundar achanak laal kyun ho jata hai?", "10": "\"Imperfect fungi\" matlab kya? Perfect matlab kaisa hota hai?"};
var NEXTLINK_BC = {"1": "Ye two-kingdom problems hi aage Whittaker system ki neev bani.", "2": "NCERT Table 2.1 NEET me seedha poocha jata hai — ratta pakka rakho.", "8": "Protozoans ke examples — Animal Kingdom chapter me wapas judenge.", "11": "Lichens ka symbiosis — Ecosystem chapter me phir milega."};
var PRIO_BC = {"0": 2, "1": 2, "2": 3, "3": 2, "4": 2, "5": 3, "6": 3, "7": 2, "8": 3, "9": 3, "10": 3, "11": 3};
var TRAPS_BC = ["❌ Trap: Two-kingdom me fungi plants me the — cell wall dekh kar. Asli fark baad me samjha: chitin vs cellulose!", "❌ Trap: 1.7–1.8 million \"discovered\" hain, 8.7 million sirf estimated total hai — mix mat karna!", "❌ Trap: Archaebacteria bhi Bacteria hi hain Whittaker me (Monera). Domain system alag kahani hai.", "❌ Trap: Euglena plant nahi hai — Protista hai. Andhere me heterotroph ban jata hai!", "❌ Trap: \"Imperfect fungi\" kharab nahi hote — unka sexual stage bas unknown tha.", "❌ Trap: Mycoplasma sabse chhote living cells hain — no cell wall, bina oxygen bhi survive!", "❌ Trap: Red tide khoon nahi hota — Gonyaulax ki rapid multiplication hai!", "❌ Trap: Virus me DNA aur RNA dono nahi hote — sirf ek hi nucleic acid, hamesha!", "❌ Trap: Lichen ek organism nahi — algae (phycobiont) + fungi (mycobiont) do jeev saath-saath!", "❌ Trap: Halophile = namak wala, thermoacidophile = garam paani wala, methanogen = methane wala — naam hi hint hai!", "❌ Trap: Ascospores ANDAR (asci me), basidiospores BAHAR (basidium par) — endo/exo mix mat karna!", "❌ Trap: Diatom ki wall silica ki hoti hai — isliye indestructible, aur diatomaceous earth banta hai."];
var BANK_KW_BC = [["million", "describe", "species"], ["aristotle", "linnaeus", "two kingdom", "kingdom system"], ["whittaker", "five-kingdom", "five kingdom", "criterion"], ["bacteria belong", "monera", "shape", "bacillus", "coccus"], ["halophiles", "methanogen", "archaebacteria", "thermoacidophiles"], ["mycoplasma", "heterocyst", "nostoc", "anabaena", "nitrosomonas", "cyanobacteria"], ["protists are distinguished", "membrane-bound", "diatom", "protista"], ["gonyaulax", "red tide", "dinoflagellate", "euglena", "euglenoid"], ["plasmodium", "slime", "protozoan", "amoeba", "paramecium"], ["ascospores", "asci", "penicillium", "neurospora", "ascomycetes"], ["basidiospore", "basidium", "deuteromycetes", "trichoderma", "puccinia"], ["viroid", "spindle tuber", "lichen", "phycobiont", "mycobiont", "virion", "prion"]];
/* ---------------- p92: Plant Kingdom diagrams ---------------- */
function diaPkRoadmap() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Plant kingdom groups">';
  s += diaTitle('Plant Kingdom — 5 Groups');
  s += '<path class="dr dr-d" pathLength="100" style="animation-delay:.3s" d="M10 188 Q150 196 290 186"/>';
  s += '<g class="dr dr-t" pathLength="100" style="animation-delay:.5s"><circle cx="34" cy="168" r="11"/><circle cx="50" cy="160" r="8"/><circle cx="24" cy="156" r="6"/></g>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.7s" d="M92 186 q-3 -12 2 -22 M92 172 q-8 -3 -12 -10 M94 170 q8 -2 12 -9"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.9s" d="M140 186 q2 -22 -4 -38 M136 158 q-10 -6 -16 -16 M138 150 q10 -5 17 -14 M135 142 q-8 -10 -9 -20"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:1.1s" d="M196 186 L196 128 M196 150 L182 134 M196 150 L210 132 M196 128 L183 112 M196 128 L209 110 M196 112 L196 96"/>';
  s += '<g class="dr dr-o" pathLength="100" style="animation-delay:1.25s"><path d="M196 96 q-10 -14 0 -22 q10 8 0 22"/><path d="M248 150 q-2 -16 8 -22 M238 140 q-12 -4 -14 -14 M256 136 q12 -2 16 -12"/></g>';
  s += '<circle class="dr dr-o" pathLength="100" style="animation-delay:1.3s" cx="250" cy="118" r="5"/>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:1.4s" d="M250 128 v22 M62 168 h14 M116 168 h14 M168 168 h14 M222 168 h14"/>';
  s += '<text class="ltr fl" x="16" y="208" style="animation-delay:.8s">Algae</text>';
  s += '<text class="ltr fl" x="72" y="208" style="animation-delay:1s">Bryophyta</text>';
  s += '<text class="ltr fl" x="118" y="208" style="animation-delay:1.2s">Pteridophyta</text>';
  s += '<text class="ltr fl" x="178" y="208" style="animation-delay:1.4s">Gymnosperms</text>';
  s += '<text class="ltr fl" x="240" y="208" style="animation-delay:1.6s">Angiosperms</text>';
  s += '<text class="ltr fl" x="14" y="52" style="animation-delay:1.5s">simple → advanced</text>';
  s += '</svg></div>';
  return s;
}
function diaPkAlgaeFig() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Figure 3.1 Algae">';
  s += diaTitle('Figure 3.1 — Algae (NCERT)');
  s += '<text class="ltr fl" x="14" y="46" style="animation-delay:.3s">(a) Green</text>';
  s += '<text class="ltr fl" x="118" y="46" style="animation-delay:.45s">(b) Brown</text>';
  s += '<text class="ltr fl" x="226" y="46" style="animation-delay:.6s">(c) Red</text>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.5s" cx="38" cy="78" r="15"/>';
  s += '<g class="idle-sway"><circle class="flf pp" style="animation-delay:.8s" cx="38" cy="78" r="2.4" fill="#059669"/><circle class="flf pp" style="animation-delay:.9s" cx="30" cy="70" r="2" fill="#059669"/><circle class="flf pp" style="animation-delay:1s" cx="46" cy="84" r="2" fill="#059669"/><circle class="flf pp" style="animation-delay:1.1s" cx="44" cy="68" r="2" fill="#059669"/></g>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.7s" d="M62 58 q8 18 -2 34 q-8 14 0 30"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.85s" d="M18 118 h44 M18 140 h44 M18 162 h44"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.95s" d="M24 118 q6 -8 12 0 q6 8 12 0 M24 140 q6 -8 12 0 q6 8 12 0 M24 162 q6 -8 12 0 q6 8 12 0"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.6s" d="M138 58 q-10 22 2 42 q10 18 -2 36 q-8 14 2 26"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.8s" d="M168 70 q4 16 -2 28 M168 98 q10 2 14 12 M166 98 q-10 4 -12 14"/>';
  s += '<circle class="dr dr-o" pathLength="100" style="animation-delay:.9s" cx="168" cy="64" r="5"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:1s" d="M186 120 l18 -16 M190 132 l16 -10 M184 108 l16 -18"/>';
  s += '<path class="dr dr-d" pathLength="100" style="animation-delay:.55s" d="M240 62 q16 20 4 42 q-10 20 4 38 q10 14 2 24"/>';
  s += '<path class="dr dr-d" pathLength="100" style="animation-delay:.75s" d="M268 66 q-6 16 2 30 M270 96 q8 14 0 28 M268 124 q-6 14 2 26"/>';
  s += '<text class="ltr fl" x="8" y="206" style="animation-delay:1.2s">Volvox · Ulothrix</text>';
  s += '<text class="ltr fl" x="116" y="206" style="animation-delay:1.3s">Laminaria · Fucus</text>';
  s += '<text class="ltr fl" x="222" y="206" style="animation-delay:1.4s">Porphyra · Polysiphonia</text>';
  s += '</svg></div>';
  return s;
}
function diaPkEco() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Economic importance of algae">';
  s += diaTitle('Algae Ke Fayde');
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.4s" cx="66" cy="96" r="34"/>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.55s" cx="66" cy="96" r="24"/>';
  s += '<text class="ltr fl" x="42" y="92" style="animation-delay:.8s">CO2 ka</text>';
  s += '<text class="ltr fl" x="38" y="108" style="animation-delay:.9s">AADHA</text>';
  s += '<text class="ltr fl" x="34" y="124" style="animation-delay:1s">fixation!</text>';
  s += '<g class="bob"><circle class="flf pp" style="animation-delay:1.1s" cx="150" cy="70" r="4" fill="#38bdf8"/><circle class="flf pp" style="animation-delay:1.2s" cx="162" cy="58" r="3" fill="#38bdf8"/><circle class="flf pp" style="animation-delay:1.3s" cx="142" cy="52" r="2.4" fill="#38bdf8"/></g>';
  s += '<text class="ltr fl" x="172" y="66" style="animation-delay:1.15s">dissolved O2 +</text>';
  s += '<text class="ltr fl" x="172" y="82" style="animation-delay:1.25s">primary producers</text>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.7s" d="M30 168 q10 -12 20 0 q10 12 20 0 M110 168 q10 -12 20 0 q10 12 20 0"/>';
  s += '<text class="ltr fl" x="16" y="196" style="animation-delay:1.3s">Agar · Algin · Carrageen</text>';
  s += '<text class="ltr fl" x="170" y="196" style="animation-delay:1.45s">Chlorella = space food</text>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:1.2s" d="M120 120 h56 M120 140 h56 M120 160 h56"/>';
  s += '<text class="ltr fl" x="184" y="124" style="animation-delay:1.35s">70 marine khana</text>';
  s += '<text class="ltr fl" x="184" y="144" style="animation-delay:1.5s">ice-cream, jelly</text>';
  s += '<text class="ltr fl" x="184" y="164" style="animation-delay:1.65s">agar = microbes culture</text>';
  s += '</svg></div>';
  return s;
}
function diaPkGreen() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Green algae forms">';
  s += diaTitle('Green Algae — Forms');
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.4s" d="M44 92 q-14 -22 -10 -40 M56 92 q14 -22 10 -40"/>';
  s += '<ellipse class="dr dr-t" pathLength="100" style="animation-delay:.55s" cx="55" cy="128" rx="24" ry="34"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.7s" d="M38 116 q17 -16 34 0 q0 24 -17 30 q-17 -6 -17 -30"/>';
  s += '<circle class="dr dr-o" pathLength="100" style="animation-delay:.85s" cx="55" cy="130" r="6"/>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.6s" cx="152" cy="118" r="40"/>';
  s += '<g class="idle-sway"><circle class="flf pp" style="animation-delay:.9s" cx="152" cy="118" r="3" fill="#059669"/><circle class="flf pp" style="animation-delay:1s" cx="128" cy="102" r="2.6" fill="#059669"/><circle class="flf pp" style="animation-delay:1.1s" cx="176" cy="104" r="2.6" fill="#059669"/><circle class="flf pp" style="animation-delay:1.2s" cx="136" cy="140" r="2.6" fill="#059669"/><circle class="flf pp" style="animation-delay:1.3s" cx="170" cy="142" r="2.6" fill="#059669"/><circle class="flf pp" style="animation-delay:1.4s" cx="152" cy="88" r="2.6" fill="#059669"/></g>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.75s" d="M232 62 v128 M232 92 h20 M232 122 h20 M232 152 h20"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.9s" d="M252 70 q-14 12 0 24 q14 12 0 24 q-14 12 0 24 q14 12 0 24"/>';
  s += '<text class="ltr fl" x="22" y="200" style="animation-delay:1.2s">Chlamydomonas</text>';
  s += '<text class="ltr fl" x="128" y="200" style="animation-delay:1.35s">Volvox colony</text>';
  s += '<text class="ltr fl" x="222" y="200" style="animation-delay:1.5s">Spirogyra</text>';
  s += '<text class="ltr fl" x="70" y="42" style="animation-delay:1.3s">2 flagella</text>';
  s += '</svg></div>';
  return s;
}
function diaPkBrown() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Brown algae kelp">';
  s += diaTitle('Brown Algae — Kelp Body');
  s += '<path class="dr dr-d" pathLength="100" style="animation-delay:.3s" d="M16 196 Q150 204 284 194"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.5s" d="M96 194 q-12 -8 -18 -20 M96 194 q0 -14 6 -24 M96 194 q12 -6 20 -18"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.65s" d="M102 172 q-4 -34 4 -66"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.8s" d="M106 118 q-26 -8 -34 -30 q22 -2 34 16 M108 104 q24 -10 30 -32 q-22 0 -30 18 M106 92 q-20 -14 -22 -34 q18 6 24 24"/>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:1s" cx="226" cy="118" r="30"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:1.15s" d="M214 104 q12 -14 24 0 q-2 20 -12 26 q-10 -6 -12 -26"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:1.3s" d="M218 106 q-14 -12 -20 -26 M232 106 q14 -10 22 -24"/>';
  s += '<text class="ltr fl" x="16" y="158" style="animation-delay:1.2s">holdfast</text>';
  s += '<text class="ltr fl" x="16" y="128" style="animation-delay:1.35s">stipe</text>';
  s += '<text class="ltr fl" x="16" y="80" style="animation-delay:1.5s">frond</text>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:1.25s" d="M58 154 h22 M52 124 h30 M54 76 h26"/>';
  s += '<text class="ltr fl" x="196" y="172" style="animation-delay:1.5s">zoospore (2 flagella)</text>';
  s += '<text class="ltr fl" x="196" y="188" style="animation-delay:1.65s">laminarin store</text>';
  s += '</svg></div>';
  return s;
}
function diaPkRedTable() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Comparison of three algae classes">';
  s += diaTitle('Table 3.1 — Teen Classes');
  s += '<rect class="dr dr-t" pathLength="100" style="animation-delay:.3s" x="86" y="40" width="66" height="118" fill="none"/>';
  s += '<rect class="dr dr-o" pathLength="100" style="animation-delay:.45s" x="152" y="40" width="66" height="118" fill="none"/>';
  s += '<rect class="dr dr-d" pathLength="100" style="animation-delay:.6s" x="218" y="40" width="66" height="118" fill="none"/>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:.8s" d="M86 68 h198 M86 96 h198 M86 124 h198 M86 144 h198"/>';
  s += '<circle class="flf pp" style="animation-delay:.9s" cx="100" cy="54" r="6" fill="#16a34a"/>';
  s += '<circle class="flf pp" style="animation-delay:1s" cx="166" cy="54" r="6" fill="#b45309"/>';
  s += '<circle class="flf pp" style="animation-delay:1.1s" cx="232" cy="54" r="6" fill="#dc2626"/>';
  s += '<text class="ltr fl" x="110" y="58" font-size="10" style="animation-delay:.95s">GREEN</text>';
  s += '<text class="ltr fl" x="176" y="58" font-size="10" style="animation-delay:1.05s">BROWN</text>';
  s += '<text class="ltr fl" x="242" y="58" font-size="10" style="animation-delay:1.15s">RED</text>';
  s += '<text class="ltr fl" x="8" y="60" font-size="9" style="animation-delay:1s">Pigment</text>';
  s += '<text class="ltr fl" x="8" y="88" font-size="9" style="animation-delay:1.1s">Stored food</text>';
  s += '<text class="ltr fl" x="8" y="116" font-size="9" style="animation-delay:1.2s">Cell wall</text>';
  s += '<text class="ltr fl" x="8" y="140" font-size="9" style="animation-delay:1.3s">Flagella</text>';
  s += '<text class="ltr fl" x="90" y="82" font-size="9" style="animation-delay:1.15s">chl a, b</text>';
  s += '<text class="ltr fl" x="90" y="110" font-size="9" style="animation-delay:1.25s">starch</text>';
  s += '<text class="ltr fl" x="90" y="138" font-size="9" style="animation-delay:1.35s">cellulose+</text>';
  s += '<text class="ltr fl" x="90" y="156" font-size="9" style="animation-delay:1.45s">2-8 equal</text>';
  s += '<text class="ltr fl" x="156" y="82" font-size="9" style="animation-delay:1.25s">a,c fucoxanthin</text>';
  s += '<text class="ltr fl" x="156" y="110" font-size="9" style="animation-delay:1.35s">laminarin</text>';
  s += '<text class="ltr fl" x="156" y="138" font-size="9" style="animation-delay:1.45s">cellulose+algin</text>';
  s += '<text class="ltr fl" x="156" y="156" font-size="9" style="animation-delay:1.55s">2 unequal</text>';
  s += '<text class="ltr fl" x="222" y="82" font-size="9" style="animation-delay:1.35s">a,d phycoerythrin</text>';
  s += '<text class="ltr fl" x="222" y="110" font-size="9" style="animation-delay:1.45s">floridean starch</text>';
  s += '<text class="ltr fl" x="222" y="138" font-size="9" style="animation-delay:1.55s">pectin+sulphate</text>';
  s += '<text class="ltr fl" x="222" y="156" font-size="9" style="animation-delay:1.65s">ABSENT</text>';
  s += '<text class="ltr fl" x="86" y="186" style="animation-delay:1.7s">Basis: pigment + stored food</text>';
  s += '</svg></div>';
  return s;
}
function diaPkMarchantia() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Marchantia liverwort">';
  s += diaTitle('Marchantia — Liverwort (Fig 3.2)');
  s += '<path class="dr dr-d" pathLength="100" style="animation-delay:.3s" d="M12 196 Q150 204 288 194"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.5s" d="M24 178 q40 -14 84 -6 q52 10 88 -2 q30 -8 44 4 l-4 12 q-60 12 -118 2 q-58 -10 -92 2 Z"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.7s" d="M60 182 q-4 8 -2 14 M104 186 q-2 8 2 13 M150 186 q0 8 4 12 M196 182 q3 8 5 12"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.85s" d="M118 164 q-4 -16 6 -24 q10 8 6 24"/>';
  s += '<circle class="dr dr-o" pathLength="100" style="animation-delay:1s" cx="124" cy="134" r="4"/>';
  s += '<circle class="dr dr-o" pathLength="100" style="animation-delay:1.1s" cx="134" cy="138" r="3.4"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.95s" d="M238 176 q4 -44 -2 -74"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:1.1s" d="M214 102 q22 -12 44 0 q-4 10 -14 12 q-16 4 -30 -12"/>';
  s += '<text class="ltr fl" x="12" y="120" style="animation-delay:1.25s">dorsiventral thallus</text>';
  s += '<text class="ltr fl" x="140" y="132" style="animation-delay:1.4s">gemma cup</text>';
  s += '<text class="ltr fl" x="196" y="86" style="animation-delay:1.5s">archegoniophore</text>';
  s += '<text class="ltr fl" x="230" y="212" style="animation-delay:1.6s">rhizoids</text>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:1.3s" d="M108 116 h20 M196 172 h28 M214 210 h18"/>';
  s += '</svg></div>';
  return s;
}
function diaPkMossCycle() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Moss life cycle">';
  s += diaTitle('Moss Life Cycle');
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.4s" cx="52" cy="160" r="17"/>';
  s += '<text class="ltr fl" x="38" y="164" style="animation-delay:.7s">spore</text>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.6s" d="M82 148 q18 -16 34 -4 q16 12 30 2"/>';
  s += '<text class="ltr fl" x="96" y="182" style="animation-delay:.9s">protonema</text>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.8s" d="M196 150 q4 -34 16 -52 M212 128 q-14 -4 -20 -14 M212 128 q12 -4 18 -14"/>';
  s += '<circle class="dr dr-o" pathLength="100" style="animation-delay:1.05s" cx="212" cy="94" r="4"/>';
  s += '<text class="ltr fl" x="176" y="190" style="animation-delay:1.1s">leafy gametophyte</text>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:1s" d="M232 108 q22 6 26 26 q2 16 -8 28"/>';
  s += '<ellipse class="dr dr-o" pathLength="100" style="animation-delay:1.2s" cx="248" cy="92" rx="8" ry="13"/>';
  s += '<text class="ltr fl" x="196" y="66" style="animation-delay:1.5s">sporophyte capsule</text>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:1.3s" d="M72 142 q60 -62 140 -56 M236 168 q-70 34 -150 24 M196 96 q-8 20 -8 34"/>';
  s += '<text class="ltr fl" x="120" y="56" style="animation-delay:1.6s">meiosis</text>';
  s += '<text class="ltr fl" x="128" y="204" style="animation-delay:1.7s">n → 2n → n alternation</text>';
  s += '</svg></div>';
  return s;
}
function diaPkFunaria() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Funaria and Sphagnum">';
  s += diaTitle('Funaria + Sphagnum (Fig 3.2)');
  s += '<path class="dr dr-d" pathLength="100" style="animation-delay:.3s" d="M12 196 Q150 204 288 194"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.5s" d="M84 194 q2 -40 -4 -76 M80 150 q-16 -6 -24 -18 M82 138 q14 -8 20 -20 M80 162 q-14 -2 -24 -12"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.75s" d="M80 118 q18 -10 30 -6 q-4 16 -20 20 q-10 -2 -10 -14"/>';
  s += '<ellipse class="dr dr-o" pathLength="100" style="animation-delay:.95s" cx="104" cy="124" rx="9" ry="15" transform="rotate(28 104 124)"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.65s" d="M180 194 q-2 -14 4 -26 M188 194 q4 -16 12 -26 M196 194 q8 -12 14 -22 M184 168 q-12 -4 -18 -14 M200 166 q10 -8 12 -18"/>';
  s += '<text class="ltr fl" x="118" y="104" style="animation-delay:1.3s">capsule</text>';
  s += '<text class="ltr fl" x="16" y="84" style="animation-delay:1.4s">seta</text>';
  s += '<text class="ltr fl" x="52" y="208" style="animation-delay:1.5s">Funaria</text>';
  s += '<text class="ltr fl" x="182" y="208" style="animation-delay:1.6s">Sphagnum → peat</text>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:1.2s" d="M116 122 h14 M64 88 h30"/>';
  s += '</svg></div>';
  return s;
}
function diaPkPteridoFig() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Figure 3.3 Pteridophytes">';
  s += diaTitle('Figure 3.3 — Pteridophytes (NCERT)');
  s += '<text class="ltr fl" x="18" y="48" style="animation-delay:.3s">(a) Selaginella</text>';
  s += '<text class="ltr fl" x="122" y="48" style="animation-delay:.45s">(b) Equisetum</text>';
  s += '<text class="ltr fl" x="228" y="48" style="animation-delay:.6s">(c) Fern</text>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.5s" d="M20 188 q30 -18 58 -8 q22 7 34 -6"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.65s" d="M34 182 q-6 -10 -2 -18 M56 178 q-2 -12 4 -20 M78 176 q2 -10 8 -16"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.8s" d="M112 176 q-12 -22 -4 -40 M118 140 q-12 -8 -14 -20 M116 128 q-8 -12 -6 -24"/>';
  s += '<ellipse class="dr dr-o" pathLength="100" style="animation-delay:.95s" cx="112" cy="96" rx="9" ry="16"/>';
  s += '<path class="dr dr-hetero" pathLength="100" style="animation-delay:1.05s" d="M104 88 l16 0 M104 100 l16 0 M104 112 l16 0"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.7s" d="M252 188 q-4 -40 8 -72 q12 -36 30 -52"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.9s" d="M262 140 q-14 -6 -22 -18 M266 124 q-12 -10 -16 -24 M272 108 q-10 -12 -12 -26 M282 92 q-6 -14 -6 -28"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:1.1s" d="M252 188 q-14 2 -24 -6 M248 188 q12 4 22 -2"/>';
  s += '<text class="ltr fl" x="14" y="208" style="animation-delay:1.25s">microphylls + cone</text>';
  s += '<text class="ltr fl" x="108" y="208" style="animation-delay:1.4s">jointed stem</text>';
  s += '<text class="ltr fl" x="222" y="208" style="animation-delay:1.55s">macrophyll frond</text>';
  s += '</svg></div>';
  return s;
}
function diaPkHetero() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Heterospory and seed habit">';
  s += diaTitle('Homospory vs Heterospory');
  s += '<text class="ltr fl" x="24" y="52" style="animation-delay:.4s">HOMOSPOROUS</text>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.55s" cx="52" cy="104" r="20"/>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.7s" cx="52" cy="104" r="20"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.8s" d="M76 96 h22 M98 88 v16"/>';
  s += '<text class="ltr fl" x="30" y="108" font-size="10" style="animation-delay:.9s">ek type</text>';
  s += '<text class="ltr fl" x="30" y="142" style="animation-delay:1s">spores sab same</text>';
  s += '<text class="ltr fl" x="176" y="52" style="animation-delay:.5s">HETEROSPOROUS</text>';
  s += '<circle class="dr dr-o" pathLength="100" style="animation-delay:.65s" cx="198" cy="86" r="13"/>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.8s" cx="198" cy="122" r="7"/>';
  s += '<text class="ltr fl" x="176" y="90" style="animation-delay:.95s">macro</text>';
  s += '<text class="ltr fl" x="176" y="126" style="animation-delay:1.05s">micro</text>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:1s" d="M232 84 q18 6 22 24 M232 118 q18 -2 24 -16"/>';
  s += '<path class="dr dr-d" pathLength="100" style="animation-delay:1.2s" d="M24 168 h252"/>';
  s += '<text class="ltr fl" x="66" y="196" style="animation-delay:1.45s">SEED HABIT ki shuruaat →</text>';
  s += '<text class="ltr fl" x="190" y="166" style="animation-delay:1.6s">Selaginella · Salvinia</text>';
  s += '</svg></div>';
  return s;
}
function diaPkGymnoFig() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Figure 3.4 Gymnosperms">';
  s += diaTitle('Figure 3.4 — Gymnosperms (NCERT)');
  s += '<text class="ltr fl" x="26" y="200" style="animation-delay:1.2s">(a) Cycas</text>';
  s += '<text class="ltr fl" x="124" y="200" style="animation-delay:1.35s">(b) Pinus</text>';
  s += '<text class="ltr fl" x="226" y="200" style="animation-delay:1.5s">(c) Ginkgo</text>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.4s" d="M30 178 h44 M40 178 q-4 -16 2 -28 q6 12 2 28"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.6s" d="M52 152 q-26 -6 -40 -26 q22 -4 38 12 M52 152 q26 -6 40 -26 q-22 -4 -38 12 M52 152 q0 -28 -12 -48 M52 152 q0 -28 12 -48 M52 152 v-52"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:.8s" d="M44 180 q-8 6 -14 6 M58 180 q8 6 14 6"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.5s" d="M150 186 V96 M150 128 L128 112 M150 128 L172 112 M150 108 L132 94 M150 108 L168 94 M150 96 L150 78"/>';
  s += '<ellipse class="dr dr-o" pathLength="100" style="animation-delay:1s" cx="172" cy="122" rx="7" ry="12" transform="rotate(24 172 122)"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.7s" d="M252 186 q-2 -34 4 -60 M256 126 q-18 -8 -26 -22 M256 126 q18 -6 26 -20 M256 110 q-12 -16 -10 -34 M256 110 q12 -14 12 -32"/>';
  s += '<circle class="flf pp" style="animation-delay:1.15s" cx="240" cy="96" r="4" fill="#84cc16"/><circle class="flf pp" style="animation-delay:1.25s" cx="270" cy="94" r="4" fill="#84cc16"/><circle class="flf pp" style="animation-delay:1.35s" cx="256" cy="82" r="4" fill="#84cc16"/>';
  s += '<text class="ltr fl" x="8" y="52" style="animation-delay:1.2s">coralloid roots</text>';
  s += '<text class="ltr fl" x="196" y="60" style="animation-delay:1.4s">fan leaves</text>';
  s += '</svg></div>';
  return s;
}
function diaPkCone() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Male and female cones">';
  s += diaTitle('Cones — Male / Female Strobili');
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.4s" d="M64 52 v118"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.6s" d="M64 66 q-16 6 -20 18 M64 66 q16 6 20 18 M64 88 q-18 6 -22 20 M64 88 q18 6 22 20 M64 112 q-18 6 -22 20 M64 112 q18 6 22 20 M64 136 q-16 6 -20 18 M64 136 q16 6 20 18 M64 158 q-12 6 -16 16 M64 158 q12 6 16 16"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.8s" d="M232 52 v118"/>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:1s" d="M232 70 q-20 8 -24 24 M232 70 q20 8 24 24 M232 98 q-22 8 -26 26 M232 98 q22 8 26 26 M232 128 q-20 8 -24 24 M232 128 q20 8 24 24"/>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:1.15s" cx="64" cy="42" r="8"/>';
  s += '<circle class="flf pp" style="animation-delay:1.3s" cx="64" cy="42" r="3" fill="#f59e0b"/>';
  s += '<text class="ltr fl" x="30" y="198" style="animation-delay:1.35s">male cone · pollen</text>';
  s += '<text class="ltr fl" x="196" y="198" style="animation-delay:1.5s">female cone · ovules</text>';
  s += '<text class="ltr fl" x="108" y="96" style="animation-delay:1.55s">pollen tube →</text>';
  s += '<path class="dr dr-o" pathLength="100" style="animation-delay:1.4s" d="M120 110 q22 4 34 24 q-12 2 -24 -8 q-10 -8 -10 -16"/>';
  s += '</svg></div>';
  return s;
}
function diaPkAngioFig() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Figure 3.5 Angiosperms">';
  s += diaTitle('Figure 3.5 — Angiosperms (NCERT)');
  s += '<text class="ltr fl" x="14" y="46" style="animation-delay:.3s">(a) Dicotyledon</text>';
  s += '<text class="ltr fl" x="182" y="46" style="animation-delay:.45s">(b) Monocotyledon</text>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.5s" d="M70 128 v52 M70 158 l-16 14 M70 158 l16 14 M70 170 l-10 16 M70 170 l10 16"/>';
  s += '<ellipse class="dr dr-t" pathLength="100" style="animation-delay:.7s" cx="70" cy="104" rx="26" ry="18"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.85s" d="M46 104 h48 M70 88 v32 M56 96 l28 16 M84 96 l-28 16"/>';
  s += '<g class="dr dr-o" pathLength="100" style="animation-delay:1s"><circle cx="70" cy="66" r="5"/><ellipse cx="58" cy="58" rx="7" ry="10"/><ellipse cx="82" cy="58" rx="7" ry="10"/><ellipse cx="58" cy="76" rx="7" ry="10"/><ellipse cx="82" cy="76" rx="7" ry="10"/></g>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.6s" d="M240 112 v44 M240 132 q-16 8 -24 22 M240 132 q16 8 24 22 M240 144 q-12 10 -18 24 M240 144 q12 10 18 24 M240 156 q-8 12 -12 24 M240 156 q8 12 12 24"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.8s" d="M240 112 q-18 -24 -30 -52 M240 112 q18 -22 30 -50"/>';
  s += '<path class="dr dr-t" pathLength="100" style="animation-delay:.95s" d="M228 84 l24 0 M224 72 l32 0 M220 60 l40 0"/>';
  s += '<g class="dr dr-o" pathLength="100" style="animation-delay:1.1s"><circle cx="240" cy="66" r="5"/><ellipse cx="228" cy="56" rx="8" ry="11"/><ellipse cx="252" cy="56" rx="8" ry="11"/><ellipse cx="240" cy="46" rx="8" ry="11"/></g>';
  s += '<text class="ltr fl" x="18" y="206" style="animation-delay:1.3s">tap root · net veins</text>';
  s += '<text class="ltr fl" x="176" y="206" style="animation-delay:1.45s">fibrous · parallel veins</text>';
  s += '</svg></div>';
  return s;
}
function diaPkLifeCycle() {
  var s = '<div class="lw3-dia"><svg viewBox="0 0 300 216" role="img" aria-label="Life cycle patterns">';
  s += diaTitle('Life Cycle Patterns');
  s += '<text class="ltr fl" x="14" y="48" style="animation-delay:.3s">HAPLONTIC</text>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.5s" cx="52" cy="96" r="26"/>';
  s += '<text class="ltr fl" x="42" y="100" style="animation-delay:.75s">n</text>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:.8s" d="M52 124 v14 M46 134 h12"/>';
  s += '<circle class="dr dr-o" pathLength="100" style="animation-delay:.9s" cx="52" cy="152" r="8"/>';
  s += '<text class="ltr fl" x="46" y="156" style="animation-delay:1.05s">2n</text>';
  s += '<text class="ltr fl" x="10" y="186" font-size="10" style="animation-delay:1.2s">Volvox · Spirogyra</text>';
  s += '<text class="ltr fl" x="118" y="48" style="animation-delay:.45s">HAPLO-DIPLONTIC</text>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:.6s" cx="132" cy="84" r="17"/>';
  s += '<circle class="dr dr-o" pathLength="100" style="animation-delay:.75s" cx="132" cy="138" r="17"/>';
  s += '<text class="ltr fl" x="126" y="88" style="animation-delay:.9s">n</text>';
  s += '<text class="ltr fl" x="122" y="142" style="animation-delay:1.05s">2n</text>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:1s" d="M140 100 v24 M146 100 l-6 10 M146 124 l-6 -10 M124 100 v24 M118 100 l6 10 M118 124 l6 -10"/>';
  s += '<text class="ltr fl" x="104" y="186" font-size="10" style="animation-delay:1.3s">Bryophyta · Pteridophyta</text>';
  s += '<text class="ltr fl" x="222" y="48" style="animation-delay:.6s">DIPLONTIC</text>';
  s += '<circle class="dr dr-o" pathLength="100" style="animation-delay:.7s" cx="252" cy="104" r="26"/>';
  s += '<text class="ltr fl" x="242" y="108" style="animation-delay:.95s">2n</text>';
  s += '<path class="dr dr-d thin" pathLength="100" style="animation-delay:1.05s" d="M252 132 v12"/>';
  s += '<circle class="dr dr-t" pathLength="100" style="animation-delay:1.15s" cx="252" cy="156" r="9"/>';
  s += '<text class="ltr fl" x="246" y="160" style="animation-delay:1.3s">n</text>';
  s += '<text class="ltr fl" x="206" y="186" font-size="10" style="animation-delay:1.4s">Fucus · Gymno · Angio</text>';
  s += '<text class="ltr fl" x="92" y="210" style="animation-delay:1.6s">meiosis kahan? — yehi pattern hai</text>';
  s += '</svg></div>';
  return s;
}
var DUR_PK = [85.1, 82.4, 64.7, 66.8, 89.4, 66.2, 85.4, 86.8, 67.4, 63.7, 88.0, 94.6];
var LECTURE_PK = {"id": "plant-kingdom-v1", "title": "Plant Kingdom", "sub": "Biology · Class XI · Chapter 3 · NCERT + NEET PYQ", "scenes": [{"t": "Plant Kingdom — Paanch Groups Ka Safar", "dur": 85.1, "cues": [0.0, 0.105, 0.204, 0.322, 0.447, 0.6, 0.746, 0.873], "lines": ["Pichhle chapter mein Whittaker ke five kingdoms padhe the. Is chapter mein sirf Plantae — Plant Kingdom — ke andar ki classification detail mein dekhenge.", "Ek bada change: Fungi aur cell-wall wale Monera-Protista ab Plantae se bahar hain. Cyanobacteria, yaani blue-green algae, ab algae nahi mane jate.", "Plantae ke paanch groups hain — Algae, Bryophytes, Pteridophytes, Gymnosperms aur Angiosperms. Simple algae se phool wale angiosperms tak ka poora safar isi chapter mein hai.", "Pehle systems sirf upar ke morphological characters dekhte the — habit, colour, leaves ka number-shape. Kuch vegetative characters par, kuch Linnaeus ki tarah androecium par based the.", "Aise systems artificial the — few characters par bane hone se closely related species alag ho jati thi, aur vegetative-sexual characters ko equal weight milta tha. Jabki vegetative characters environment se jaldi badalte hain.", "Iske opposite natural systems aaye — natural affinities par based, internal features ke saath: ultrastructure, anatomy, embryology, phytochemistry. Flowering plants ke liye Bentham aur Hooker ka system mashhoor hai.", "Aaj phylogenetic systems acceptable hain, jo evolutionary relationships par based hain — same taxa ka ek common ancestor hota hai. Fossil evidence na ho to kai dusre sources use hote hain.", "Numerical taxonomy computer se saare characters ko codes dekar process karti hai. Cytotaxonomy chromosome number-structure-behaviour par, chemotaxonomy chemical constituents par based hai."], "diagram": {"at": 0.18, "html": diaPkRoadmap(), "cap": "Plant Kingdom ke 5 groups — simple se advanced"}, "points": ["**Whittaker (1969)** — Five Kingdoms: Monera, Protista, Fungi, Animalia, Plantae", "Is chapter mein sirf **Kingdom Plantae** ki internal classification", "**Fungi** aur cell-wall wale **Monera-Protista** ab Plantae se **bahar**", "**Cyanobacteria (blue-green algae) ab 'algae' nahi** mane jate", "Plantae ke 5 groups: **Algae, Bryophytes, Pteridophytes, Gymnosperms, Angiosperms**", "Angiosperms ki classification se systems ke **concerns** samajhne ko milte hain", "Sabse pehle systems: sirf **gross morphological characters** — habit, colour, leaf number/shape", "Linnaeus ka system **androecium structure** par based tha", "Artificial systems: **few characters** → closely related species alag ho jati thi", "Artificial flaw 2: vegetative = sexual ko **equal weightage**; vegetative characters environment se jaldi badalte hain", "**Natural systems**: natural affinities + external **aur internal** features (ultrastructure, anatomy, embryology, phytochemistry)", "Flowering plants ke liye natural system: **George Bentham & Joseph Dalton Hooker**", "**Phylogenetic systems** aaj acceptable — evolutionary relationships, same taxa = **common ancestor**", "Fossil evidence na ho to classification **kai dusre sources** se resolve hoti hai", "**Numerical taxonomy**: computer se saare observable characters ko codes, har character ko **equal importance**, hundreds of characters", "**Cytotaxonomy**: chromosome number, structure, behaviour · **Chemotaxonomy**: chemical constituents par based"]}, {"t": "Algae — Sabse Simple Paudhe", "dur": 82.4, "cues": [0.0, 0.135, 0.295, 0.414, 0.514, 0.636, 0.788, 0.861], "lines": ["Algae chlorophyll wale, simple, thalloid aur autotrophic jeev hain. Yeh largely aquatic hote hain — fresh water mein bhi aur samundar mein bhi. Kuch moist stones, soil aur wood par bhi milte hain.", "Kuch algae fungi ke saath lichen mein rehte hain, aur kuch animals ke saath bhi — jaise sloth bear par. Inka form aur size bahut variable hai — Volvox jaise colonial forms se lekar Ulothrix aur Spirogyra jaise filamentous forms tak.", "Kuch marine forms, jaise kelps, massive plant bodies banate hain. Ab reproduction dekhte hain — algae vegetative, asexual aur sexual, teeno methods se reproduce karte hain.", "Vegetative reproduction fragmentation se hota hai. Har fragment ek naye thallus mein develop ho jata hai — matlab tukda toota, naya paudha bana.", "Asexual reproduction different types ke spores se hota hai, jismein sabse common zoospores hain. Yeh flagellated aur motile hote hain, aur germinate hokar naye plants dete hain.", "Sexual reproduction mein do gametes fuse hote hain. Jab dono gametes flagellated aur same size ke hon — jaise Ulothrix mein — ya non-flagellated par same size ke hon — jaise Spirogyra mein — toh use isogamous kehte hain.", "Jab dono gametes size mein dissimilar hon, jaise Eudorina ki species mein, toh use anisogamous kehte hain.", "Aur jab ek bada, non-motile female gamete aur ek chhota, motile male gamete fuse hon, toh woh oogamous hota hai — Volvox aur Fucus iske examples hain. Ab teeno classes ke examples Figure 3.1 mein dekho."], "diagram": {"at": 0.25, "html": diaPkAlgaeFig(), "cap": "Figure 3.1 Algae — NCERT ke teen panels"}, "points": ["Algae = **chlorophyll-bearing, simple, thalloid, autotrophic**, largely aquatic", "Habitats: fresh water, marine, **moist stones, soil, wood**", "Association: **fungi ke saath lichen** mein, animals par (sloth bear)", "Size/form variable: **Volvox** (colonial) → **Ulothrix, Spirogyra** (filamentous) — Fig 3.1", "Kuch marine forms (**kelps**) massive plant bodies banate hain", "Reproduction ke 3 methods: **vegetative, asexual, sexual**", "Vegetative = **fragmentation**; har fragment → naya thallus", "Asexual = different spores; sabse common **zoospores** — flagellated, motile, germinate → new plant", "**Isogamous**: same size gametes — flagellated (Ulothrix) ya non-flagellated (Spirogyra)", "**Anisogamous**: dissimilar size (species of **Eudorina**)", "**Oogamous**: bada non-motile female + chhota motile male (**Volvox, Fucus**)"]}, {"t": "Algae Ke Fayde Aur Classification Ka Basis", "dur": 64.7, "cues": [0.0, 0.129, 0.316, 0.417, 0.569, 0.685, 0.798], "lines": ["Algae insaan ke liye bahut useful hain. Earth par total carbon dioxide fixation ka kam se kam aadha hissa algae photosynthesis ke through karte hain.", "Photosynthetic hone ki wajah se yeh apne immediate environment mein dissolved oxygen ka level badhate hain. Yeh energy-rich compounds ke primary producers hain — saare aquatic animals ke food cycles ki basis yehi hain.", "Porphyra, Laminaria aur Sargassum jaisi kai species un 70 marine algae mein hain jo food ke roop mein use hoti hain.", "Kuch marine brown aur red algae badi matra mein hydrocolloids banate hain — water holding substances. Brown algae se algin aur red algae se carrageen commercially use hota hai.", "Gelidium aur Gracilaria se agar milta hai, jo microbes ko grow karne mein aur ice-creams aur jellies ki preparations mein use hota hai.", "Chlorella ek unicellular alga hai jo proteins mein rich hai — ise space travellers bhi food supplement ke roop mein use karte hain.", "Ab classification ka basis: algae ko teen main classes mein baanta gaya hai — Chlorophyceae, Phaeophyceae aur Rhodophyceae. Basis hai pigmentation ka type aur stored food ka type. Agle teen scenes mein ek-ek class detail mein dekhenge."], "diagram": {"at": 0.2, "html": diaPkEco(), "cap": "Algae ke economic fayde — NCERT"}, "poll": {"at": 0.6, "pre": 2, "ans": 1, "src": "NCERT Table 3.1 · Concept check", "q": "Brown algae mein stored food kis form mein store hota hai?", "opts": ["A) Starch (pyrenoids mein)", "B) Laminarin ya mannitol", "C) Floridean starch", "D) Oil droplets"], "why": "<b>Sahi jawab: B.</b> Brown algae (Phaeophyceae) mein food laminarin ya mannitol ke roop mein store hota hai. Starch green algae mein pyrenoids mein, aur floridean starch red algae mein hota hai — Table 3.1 NEET favourite hai!"}, "points": ["**Kam se kam aadha** total CO2 fixation algae se", "Algae **dissolved oxygen** level immediate environment mein badhate hain", "**Primary producers** of energy-rich compounds — aquatic food cycles ki basis", "**70 species** of marine algae used as food (Porphyra, Laminaria, Sargassum)", "**Hydrocolloids** = water holding substances; brown se **algin**, red se **carrageen** — commercial use", "**Agar**: Gelidium + Gracilaria se; microbes grow karne mein + ice-cream/jelly preparations mein", "**Chlorella**: unicellular, protein-rich — **space travellers** ka food supplement", "Classification basis: **pigment type + stored food type**", "3 classes: **Chlorophyceae, Phaeophyceae, Rhodophyceae**"]}, {"t": "Chlorophyceae — Hari Bhari Green Algae", "dur": 66.8, "cues": [0.0, 0.109, 0.239, 0.339, 0.531, 0.61, 0.766, 0.89], "lines": ["Chlorophyceae ke members ko commonly green algae kaha jata hai. Inka plant body unicellular, colonial ya filamentous ho sakta hai.", "Yeh usually grass green dikhte hain kyunki inmein chlorophyll a aur b pigments dominant hote hain. Pigments definite chloroplasts mein localized hote hain.", "Chloroplasts alag-alag species mein discoid, plate-like, reticulate, cup-shaped, spiral ya ribbon-shaped ho sakte hain.", "Zyadatar members mein ek ya zyada storage bodies hoti hain jinko pyrenoids kehte hain — yeh chloroplasts ke andar located hote hain, aur protein ke alawa starch rakhte hain. Kuch algae oil droplets mein bhi food store karte hain.", "Green algae ki cell wall rigid hoti hai — inner layer cellulose ki aur outer layer pectose ki.", "Vegetative reproduction usually fragmentation se, ya different types ke spores banne se hota hai. Asexual reproduction flagellated zoospores se hota hai, jo zoosporangia mein bante hain.", "Sexual reproduction mein sex cells ke type aur formation mein kaafi variation hota hai — yeh isogamous, anisogamous ya oogamous, teeno ho sakta hai.", "Commonly milne wale green algae hain — Chlamydomonas, Volvox, Ulothrix, Spirogyra aur Chara. Yeh Figure 3.1a mein dikhaye gaye hain."], "diagram": {"at": 0.18, "html": diaPkGreen(), "cap": "Green algae ke forms — Chlamydomonas, Volvox, Spirogyra"}, "points": ["Common name: **green algae**", "Plant body: **unicellular, colonial ya filamentous**", "Grass green — dominance of **chlorophyll a aur b**", "Pigments **definite chloroplasts** mein localized", "Chloroplast shapes: discoid, plate-like, reticulate, **cup-shaped, spiral, ribbon-shaped**", "**Pyrenoids**: 1 ya zyada storage bodies chloroplasts mein; **protein + starch** contain karte hain", "Kuch algae food **oil droplets** mein bhi store karte hain", "Cell wall rigid: inner **cellulose**, outer **pectose**", "Vegetative: **fragmentation** ya different spores", "Asexual: **flagellated zoospores**, zoosporangia mein bante hain", "Sexual: **isogamous, anisogamous ya oogamous** — kaafi variation", "Examples (Fig 3.1a): **Chlamydomonas, Volvox, Ulothrix, Spirogyra, Chara**"]}, {"t": "Phaeophyceae — Samundar Ki Brown Algae", "dur": 89.4, "cues": [0.0, 0.089, 0.198, 0.329, 0.453, 0.607, 0.762, 0.921], "lines": ["Phaeophyceae, yaani brown algae, primarily marine habitats mein milte hain. Inmein size aur form ki great variation hoti hai.", "Yeh simple branched filamentous forms jaise Ectocarpus se lekar profusely branched kelps tak hote hain — kelps ki height 100 metres tak pahunch sakti hai.", "Inmein chlorophyll a aur c, carotenoids aur xanthophylls hote hain. Xanthophyll pigment fucoxanthin ki matra par inka colour olive green se lekar brown ke kai shades mein vary karta hai.", "Food complex carbohydrates ki form mein store hota hai — laminarin ya mannitol. Vegetative cells ki wall cellulosic hoti hai, jiske bahar algin ki gelatinous coating hoti hai.", "Protoplast mein plastids ke alawa centrally located vacuole aur nucleus hota hai. Plant body substratum se holdfast dwara attached hoti hai, aur ismein stalk — stipe — aur leaf-like photosynthetic organ frond hota hai.", "Vegetative reproduction fragmentation se hota hai. Asexual reproduction zyadatar brown algae mein biflagellate zoospores se hota hai — yeh pear-shaped hote hain aur inke do unequal laterally attached flagella hote hain.", "Sexual reproduction isogamous, anisogamous ya oogamous ho sakta hai. Gametes ka union water mein hota hai, ya oogamous species mein oogonium ke andar. Gametes pyriform hote hain aur do laterally attached flagella rakhte hain.", "Common forms hain — Ectocarpus, Dictyota, Laminaria, Sargassum aur Fucus, jo Figure 3.1b mein dikhaye gaye hain."], "diagram": {"at": 0.18, "html": diaPkBrown(), "cap": "Brown algae — kelp ki body: holdfast-stipe-frond"}, "points": ["Common name: **brown algae**; primarily **marine** habitats", "Size/form: simple branched filamentous (**Ectocarpus**) → profusely branched **kelps**", "Kelps ki height **100 metres** tak", "Pigments: **chlorophyll a, c, carotenoids, xanthophylls**", "Colour olive-green → brown shades: **fucoxanthin** ki matra par depend", "Stored food: **laminarin ya mannitol** (complex carbohydrates)", "Wall: **cellulosic** + bahar **algin** ki gelatinous coating", "Protoplast: plastids + **central vacuole** + nucleus", "Body parts: **holdfast** (attachment), **stipe** (stalk), **frond** (leaf-like photosynthetic)", "Vegetative: **fragmentation**", "Asexual: **biflagellate zoospores** — pear-shaped, **2 unequal lateral flagella**", "Sexual: iso/aniso/oogamous; union **water mein ya oogonium mein**; gametes **pyriform**, 2 lateral flagella", "Examples (Fig 3.1b): **Ectocarpus, Dictyota, Laminaria, Sargassum, Fucus**"]}, {"t": "Rhodophyceae — Gehre Paani Ki Red Algae", "dur": 66.2, "cues": [0.0, 0.109, 0.301, 0.4, 0.507, 0.605, 0.81], "lines": ["Rhodophyceae ke members ko red algae kaha jata hai, kyunki inke body mein red pigment r-phycoerythrin predominate karta hai.", "Zyadatar red algae marine hain, aur warmer areas mein inki concentrations zyada milti hain. Yeh well-lighted surface regions mein bhi milte hain aur great depths mein bhi, jahan relatively kam light penetrate karti hai.", "Zyadatar red algae ke red thalli multicellular hote hain, aur kuch mein complex body organisation bhi milta hai.", "Inmein food floridean starch ki form mein store hota hai, jo structure mein amylopectin aur glycogen ke bahut similar hai.", "Red algae mein flagella absent hote hain. Cell wall cellulose, pectin aur polysulphate esters ki bani hoti hai.", "Yeh usually vegetative reproduction fragmentation se karte hain, asexually non-motile spores se, aur sexually non-motile gametes se. Sexual reproduction oogamous hota hai, aur complex post-fertilisation developments ke saath hota hai.", "Common members hain — Polysiphonia, Porphyra, Gracilaria aur Gelidium. Porphyra Figure 3.1c mein dikhaya gaya hai. Ab teeno classes ki Table 3.1 se ek saath comparison dekh lo — pigment, stored food, wall aur flagella."], "diagram": {"at": 0.3, "html": diaPkRedTable(), "cap": "Table 3.1 — teeno algae classes ki comparison"}, "points": ["Common name: **red algae** — predominance of **r-phycoerythrin**", "**Majority marine**, warmer areas mein greater concentrations", "Well-lighted regions **surface ke paas** bhi, aur **great depths** mein bhi (kam light penetrate)", "Red thalli zyadatar **multicellular**; kuch mein **complex body organisation**", "Stored food: **floridean starch** — structure mein **amylopectin aur glycogen** ke similar", "Vegetative: **fragmentation**", "Asexual: **non-motile spores**", "Sexual: **non-motile gametes**, **oogamous** + complex post-fertilisation developments", "Wall: cellulose, pectin, **poly sulphate esters** · **Flagella absent** (Table 3.1)", "Examples (Fig 3.1c): **Polysiphonia, Porphyra, Gracilaria, Gelidium**"]}, {"t": "Bryophytes — Pedon Ke Amphibians", "dur": 85.4, "cues": [0.0, 0.09, 0.22, 0.295, 0.451, 0.518, 0.68, 0.85], "lines": ["Bryophytes mein mosses aur liverworts aate hain — moist shaded areas mein common, khaas kar pahadon mein. Figure 3.2 dekho.", "Inhe plant kingdom ke amphibians kehte hain: soil par reh sakte hain, lekin sexual reproduction ke liye water par dependent hain. Yeh damp, humid, shaded jagah pasand karte hain.", "Yeh bare rocks aur soil par plant succession ke pioneers hain. Body algae se zyada differentiated hai.", "Body thallus-like hai — prostrate ya erect — rhizoids se attached. Rhizoids unicellular ya multicellular hote hain. True roots, stem, leaves nahi hote, lekin root-like, leaf-like, stem-like structures ho sakte hain.", "Main body haploid gametophyte hai — gametes banata hai. Sex organs multicellular hote hain.", "Male organ antheridium biflagellate antherozoids deta hai. Female organ archegonium flask-shaped hai, ek single egg deta hai. Antherozoids paani mein tair kar archegonium tak jate hain — egg se fuse hokar zygote banta hai.", "Zygote turant meiosis nahi karta — multicellular sporophyte banata hai, jo gametophyte se attached rehta hai aur usi se nourishment leta hai. Sporophyte ki kuch cells meiosis se haploid spores banati hain, jo gametophyte banate hain.", "Liverworts moist shady habitats mein milte hain — stream banks, marshy ground, pedon ki bark. Example Marchantia: dorsiventral thallus, substrate se closely appressed, do rows mein tiny leaf-like appendages."], "diagram": {"at": 0.3, "html": diaPkMarchantia(), "cap": "Marchantia — dorsiventral thallus aur gemma cup (Fig 3.2)"}, "points": ["Bryophytes = **mosses + liverworts**, moist shaded areas in hills (Fig 3.2)", "**Amphibians of plant kingdom**: soil par reh sakte hain, **sexual reproduction ke liye water dependent**", "Damp, humid, shaded localities; **plant succession on bare rocks/soil** mein important role", "Body algae se **more differentiated**; **thallus-like, prostrate ya erect**", "Attachment: **unicellular ya multicellular rhizoids**", "**True roots, stem, leaves nahi** — root-like/leaf-like/stem-like structures ho sakte hain", "Main body **haploid gametophyte** — gametes produce karta hai", "Sex organs **multicellular**: male **antheridium** → **biflagellate antherozoids**; female **archegonium** flask-shaped → **single egg**", "Antherozoids water mein release → archegonium contact → egg fusion → **zygote**", "Zygote **turant reduction division nahi** karta → **multicellular sporophyte**", "Sporophyte **free-living nahi** — gametophyte se attached, nourishment usi se", "Sporophyte ki kuch cells **meiosis** → haploid spores → germinate → gametophyte", "**Liverworts**: moist shady — stream banks, marshy ground, damp soil, bark, deep woods", "Liverwort body **thalloid** (e.g. **Marchantia**); thallus **dorsiventral**, substrate se closely appressed", "Leafy members: **tiny leaf-like appendages two rows** mein stem-like structures par"]}, {"t": "Mosses — Protonema Se Peat Tak", "dur": 86.8, "cues": [0.0, 0.14, 0.249, 0.353, 0.491, 0.599, 0.736, 0.786, 0.879], "lines": ["Liverworts mein asexual reproduction fragmentation se, ya gemmae se hota hai. Gemmae green multicellular buds hain jo thalli par gemma cups mein bante hain — detach hokar naye plant banate hain.", "Sporophyte foot, seta aur capsule mein differentiated hota hai. Meiosis ke baad capsule mein spores bante hain, jo free-living gametophytes dete hain.", "Moss mein predominant stage gametophyte hai, jiske do stages hain. Pehla protonema — spore se directly, creeping, green, branched, filamentous.", "Dusra leafy stage secondary protonema se lateral bud ke roop mein banta hai — upright slender axes, spirally arranged leaves, multicellular branched rhizoids. Yehi sex organs bear karta hai.", "Vegetative reproduction fragmentation aur secondary protonema mein budding se hota hai. Antheridia aur archegonia leafy shoots ke apex par bante hain.", "Fertilisation ke baad zygote sporophyte banata hai — foot, seta, capsule. Moss ka sporophyte liverwort se zyada elaborate hota hai, aur spores ke dispersal ka elaborate mechanism hota hai.", "Common mosses: Funaria, Polytrichum aur Sphagnum — Figure 3.2c, 3.2d.", "Kuch mosses mammals-birds ko food dete hain. Sphagnum ka peat fuel aur packing mein use hota hai — paani hold karne ki wajah se.", "Mosses lichens ke saath pehle rocks colonise karte hain. Rocks decompose hokar substrate higher plants ke liye ready hota hai, aur dense mats se soil erosion rukta hai."], "diagram": {"at": 0.22, "html": diaPkMossCycle(), "cap": "Moss life cycle — protonema se capsule tak"}, "diagram2": {"at": 0.72, "html": diaPkFunaria(), "cap": "Funaria aur Sphagnum — peat moss (Fig 3.2)"}, "points": ["**Gemmae**: green, multicellular, asexual buds — **gemma cups** (receptacles) mein thalli par develop", "Gemmae detach → germinate → **new individuals**", "Sexual organs **same ya different thalli** par (liverworts)", "Sporophyte differentiated: **foot, seta, capsule**; meiosis → spores capsule mein → free-living gametophytes", "Moss predominant stage = **gametophyte**, 2 stages", "**Protonema**: spore se directly; creeping, green, branched, frequently **filamentous**", "**Leafy stage**: secondary protonema se lateral bud; upright slender axes, **spirally arranged leaves**", "Attachment: **multicellular branched rhizoids**; yehi stage **sex organs** bear karta hai", "Vegetative (mosses): **fragmentation + budding** in secondary protonema", "Antheridia + archegonia **apex of leafy shoots** par", "Zygote → sporophyte (foot, seta, capsule); moss sporophyte **liverworts se zyada elaborate**", "Spores **meiosis ke baad** capsule mein; **elaborate spore dispersal mechanism**", "Examples: **Funaria, Polytrichum, Sphagnum** (Fig 3.2)", "Mosses food dete hain **herbaceous mammals, birds** ko; **Sphagnum → peat**: fuel + packing material (water holding capacity)", "Mosses + lichens = **first colonisers of rocks**; rocks decompose → substrate higher plants ke liye ready", "Dense mats → falling rain impact kam, **soil erosion prevent**"]}, {"t": "Pteridophytes — Pehle Vascular Paudhe", "dur": 67.4, "cues": [0.0, 0.101, 0.259, 0.374, 0.51, 0.635, 0.738, 0.858], "lines": ["Pteridophytes mein horsetails aur ferns aate hain. Yeh medicinal uses, soil-binding aur ornamental growth ke liye mashhoor hain.", "Evolutionarily yeh pehle terrestrial plants hain jinmein vascular tissues — xylem aur phloem — hote hain. Yeh cool, damp, shady places pasand karte hain, kuch sandy soil mein bhi flourish karte hain.", "Bryophytes mein gametophyte dominant tha, lekin pteridophytes mein main body sporophyte hai — true root, stem, leaves ke saath. Figure 3.3 dekho.", "Leaves chhote microphylls ho sakte hain, jaise Selaginella mein, ya bade macrophylls, jaise ferns mein. Sporophytes sporangia bear karte hain, jo sporophylls par hote hain.", "Kuch mein sporophylls compact strobili ya cones banate hain — Selaginella aur Equisetum mein. Sporangia mein spore mother cells meiosis se spores banate hain.", "Yeh spores germinate hokar chhote, multicellular, free-living, mostly photosynthetic thalloid gametophytes dete hain — prothallus.", "Prothallus ko cool, damp, shady jagah chahiye, aur fertilisation ke liye paani bhi. Isiliye pteridophytes ka spread limited hai — narrow regions tak hi.", "Gametophytes par antheridia aur archegonia hote hain. Antherozoids ko archegonium tak pahunchane ke liye water chahiye. Fusion se zygote banta hai, jo dominant sporophyte deta hai."], "diagram": {"at": 0.2, "html": diaPkPteridoFig(), "cap": "Figure 3.3 Pteridophytes — Selaginella, Equisetum, Fern"}, "points": ["Pteridophytes = **horsetails + ferns** (Fig 3.3)", "Uses: **medicinal**, **soil-binders**, ornamentals ke roop mein grow", "Evolutionarily **first terrestrial plants with vascular tissues — xylem aur phloem** (tissues detail Chapter 6 mein)", "Habitat: **cool, damp, shady** places; kuch **sandy-soil** mein bhi flourish", "Bryophytes mein dominant = **gametophytic body**; pteridophytes mein main body = **sporophyte**", "Sporophyte differentiated into **true root, stem, leaves** — well-differentiated vascular tissues ke saath", "Leaves: **microphylls** (small, Selaginella) ya **macrophylls** (large, ferns)", "Sporangia **sporophylls** (leaf-like appendages) par subtended", "Sporophylls compact **strobili/cones** bana sakte hain — **Selaginella, Equisetum**", "Sporangia: spore mother cells mein **meiosis** → spores", "Spores → **prothallus**: inconspicuous, small, multicellular, **free-living, mostly photosynthetic thalloid** gametophyte", "Prothallus ko **cool, damp, shady** chahiye — isiliye spread **limited, narrow geographical regions** tak", "Gametophytes: **antheridia + archegonia**; antherozoids transfer ke liye **water required**", "Fusion → zygote → **multicellular well-differentiated sporophyte** = dominant phase"]}, {"t": "Heterospory — Seed Habit Ki Shuruaat", "dur": 63.7, "cues": [0.0, 0.099, 0.259, 0.427, 0.584, 0.69, 0.824], "lines": ["Zyadatar pteridophytes mein saare spores similar kinds ke hote hain — aise plants homosporous kehlate hain.", "Lekin kuch genera, jaise Selaginella aur Salvinia, do kinds ke spores banate hain — macro spores, matlab bade, aur micro spores, matlab chhote. Yeh heterosporous hote hain.", "Megaspores se female gametophytes aur microspores se male gametophytes bante hain. Female gametophytes in plants mein parent sporophytes par variable periods tak retained rehte hain.", "Zygotes ka young embryos mein development female gametophytes ke andar hi hota hai. Yeh event seed habit ka precursor hai — evolution ka ek important step mana jata hai.", "Pteridophytes ko chaar classes mein further classify kiya gaya hai. Pehli class hai Psilopsida — example Psilotum.", "Dusri class Lycopsida hai — Selaginella aur Lycopodium. Teesri Sphenopsida — Equisetum. Aur chauthi Pteropsida — Dryopteris, Pteris aur Adiantum.", "Exam trick yaad rakho: homosporous mein spores ek hi type ke — jaise zyadatar ferns. Heterosporous mein macro aur micro — Selaginella, Salvinia. Yehi heterospory aage seed habit ki neev bani."], "diagram": {"at": 0.25, "html": diaPkHetero(), "cap": "Homospory vs heterospory — seed habit ki neev"}, "points": ["**Homosporous**: saare spores **similar kinds** (majority pteridophytes)", "**Heterosporous**: **macro (large) + micro (small)** spores — **Selaginella, Salvinia**", "Megaspores → **female gametophytes**; microspores → **male gametophytes**", "Female gametophytes **parent sporophytes par retained** (variable periods)", "Zygote → young embryo **female gametophyte ke andar**", "Yeh event **precursor to seed habit** — important step in evolution", "4 classes: **Psilopsida (Psilotum)**, **Lycopsida (Selaginella, Lycopodium)**, **Sphenopsida (Equisetum)**, **Pteropsida (Dryopteris, Pteris, Adiantum)**"]}, {"t": "Gymnosperms — Nange Beej Wale Paudhe", "dur": 88.0, "cues": [0.0, 0.103, 0.181, 0.289, 0.391, 0.499, 0.595, 0.734, 0.869], "lines": ["Gymnosperms matlab naked seeds. Ovules ovary wall mein enclosed nahi hote — fertilisation se pehle bhi exposed, baad mein bhi. Seeds naked hote hain.", "Yeh medium aur tall trees aur shrubs hain — Figure 3.4. Sequoia, giant redwood, sabse unche pedon mein se ek hai.", "Roots generally tap roots hain. Pinus mein fungal association hai — mycorrhiza. Cycas mein coralloid roots nitrogen-fixing cyanobacteria ke saath rehti hain.", "Stems unbranched, jaise Cycas, ya branched, jaise Pinus aur Cedrus. Leaves simple ya compound; Cycas ke pinnate leaves kuch saal persist karte hain.", "Leaves extremes ke liye adapted hain: conifers ke needle-like leaves surface area kam karte hain, thick cuticle aur sunken stomata water loss kam karte hain.", "Gymnosperms heterosporous hain. Spores sporangia mein bante hain, jo sporophylls par spirally arranged hokar cones — strobili — banate hain.", "Male cones ke microsporophylls se pollen grain banta hai — bahut reduced male gametophyte. Female cones megasporophylls par ovules rakhte hain. Pinus mein dono ek hi tree par, Cycas mein alag trees par.", "Megaspore mother cell nucellus se banti hai — nucellus envelopes ke saath ovule. Meiosis se chaar megaspores bante hain; ek andar hi female gametophyte banata hai, jismein kai archegonia hote hain.", "Gametophytes free-living nahi — sporangia mein hi rehte hain. Pollen hawa se ovule tak jata hai, pollen tube archegonia ke paas male gametes discharge karta hai. Ovule seed banta hai — naked."], "diagram": {"at": 0.15, "html": diaPkGymnoFig(), "cap": "Figure 3.4 Gymnosperms — Cycas, Pinus, Ginkgo"}, "diagram2": {"at": 0.62, "html": diaPkCone(), "cap": "Male/female cones aur pollen tube"}, "poll": {"at": 0.62, "pre": 2, "ans": 1, "src": "NCERT · Gymnosperms", "q": "Pinus mein male aur female cones kahan hote hain?", "opts": ["A) Hamesha alag-alag trees par", "B) Ek hi tree (monoecious) par", "C) Sirf female cones hote hain", "D) Pinus mein cones hote hi nahi"], "why": "<b>Sahi jawab: B.</b> Pinus mein male aur female cones ek hi tree par hote hain (monoecious), jabki Cycas mein male cones aur megasporophylls different trees par borne hote hain (dioecious)."}, "points": ["**Gymnos** = naked, **sperma** = seeds; ovules **ovary wall se enclosed nahi**, fertilisation se pehle aur baad dono exposed", "Seeds post-fertilisation **naked (not covered)**", "Medium/tall trees aur shrubs (Fig 3.4); **Sequoia** (giant redwood) one of tallest species", "Roots generally **tap roots**; **Pinus** mein **mycorrhiza** (fungal association); **Cycas** mein **coralloid roots** + N2-fixing cyanobacteria", "Stems: **unbranched (Cycas)** ya **branched (Pinus, Cedrus)**", "Leaves simple/compound; **Cycas pinnate leaves** kuch saal persist", "Leaves extremes (temperature, humidity, wind) ke liye adapted; conifers ke **needle-like leaves** → surface area kam", "**Thick cuticle + sunken stomata** → water loss reduce", "**Heterosporous**: haploid microspores + megaspores; sporangia **sporophylls** par spirally arranged → **strobili/cones**", "Male strobili: microsporophylls + microsporangia; microspore → **pollen grain** (highly reduced, limited cells), development microsporangia mein", "Female cones: megasporophylls + ovules; **Pinus** same tree par dono cones, **Cycas** different trees par (dioecious)", "Megaspore mother cell **nucellus** ki cell se; nucellus + envelopes = **ovule**; MMC meiosis → **4 megaspores**", "Ek megaspore → multicellular **female gametophyte** with **2+ archegonia**, megasporangium mein retained", "Male/female gametophytes **free-living nahi** — sporangia mein sporophytes par retained (bryophyte/pteridophyte ke opposite)", "Pollen air currents se ovule opening tak; **pollen tube** → archegonia mouth par discharge", "Fertilisation → zygote = **embryo**, ovules = **seeds (not covered)**"]}, {"t": "Angiosperms Aur Life Cycle Patterns — Full Recap", "dur": 94.6, "cues": [0.0, 0.11, 0.197, 0.305, 0.37, 0.478, 0.577, 0.667, 0.788, 0.882], "lines": ["Angiosperms, yaani flowering plants, gymnosperms se alag hain kyunki inmein pollen grains aur ovules specialised structures — flowers — mein develop hote hain.", "Inmein seeds fruits ke andar enclosed hote hain. Yeh exceptionally large group hai, jo wide range of habitats mein milta hai.", "Size range dekho: sabse chhote Wolffia se lekar 100 metres se unche Eucalyptus tak. Yeh food, fodder, fuel, medicines aur kai commercial products dete hain.", "Angiosperms do classes mein divided hain — dicotyledons aur monocotyledons. Figure 3.5 dekho.", "Ab life-cycle patterns dekho: meiosis kab-kahan hota hai, yehi har group ko alag karta hai. Haplontic mein sirf zygote diploid hota hai — Volvox, Spirogyra.", "Bryophytes mein gametophyte dominant, sporophyte dependent. Pteridophytes mein sporophyte dominant. Gymnosperms-angiosperms mein diplontic hai.", "Archegonia teen groups bear karte hain — bryophytes, pteridophytes, gymnosperms. Bada trap: angiosperms mein archegonia nahi hote.", "Ploidy: moss protonemal cell haploid, dicot endosperm triploid, fern prothallus haploid, gemma haploid, monocot meristem diploid, liverwort ovum haploid, fern zygote diploid.", "Heterospory ka significance yehi seed habit hai — female gametophyte retained, embryo andar develop. Examples: Selaginella aur Salvinia.", "Recap: red algae — phycoerythrin, floridean starch; brown — fucoxanthin, laminarin. Liverwort thalloid, moss leafy upright. Homosporous ek type, heterosporous macro-micro."], "diagram": {"at": 0.12, "html": diaPkAngioFig(), "cap": "Figure 3.5 Angiosperms — dicot aur monocot"}, "diagram2": {"at": 0.55, "html": diaPkLifeCycle(), "cap": "Teeno life-cycle patterns ek saath"}, "points": ["Angiosperms: pollen grains + ovules **specialised structures (flowers)** mein develop", "Seeds **enclosed in fruits** (gymnosperms ke opposite)", "Exceptionally large group, **wide range of habitats**", "Size range: smallest **Wolffia** → **Eucalyptus over 100 metres**", "Products: **food, fodder, fuel, medicines**, commercially important products", "Two classes: **dicotyledons + monocotyledons** (Fig 3.5)", "**Haplontic** pattern: sirf **zygote diploid**, meiosis zygote mein — **Volvox, Spirogyra**", "**Diplontic**: sporophyte dominant independent, gametophyte reduced — **Fucus, gymnosperms, angiosperms**", "**Haplo-diplontic**: dono multicellular — bryophytes (gametophyte dominant), pteridophytes (sporophyte dominant)", "Archegonia wale **3 groups**: bryophytes, pteridophytes, gymnosperms (angiosperms mein **nahi**)", "Ploidy: protonemal cell (moss) **n**; primary endosperm nucleus (dicot) **3n**; leaf cell (moss) **n**; prothallus cell (fern) **n**", "Ploidy contd.: gemma cell (Marchantia) **n**; meristem cell (monocot) **2n**; ovum (liverwort) **n**; zygote (fern) **2n**", "**Heterospory** significance: female gametophyte retained + embryo andar develop = **seed habit precursor**; examples **Selaginella, Salvinia**", "Red vs Brown algae; liverwort vs moss; homosporous vs heterosporous — **teenon differentiations** recap"]}]};
var QUIZZES_PK = [{"q": "Sabse pehle classification systems (Linnaeus wale) kis par based the?", "opts": ["Sirf superficial morphological characters — habit, colour, leaf shape", "DNA sequencing par", "Chromosome number par", "Fossil records par"], "ans": 0, "why": "Pehle systems gross superficial morphological characters par based the — vegetative characters ya androecium structure (Linnaeus). Isiliye woh artificial kehlaye."}, {"q": "Spirogyra mein sexual reproduction kaisa hota hai?", "opts": ["Flagellated isogamous", "Non-flagellated isogamous", "Oogamous", "Anisogamous"], "ans": 1, "why": "Spirogyra ke gametes non-motile par same size ke hote hain — isogamous. Ulothrix mein gametes flagellated aur similar size ke hote hain."}, {"q": "Agar (agar-agar) kin algae se milta hai?", "opts": ["Brown algae — Laminaria", "Green algae — Chara", "Red algae — Gelidium aur Gracilaria", "Cyanobacteria — Nostoc"], "ans": 2, "why": "Commercial agar red algae Gelidium aur Gracilaria se milta hai — microbes culture aur ice-cream/jelly preparations mein use hota hai."}, {"q": "Green algae ki cell wall kiski bani hoti hai?", "opts": ["Inner chitin, outer silica", "Inner cellulose, outer pectose", "Sirf algin ki bani", "Cellulose aur polysulphate esters"], "ans": 1, "why": "Chlorophyceae ki rigid wall inner cellulose aur outer pectose layer ki bani hoti hai. Algin brown algae ki bahari coating hai."}, {"q": "Brown algae mein stored food kis form mein hota hai?", "opts": ["Starch", "Floridean starch", "Oil droplets", "Laminarin ya mannitol"], "ans": 3, "why": "Phaeophyceae food laminarin ya mannitol (complex carbohydrates) ke roop mein store karti hai. Starch green algae mein pyrenoids mein milta hai."}, {"q": "Red algae ka characteristic red pigment kaunsa hai?", "opts": ["Fucoxanthin", "R-phycoerythrin", "Chlorophyll b", "Carrageen"], "ans": 1, "why": "Rhodophyceae mein red pigment r-phycoerythrin predominate karta hai — isiliye ye red algae kehlate hain. Fucoxanthin brown algae ka xanthophyll hai."}, {"q": "Bryophytes ko 'amphibians of plant kingdom' kyun kehte hain?", "opts": ["Yeh paani ke andar rehte hain", "Yeh soil par reh sakte hain lekin sexual reproduction ke liye water par dependent hain", "Inke paas true roots hote hain", "Yeh sirf samundar mein milte hain"], "ans": 1, "why": "Bryophytes soil par jee sakte hain, lekin antherozoids ko archegonium tak pahunchane ke liye water chahiye — isiliye amphibians."}, {"q": "Moss mein protonema kya hai?", "opts": ["Ek type ka spore", "Creeping, green, branched filamentous stage jo spore se directly banta hai", "Sporophyte ka hissa", "Male sex organ"], "ans": 1, "why": "Moss gametophyte ka pehla stage protonema hai — spore se directly develop hota hai, creeping green branched filamentous. Dusra stage leafy stage hai."}, {"q": "Pteridophytes mein dominant phase kaunsa hai?", "opts": ["Gametophyte (prothallus)", "Sporophyte — true root, stem, leaves wala", "Dono absent hote hain", "Sirf rhizoids wala thallus"], "ans": 1, "why": "Pteridophytes mein main plant body sporophyte hai — true root stem leaves ke saath, well-differentiated vascular tissues ke saath. Gametophyte sirf prothallus hai."}, {"q": "Heterosporous pteridophytes ke examples kaunsa hai?", "opts": ["Dryopteris aur Pteris", "Selaginella aur Salvinia", "Psilotum aur Equisetum", "Funaria aur Polytrichum"], "ans": 1, "why": "Selaginella aur Salvinia do type ke spores — macro aur micro — banate hain, isiliye heterosporous. Dryopteris homosporous fern hai."}, {"q": "Gymnosperms mein seeds naked kyun hote hain?", "opts": ["Kyunki inmein fruit nahi banta aur ovules ovary wall se enclosed nahi hote", "Kyunki yeh monoecious hain", "Kyunki pollen grain hota hai", "Kyunki roots tap roots hain"], "ans": 0, "why": "Gymnosperms mein ovules ovary wall se enclosed nahi hote — fertilisation se pehle aur baad bhi exposed rehte hain, isiliye seeds naked."}, {"q": "Dicot mein primary endosperm nucleus ki ploidy kya hoti hai?", "opts": ["Haploid (n)", "Diploid (2n)", "Triploid (3n)", "Tetraploid (4n)"], "ans": 2, "why": "Primary endosperm nucleus triploid (3n) hota hai — double fertilisation ka result. Protonemal cell haploid, meristem cell diploid hai."}];
var QUIZ_META_PK = [{"hint": "Whittaker ke baad kya badla? Plantae se kaun bahar hua?", "recall": "Cyanobacteria ko algae kyun nahi mante — ek line mein.", "at": 0.35}, {"hint": "Iso, aniso, oo — gametes ka size dekho.", "recall": "Spirogyra aur Ulothrix mein isogamous kaisa hai?", "at": 0.4}, {"hint": "Ice-cream wala agar kis rang ki algae se aata hai?", "recall": "Agar, algin, carrageen — teenon sources yaad karo.", "at": 0.45}, {"hint": "Pyrenoid mein starch ke alawa kya aur hota hai?", "recall": "Pyrenoids kahan located hote hain aur kya store karte hain?", "at": 0.4}, {"hint": "100 metres wali kelp — uski teen body parts?", "recall": "Holdfast, stipe, frond — kaunsi kis kaam aati hai?", "at": 0.35}, {"hint": "Floridean starch structure mein kis ke similar hai?", "recall": "Red algae ka stored food aur wall material yaad karo.", "at": 0.5}, {"hint": "Antherozoid ko archegonium tak pahunchne ke liye kya chahiye?", "recall": "Bryophyte mein sporophyte independent hai ya dependent?", "at": 0.45}, {"hint": "Protonema ke baad dusra stage kaunsa hai?", "recall": "Moss ke gametophyte ke do stages ke naam yaad karo.", "at": 0.35}, {"hint": "Microphylls kis mein, macrophylls kis mein?", "recall": "Selaginella aur fern ke leaves ka fark yaad karo.", "at": 0.4}, {"hint": "Macro bada — kis gametophyte ko deta hai?", "recall": "Heterospory seed habit ka precursor kyun hai?", "at": 0.45}, {"hint": "Pinus aur Cycas mein cones ka fark?", "recall": "Dioecious aur monoecious examples yaad karo.", "at": 0.4}, {"hint": "Wolffia se Eucalyptus tak — size range?", "recall": "Teeno life-cycle patterns ke ek-ek example yaad karo.", "at": 0.5}];
var HOOKS_PK = ["Whittaker ke paanch kingdoms — ab Plantae ke andar jhankte hain.", "Sabse simple paudha jo lambe dhaage jaisa hai — algae!", "Samundar ki sair: khana, agar, ice-cream — sab algae se?", "Hari bhari duniya: ek cell se colony tak.", "100 metre unchi samundri bel — kelp ki kahani.", "Gehre paani mein laal rang ka raaz kya hai?", "Pedon ke amphibians — bina jado ke zinda rehne wale.", "Chhota sa moss, badi kaari — protonema se peat tak.", "Pehle paudhe jinke paas asli jadein aur tane aaye.", "Do tarah ke spores — seed habit ki pehli seedhi.", "Nange beejon wala ped — Sequoia kitna uncha hoga?", "Phool, phal aur teen life-cycle patterns — full recap!"];
var PREDICTS_PK = {"2": "Brown algae mein khana kis form mein store hota hoga — starch?", "5": "Red algae gehre paani mein kaise survive karti hain?", "9": "Heterospory ka seed habit se kya connection hoga?"};
var NEXTLINK_PK = {"1": "Algae ki reproduction yahan — Bryophyta mein paani ki kahani yahan se judti hai.", "4": "Brown algae ke kelps — size ka record yahan se shuru.", "8": "Heterospory aage gymno-angiosperms mein seed banegi.", "11": "Ye patterns Animal Kingdom aur reproduction chapters mein phir milenge."};
var PRIO_PK = {"0": 2, "1": 2, "2": 3, "3": 2, "4": 2, "5": 3, "6": 3, "7": 2, "8": 3, "9": 3, "10": 3, "11": 3};
var TRAPS_PK = ["❌ Trap: Cyanobacteria (blue-green algae) ab Plantae/algae nahi mane jate — Whittaker ke baad woh Monera mein gaye!", "❌ Trap: Isogamous matlab gametes same size — Spirogyra non-motile, Ulothrix motile. Uljhan mat karo!", "❌ Trap: Agar red algae se (Gelidium, Gracilaria); algin brown se, carrageen red se — teeno mix mat karna!", "❌ Trap: Green algae ki wall = cellulose + pectose. Algin sirf brown algae ki bahari coating hai!", "❌ Trap: Brown algae ka stored food starch nahi — laminarin/mannitol. Table 3.1 NEET favourite hai!", "❌ Trap: Red algae mein flagella bilkul absent hain — chahe gamete ho ya spore!", "❌ Trap: Bryophyte ka sporophyte free-living NAHI hai — gametophyte par dependent hai. Ye pteridophytes se ulta hai!", "❌ Trap: Protonema haploid hai (spore se banta hai) — leafy gametophyte bhi haploid. 2n sirf sporophyte cells hain!", "❌ Trap: Pteridophyte gametophyte (prothallus) ko bhi paani chahiye fertilisation ke liye — isiliye spread limited hai!", "❌ Trap: Heterosporous pteridophytes sirf Selaginella aur Salvinia hain — ferns zyadatar homosporous!", "❌ Trap: Gymnosperm endosperm fertilisation SE PEHLE banta hai — haploid female gametophyte hi hai. Angiosperm jaisa triploid nahi!", "❌ Trap: Angiosperms mein archegonia NAHI hote — archegonia sirf bryophytes, pteridophytes aur gymnosperms mein!"];
var BANK_KW_PK = [["artificial", "natural classification", "phylogenetic", "linnaeus", "bentham"], ["algae are", "thalloid", "isogamous", "anisogamous", "oogamous", "zoospores"], ["economic importance", "agar", "algin", "carrageen", "chlorella", "hydrocolloids"], ["chlorophyceae", "pyrenoids", "green algae", "chlorophyll"], ["phaeophyceae", "fucoxanthin", "laminarin", "mannitol", "kelp", "holdfast"], ["rhodophyceae", "phycoerythrin", "floridean", "red algae"], ["bryophytes", "amphibians", "archegonium", "antheridium", "gametophyte"], ["mosses", "protonema", "sphagnum", "peat", "funaria"], ["pteridophytes", "prothallus", "sporophyll", "microphylls", "macrophylls"], ["heterosporous", "homosporous", "selaginella", "salvinia", "seed habit"], ["gymnosperms", "naked", "coralloid", "mycorrhiza", "sequoia", "cones"], ["angiosperms", "wolffia", "eucalyptus", "dicotyledons", "monocotyledons", "haplontic", "diplontic"]];
var PK4 = { lec: LECTURE_PK, dur: DUR_PK, quizzes: QUIZZES_PK, meta: QUIZ_META_PK, hooks: HOOKS_PK, predicts: PREDICTS_PK, nextlink: NEXTLINK_PK, prio: PRIO_PK, traps: TRAPS_PK, bankKw: BANK_KW_PK, bankFiles: { ex1: 'data/biology-plant-kingdom-ex1.json' }, lsp: 'ep_pk_', ap: 'plant-kingdom-v1', notes: 'https://ncert.nic.in/ncerts/l/kebo103.pdf', progChapter: 'Plant Kingdom', wb: 1 };
var BC4 = { lec: LECTURE_BC, dur: DUR_BC, quizzes: QUIZZES_BC, meta: QUIZ_META_BC, hooks: HOOKS_BC, predicts: PREDICTS_BC, nextlink: NEXTLINK_BC, prio: PRIO_BC, traps: TRAPS_BC, bankKw: BANK_KW_BC, bankFiles: { ex1: 'data/biology-biological-classification-ex1.json' }, lsp: 'ep_bc_', ap: 'biological-classification-v1', notes: 'https://ncert.nic.in/ncerts/l/kebo102.pdf', progChapter: 'Biological Classification' };

var LW4 = { lec: LECTURE, dur: DUR4, quizzes: QUIZZES, meta: QUIZ_META, hooks: HOOKS, predicts: PREDICTS, nextlink: NEXTLINK, prio: PRIO, traps: TRAPS, bankKw: BANK_KW, bankFiles: BANK_FILES, lsp: 'ep_lw4_', ap: 'living-world-v4', notes: LW_NOTES_URL, progChapter: 'Diversity in the Living World' };
var LW3_WB = false;
function loadCfg(cfg) {
  if (!cfg) cfg = LW4;
  LECTURE = cfg.lec; DUR4 = cfg.dur; QUIZZES = cfg.quizzes; QUIZ_META = cfg.meta;
  HOOKS = cfg.hooks; PREDICTS = cfg.predicts; NEXTLINK = cfg.nextlink; PRIO = cfg.prio; TRAPS = cfg.traps;
  BANK_KW = cfg.bankKw; BANK_FILES = cfg.bankFiles; BANK_CACHE = {};
  LSP = cfg.lsp; AP = cfg.ap; NSC = cfg.lec.scenes.length; CURCH = cfg.progChapter;
  CAP_KEY = LSP + 'cap_v1'; DONE_KEY = LSP + 'done_v1'; PROG_KEY3 = LSP + 'progress_v1';
  LW_NOTES_URL = cfg.notes;
  LW3_WB = !!cfg.wb;
  try { S.doneSet = JSON.parse(localStorage.getItem(DONE_KEY) || '{}') || {}; } catch (e) { S.doneSet = {}; }
  try { S.capOn = localStorage.getItem(CAP_KEY) !== '0'; } catch (e) {}
  try { var _sp2 = parseFloat(localStorage.getItem(LSP + 'speed_v1')); S.speed = (_sp2 >= 0.5 && _sp2 <= 2) ? _sp2 : 1; } catch (e) {}
  try { S.loop = localStorage.getItem(LSP + 'loop_v1') === '1'; } catch (e) {}
  try { S.capSize = parseInt(localStorage.getItem(LSP + 'capv1') || '2', 10) || 2; if (S.capSize < 1 || S.capSize > 3) S.capSize = 2; } catch (e) {}
  S.transCache = {}; S.captionText = null; S.captionSents = []; S.capIdx = -1;
}

/* ---------------- p80: 3D clay teacher (bundled animated character, lazy) ---------------- */
var __t3d = { ready:false, loading:false, raf:0, MOD:null, THREE:null, renderer:null, scene:null, camera:null, ch:null, canvas:null, container:null, fw:null, expr:'neutral', waveUntil:0, lastT:0, reduced:false, ro:null,
  gesture:'idle', gestureStart:0, blendStart:-10, from:null, curPose:null, face:null, talkAmount:0, nextBlink:1.6, blinkStart:-1, saccade:null, saccadeTarget:null, nextSaccade:1, time:0, headExtra:null, react:{expr:'',gesture:'',until:0} };
function t3dReady(MOD) {
  if (!MOD || !MOD.THREE || !MOD.Character) return false;
  __t3d.MOD = MOD; __t3d.THREE = MOD.THREE; __t3d.ready = true; __t3d.loading = false;
  try { __t3d.reduced = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches); } catch (e) {}
  t3dMount();
  return true;
}
function t3dEnsure() {
  if (__t3d.ready) { t3dMount(); return; }
  if (window.EduTeacher3D && t3dReady(window.EduTeacher3D)) return;
  if (__t3d.loading) return;
  __t3d.loading = true;
  var sc = document.createElement('script');
  sc.src = './Js/vendor/teacher3d.bundle.js?v=87';
  sc.async = true;
  sc.onload = function () { if (!t3dReady(window.EduTeacher3D)) { __t3d.loading = false; try { window.__t3dErr = 'bundle loaded but EduTeacher3D missing'; } catch (e) {} } };
  sc.onerror = function () { __t3d.loading = false; try { window.__t3dErr = 'bundle script load failed'; } catch (e) {} };
  (document.head || document.documentElement).appendChild(sc);
}
window.__t3dWave = function () { __t3d.waveUntil = performance.now() + 2300; };
window.__t3dExpr = function (n) { __t3d.expr = n || 'neutral'; };
window.__t3dStop = function () { if (__t3d.raf) { cancelAnimationFrame(__t3d.raf); __t3d.raf = 0; } };
window.__t3dReact = function (expr, gesture, ms) { __t3d.react.expr = expr || ''; __t3d.react.gesture = gesture || ''; __t3d.react.until = performance.now() + (ms || 1500); };
function t3dMount() {
  var fw = $('lw3-facewrap'); if (!fw) return;
  var box = fw.querySelector('.lw3-teacher3d'); if (!box || !__t3d.MOD) return;
  try {
    if (!__t3d.scene) t3dBuild();
    __t3d.container = box; __t3d.fw = fw;
    if (__t3d.canvas.parentNode !== box) box.appendChild(__t3d.canvas);
    fw.classList.add('has3d');
    try {
      if (__t3d.ro) __t3d.ro.disconnect();
      if (typeof ResizeObserver === 'function') { __t3d.ro = new ResizeObserver(function () { t3dResize(); }); __t3d.ro.observe(box); }
    } catch (e) {}
    t3dResize();
    if (__t3d.reduced) { t3dFrame(0, 0.016); }
    else if (!__t3d.raf) { __t3d.lastT = performance.now(); __t3d.raf = requestAnimationFrame(t3dLoop); }
  } catch (e) {
    try { window.__t3dErr = 'mount: ' + (e && e.message || e); } catch (e3) {}
    try { fw.classList.remove('has3d'); } catch (e2) {}
    if (__t3d.raf) { cancelAnimationFrame(__t3d.raf); __t3d.raf = 0; }
  }
}
function t3dResize() {
  var box = __t3d.container, T = __t3d.THREE;
  if (!box || !__t3d.renderer || !T) return;
  var w = box.clientWidth || 200, h = box.clientHeight || 200;
  __t3d.renderer.setSize(w, h, false);
  var cam = __t3d.camera, aspect = w / h;
  var tan = Math.tan(T.MathUtils.degToRad(24 / 2));
  var dist = Math.max(13.2 / 2 / tan, 8.2 / 2 / (tan * aspect));
  var tx = 0.6, ty = -1.83, el = 0.03;
  cam.aspect = aspect;
  cam.position.set(tx, ty + Math.sin(el) * dist, Math.cos(el) * dist);
  cam.lookAt(tx, ty, 0);
  cam.updateProjectionMatrix();
}
function t3dLoop(now) {
  __t3d.raf = requestAnimationFrame(t3dLoop);
  var fw = __t3d.fw;
  if (!fw || !fw.isConnected) { cancelAnimationFrame(__t3d.raf); __t3d.raf = 0; return; }
  var dt = Math.min(0.05, (now - __t3d.lastT) / 1000 || 0.016); __t3d.lastT = now;
  try { t3dFrame(now, dt); } catch (e) { try { window.__t3dErr = 'frame: ' + (e && e.message || e); } catch (e3) {} cancelAnimationFrame(__t3d.raf); __t3d.raf = 0; try { fw.classList.remove('has3d'); } catch (e2) {} }
}
function t3dBuild() {
  var MOD = __t3d.MOD, T = MOD.THREE;
  var renderer = new T.WebGLRenderer({ antialias:true, alpha:true, powerPreference:'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = T.PCFShadowMap;
  renderer.toneMapping = T.NeutralToneMapping;
  renderer.toneMappingExposure = 1.02;
  __t3d.renderer = renderer; __t3d.canvas = renderer.domElement;
  var scene = new T.Scene(); __t3d.scene = scene;
  __t3d.camera = new T.PerspectiveCamera(24, 1, 0.5, 200);
  try {
    var pmrem = new T.PMREMGenerator(renderer);
    scene.environment = pmrem.fromScene(new MOD.RoomEnvironment(), 0.04).texture;
    if ('environmentIntensity' in scene) scene.environmentIntensity = 0.5;
  } catch (e) {}
  scene.add(new T.HemisphereLight(0xfff6e8, 0x33473c, 0.5));
  var key = new T.DirectionalLight(0xffe9c4, 2.0);
  key.position.set(-5, 7, 9); key.castShadow = true;
  key.shadow.mapSize.set(1024, 1024);
  Object.assign(key.shadow.camera, { left:-7, right:7, top:6, bottom:-8, near:1, far:40 });
  key.shadow.camera.updateProjectionMatrix();
  key.shadow.bias = -0.0004; key.shadow.radius = 4;
  scene.add(key);
  var rim = new T.DirectionalLight(0xbfe0ff, 1.1); rim.position.set(6, 5, -6); scene.add(rim);
  var rim2 = new T.DirectionalLight(0xffffff, 0.6); rim2.position.set(-7, 2, -5); scene.add(rim2);
  var fill = new T.DirectionalLight(0xffffff, 0.7); fill.position.set(7, -0.5, 6); scene.add(fill);
  var ch = new MOD.Character();
  ch.setLook('chestnut');
  scene.add(ch.root);
  __t3d.ch = ch;
  try {
    var blob = new T.Mesh(new T.CircleGeometry(1.9, 40), new T.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.16, depthWrite: false }));
    blob.rotation.x = -Math.PI / 2;
    blob.position.set(0, -8.0, 0.15);
    blob.scale.set(1.35, 0.6, 1);
    scene.add(blob);
  } catch (e) {}
  __t3d.face = MOD.cloneFace(MOD.EXPRESSIONS.friendly.face);
  __t3d.saccade = new T.Vector2(); __t3d.saccadeTarget = new T.Vector2();
  __t3d.headExtra = new T.Vector2();
  window.addEventListener('resize', function () { if (__t3d.ready) t3dResize(); });
}
var T3D_EXPRMAP = { neutral:'friendly', happy:'excited', excited:'excited', surprised:'surprised', thinking:'thinking', encourage:'friendly' };
function t3dFrame(now, dt) {
  var MOD = __t3d.MOD, T = __t3d.THREE, ch = __t3d.ch; if (!ch) return;
  var fw = __t3d.fw;
  __t3d.time += dt;
  var t = __t3d.time;
  var talking = !!(fw && fw.classList.contains('talking'));
  var pointing = !!(fw && fw.classList.contains('pointing'));
  var expr = __t3d.expr || 'neutral';
  var reactOn = __t3d.react && __t3d.react.until > performance.now() && __t3d.react.gesture && MOD.GESTURES[__t3d.react.gesture];
  var g = 'idle';
  if (reactOn) g = __t3d.react.gesture;
  else if (__t3d.waveUntil > performance.now()) g = 'wave';
  else if (pointing) g = 'point';
  else if (expr === 'thinking') g = 'think';
  else if (talking) g = 'explain';
  else if (expr === 'encourage' || expr === 'excited') g = 'present';
  if (g !== __t3d.gesture) { __t3d.from = __t3d.curPose || null; __t3d.gesture = g; __t3d.gestureStart = t; __t3d.blendStart = t; }
  var target = MOD.resolvePose(MOD.GESTURES[g].pose(t - __t3d.gestureStart));
  var w = Math.max(0, Math.min(1, (t - __t3d.blendStart) / 0.6));
  var pose = (__t3d.from && w < 1) ? MOD.blendPose(__t3d.from, target, w) : target;
  if (w >= 1) __t3d.from = null;
  __t3d.curPose = pose;
  var damp = T.MathUtils.damp, clamp = T.MathUtils.clamp, lerp = T.MathUtils.lerp;
  var goalKey = (__t3d.react && __t3d.react.until > performance.now() && __t3d.react.expr && MOD.EXPRESSIONS[__t3d.react.expr]) ? __t3d.react.expr : (T3D_EXPRMAP[expr] || 'friendly');
  var goal = MOD.EXPRESSIONS[goalKey].face;
  var f = __t3d.face, k = 13;
  var pairs = ['browRaise', 'browInner', 'browOuter', 'lidUp', 'lidLow', 'look'];
  for (var pi = 0; pi < pairs.length; pi++) { var pk = pairs[pi]; f[pk][0] = damp(f[pk][0], goal[pk][0], k, dt); f[pk][1] = damp(f[pk][1], goal[pk][1], k, dt); }
  var singles = ['browArch', 'lidRoll', 'pupil', 'blush'];
  for (var si = 0; si < singles.length; si++) { var sk = singles[si]; f[sk] = damp(f[sk], goal[sk], k, dt); }
  var mk = Object.keys(f.mouth);
  for (var mi = 0; mi < mk.length; mi++) { var mv = damp(f.mouth[mk[mi]], goal.mouth[mk[mi]], k, dt); f.mouth[mk[mi]] = Math.abs(mv - goal.mouth[mk[mi]]) < 0.002 ? goal.mouth[mk[mi]] : mv; }
  f.tear = goal.tear; f.emote = goal.emote;
  var face = MOD.cloneFace(f);
  __t3d.talkAmount = damp(__t3d.talkAmount, talking ? 1 : 0, 14, dt);
  if (__t3d.talkAmount > 0.01) {
    var syllable = clamp(Math.abs(Math.sin(t * 9.4)) * (0.64 + 0.36 * Math.sin(t * 3.3 + 1)) + 0.16 * Math.sin(t * 22.7), 0, 1);
    var round = Math.max(0, Math.sin(t * 4.7)) * 0.42;
    var a = __t3d.talkAmount, m = face.mouth;
    m.open = lerp(m.open, 0.05 + syllable * 0.75, a);
    m.round = lerp(m.round, round, a);
    m.width = lerp(m.width, 0.45 - round * 0.12, a);
    m.smile = lerp(m.smile, m.smile * 0.75, a);
    m.grit = lerp(m.grit, 0, a);
    m.teeth = lerp(m.teeth, 0.8, a);
  }
  if (t > __t3d.nextBlink) { __t3d.blinkStart = t; __t3d.nextBlink = t + 2 + Math.random() * 3.2; }
  var b = (t - __t3d.blinkStart) / 0.18;
  if (b >= 0 && b < 1) {
    var bk = Math.sin(Math.PI * b);
    for (var bi = 0; bi < 2; bi++) {
      if (face.lidUp[bi] - face.lidLow[bi] < 6) continue;
      face.lidUp[bi] = lerp(face.lidUp[bi], -10, bk);
      face.lidLow[bi] = lerp(face.lidLow[bi], Math.max(face.lidLow[bi], -10), bk);
    }
  }
  if (t > __t3d.nextSaccade) {
    __t3d.saccadeTarget.set((Math.random() - 0.5) * 0.3, (Math.random() - 0.5) * 0.16);
    __t3d.nextSaccade = t + 0.8 + Math.random() * 2.2;
  }
  __t3d.saccade.lerp(__t3d.saccadeTarget, 1 - Math.exp(-28 * dt));
  face.look[0] = clamp(face.look[0] + pose.look.x + __t3d.saccade.x, -1, 1);
  face.look[1] = clamp(face.look[1] + pose.look.y + __t3d.saccade.y, -1, 1);
  var lookScale = pointing ? 0.25 : 1;
  __t3d.headExtra.set(Math.sin(t * 0.45) * 0.12 * lookScale, Math.sin(t * 0.62 + 1.2) * 0.05 * lookScale);
  if (ch.root && ch.root.position) { ch.root.position.y = Math.sin(t * 1.9) * 0.02; ch.root.position.x = Math.sin(t * 0.4) * 0.03; }
  ch.apply(pose, face, t, __t3d.headExtra);
  __t3d.renderer.render(__t3d.scene, __t3d.camera);
  if (!__t3d.checked) {
    __t3d.checked = true;
    try {
      var gl = __t3d.renderer.getContext();
      var W2 = gl.drawingBufferWidth, H2 = gl.drawingBufferHeight, hit = 0, px = new Uint8Array(4), gx, gy;
      for (gx = 1; gx <= 5 && !hit; gx++) for (gy = 1; gy <= 5 && !hit; gy++) { gl.readPixels(Math.floor(W2 * gx / 6), Math.floor(H2 * gy / 6), 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); if (px[3] > 0) hit = 1; }
      if (!hit) throw new Error('blank 3D frame');
    } catch (e) { if (e && e.message === 'blank 3D frame') throw e; }
  }
}

W.epLectures = { render: renderLectures, stop: stopLecture, go: function (i) { if (S.lec) buildScene(i, false); }, setF: applyFraction };
})();
