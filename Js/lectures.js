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
function fmtLine(s) { return esc(s).replace(/\*\*([^*]+)\*\*/g, '<span class="lw3-hl">$1</span>'); }
function pick(a) { return a[Math.floor(Math.random() * a.length)]; }

/* ---------------- teacher face (redrawn from generated reference) ---------------- */
var FACE_SVG = '<svg id="lw3-face-svg" class="lw-face-svg expr-neutral" viewBox="0 0 100 100" aria-hidden="true"><defs><clipPath id="lw3-clip"><circle cx="50" cy="50" r="48"></circle></clipPath><linearGradient id="lw3-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fdf6e3"></stop><stop offset="1" stop-color="#e3f0ea"></stop></linearGradient></defs><g clip-path="url(#lw3-clip)"><rect width="100" height="100" fill="url(#lw3-bg)"></rect><path d="M14 100 Q18 80 36 75 L64 75 Q82 80 86 100 Z" fill="#0e5a6d"></path><path d="M41 75 L50 86 L59 75 L64 80 L50 96 L36 80 Z" fill="#0a4453"></path><path d="M50 86 L50 100" stroke="#0a4453" stroke-width="2"></path><circle cx="50" cy="92" r="1.7" fill="#bfd9de"></circle><path d="M43 60 L57 60 L57 74 Q50 78 43 74 Z" fill="#dd9257"></path><ellipse cx="50" cy="72.5" rx="7" ry="3" fill="#d98a4e" opacity=".55"></ellipse><ellipse cx="24.5" cy="50" rx="4.6" ry="6.5" fill="#eda76f"></ellipse><ellipse cx="75.5" cy="50" rx="4.6" ry="6.5" fill="#eda76f"></ellipse><path d="M24.5 47 Q23.5 50 24.5 53" stroke="#cf8550" stroke-width="1.6" fill="none" stroke-linecap="round"></path><path d="M75.5 47 Q76.5 50 75.5 53" stroke="#cf8550" stroke-width="1.6" fill="none" stroke-linecap="round"></path><ellipse cx="50" cy="47" rx="25" ry="27" fill="#f0aa73"></ellipse><path class="lw-beard" d="M26 52 Q27 75 50 79 Q73 75 74 52 Q70 66 60 70 Q50 73 40 70 Q30 66 26 52 Z" fill="#2b211c"></path><ellipse class="lw-soulpatch" cx="50" cy="73.5" rx="4" ry="2.3" fill="#2b211c"></ellipse><path class="lw-moustache" d="M39 63.5 Q45 61 50 62.8 Q55 61 61 63.5 Q56 66.5 50 65.8 Q44 66.5 39 63.5 Z" fill="#2b211c"></path><path d="M41 66.5 Q50 70.5 59 66.5 Q50 68.4 41 66.5 Z" id="lw3-mouth" fill="#9c3d2e"></path><ellipse id="lw3-tongue" cx="50" cy="70.5" rx="5" ry="2" fill="#e2746b" opacity="0"></ellipse><path id="lw3-teeth" d="M43.5 66.8 Q50 69.6 56.5 66.8 L55.5 69.6 Q50 71.4 44.5 69.6 Z" fill="#ffffff" opacity="0"></path><path d="M24 47 Q21 14 48 12 Q75 13 76 45 Q74 29 61 24 Q43 17 32 27 Q26 33 24 47 Z" fill="#17130f"></path><path d="M34 24 Q46 17 62 22" stroke="#453a30" stroke-width="2.4" fill="none" stroke-linecap="round" opacity=".85"></path><path class="lw-brow lw-brow-l" d="M33 41.5 Q39 38.5 45.5 40.5" stroke="#241a14" stroke-width="3.4" fill="none" stroke-linecap="round"></path><path class="lw-brow lw-brow-r" d="M54.5 40.5 Q61 38.5 67 41.5" stroke="#241a14" stroke-width="3.4" fill="none" stroke-linecap="round"></path><ellipse class="lw-eye" cx="39.5" cy="48.5" rx="4.4" ry="3.3" fill="#ffffff"></ellipse><ellipse class="lw-eye" cx="60.5" cy="48.5" rx="4.4" ry="3.3" fill="#ffffff"></ellipse><g class="lw-pupils"><circle cx="39.5" cy="48.8" r="1.9" fill="#26313f"></circle><circle cx="60.5" cy="48.8" r="1.9" fill="#26313f"></circle></g><g fill="none" stroke="#26313f" stroke-width="2"><circle cx="39.5" cy="48.5" r="8.6"></circle><circle cx="60.5" cy="48.5" r="8.6"></circle><path d="M48.1 47.5 L51.9 47.5"></path><path d="M30.9 46 L24.8 44.5"></path><path d="M69.1 46 L75.2 44.5"></path></g><path d="M50 52 Q52 57.5 49.2 60" stroke="#cf8550" stroke-width="2.2" fill="none" stroke-linecap="round"></path><ellipse class="lw-cheek" cx="34" cy="59" rx="4.6" ry="2.8" fill="#e88ca0" opacity="0"></ellipse><ellipse class="lw-cheek" cx="66" cy="59" rx="4.6" ry="2.8" fill="#e88ca0" opacity="0"></ellipse></g></svg>';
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
function diaDiversity() {
  return '<div class="lw3-dia"><div class="lw3-dia-t">🌍 Diversity — bade numbers</div><div class="lw3-bignums"><div><b><span data-count="8.7">0.0</span>M</b><span>estimated species</span></div><div><b><span data-count="1.7">0.0</span>M</b><span>described so far</span></div></div><div class="lw3-bar"><i style="width:20%"></i></div><div class="lw3-chips"><span>🌿 Plants</span><span>🐾 Animals</span><span>🍄 Fungi</span><span>🦠 Microbes</span></div><p>Sirf ~20% discover hue — baaki ab bhi unknown!</p></div>';
}
function diaGrowth() {
  return '<div class="lw3-dia"><div class="lw3-dia-t">🌱 Growth — andar ya bahar se?</div><div class="lw3-vs"><div class="lw3-vs-card ok"><b>Intrinsic ✓</b><span>Living: andar se material banta hai</span></div><div class="lw3-vs-card no"><b>Extrinsic ✗</b><span>Pahaad · barf · crystal: bahar se jama</span></div></div><div class="lw3-chips"><span>🌿 Plants: indeterminate</span><span>🐾 Animals: determinate</span></div><p>⚠️ Mule + worker honeybee sterile — phir bhi living!</p></div>';
}
function diaTrio() {
  var ic1 = '<svg viewBox="0 0 24 24" class="lw3-ic"><circle cx="12" cy="12" r="3.2" fill="#0d9488"></circle><path d="M12 2v4M12 18v4M2 12h4M18 12h4M4.9 4.9l2.8 2.8M16.3 16.3l2.8 2.8M19.1 4.9l-2.8 2.8M7.7 16.3l-2.8 2.8" stroke="#0d9488" stroke-width="2.2" stroke-linecap="round"></path></svg>';
  var ic2 = '<svg viewBox="0 0 24 24" class="lw3-ic"><circle cx="12" cy="12" r="9" fill="none" stroke="#2563eb" stroke-width="2.2"></circle><circle cx="12" cy="12" r="3.4" fill="#2563eb"></circle></svg>';
  var ic3 = '<svg viewBox="0 0 24 24" class="lw3-ic"><path d="M2 12 Q12 3 22 12 Q12 21 2 12 Z" fill="none" stroke="#7c3aed" stroke-width="2.2"></path><circle cx="12" cy="12" r="3.4" fill="#7c3aed"></circle></svg>';
  return '<div class="lw3-dia"><div class="lw3-dia-t">⭐ Defining Trio — bina exception</div><div class="lw3-trio"><div>' + ic1 + '<b>Metabolism</b><span>saari reactions</span></div><div>' + ic2 + '<b>Cellular Org.</b><span>ek ya zyada cells</span></div><div>' + ic3 + '<b>Consciousness</b><span>feel + respond</span></div></div><div class="lw3-dia-strip">✓ Teeno — bina exception, har living thing mein</div><p>Growth &amp; reproduction = sirf characteristics</p></div>';
}
function diaTaxonomy() {
  return '<div class="lw3-dia"><div class="lw3-dia-t">🧭 Taxonomy ke 4 steps</div><div class="lw3-flow"><span>1 · Characterisation</span><i>→</i><span>2 · Identification</span><i>→</i><span>3 · Classification</span><i>→</i><span>4 · Nomenclature</span></div><div class="lw3-chips"><span>👨‍🏫 Carolus Linnaeus — father of taxonomy</span></div><p>+ Systematics = taxonomy + <b>evolution</b></p></div>';
}
function diaHierarchy() {
  var rows = [['Kingdom', 100], ['Phylum / Division', 88], ['Class', 76], ['Order', 64], ['Family', 52], ['Genus', 40], ['Species', 28]];
  var h = '<div class="lw3-dia"><div class="lw3-dia-t">🪜 Hierarchy — upar bada, neeche precise</div><div class="lw3-ladder">';
  rows.forEach(function (r) { h += '<div class="lw3-rung" style="width:' + r[1] + '%">' + r[0] + '</div>'; });
  h += '</div><div class="lw3-chips"><span>Species = sabse chhoti category</span><span>Kingdom = sabse badi</span></div><p>↑ common characters kam &nbsp;·&nbsp; ↓ shared characters zyada</p></div>';
  return h;
}
function diaBinomial() {
  return '<div class="lw3-dia"><div class="lw3-dia-t">🏷️ Binomial naam ki anatomy</div><div class="lw3-bin"><span class="lw3-bin-g">Mangifera</span><span class="lw3-bin-s">indica</span></div><div class="lw3-bin-labels"><span>↑ Genus (Capital)</span><span>↑ species (chhota)</span></div><div class="lw3-chips"><span>Print: italics</span><span>Haath se: alag underline</span><span>ICBN · ICZN</span></div><div class="lw3-chips"><span>👤 Homo sapiens</span><span>🌱 Pisum sativum Linn.</span></div></div>';
}
function diaAids1() {
  return '<div class="lw3-dia"><div class="lw3-dia-t">🗂️ Do pehle aids — preserved ya living?</div><div class="lw3-vs"><div class="lw3-vs-card ok"><b>🌿 Herbarium</b><span>Sookhi pressed sheets + label</span></div><div class="lw3-vs-card no" style="border-color:#059669"><b>🌴 Botanical Garden</b><span>Living plants, labelled</span></div></div><div class="lw3-chips"><span>🏛 Museum = preserved</span><span>🦁 Zoo = living</span></div><p>Examples: Kew (London) · Howrah (India)</p></div>';
}
function diaKey() {
  return '<div class="lw3-dia"><div class="lw3-dia-t">🔑 Key — couplet → lead</div><div class="lw3-keyflow"><div class="lw3-kf-q">Character hai? Haan / Naa</div><i>↓</i><div class="lw3-kf-row"><span>Lead A ✓ accept</span><span>Lead B ✗ reject</span></div><i>↓</i><div class="lw3-kf-q ok">Sahi pehchan tak!</div></div><div class="lw3-chips"><span>📖 Flora</span><span>📘 Manual</span><span>📗 Monograph</span><span>🗂 Catalogue</span></div><p>Har category ke liye alag key</p></div>';
}
function diaMetab() {
  return '<div class="lw3-dia"><div class="lw3-dia-t">🎯 Key phrase — LIVING BODY</div><div class="lw3-vs"><div class="lw3-vs-card no"><b>🧪 Test-tube reactions</b><span>Living body ke <b>bahar</b> → metabolism NAHI</span></div><div class="lw3-vs-card ok"><b>🧍 Living body</b><span>Saari chemical reactions ka total = <b>Metabolism ✓</b></span></div></div><p>NCERT ki exact line yaad rakho — definition Q yahin se!</p></div>';
}
function diaRevision() {
  var items = ['Defining trio: Metabolism · Cell · Consciousness', 'Traps: growth extrinsic, reproduction sterile exceptions', 'Hierarchy mnemonic + golden rule', 'Binomial: Capital / small / italics / underline', 'Preserved: herbarium, museum · Living: garden, zoo'];
  var h = '<div class="lw3-dia"><div class="lw3-dia-t">✅ Rapid checklist</div><ul class="lw3-check">';
  items.forEach(function (s) { h += '<li>' + esc(s) + '</li>'; });
  return h + '</ul></div>';
}

/* ---------------- lecture data (fresh v3) ---------------- */
var DUR3 = [83.6, 85.7, 83.3, 84.3, 84.6, 79.3, 78.5, 81.7, 75.4, 85.4];
var LECTURE = {
  id: 'living-world-v3', title: 'The Living World', sub: 'Biology · Class XI · Chapter 1 · NCERT + Allen PYQ',
  scenes: [
    { t: 'Welcome — Diversity Kitna Bada Hai?', dur: DUR3[0], cues: [0, .129, .282, .414, .51, .664, .825],
      lines: ['The Living World — Class 11 Biology', 'Earth par jeevan kitna zyada hai?', 'Estimated species ≈ **8.7 million**', 'Discovered sirf ≈ **1.7 million**', 'Lakhs jeev — naam aur pehchan kaise?', 'Isiliye aayi **taxonomy**', 'Aaj: features → hierarchy → aids'],
      diagram: { at: 0.18, html: diaDiversity(), cap: 'Diversity ke bade numbers — NCERT lines' },
      points: ['Estimated species ≈ **8.7 million** (NCERT)', 'Discovered/described ≈ **1.7 million**', 'Local names unreliable: ek jeev = kayi naam, ek naam = kayi jeev', 'Isiliye universal scientific naam + classification zaroori', 'Roadmap: features → hierarchy → binomial → aids'] },
    { t: 'Growth & Reproduction — Pehle Traps', dur: DUR3[1], cues: [0, .099, .213, .363, .528, .685, .835],
      lines: ['**Growth:** mass / size badhna', 'Living growth = **intrinsic** (andar se)', 'Pahaad, barf, crystal = **extrinsic**', 'Plants mein growth **indeterminate**', '**Reproduction:** naye jeev banana', 'Asexual (ek parent) · Sexual (fusion)', 'Exception: **mule, worker honeybee** ⚠️'],
      diagram: { at: 0.12, html: diaGrowth(), cap: 'Intrinsic vs extrinsic growth' },
      points: ['Growth = mass/size increase','Living growth **intrinsic**; mountain/crystal/barf = **extrinsic** (surface accumulation)','Plants: **indeterminate** (meristem se, saalon tak) · Animals: determinate','Reproduction essential nahi: **mule, worker honeybee** sterile','Growth bhi defining nahi — non-living bhi badh sakta hai','Defining = bina exception har living mein mile'] },
    { t: 'Metabolism, Cells & Consciousness', dur: DUR3[2], cues: [0, .118, .263, .396, .521, .627, .81],
      lines: ['**Metabolism:** saari reactions ka total', '**Anabolism** banna · **Catabolism** tootna', 'Test-tube reactions ≠ metabolism!', '**Cell:** life ki unit — sab mein hai', 'Prokaryote: no nucleus · Eukaryote: hai', '**Consciousness:** feel + respond (plants bhi!)', 'Defining trio = **Metabolism · Cell · Consciousness**'],
      diagram: { at: 0.08, html: diaTrio(), cap: 'Defining trio — bina exception' },
      points: ['Metabolism = living body ki **saari** chemical reactions ka total','Anabolism (banna, photosynthesis) + Catabolism (tootna, respiration)','Test-tube reactions ≠ metabolism (living body ke andar hi)','All organisms cellular; prokaryote (no nucleus) vs eukaryote (nucleus present)','Consciousness = stimuli feel + respond; plants bhi (chhui-mui)','Defining trio: **Metabolism · Cellular organisation · Consciousness**'] },
    { t: 'Taxonomy vs Systematics', dur: DUR3[3], cues: [0, .171, .349, .523, .69, .845],
      lines: ['Taxonomy = **pehchan + naam + vargikaran**', 'Steps: **characterise → identify**', '**→ classify → name**', '**Systematics** = taxonomy + **evolution**', 'Father of Taxonomy = **Linnaeus**', 'Taxon = kisi bhi rank ka group'],
      diagram: { at: 0.2, html: diaTaxonomy(), cap: 'Taxonomy ke chaar steps' },
      points: ['Taxonomy = identification + nomenclature + classification (characters par based)','4 processes: characterisation → identification → classification → nomenclature','Systematics = taxonomy + evolutionary relationships (phylogeny)','Father of Taxonomy: **Carolus Linnaeus** (Linn.)','Taxon = taxonomic group of **any rank** (dogs, mammals, animals)','Taxonomy ≠ Systematics — systematics zyada broad hai'] },
    { t: 'Hierarchy Ki Seedhi', dur: DUR3[4], cues: [0, .151, .318, .475, .647, .811],
      lines: ['Species → Genus → Family → Order', '→ Class → Phylum/Division → Kingdom', 'Mnemonic: **King Philip Came Over**', '**For Good Spaghetti** 🍝', 'Upar ↑ group bada, common characters **kam**', 'Neeche ↓ group chhota, common characters **zyada**'],
      diagram: { at: 0.06, html: diaHierarchy(), cap: 'Taxonomic hierarchy ladder' },
      points: ['7 categories ascending: Species → Genus → Family → Order → Class → Phylum/Division → Kingdom','Mnemonic: **King Philip Came Over For Good Spaghetti**','Golden rule: upar = bada group, common characters **kam**; neeche = ulta','Species = lowest · Kingdom = highest','Phylum (animals) = Division (plants) — same rank','Mango: Plantae→Angiospermae→Dicotyledonae→Sapindales→Anacardiaceae→Mangifera→indica','Human: Animalia→Chordata→Mammalia→Primata→Hominidae→Homo→sapiens'] },
    { t: 'Binomial Nomenclature — Naam Ke Rules', dur: DUR3[5], cues: [0, .161, .259, .429, .528, .641, .809],
      lines: ['Scientific naam = **do hisse** (Latin)', 'Pehla = **Genus** — Capital letter', 'Dusra = **species** — chhota letter', 'Print mein **italics** · haath se underline', 'Baad mein scientist: **Linn.**', 'Example: **Mangifera indica** 🥭', 'Codes: **ICBN** plants · **ICZN** animals'],
      diagram: { at: 0.12, html: diaBinomial(), cap: 'Binomial naam ki anatomy' },
      points: ['Binomial nomenclature by **Carolus Linnaeus** — 2 parts, Latin','Genus **Capital** · Species **small** letter','Print: **italics** · Handwritten: dono naam **alag-alag underline**','Author name baad mein: capital, Roman — e.g. Pisum sativum **Linn.**','Examples: **Mangifera indica** (mango), **Homo sapiens** (human)','Codes: **ICBN** = plants · **ICZN** = animals','Genus = related species ka group (Panthera: lion, tiger, leopard)'] },
    { t: 'Taxonomical Aids I — Herbarium & Garden', dur: DUR3[6], cues: [0, .17, .331, .497, .664, .82],
      lines: ['**Herbarium:** sookhi pressed plant sheets', 'Label: date · jagah · naam · collector', 'Quick-reference storehouse 📂', '**Botanical Garden:** living plants', 'Labelled: botanical naam + family', 'Famous: **Kew** (London) · Howrah'],
      diagram: { at: 0.08, html: diaAids1(), cap: 'Herbarium (preserved) vs Garden (living)' },
      points: ['Herbarium = dried, pressed, preserved plant specimens on sheets','Label: date, place, English/local/botanical names, family, collector','Sheets arranged in universal classification order — quick referral','Botanical Garden = **living** plants, labelled botanical name + family','Examples: **Kew, London** · Indian Botanic Garden, Howrah','Garden uses: research, education, conservation','Contrast: herbarium = preserved plants · garden = living plants'] },
    { t: 'Taxonomical Aids II — Museum, Zoo, Key', dur: DUR3[7], cues: [0, .158, .302, .507, .618, .793],
      lines: ['**Museum:** preserved specimens (jars, stuffed)', '**Zoological Park:** living animals, natural mahol', '**Key:** couplet → lead (haan/naa) steps', 'Har category ke liye **alag key**', '**Flora:** ilaake ke plants ka record', '**Manual · Monograph · Catalogue:** guide, study, list'],
      diagram: { at: 0.3, html: diaKey(), cap: 'Key ka flowchart — couplet se pehchan tak' },
      points: ['Museum = **preserved** specimens (jars, stuffed, pinned insects)','Zoological Park = **living** animals, near-natural protected conditions','Key: analytical tool — **couplet** (2 statements) → **lead** (choice)','Separate key for each taxonomic category','Flora = actual account of plants of an area (habitat/distribution)','Manual = identification info · Monograph = one taxon in depth · Catalogue = alphabetical list','Golden contrast: herbarium+museum = preserved · garden+zoo = living'] },
    { t: 'PYQ Poll — Metabolism Definition', dur: DUR3[8], cues: [0, .141, .277, .437, .608, .811],
      poll: { at: 0.277, pre: 2, ans: 2, src: 'Allen Ex-1 · Q5',
        q: 'Metabolism can be defined as?',
        opts: ['A) Body ke bahar hone wali saari reactions', 'B) Sirf kuch khaas cells ki reactions', 'C) Living body ki saari reactions ka total', 'D) Cells ke bahar hone wali reactions'],
        why: '<b>Sahi jawab: C.</b> Key phrase hai <b>living body</b>. Test-tube reactions metabolism nahi hain kyunki wo living system ke andar nahi ho rahi. NCERT: “sum total of all chemical reactions occurring in living organisms”.' },
      diagram2: { at: 0.55, html: diaMetab(), cap: 'Key phrase = LIVING BODY' },
      lines: ['**PYQ Poll 🗳️** — metabolism kya hai?', 'Options neeche hain — pehle socho!', 'Sahi jawab: **C — living body ki reactions**', 'Key word: **living body**', 'Test-tube reactions metabolism **nahi**', 'Elimination trick se options kato 🎯'],
      points: ['Sahi jawab **C**: sum total of all chemical reactions in living body','Key phrase: **living body** — test-tube/outside reactions galat','Definition Qs = NCERT exact wording','Elimination: outside-body options pehle kato, fir sirf-kuch-cells wale','Allen Ex-1 Q5 pattern — definition traps NEET favourite'] },
    { t: 'Rapid Revision + Exam Strategy', dur: DUR3[9], cues: [0, .098, .257, .378, .533, .656, .821],
      lines: ['⚡ 60-second revision — poora chapter!', 'Defining: **Metabolism · Cell · Consciousness**', 'Growth andar se · Reproduction sterile exception', 'Hierarchy: **King Philip… Spaghetti**', 'Binomial: Genus capital, species chhota', 'Aids: herbarium/garden/museum/zoo/key + flora…', 'Mantra: **NCERT line = PYQ line** 🏆'],
      diagram: { at: 0.1, html: diaRevision(), cap: 'Poora chapter — rapid checklist' },
      points: ['Defining trio: Metabolism · Cellular organisation · Consciousness','Traps: growth (extrinsic), reproduction (sterile mule/worker bee)','Hierarchy mnemonic + golden rule','Binomial rules + ICBN/ICZN','Aids contrast: preserved (herbarium, museum) vs living (garden, zoo)','Virus = borderline: inert outside host, replicate inside','Strategy: statement-based Qs, NCERT lines rat lo — 1–2 marks pakke'] }
  ]
};

/* ---------------- state ---------------- */
var S = { lec: null, idx: 0, playing: false, wantPlay: false, audio: null, audioOK: false,
  timer: null, words: [], wordShown: 0, speed: 1, capOn: true, autoplay: true,
  pollGate: false, pollDone: false, gatePaused: false, timedElapsed: 0, timedBase: 0, timedT0: null,
  captionText: null, captionSents: [], capIdx: -1, transCache: {}, pendingSeek: null, doneSet: {}, expr: 'neutral' };
var CAP_KEY = 'ep_lw3_cap_v1', DONE_KEY = 'ep_lw3_done_v1', PROG_KEY3 = 'ep_lw3_progress_v1';
try { S.capOn = localStorage.getItem(CAP_KEY) !== '0'; } catch (e) {}
try { S.doneSet = JSON.parse(localStorage.getItem(DONE_KEY) || '{}') || {}; } catch (e) { S.doneSet = {}; }
function audioUrl(i) { return 'audio/lectures/living-world-v3-' + pad2(i + 1) + '.mp3'; }
function txtUrl(i) { return 'audio/lectures/living-world-v3-' + pad2(i + 1) + '.txt'; }
function saveDone() { try { localStorage.setItem(DONE_KEY, JSON.stringify(S.doneSet)); } catch (e) {} }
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
  if (svg) svg.setAttribute('class', 'lw-face-svg expr-' + name);
  if (!(S.playing && !S.gatePaused)) setMouth(EXPR_MOUTH[name] || 'closed');
}
var faceTimer = null;
function faceLoopTick() {
  var sc = S.lec && S.lec.scenes[S.idx];
  if (!sc) { stopFaceLoop(); return; }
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
    renderCaptions(currentFrac());
  };
  if (S.transCache[url]) { apply(S.transCache[url]); return; }
  fetch(url).then(function (r) { if (!r.ok) throw new Error('nf'); return r.text(); }).then(function (txt) { S.transCache[url] = txt; apply(txt); }).catch(function () { S.captionText = ''; S.captionSents = []; });
}
function renderCaptions(f) {
  var box = $('lw3-caption'); if (!box || !S.capOn) return;
  if (!S.captionSents || !S.captionSents.length) { box.textContent = (S.captionText === null || S.captionText === undefined) ? '🎧 Captions load ho rahe hain…' : '🎧 Captions is scene ke liye available nahi hain'; return; }
  var pos = Math.min(0.999, Math.max(0, f || 0)) * (S.captionText.length || 1);
  var idx = 0;
  for (var i = 0; i < S.captionSents.length; i++) if (pos >= S.captionSents[i].start) idx = i;
  if (idx !== S.capIdx || box.dataset.done !== '1') {
    S.capIdx = idx;
    var cur = S.captionSents[idx], prev = S.captionSents[idx - 1], nxt = S.captionSents[idx + 1];
    box.innerHTML = (prev ? '<span class="lw3-cap-dim">' + esc(prev.text) + '</span> ' : '') + '<span class="lw3-cap-cur">' + esc(cur.text) + '</span>' + (nxt ? ' <span class="lw3-cap-dim">' + esc(nxt.text) + '</span>' : '') + '<span class="lw3-capbar"><i id="lw3-cap-fill"></i></span>';
    box.dataset.done = '1';
  }
  var fill = $('lw3-cap-fill'), cur2 = S.captionSents[idx];
  if (fill && cur2) fill.style.width = Math.min(100, Math.max(0, (pos - cur2.start) / Math.max(1, cur2.end - cur2.start) * 100)) + '%';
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
    var showD = false;
    if (sc.diagram && f >= sc.diagram.at - 0.001) showD = true;
    else if (sc.diagram2 && S.pollDone && f >= sc.diagram2.at - 0.001) showD = true;
    if (showD && dia.dataset.shown !== '1') {
      dia.dataset.shown = '1';
      dia.classList.remove('show'); void dia.offsetWidth;
      diaJustShown(dia);
    } else if (!showD && dia.dataset.shown === '1') dia.dataset.shown = '';
    dia.hidden = !showD;
    dia.classList.toggle('show', !!showD);
  }
  renderCaptions(f);
  updateSegments(f);
  setTime(fmtT(f * sc.dur) + ' / ' + fmtT(sc.dur));
  if (sc.poll && !S.pollDone && !S.pollGate && f >= sc.poll.at) openGate();
}
function updateSegments(f) {
  var segs = D.querySelectorAll('#lw3-segs .lw3-seg em');
  for (var i = 0; i < segs.length; i++) segs[i].style.width = (i < S.idx ? 100 : i > S.idx ? 0 : Math.round((f || 0) * 100)) + '%';
  var mf = $('lw3-minibar-fill');
  if (mf && S.lec) mf.style.width = (((S.idx + (f || 0)) / S.lec.scenes.length) * 100) + '%';
}
function setTime(t) { var el = $('lw3-time'); if (el) el.textContent = t; }
function setPlayIcon() {
  var b = $('lw3-play'); if (!b) return;
  b.innerHTML = S.playing ? '<i class="fa-solid fa-pause"></i>' : '<i class="fa-solid fa-play"></i>';
  b.setAttribute('aria-label', S.playing ? 'Pause' : 'Play');
  var big = $('lw3-bigplay');
  if (big) big.classList.toggle('show', !S.playing && !S.gatePaused);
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
function flashPlayIcon() {
  var f = $('lw3-flash'); if (!f) return;
  f.innerHTML = (S.playing && !S.gatePaused) ? '<i class="fa-solid fa-pause"></i>' : '<i class="fa-solid fa-play"></i>';
  f.classList.remove('go'); void f.offsetWidth; f.classList.add('go');
}
function playLecture() {
  var sc = S.lec && S.lec.scenes[S.idx];
  if (sc && sc.poll && S.pollGate && !S.pollDone) { nudgePoll(); return; }
  S.playing = true; S.wantPlay = true; setPlayIcon(); startFaceLoop(); lw3ChromeSched();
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
  if (S.audio) { try { S.audio.pause(); } catch (e) {} }
  setPlayIcon();
}
function stopLecture() {
  S.playing = false; S.wantPlay = false; S.gatePaused = false; stopTimers(); stopFaceLoop();
  if (S.audio) { try { S.audio.pause(); } catch (e) {} }
  setPlayIcon();
}
function onSceneEnded() {
  var sc = S.lec.scenes[S.idx];
  S.doneSet[S.idx] = 1; saveDone(); updateChapters(); updateTopProgress();
  if (S.idx >= S.lec.scenes.length - 1) {
    pauseLecture(); setExpression('excited');
    var st = $('lw3-status'); if (st) st.textContent = '🏆 Lecture complete! Ab practice set lagao — NCERT line hi PYQ line hai.';
    return;
  }
  if (S.autoplay === false) { pauseLecture(); return; }
  buildScene(S.idx + 1, S.playing);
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
  if (idx !== S.idx) buildScene(idx, false);
  var sc = S.lec.scenes[idx];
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
  return '<div class="lw3-poll" id="lw3-poll"><div class="lw3-poll-h">🗳️ PYQ Poll <small>' + esc(p.src) + '</small></div>' +
    '<div class="lw3-poll-q">' + esc(p.q) + '</div>' +
    '<div class="lw3-opts">' + p.opts.map(function (o, i) { return '<button type="button" class="lw3-opt" data-poll="' + i + '" disabled>' + esc(o) + '</button>'; }).join('') + '</div>' +
    '<div class="lw3-poll-status wait" id="lw3-poll-status">🎧 Audio suno… sahi time par poll khulega!</div>' +
    '<div class="lw3-why" id="lw3-poll-why" hidden>' + p.why + '</div>' +
    '<button type="button" class="lw3-poll-skip" id="lw3-poll-skip" hidden>⏭ Bina jawab aage badhao</button></div>';
}
function openGate() {
  var sc = S.lec.scenes[S.idx];
  if (!sc || !sc.poll || S.pollGate || S.pollDone) return;
  S.pollGate = true; S.gatePaused = true;
  stopFaceLoop(); setExpression('excited');
  applyFraction(sc.poll.at);
  if (S.audioOK && S.audio) { try { S.audio.pause(); } catch (e) {} }
  var card = $('lw3-poll');
  if (card) {
    card.classList.add('ready');
    var btns = card.querySelectorAll('.lw3-opt');
    for (var i = 0; i < btns.length; i++) btns[i].disabled = false;
    var skip = $('lw3-poll-skip'); if (skip) skip.hidden = false;
    try { card.scrollIntoView({ behavior: 'smooth', block: 'center' }); } catch (e) {}
  }
  var st = $('lw3-poll-status');
  if (st) { st.className = 'lw3-poll-status'; st.textContent = '🗳️ Ab tumhari baari! Jawab choose karo — audio ruk gaya hai.'; }
}
function nudgePoll() {
  var card = $('lw3-poll'); if (!card) return;
  try { card.scrollIntoView({ behavior: 'smooth', block: 'center' }); } catch (e) {}
  var st = $('lw3-poll-status');
  if (st) st.textContent = '👇 Pehle poll ka jawab do — phir audio aage badhega!';
}
function markPoll(picked, revealOnly) {
  var sc = S.lec.scenes[S.idx];
  if (!sc || !sc.poll || S.pollDone) return;
  S.pollDone = true; S.pollGate = false; S.gatePaused = false;
  var card = $('lw3-poll');
  if (card) {
    card.classList.remove('ready');
    var btns = card.querySelectorAll('.lw3-opt');
    for (var i = 0; i < btns.length; i++) {
      btns[i].disabled = true;
      if (i === sc.poll.ans) btns[i].classList.add('correct');
      else if (i === picked) btns[i].classList.add('wrong');
    }
  }
  var why = $('lw3-poll-why'); if (why) why.hidden = false;
  var skip = $('lw3-poll-skip'); if (skip) skip.hidden = true;
  var st = $('lw3-poll-status');
  var okP = picked === sc.poll.ans;
  if (st) {
    st.className = 'lw3-poll-status';
    st.textContent = revealOnly ? '👀 Sahi jawab upar green mein hai — audio aage badhega.' : (okP ? '✅ Sahi jawab! Audio aage badhega.' : '❌ Galat — sahi jawab green mein hai. Audio aage badhega.');
  }
  setExpression(okP ? 'happy' : 'encourage');
  applyFraction(currentFrac());
  if (S.playing) {
    startFaceLoop();
    if (S.audioOK && S.audio) { var p = null; try { p = S.audio.play(); } catch (e) {} if (p && p.catch) p.catch(function () {}); }
  }
}
function wirePoll() {
  var card = $('lw3-poll'); if (!card) return;
  var btns = card.querySelectorAll('.lw3-opt');
  for (var i = 0; i < btns.length; i++) btns[i].onclick = (function (k) { return function () { markPoll(k, false); }; })(i);
  var skip = $('lw3-poll-skip');
  if (skip) skip.onclick = function () { markPoll(-1, true); };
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
}
function buildScene(i, autoplay) {
  stopTimers(); stopFaceLoop();
  if (S.audio) { try { S.audio.pause(); S.audio.src = ''; } catch (e) {} S.audio = null; }
  S.idx = i; S.audioOK = false; S.pollGate = false; S.pollDone = false; S.gatePaused = false;
  S.timedElapsed = 0; S.timedBase = 0; S.timedT0 = null; S.pendingSeek = null; S.wordShown = 0;
  var sc = S.lec.scenes[i];
  saveProg3();
  var board = $('lw3-board'); if (!board) return;
  board.innerHTML = '<div class="lw3-title">' + esc(sc.t) + '</div>' +
    '<div id="lw3-lines">' + sc.lines.map(function (l) { return '<div class="lw3-line lw3-hide">' + lineWordsHtml(l) + '</div>'; }).join('') + '</div>';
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
  }
  var dia = $('lw3-diagram');
  if (dia) { dia.innerHTML = sc.diagram ? sc.diagram.html : (sc.diagram2 ? sc.diagram2.html : ''); dia.hidden = true; dia.classList.remove('show'); dia.dataset.shown = ''; }
  var scrEl = $('lw3-screen');
  if (scrEl) scrEl.classList.toggle('has-dia', !!(sc.diagram || sc.diagram2));
  var pollSlot = $('lw3-poll-slot');
  if (pollSlot) pollSlot.innerHTML = sc.poll ? pollHtml(sc) : '';
  if (sc.poll) wirePoll();
  /* notes panel */
  var notes = $('lw3-notes-list');
  if (notes) {
    notes.innerHTML = (sc.points || []).map(function (pt) { return '<li class="lw3-point lw3-hide">' + fmtLine(pt) + '</li>'; }).join('');
  }
  var capT = $('lw3-notes-cap');
  if (capT) capT.textContent = sc.diagram ? sc.diagram.cap : 'Board ke saare points dhyaan se likho ✍️';
  var st = $('lw3-status');
  if (st) st.textContent = 'Scene ' + (i + 1) + ' — ' + sc.t;
  var ttl = $('lw3-scene-title'); if (ttl) ttl.textContent = sc.t;
  var cnt = $('lw3-count'); if (cnt) cnt.textContent = 'Scene ' + (i + 1) + ' / ' + S.lec.scenes.length;
  /* captions reset + load */
  S.captionText = null; S.captionSents = []; S.capIdx = -1;
  var capBox = $('lw3-caption');
  if (capBox) { capBox.hidden = !S.capOn; capBox.dataset.done = ''; capBox.textContent = '🎧 Captions load ho rahe hain…'; }
  loadCaptionText(i);
  stopFaceLoop();
  setExpression(sc.poll ? 'thinking' : (i === 1 ? 'surprised' : 'neutral'));
  updateChapters(); updateTopProgress(); updateSegments(0);
  setTime('0:00 / ' + fmtT(sc.dur));
  /* audio */
  var a = new Audio(); a.preload = 'metadata'; a.playbackRate = S.speed; a.src = audioUrl(i);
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
        '<div class="lw3-brand"><span class="lw3-logo"><i class="fa-solid fa-chalkboard-user"></i></span><div><b>EduPulse Lectures</b><small>NCERT · Class XI Biology</small></div></div>' +
        '<div class="lw3-top-right"><span class="lw3-progwrap"><span class="lw3-progbar"><i id="lw3-prog-fill"></i></span><span id="lw3-prog-text">0 / ' + lec.scenes.length + ' scenes done</span></span>' +
        '<a class="lw3-pdfbtn" href="' + LW_NOTES_URL + '" target="_blank" rel="noopener"><i class="fa-solid fa-file-pdf"></i> NCERT Notes PDF</a></div>' +
      '</header>' +
      '<div class="lw3-layout">' +
        '<main class="lw3-main">' +
          '<section class="lw3-screen" id="lw3-screen">' +
            '<div class="lw3-board" id="lw3-board"></div>' +
            '<div class="lw3-diagram" id="lw3-diagram" hidden></div>' +
            '<div class="lw3-facewrap" id="lw3-facewrap" data-expr="neutral" aria-hidden="true"><div class="lw3-facecircle">' + FACE_SVG + '</div><span class="lw3-facename">Marker Sir 🎓</span></div>' +
            '<button type="button" class="lw3-bigplay" id="lw3-bigplay" aria-label="Play"><i class="fa-solid fa-play"></i></button>' +
            '<div class="lw3-flash" id="lw3-flash" aria-hidden="true"></div>' +
            '<div class="lw3-caption" id="lw3-caption" aria-hidden="true">🎧 Captions load ho rahe hain…</div>' +
            '<div class="lw3-controls">' +
              '<div class="lw3-segs" id="lw3-segs">' + lec.scenes.map(function (sc, si) { return '<button type="button" class="lw3-seg" data-scene="' + si + '" title="' + esc(sc.t) + '"><i><em></em></i></button>'; }).join('') + '<div class="lw3-seek-tip" id="lw3-seek-tip" hidden></div></div>' +
              '<div class="lw3-crow">' +
                '<button type="button" class="lw3-cbtn" id="lw3-prev" aria-label="Pichhla scene"><i class="fa-solid fa-backward-step"></i></button>' +
                '<button type="button" class="lw3-play" id="lw3-play" aria-label="Play"><i class="fa-solid fa-play"></i></button>' +
                '<button type="button" class="lw3-cbtn" id="lw3-next" aria-label="Agla scene"><i class="fa-solid fa-forward-step"></i></button>' +
                '<button type="button" class="lw3-cbtn" id="lw3-replay" title="Scene replay (R)" aria-label="Replay scene"><i class="fa-solid fa-rotate-left"></i></button>' +
                '<span class="lw3-count" id="lw3-count"></span><span class="lw3-time" id="lw3-time">--:--</span>' +
                '<span class="lw3-sp"></span>' +
                '<button type="button" class="lw3-pill" id="lw3-auto" aria-pressed="true" title="Agla scene auto-play">⏭ Auto</button>' +
                '<button type="button" class="lw3-pill on" id="lw3-cap" aria-pressed="true" title="Captions (C)">CC</button>' +
                '<button type="button" class="lw3-pill" id="lw3-speed" aria-label="Playback speed">1×</button>' +
                '<button type="button" class="lw3-cbtn" id="lw3-fs" title="Fullscreen (F)" aria-label="Fullscreen"><i class="fa-solid fa-expand"></i></button>' +
              '</div>' +
            '</div>' +
            '<div class="lw3-minibar" id="lw3-minibar"><i id="lw3-minibar-fill"></i></div>' +
          '</section>' +
          '<div id="lw3-poll-slot"></div>' +
          '<div class="lw3-underbar"><div><h3 id="lw3-scene-title"></h3><p id="lw3-status"></p></div><div class="lw3-actions"><button type="button" class="lw3-pill" id="lw3-copy">📋 Copy points</button><a class="lw3-pill lw3-pdf2" href="' + LW_NOTES_URL + '" target="_blank" rel="noopener">📖 NCERT PDF ↗</a></div></div>' +
          '<p class="lw3-keys">⌨️ Space/K Play · J/L −10s/+10s · ← → Scene · R Replay · C Captions · F/Double-click Fullscreen</p>' +
        '</main>' +
        '<aside class="lw3-side">' +
          '<div class="lw3-tabs"><button type="button" class="lw3-tab on" id="lw3-tab-ch">Chapters</button><button type="button" class="lw3-tab" id="lw3-tab-notes">Notes ✍️</button></div>' +
          '<div class="lw3-chapters" id="lw3-chapters">' + lec.scenes.map(function (sc, si) {
            return '<button type="button" class="lw3-ch-row" data-scene="' + si + '"><span class="lw3-ch-thumb"><i class="fa-solid fa-play"></i></span><span class="lw3-ch-tx"><b>' + esc(sc.t) + '</b><small>' + fmtT(sc.dur) + ' · Scene ' + (si + 1) + '</small></span><span class="lw3-ch-state"><i class="fa-solid fa-circle-check"></i></span></button>';
          }).join('') + '</div>' +
          '<div class="lw3-notes" id="lw3-notes-panel" hidden>' +
            '<div class="lw3-notes-h">⭐ Is scene ke saare important points</div>' +
            '<ul class="lw3-notes-list" id="lw3-notes-list"></ul>' +
            '<p class="lw3-notes-cap" id="lw3-notes-cap"></p>' +
            '<a class="lw3-pdfbtn lw3-notes-pdf" href="' + LW_NOTES_URL + '" target="_blank" rel="noopener"><i class="fa-solid fa-file-pdf"></i> Poora chapter notes (NCERT PDF)</a>' +
          '</div>' +
        '</aside>' +
      '</div>' +
    '</div>';
  wireControls();
  buildScene(0, false);
  updateTopProgress();
  var st = $('main-container'); if (st) st.scrollTop = 0;
}
function wireControls() {
  var play = $('lw3-play'), prev = $('lw3-prev'), next = $('lw3-next'), replay = $('lw3-replay'),
    speed = $('lw3-speed'), autoB = $('lw3-auto'), capB = $('lw3-cap'), fsB = $('lw3-fs'),
    big = $('lw3-bigplay'), copyB = $('lw3-copy');
  var togglePlay = function () { if (S.playing && !S.gatePaused) pauseLecture(); else playLecture(); };
  if (play) play.onclick = togglePlay;
  if (big) big.onclick = function () { playLecture(); };
  if (prev) prev.onclick = function () { advanceManual(-1); };
  if (next) next.onclick = function () { advanceManual(1); };
  if (replay) replay.onclick = function () { buildScene(S.idx, true); };
  if (speed) speed.onclick = function () {
    var seq = [1, 1.25, 1.5, 0.75], k = seq.indexOf(S.speed);
    S.speed = seq[(k + 1) % seq.length];
    speed.textContent = S.speed + '×';
    if (S.audio) S.audio.playbackRate = S.speed;
    S.timedBase = S.timedElapsed; S.timedT0 = Date.now();
  };
  if (autoB) autoB.onclick = function () {
    S.autoplay = S.autoplay === false ? true : false;
    autoB.classList.toggle('on', S.autoplay);
    autoB.setAttribute('aria-pressed', S.autoplay ? 'true' : 'false');
  };
  autoB.classList.toggle('on', S.autoplay !== false);
  if (capB) { capB.classList.toggle('on', !!S.capOn); capB.setAttribute('aria-pressed', S.capOn ? 'true' : 'false'); capB.onclick = function () { toggleCaptions(); }; }
  if (fsB) fsB.onclick = toggleFs;
  if (copyB) copyB.onclick = function () {
    var sc = S.lec.scenes[S.idx];
    var txt = sc.t + '\n' + (sc.points || []).join('\n');
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(function () {}, function () {});
    } catch (e) {}
    var st2 = $('lw3-status'); if (st2) st2.textContent = '📋 Points copy ho gaye — notes mein paste kar do ✍️';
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
      if (t && t.closest && t.closest('button, a, .lw3-controls, .lw3-diagram, .lw3-caption')) return;
      if (S.scrubbing) return;
      flashPlayIcon();
      togglePlay();
    });
    screenEl.addEventListener('dblclick', function (ev) {
      var t = ev.target;
      if (t && t.closest && t.closest('button, a, .lw3-controls, .lw3-diagram, .lw3-caption')) return;
      toggleFs();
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
    seekTip.textContent = 'Scene ' + (t.idx + 1) + ' · ' + fmtT(t.f * S.lec.scenes[t.idx].dur) + ' / ' + fmtT(S.lec.scenes[t.idx].dur);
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
function lw3FakeOn(el) { el.classList.add('lw3-fsfake'); D.documentElement.classList.add('lw3-fson'); }
function lw3FakeOff(el) { el.classList.remove('lw3-fsfake'); D.documentElement.classList.remove('lw3-fson'); }
function toggleFs() {
  var el = $('lw3-screen'); if (!el) return;
  if (el.classList.contains('lw3-fsfake')) { lw3FakeOff(el); return; }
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
    if (pr && typeof pr.catch === 'function') pr.catch(fail);
  } catch (e) { fail(); }
  setTimeout(function () { if (el._fsPending && !D.fullscreenElement && !D.webkitFullscreenElement) fail(); }, 800);
}
var lw3FsEnter = function () { var el = $('lw3-screen'); if (el) { el._fsPending = false; lw3FakeOff(el); } };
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
  else if (k === 'f' || k === 'F') { toggleFs(); }
  else if (k === 'j' || k === 'J') { seekBy(-10); }
  else if (k === 'l' || k === 'L') { seekBy(10); }
  else if (k === 'k' || k === 'K') { flashPlayIcon(); if (S.playing && !S.gatePaused) pauseLecture(); else playLecture(); }
  else if (k === 'Escape') { var fsx = $('lw3-screen'); if (fsx) lw3FakeOff(fsx); }
});

/* ---------------- nav + tab wiring ---------------- */
function injectNav() {
  var anchor = $('nav-ncertlib') || $('nav-ncert');
  if (anchor && !$('nav-lectures')) {
    var b = D.createElement('button'); b.id = 'nav-lectures';
    b.setAttribute('onclick', "switchTab('lectures')");
    b.innerHTML = '<i class="fa-solid fa-chalkboard-user w-5 text-teal-500"></i> Lectures';
    anchor.after(b);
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
    if (tab === 'lectures') renderLectures();
    return r;
  };
  lecWrap.__lec = 1; W.switchTab = lecWrap;
}
W.epLectures = { render: renderLectures, stop: stopLecture, go: function (i) { if (S.lec) buildScene(i, false); }, setF: applyFraction };
})();
