/* EduPulse Lectures v2 — interactive whiteboard lessons in Hinglish.
   Source of the #ep-lectures-js block in index.html (CSS: Js/lectures.css).
   A lecture = ordered scenes; each scene has board lines + one audio clip
   (audio/lectures/<lecture>-NN.mp3) + transcript (…-NN.txt).
   v2 additions: per-line weighted reveal (sync), image cards, Exam Points
   panel, gated live polls on PYQ scenes (audio pauses, student votes,
   explanation resumes), a rapid-fire quiz scene, theatre mode, roadmap
   jumps and resume-progress. Timed fallback when audio is unavailable. */
(function () {
'use strict';
var D = document, W = window;
function $(id) { return D.getElementById(id); }
function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
function pad2(n) { return (n < 10 ? '0' : '') + n; }
function fmtT(sec) { if (!isFinite(sec) || sec < 0) sec = 0; var m = Math.floor(sec / 60), s = Math.floor(sec % 60); return m + ':' + pad2(s); }
function fmtLine(s) { return esc(s).replace(/\*\*([^*]+)\*\*/g, '<span class=\"lw-hl\">$1</span>'); }
function plainLen(s) { return String(s).replace(/\*\*/g, '').length; }

/* ---------------- lecture data ---------------- */
/* dur = measured clip length (seconds) — drives timed fallback + time label */
var DUR = [51.0,48.2,49.5,49.7,48.0,46.0,47.4,48.8,48.9,50.9,55.3,49.5,51.8,54.3,50.4,47.1,49.5,55.1,48.8,41.2,49.3,44.7,45.8,18.8,47.2,38.4];
var LECTURES = [{
  id: 'the-living-world', title: 'The Living World', sub: 'Biology · Class XI · Chapter 1',
  mins: '~21 min', tag: 'NCERT + Allen PYQs',
  scenes: [
    { t: 'Swagat Hai!', sub: 'Poora chapter — ek board par!',
      images: [{ src: 'images/lectures/biodiversity.jpg', at: 0.06, cap: '🌿 Biodiversity — dharti par jeevan ki variety, soch se kahin zyada!' }],
      lines: ['The Living World', 'Class 11 Biology — Chapter 1', 'Aaj: poora chapter, ek saath!', '**NCERT concepts + NEET PYQs**', 'Board pen ready hai? Chaliye shuru!'],
      points: ['Chapter 1 ke **5 defining features**: growth, reproduction, metabolism, cellular organisation, consciousness', 'Phir **taxonomy**: hierarchy + binomial naming + taxonomical aids', 'End mein **Allen PYQs**, live polls aur bonus rapid-fire quiz', 'Har scene ke **Exam Points** copy mein likho — wahi NEET lines hain'] },
    { t: 'Living World Kitna Bada Hai?',
      lines: ['Zindagi har jagah hai!', 'Estimated **8.7 million** species', 'Discover hue abhi sirf ~1.7 million', 'Living vs Non-living — farak kya hai?'],
      points: ['Earth par estimated species ≈ **8.7 million**', 'Abhi tak discover ≈ **1.7 million** hi hue', 'Living vs non-living ka farak **characteristics** se pata chalta hai'] },
    { t: 'Growth — Andar Se Badhna',
      lines: ['**Growth** = size / mass mein badhotari', 'Living mein growth andar se — **intrinsic**', 'Pahaad / barf = **extrinsic** (bahar se jama)', 'Plants mein growth **indeterminate** hoti hai', 'Ek cell wale mein growth = **cell division**'],
      points: ['Living growth = **intrinsic** (andar se badhna)', 'Pahaad/barf ki growth = extrinsic — **living growth nahi hai**', 'Plants mein growth **indeterminate** (jahan meristem ho, wahan)', 'Unicellular mein growth = **cell division**'] },
    { t: 'Reproduction',
      lines: ['Reproduction = naye jeev banana', '**Asexual:** ek parent — Amoeba, budding', '**Sexual:** gametes ka fusion', 'Exception: **mule, worker honeybee** (sterile!)', 'Isliye reproduction **essential nahi** hai'],
      points: ['**Sterile exceptions:** mule, worker honeybee', 'Isliye reproduction **essential/defining nahi** hai', 'Asexual = ek parent · Sexual = gamete fusion'] },
    { t: 'Metabolism',
      lines: ['**Metabolism** = saari chemical reactions ka total', '**Anabolism:** banna (photosynthesis)', '**Catabolism:** tootna (respiration)', 'Liver = metabolic factory', 'Test-tube reactions = living metabolism **nahi**'],
      points: ['Metabolism = living body ki **saari** chemical reactions ka total', '**Anabolism** (banna) + **Catabolism** (tootna)', 'Test-tube reactions ≠ metabolism — **key trap!**'] },
    { t: 'Cellular Organisation',
      lines: ['**Cell** = life ki sabse chhoti unit', 'Bacteria = 1 cell, hum = trillions', '**Prokaryote:** nucleus nahi | **Eukaryote:** nucleus hai', 'Har living body cells se bani hai'],
      points: ['Cell = life ki structural & functional **unit**', '**Prokaryote:** no true nucleus · **Eukaryote:** nucleus present', 'Har living body **ek ya zyada** cells se bani hai'] },
    { t: 'Consciousness',
      lines: ['**Consciousness** = surroundings ko feel karna', 'Light, temperature, touch, chemicals = **stimuli**', 'Plants bhi respond karte hain!', 'Insaan mein hai **self-consciousness**'],
      points: ['Consciousness = surroundings ko **feel** karna', 'Light, temperature, touch, chemicals = **stimuli**', 'Humans mein **self-consciousness** bhi hoti hai', 'Plants bhi stimuli ko respond karte hain'] },
    { t: 'Recap + PYQ Poll', sub: 'Allen PYQ · Live Poll 🗳️', chip: ['poll', '🗳️ Poll'],
      poll: { src: 'Allen Ex-1 · Q3', at: 0.52, pre: 4, ans: 2,
        q: 'Reproduction ko defining property isliye nahi maan sakte kyunki…',
        opts: ['A) Unicellular jeev cell division se badhte hain', 'B) Multicellular jeev dono methods use karte hain', 'C) Kuch jeev sterile nature ke hote hain', 'D) Reproduction har living mein hota hai'],
        why: '<b>Sahi jawab: C.</b> Mule aur worker honeybee sterile hote hain — reproduce nahi karte — phir bhi living hain. <b>Defining property</b> wahi hai jo bina exception har living organism mein mile.' },
      lines: ['Growth ✓  Reproduction ✓  Metabolism ✓', 'Cellular organisation ✓  Consciousness ✓', '**PYQ (Allen):** Reproduction defining property kyun nahi?', '👉 Ab tumhari baari — neeche poll mein vote karo!', 'Sahi jawab: **C) Kuch jeev sterile hote hain**', 'Mule 🐴 + worker honeybee = sterile, phir bhi living!', 'Defining property = bina exception har living mein mile'],
      points: ['**Defining property** = bina exception har living mein mile', 'Mule + worker honeybee **sterile** hain — reproduction essential nahi', 'Growth bhi defining nahi (non-living mein bhi dikh sakti hai)'] },
    { t: 'Classification Kyun Zaroori?',
      lines: ['Itni zyada diversity — yaad kaise rakhein?', 'Har jeev ko **naam** dena zaroori hai', 'Pehchan (identification) chahiye', 'Isiliye aayi **taxonomy**'],
      points: ['Diversity itni zyada hai ki **naam/pehchan** zaroori hai', 'Pehchan ke liye **classification** chahiye', 'Classification ka science = **taxonomy**'] },
    { t: 'Taxonomy & Systematics',
      lines: ['**Taxonomy** = classification ka science', 'Father of Taxonomy = **Linnaeus**', '**Systematics** = taxonomy + evolutionary history', 'Binomial naam: **Mangifera indica**', 'Genus capital letter, species chhota letter'],
      points: ['Father of Taxonomy = **Linnaeus**', '**Systematics** = taxonomy + evolutionary relationships', 'Binomial: **Mangifera indica** — Genus capital, species chhota'] },
    { t: 'Hierarchy Ki Seedhi',
      lines: ['Kingdom → Phylum → Class → Order', '→ Family → Genus → **Species**', 'Mnemonic: **K**ing **P**hilip **C**ame **O**ver', '**F**or **G**ood **S**paghetti', 'Hum: genus **Homo**, species **sapiens**', 'Upar = bada group | Neeche = zyada similarities'],
      points: ['Asc order: **Species → Genus → Family → Order → Class → Phylum → Kingdom**', 'Mnemonic: **King Philip Came Over For Good Spaghetti**', 'Upar = bada group, kam common characters · Neeche = ulta', 'Hum: **Homo sapiens**', 'Phylum = animals ke liye · Division = plants ke liye (same level!)'] },
    { t: 'Taxonomical Aids — I',
      images: [{ src: 'images/lectures/herbarium-sheet.jpg', at: 0.08, cap: '🗂️ Herbarium sheet — sookha plant, label ke saath saalon tak record.' }],
      lines: ['**Herbarium:** sookhi plant sheet + label', 'Label = jagah + date + local naam', '**Botanical Garden:** living plants', 'Example: **Kew Garden**, London'],
      points: ['**Herbarium** = pressed/dried plant sheet + label (jagah, date, local naam)', '**Botanical Garden** = living plants ka collection', 'Example: **Kew Garden**, London'] },
    { t: 'Taxonomical Aids — II',
      lines: ['**Zoological Park:** living animals', 'Natural jaise mahol mein study', '**Museum:** preserved specimens', '**Key:** dichotomous — haan / naa steps', 'Key se koi bhi pehchan kar sakta hai'],
      points: ['**Zoological Park** = living animals, natural mahol', '**Museum** = preserved specimens', '**Key** = dichotomous (haan/naa) — koi bhi pehchan kar sakta hai', 'Flora/manual/monograph/catalogue = plants aur jankari record karne ke aur aids 📚'] },
    { t: 'PYQ — Metabolism Poll', sub: 'Allen PYQ · Live Poll 🗳️', chip: ['poll', '🗳️ Poll'],
      poll: { src: 'Allen Ex-1 · Q5', at: 0.28, pre: 2, ans: 2,
        q: 'Metabolism can be defined as?',
        opts: ['A) Body ke bahar hone wali saari reactions', 'B) Sirf kuch khaas cells ki reactions', 'C) Living body ki saari reactions ka total', 'D) Cells ke bahar hone wali reactions'],
        why: '<b>Sahi jawab: C.</b> Key shabd hai <b>living body</b>. Test-tube mein reactions ho sakti hain, lekin wo metabolism nahi kyunki living system ke andar nahi ho rahi. NCERT line: “sum total of all chemical reactions occurring in living organisms”.' },
      lines: ['**PYQ (Allen):** Metabolism can be defined as?', '👉 Pehle khud socho — metabolism asl mein hota kya hai?', 'Sahi jawab: **C) Living body ki saari reactions**', 'Key shabd: **living body** — test-tube reactions metabolism nahi!', 'NCERT line: sum total of all chemical reactions in living organisms'],
      points: ['Definition wale sawal mein **exact NCERT wording** dhoondho', 'Metabolism = **living** body ki saari reactions — test-tube nahi', 'Options A/D (outside) aur B (sirf kuch cells) isiliye galat'] },
    { t: 'PYQ — Hierarchy Poll', sub: 'Allen PYQ · Live Poll 🗳️', chip: ['poll', '🗳️ Poll'],
      poll: { src: 'Allen Ex-3 · Q1', at: 0.28, pre: 2, ans: 3,
        q: 'Taxonomic hierarchy ke baare mein kaun sa statement sahi hai?',
        opts: ['A) Upar jaane par common characters badhte hain', 'B) Upar jaane par common characters ghatte hain', 'C) Neeche taxa mein shared characters zyada hote hain', 'D) B aur C dono'],
        why: '<b>Sahi jawab: D (B aur C dono).</b> Upar jaoge to group bada hoga, common cheezein kam. Neeche species par aao to group chhota, shared characteristics sabse zyada. Bas ek rule: <b>upar = bada group, kam common; neeche = chhota group, zyada common</b>.' },
      lines: ['**PYQ (Allen Ex-3):** Hierarchy mein sahi kya hai?', '👉 Har statement check karo, phir vote karo!', 'Sahi jawab: **D) B aur C dono**', 'Upar jao → group bada, common characters **kam**', 'Neeche aao → group chhota, common characters **zyada**'],
      points: ['**Upar** = bada group, common characters **kam**', '**Neeche** = chhota group, shared characters **zyada**', 'Yahi ek rule hierarchy ke saare sawal solve karta hai'] },
    { t: 'PYQ — Galat Statement Poll', sub: 'Allen PYQ · Live Poll 🗳️', chip: ['poll', '🗳️ Poll'],
      poll: { src: 'Allen Ex-1 · Q1', at: 0.34, pre: 2, ans: 1,
        q: 'Find the INCORRECT statement:',
        opts: ['A) Growth, reproduction, consciousness = living ke features', 'B) Growth aur reproduction = defining characters ✗', 'C) Metabolism, cellular organisation, consciousness = defining characters', 'D) Living = self-replicating, evolving, self-regulating'],
        why: '<b>Sahi jawab: B ✗.</b> Sawal <b>galat</b> statement pooch raha hai. Growth non-living mein bhi dikhai de sakti hai, aur reproduction sterile jeevon mein hota hi nahi — isiliye dono defining characters nahi hain. Baaki teeno NCERT ki seedhi lines hain.' },
      lines: ['**PYQ (Allen):** Galat statement chuno!', '👉 Har statement alag se check karo — jaldi mat karo', 'Sahi jawab: **B** — ye statement galat hai ✗', 'Growth non-living mein bhi dikhai de sakta hai', 'Reproduction sterile jeevon mein hota hi nahi'],
      points: ['“Incorrect statement” sawal mein pehle **galat** dhoondho — ulta mat padho', 'Growth & reproduction = features, **defining nahi**', 'Statement-based pattern NEET mein bahut common hai'] },
    { t: 'Traps Board',
      lines: ['Trap 1: Reproduction **≠ essential** characteristic', 'Trap 2: Test-tube reaction **≠ metabolism**', 'Trap 3: Pahaad ki growth **≠ living growth**', 'Trap 4: Lowest rank = **Species**', 'Trap 5: Genus hamesha **capital** letter se'],
      points: ['Trap 1: Reproduction **≠ essential** characteristic', 'Trap 2: Test-tube reaction **≠ metabolism**', 'Trap 3: Pahaad ki growth **≠ living growth**', 'Trap 4: Lowest rank = **Species**', 'Trap 5: Genus hamesha **capital** letter se'] },
    { t: 'Rapid Revision',
      lines: ['Growth — andar se badhna', 'Metabolism — reactions ka total', 'Consciousness — feel karna', 'Hierarchy — **7 steps** yaad rakho', 'King Philip Came Over For Good Spaghetti'],
      points: ['Growth andar se · Metabolism reactions ka total · Consciousness = feel karna', 'Hierarchy = **7 steps** — King Philip… Spaghetti', 'Aids: herbarium, botanical garden, zoo, museum, key'] },
    { t: 'Exam Strategy',
      lines: ['NEET style: **statement-based** questions', 'NCERT lines se seedhe questions', 'Assertion-Reason bhi aata hai', '**1–2 Qs pakke** — scoring chapter hai'],
      points: ['NEET style: **statement-based** aur assertion-reason zyada', 'Sawal seedha **NCERT lines** se banta hai', 'Is chapter se **1–2 Qs pakke** — scoring chapter hai', 'Definition wale sawal mein exact NCERT wording dhoondho'] },
    { t: 'Wrap-Up',
      lines: ['Aaj: characteristics + taxonomy + aids', 'Ab app mein **practice set** lagao', 'Galtiyon ko notebook mein likho', 'Next lecture: **Biological Classification**'],
      points: ['Characteristics + taxonomy + aids = **poora chapter done**', 'Ab app mein **practice set** lagao (25+ questions)', 'Galtiyon ko notebook mein likho — wahi exam mein kaam aayega', 'Next lecture: **Biological Classification**'] },
    { t: 'Bonus ⭐ — Herbarium Steps + Garden', sub: 'Bonus deep-dive', chip: ['bonus', '⭐ Bonus'],
      images: [
        { src: 'images/lectures/herbarium-sheet.jpg', at: 0.04, cap: '🗂️ Herbarium steps: collect → press → dry → mount + label → file.' },
        { src: 'images/lectures/botanical-garden.jpg', at: 0.55, cap: '🌴 Botanical Garden — living plants: research, education, conservation.' }],
      lines: ['Bonus block: aids ko gehraai se!', '**Step 1–2:** fresh plant collect → press karo', '**Step 3:** achhe se sukhao (fungus na lage)', '**Step 4:** sheet par chipkao + label lagao', '**Step 5:** systematic file mein rakho', 'Botanical garden = **jeevant** plants', 'Kaam: research · education · **conservation**', 'Herbarium = sookhi pehchan, Garden = jeevant pehchan'],
      points: ['Herbarium steps: **collect → press → dry → mount+label → file**', 'Label par: jagah + date + local naam + collector', 'Botanical garden ke kaam: **research, education, conservation**', 'Herbarium = sookhi pehchan · Garden = **jeevant** pehchan'] },
    { t: 'Bonus ⭐ — Binomial Nomenclature Rules', sub: 'Bonus deep-dive', chip: ['bonus', '⭐ Bonus'],
      lines: ['Rule 1: Naam **Latin** bhasha mein hota hai', 'Rule 2: Pehla hissa **Genus** — capital letter', 'Rule 3: Dusra hissa **species** — chhota letter', 'Rule 4: Dono naam **italics** (ya underline)', 'Rule 5: Baad mein scientist ka naam', 'Example: **Pisum sativum Linn.**'],
      points: ['Naam **Latin** mein — duniya bhar mein ek hi naam', '**Genus = Capital** letter · **Species = chhota** letter', 'Dono naam **italics** mein (haath se likho to underline)', 'Baad mein scientist ka naam: Pisum sativum **Linn.**', 'Codes: **ICBN** = plants ke naam · **ICZN** = animals ke naam 🌍'] },
    { t: 'Bonus ⭐ — Key in Action: Mystery Plant', sub: 'Activity · Tum bhi socho', chip: ['bonus', '⭐ Bonus'],
      lines: ['🔍 Mystery plant ki pehchan karte hain!', 'Step 1: Phool hai? → **Haan**', 'Step 2: Phool bade hain? → **Haan**', 'Step 3: Patte guchhe mein? → **Haan**', 'Step 4: Patto par tendril hai? → **Nahi**', 'End point = **mystery plant ki pehchan** ✓', 'Bina expert ke — sirf haan/naa se pehchan!'],
      points: ['Key = **dichotomous** steps (haan / naa)', 'Har step par **ek character** check karo', 'End point par jo naam likha hai wahi **pehchan**', 'Exam mein bhi yahi pattern aata hai'] },
    { t: 'Bonus 🏁 — Rapid Fire Quiz', sub: '5 sawal · Allen Exercises', chip: ['quiz', '🏁 Quiz'], kind: 'quiz',
      quiz: [
        { q: 'Classification ki sabse chhoti (basic/smallest) unit kaun si hai?', opts: ['Genus', 'Species', 'Order', 'Family'], ans: 1, note: 'Species sabse chhota taxon hai — isse neeche koi rank nahi. (Allen Ex-1)' },
        { q: '“Taxon” shabd kis cheez ko kehte hain?', opts: ['Sirf species ka naam', 'Sirf genus ka naam', 'Koi bhi taxonomic group — kisi bhi rank par', 'Sirf kingdom ka group'], ans: 2, note: 'Taxon = taxonomic group of any rank. Species bhi taxon, kingdom bhi! (Allen Ex-1)' },
        { q: 'Kis group mein reproduction aur growth bilkul ek jaise hote hain (synonymous)?', opts: ['Amoeba, bacteria aur unicellular algae', 'Algae, fungi aur lichen', 'Lower organisms', 'Higher multicellular organisms'], ans: 0, note: 'Unicellular mein cell division hi growth bhi hai aur reproduction bhi. (Allen Ex-1)' },
        { q: 'Taxonomic categories ka sahi ascending order (neeche se upar) kaun sa hai?', opts: ['Species → Genus → Family → Order → Class → Phylum → Kingdom', 'Kingdom → Phylum → Class → Order → Family → Genus → Species', 'Species → Family → Genus → Order → Class → Phylum → Kingdom', 'Genus → Species → Family → Class → Order → Division → Kingdom'], ans: 0, note: 'King Philip wala mnemonic ulta ghumao — Species sabse neeche, Kingdom sabse upar. (Allen Ex-3)' },
        { q: 'Binomial system of nomenclature kisne diya tha?', opts: ['Aristotle', 'Linnaeus', 'Whittaker', 'Woese'], ans: 1, note: 'Carl Linnaeus — isiliye naam ke baad aksar “Linn.” likha dikhta hai. (Allen Ex-1)' }],
      lines: ['🏁 Bonus rapid fire quiz ka time hai!', 'Board par **paanch sawal** aayenge — Allen se', 'Har sawal: pehle socho, phir option tap karo', 'End mein tumhaara **score** dikhega', 'Chalo shuru karte hain — poora dhyaan board par!'],
      points: ['**5 sawal** — sab Allen exercises se', 'Har sawal ke baad turant **explanation** milegi', 'Score 5/5 aaya to chapter pakka!'] },
    { t: 'Bonus ⭐ — Flash Sprint', sub: '60-second revision', chip: ['bonus', '⭐ Bonus'],
      lines: ['⚡ Flash sprint — poora chapter tezi se!', 'Growth andar se · Pahaad bahar se', 'Reproduction essential nahi — mule sterile', 'Metabolism living body ki reactions', 'Cell = life ki unit · Consciousness = feel karna', 'Taxonomy father = **Linnaeus**', 'Hierarchy 7 steps — **King Philip… Spaghetti**', 'Binomial: Genus capital, species chhota'],
      points: ['Growth andar se, pahaad bahar se', 'Metabolism = living body — test-tube nahi', 'Hierarchy **7 steps** · Aids **5 types** · Binomial rules pakke'] },
    { t: 'Bonus ⭐ — Final Challenges', sub: 'Lecture wrap-up', chip: ['bonus', '⭐ Bonus'],
      images: [{ src: 'images/lectures/biodiversity.jpg', at: 0.08, cap: '🌍 Ab tumhari baari — challenges complete karo, practice set lagao!' }],
      lines: ['🏆 Teen final challenges tumhaare liye!', '**Challenge 1:** 5 traps bade aksharon mein likho', '**Challenge 2:** Paas ke ped ka binomial naam dhundho', '**Challenge 3:** 25+ practice questions bina dekhe', 'Mantra: **NCERT line hi PYQ line hai**', 'Next: **Biological Classification** — Whittaker ke 5 kingdoms', 'Padhte raho, practice karte raho. Jai Hind! 🇮🇳'],
      points: ['Challenge 1: **5 traps** bade aksharon mein likho', 'Challenge 2: paas ke ped ka **binomial naam** dhundho', 'Challenge 3: **25+ practice questions** bina dekhe', 'Mantra: **NCERT line hi PYQ line hai**'] }
  ]
}];
for (var di = 0; di < LECTURES[0].scenes.length; di++) LECTURES[0].scenes[di].dur = DUR[di] || 45;
var UPCOMING = [
  { title: 'Biological Classification', sub: 'Biology · Class XI · Chapter 2' },
  { title: 'Plant Kingdom', sub: 'Biology · Class XI · Chapter 3' }
];

/* ---------------- player state ---------------- */
var S = { lec: null, idx: 0, playing: false, wantPlay: false, audio: null, audioOK: false,
  timer: null, endTimer: null, shown: 0, shownPts: 0, speed: 1, transOn: false, transCache: {},
  pollGate: false, pollDone: false, gatePaused: false, imgIdx: -1,
  quizIdx: 0, quizScore: 0, timedElapsed: 0, starts: [] };
var PROG_KEY = 'ep_lec_lw_progress_v2';
var CAP_KEY = 'ep_lec_cap_v1';
try { S.capOn = localStorage.getItem(CAP_KEY) !== '0'; } catch (e) { S.capOn = true; }
S.autoplay = true;
/* ---------------- fun layer: XP, mascot, badges, sfx ---------------- */
var FUN_KEY = 'ep_lec_fun_v1';
var G = (function () {
  try {
    var g = JSON.parse(localStorage.getItem(FUN_KEY) || 'null');
    if (g && typeof g === 'object') {
      g.visited = g.visited || {}; g.badges = g.badges || {}; g.pollsCorrect = g.pollsCorrect || {};
      if (typeof g.xp !== 'number') g.xp = 0;
      if (typeof g.streak !== 'number') g.streak = 0;
      if (typeof g.best !== 'number') g.best = 0;
      if (typeof g.sound !== 'boolean') g.sound = true;
      if (typeof g.quizBest !== 'number') g.quizBest = 0;
      return g;
    }
  } catch (e) {}
  return { xp: 0, streak: 0, best: 0, sound: true, visited: {}, badges: {}, pollsCorrect: {}, quizBest: 0 };
})();
function saveG() { try { localStorage.setItem(FUN_KEY, JSON.stringify(G)); } catch (e) {} }
var LEVELS = [[0, 'Naya Student 🌱'], [100, 'Board Dost 🖊️'], [250, 'PYQ Hunter 🎯'], [450, 'Poll Pro 🗳️'], [700, 'Quiz Warrior 🏁'], [1000, 'NEET Ninja 🥷'], [1400, 'Living World Legend 👑']];
var BADGE_DEFS = [['first-vote', '🗳️'], ['hat-trick', '🔥'], ['speedster', '⚡'], ['poll-master', '👑'], ['quiz-star', '🏁'], ['explorer', '🧭'], ['lecture-hero', '🏆']];
var BADGE_NAMES = { 'first-vote': 'Pehla Vote', 'hat-trick': 'Hat-trick Streak', 'speedster': 'Turbo Jawab', 'poll-master': 'Poll Master', 'quiz-star': 'Quiz Star', 'explorer': 'Bonus Explorer', 'lecture-hero': 'Chapter Hero' };
var PRAISE_CORRECT = ['🔥 Kya baat hai! Ekdum sahi!', '✅ Sahi jawab! Marker Sir khush hai!', '⚡ Lightning jawab! Bahut badhiya!', '🎯 Bullseye! Aise hi khelo!'];
var PRAISE_WRONG = ['😅 Arre! Green wala sahi tha — next pakka!', '🎯 Close! Explanation padho, concept pakka hoga!', '💪 Galat jawab = best teacher! Samjho kyun galat hua!'];
var TIPS = ['Board par likho, yaad rahega! ✍️', 'Poll aaye to pehle socho, phir tap karo! 🗳️', 'Galat jawab bhi XP deta hai — daro mat! 😎', 'Exam Points copy mein likho, wahi NEET lines hain ⭐', 'Thak gaye? Pause dabao, main wait karunga ☕', 'Streak banao — 3 sahi jawab = COMBO bonus! 🔥'];
var FACTS = {
  1: '💡 Pata hai? Ek bade ped par akela hi hazaaron jeevon ka ghar ho sakta hai! 🌳',
  3: '💡 Mule ke parents ghoda 🐴 + gadha hote hain — isiliye wo sterile rehta hai!',
  6: '💡 Chhui-mui ko chhua to patte band! Plants bhi feel karte hain! 🌿',
  10: '💡 Insaan aur chimpanzee dono Homo genus share karte hain! 🧬',
  16: '💡 Examiner bhi traps lagata hai — tum ab trap-spotter ho! 🚨',
  24: '💡 60 second mein poora chapter — tum flash sprint champion ho! ⚡'
};
function pick(a) { return a[Math.floor(Math.random() * a.length)]; }
function levelFor(xp) { var li = 0; for (var i = 0; i < LEVELS.length; i++) if (xp >= LEVELS[i][0]) li = i; return li; }
function badgeIcon(id) { for (var i = 0; i < BADGE_DEFS.length; i++) if (BADGE_DEFS[i][0] === id) return BADGE_DEFS[i][1]; return '⭐'; }
function renderHUD() {
  var lv = levelFor(G.xp);
  var t = $('lw-level'); if (t) t.textContent = '⭐ Lv' + (lv + 1) + ' · ' + LEVELS[lv][1];
  var bar = $('lw-xp-bar');
  if (bar) { var cur = LEVELS[lv][0], nxt = lv + 1 < LEVELS.length ? LEVELS[lv + 1][0] : cur + 400; bar.style.width = Math.min(100, Math.round((G.xp - cur) / Math.max(1, nxt - cur) * 100)) + '%'; }
  var meta = $('lw-hud-meta');
  if (meta) meta.textContent = G.xp + ' XP · 🔥 Streak x' + G.streak + ' (best ' + G.best + ') · Badges: ' + Object.keys(G.badges).length + '/' + BADGE_DEFS.length;
  var combo = $('lw-combo');
  if (combo) { combo.textContent = G.streak >= 3 ? '🔥 COMBO x2!' : (G.streak > 0 ? '🔥 x' + G.streak : ''); combo.classList.toggle('hot', G.streak >= 3); }
  var snd = $('lw-sound'); if (snd) snd.textContent = G.sound ? '🔊 Sound: ON' : '🔇 Sound: OFF';
  var shelf = $('lw-badges');
  if (shelf) shelf.innerHTML = BADGE_DEFS.map(function (b) { var owned = !!G.badges[b[0]]; return '<span class="' + (owned ? '' : 'locked') + '" title="' + esc(BADGE_NAMES[b[0]]) + '">' + b[1] + '</span>'; }).join('');
}
function say(txt) {
  var b = $('lw-mascot-say'); if (b) b.textContent = txt;
  var m = $('lw-mascot');
  if (m) { m.classList.remove('talk'); try { void m.offsetWidth; } catch (e) {} m.classList.add('talk'); }
}
function floatXP(anchorEl, text) {
  var layer = $('lw-fx'); if (!layer || !anchorEl) return;
  var r = { left: 0, top: 0, width: 0 }; try { r = anchorEl.getBoundingClientRect(); } catch (e) {}
  var s = D.createElement('span'); s.className = 'lw-floatxp'; s.textContent = text;
  s.style.left = ((r.left || 0) + (r.width || 200) / 2) + 'px';
  s.style.top = ((r.top || 0) + 6) + 'px';
  layer.appendChild(s);
  setTimeout(function () { if (s.parentNode) s.parentNode.removeChild(s); }, 1300);
}
function spawnConfetti(anchorEl, count) {
  var layer = $('lw-fx'); if (!layer || !anchorEl) return;
  var r = { left: 0, top: 0, width: 0 }; try { r = anchorEl.getBoundingClientRect(); } catch (e) {}
  var cx = (r.left || 0) + (r.width || 300) / 2, cy = (r.top || 0) + 10;
  var colors = ['#0d9488', '#f59e0b', '#ef4444', '#3b82f6', '#a855f7', '#22c55e'];
  var nodes = [];
  for (var i = 0; i < count; i++) {
    var s = D.createElement('span'); s.className = 'lw-conf';
    s.style.left = (cx + (Math.random() * 280 - 140)) + 'px';
    s.style.top = cy + 'px';
    s.style.background = colors[i % colors.length];
    s.style.animationDuration = (1.1 + Math.random() * 0.9) + 's';
    s.style.animationDelay = (Math.random() * 0.15) + 's';
    layer.appendChild(s); nodes.push(s);
  }
  setTimeout(function () { for (var j = 0; j < nodes.length; j++) if (nodes[j].parentNode) nodes[j].parentNode.removeChild(nodes[j]); }, 2400);
}
var AC = null;
function ensureCtx() {
  try {
    if (!AC) { var C = W.AudioContext || W.webkitAudioContext; if (C) AC = new C(); }
    if (AC && AC.state === 'suspended') AC.resume();
  } catch (e) {}
}
function sfx(kind) {
  if (!G.sound) return;
  ensureCtx(); if (!AC) return;
  try {
    var notes = kind === 'correct' ? [660, 880] : kind === 'wrong' ? [200, 150] : kind === 'badge' ? [523, 659, 784, 1047] : [740];
    var t = AC.currentTime;
    notes.forEach(function (f, i) {
      var o = AC.createOscillator(), g = AC.createGain();
      o.type = 'triangle'; o.frequency.value = f;
      g.gain.setValueAtTime(0.12, t + i * 0.09);
      g.gain.exponentialRampToValueAtTime(0.001, t + i * 0.09 + 0.18);
      o.connect(g); g.connect(AC.destination);
      o.start(t + i * 0.09); o.stop(t + i * 0.09 + 0.2);
    });
  } catch (e) {}
}
function addXP(n, anchorEl, label) {
  if (!n) { renderHUD(); return; }
  var before = levelFor(G.xp);
  G.xp += n; saveG();
  var after = levelFor(G.xp);
  renderHUD();
  if (anchorEl) floatXP(anchorEl, label || ('+' + n + ' XP'));
  if (after > before) { setExpression('excited'); say('🎉 LEVEL UP! Tum ab ho: ' + LEVELS[after][1]); sfx('badge'); spawnConfetti($('lw-hud') || $('lw-board'), 40); }
}
function unlockBadge(id) {
  if (G.badges[id]) return false;
  G.badges[id] = 1; saveG(); renderHUD();
  say('🏅 Badge unlock: ' + BADGE_NAMES[id] + '! ' + badgeIcon(id));
  sfx('badge'); spawnConfetti($('lw-hud') || $('lw-board'), 34);
  return true;
}
function startTurbo() {
  stopTurbo();
  var total = 15000, end = Date.now() + total;
  S.turboLeft = total;
  var bar = $('lw-turbo-bar'), txt = $('lw-turbo-txt');
  S.turboTimer = setInterval(function () {
    var left = end - Date.now(); if (left < 0) left = 0;
    S.turboLeft = left;
    if (bar) bar.style.width = Math.round(left / total * 100) + '%';
    if (txt) txt.textContent = left > 0 ? '⏱️ Turbo bonus: ' + Math.ceil(left / 1000) + 's — jaldi jawab do, +20 XP tak bonus!' : '⏱️ Turbo bonus gaya! Jawab abhi bhi de sakte ho 😎';
    if (left <= 0) { stopTurbo(); say('⏱️ Turbo bonus gaya — par koi baat nahi, sahi jawab phir bhi +50 XP!'); }
  }, 100);
}
function stopTurbo() { if (S.turboTimer) { clearInterval(S.turboTimer); S.turboTimer = null; } }
/* ---------------- p41: marker-hand writing + talking face ---------------- */
var LW_NOTES_URL = 'https://ncert.nic.in/ncerts/l/kebo101.pdf';
var FACE_SVG = '<svg id="lw-face-svg" class="lw-face-svg expr-neutral" viewBox="0 0 100 100" aria-hidden="true"><defs><clipPath id="lw-faceclip"><circle cx="50" cy="50" r="48"></circle></clipPath><linearGradient id="lw-facebg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#bae6fd"></stop><stop offset="1" stop-color="#99f6e4"></stop></linearGradient></defs><g clip-path="url(#lw-faceclip)"><rect width="100" height="100" fill="url(#lw-facebg)"></rect><path d="M16 100 Q20 78 38 73 L62 73 Q80 78 84 100 Z" fill="#0d9488"></path><path d="M41 73 L50 83 L59 73 L63 78 L50 93 L37 78 Z" fill="#0f766e"></path><rect x="43" y="60" width="14" height="15" rx="4" fill="#e8b08a"></rect><circle cx="25" cy="48" r="6" fill="#f2c09a"></circle><circle cx="75" cy="48" r="6" fill="#f2c09a"></circle><ellipse cx="50" cy="47" rx="24" ry="27" fill="#f7c9a3"></ellipse><path d="M25 46 Q22 16 50 15 Q78 16 75 46 Q69 27 50 27 Q31 27 25 46 Z" fill="#5b3a29"></path><circle cx="50" cy="13" r="6.5" fill="#5b3a29"></circle><path class="lw-brow lw-brow-l" d="M34 42 Q39.5 39 45 41" stroke="#5b3a29" stroke-width="3" fill="none" stroke-linecap="round"></path><path class="lw-brow lw-brow-r" d="M55 41 Q60.5 39 66 42" stroke="#5b3a29" stroke-width="3" fill="none" stroke-linecap="round"></path><g><ellipse class="lw-eye" cx="40" cy="49" rx="4.6" ry="3.4" fill="#ffffff"></ellipse><ellipse class="lw-eye" cx="60" cy="49" rx="4.6" ry="3.4" fill="#ffffff"></ellipse><g class="lw-pupils"><circle cx="40" cy="49.4" r="2" fill="#26313f"></circle><circle cx="60" cy="49.4" r="2" fill="#26313f"></circle></g></g><g fill="none" stroke="#334155" stroke-width="2"><circle cx="40" cy="49" r="8.5"></circle><circle cx="60" cy="49" r="8.5"></circle><path d="M48.5 48 L51.5 48"></path></g><path d="M50 52 Q52.2 58 49 60.5" stroke="#d99a6c" stroke-width="2.4" fill="none" stroke-linecap="round"></path><ellipse class="lw-cheek" cx="35" cy="60" rx="5" ry="3" fill="#f49ac1" opacity="0"></ellipse><ellipse class="lw-cheek" cx="65" cy="60" rx="5" ry="3" fill="#f49ac1" opacity="0"></ellipse><path id="lw-mouth" d="M38 68 Q50 73 62 68 Q50 70.5 38 68 Z" fill="#8a3324"></path><ellipse id="lw-tongue" cx="50" cy="77" rx="6.5" ry="2.6" fill="#e2746b" opacity="0"></ellipse><path id="lw-teeth" d="M41 66.5 Q50 71 59 66.5 L57.5 71 Q50 73 42.5 71 Z" fill="#ffffff" opacity="0"></path></g></svg>';
var MARKER_SVG = '<svg viewBox="0 0 60 60" aria-hidden="true"><g transform="rotate(38 30 38)"><rect class="lw-pen-cap" x="26" y="1" width="9" height="9" rx="3" fill="#1e40af"></rect><rect class="lw-pen-body" x="26" y="8" width="9" height="24" rx="3" fill="#2563eb"></rect><path d="M26 32 L35 32 L30.5 44 Z" fill="#fde68a"></path><path d="M29.1 40.5 L31.9 40.5 L30.5 44.5 Z" fill="#111827"></path></g><ellipse cx="35" cy="29" rx="10.5" ry="7" fill="#f7c9a3" transform="rotate(32 35 29)"></ellipse><path d="M28 24 Q35 20 42 25" stroke="#d99a6c" stroke-width="2.4" fill="none" stroke-linecap="round"></path><path d="M30 33 Q36 37 43 33" stroke="#d99a6c" stroke-width="2.4" fill="none" stroke-linecap="round"></path></svg>';
var PEN_COLORS = ['#2563eb', '#111827', '#dc2626', '#059669'];
var PEN_CAPS = ['#1e40af', '#000000', '#991b1b', '#065f46'];
var MOUTHS = {
  closed: 'M38 68 Q50 73 62 68 Q50 70.5 38 68 Z',
  flat: 'M40 70 Q50 71.5 60 70 Q50 72.5 40 70 Z',
  grin: 'M36 65 Q50 72 64 65 Q62 78 50 78 Q38 78 36 65 Z',
  small: 'M40 67 Q50 71 60 67 Q58 76 50 76.5 Q42 76 40 67 Z',
  wide: 'M37 66 Q50 72 63 66 Q60 83 50 83 Q40 83 37 66 Z',
  oo: 'M44 66 Q50 62.5 56 66 Q56.5 78 50 79 Q43.5 78 44 66 Z'
};
var EXPR_MOUTH = { neutral: 'closed', happy: 'grin', excited: 'wide', surprised: 'oo', thinking: 'flat', encourage: 'closed' };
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
      else out += '<span class="lw-word' + (bold ? ' lw-hl' : '') + '">' + esc(part) + '</span>';
    }
  }
  return out;
}
function placeMarker(wordEl, lineIdx) {
  var mk = $('lw-marker'), shell = $('lw-stage');
  if (!mk || !shell || !wordEl) return;
  var wr, sr;
  try { shell = shell.querySelector('.lec-board-shell') || shell; wr = wordEl.getBoundingClientRect(); sr = shell.getBoundingClientRect(); } catch (e) { return; }
  var lwNextW = (S.words && S.wordShown < S.words.length) ? S.words[S.wordShown] : null;
  mk.classList.toggle('lift', !lwNextW || lwNextW.line !== lineIdx);
  if (!wr.width && !sr.width) return; /* no layout (jsdom) — stay hidden */
  mk.style.left = (wr.right - sr.left - 20) + 'px';
  mk.style.top = (wr.bottom - sr.top - 38) + 'px';
  var ci = ((lineIdx || 0) % PEN_COLORS.length + PEN_COLORS.length) % PEN_COLORS.length;
  var body = mk.querySelector('.lw-pen-body'), cap = mk.querySelector('.lw-pen-cap');
  if (body) body.setAttribute('fill', PEN_COLORS[ci]);
  if (cap) cap.setAttribute('fill', PEN_CAPS[ci]);
  mk.classList.add('show');
}
function setMouth(shape) {
  var m = $('lw-mouth'); if (!m) return;
  var d = MOUTHS[shape] || MOUTHS.closed;
  if (m.getAttribute('d') !== d) m.setAttribute('d', d);
  var teeth = $('lw-teeth'), tongue = $('lw-tongue');
  if (teeth) teeth.setAttribute('opacity', shape === 'grin' ? '1' : '0');
  if (tongue) tongue.setAttribute('opacity', shape === 'wide' ? '1' : (shape === 'small' ? '0.55' : '0'));
}
function faceIdle() {
  var fw = $('lw-facewrap');
  if (fw) fw.classList.remove('talking');
  setMouth(EXPR_MOUTH[S.expr] || 'closed');
}
function setExpression(name) {
  S.expr = name;
  var fw = $('lw-facewrap'), svg = $('lw-face-svg');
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
  var fw = $('lw-facewrap');
  if (fw) {
    fw.classList.add('talking');
    fw.style.transform = 'rotate(' + (Math.sin(sec * 0.9) * 1.6).toFixed(2) + 'deg) translateY(' + (Math.sin(sec * 2.3) * 1.2).toFixed(2) + 'px)';
  }
}
function startFaceLoop() {
  if (faceTimer) return;
  faceTimer = setInterval(faceLoopTick, 90);
  faceLoopTick();
}
function stopFaceLoop() {
  if (faceTimer) { clearInterval(faceTimer); faceTimer = null; }
  var fw = $('lw-facewrap');
  if (fw) fw.style.transform = '';
  faceIdle();
}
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
  var box = $('lw-caption'); if (!box || !S.capOn) return;
  if (!S.captionSents || !S.captionSents.length) { box.textContent = (S.captionText === null || S.captionText === undefined) ? '🎧 Captions load ho rahe hain…' : '🎧 Captions is scene ke liye available nahi hain'; return; }
  var pos = Math.min(0.999, Math.max(0, f || 0)) * (S.captionText.length || 1);
  var idx = 0;
  for (var i = 0; i < S.captionSents.length; i++) if (pos >= S.captionSents[i].start) idx = i;
  if (idx !== S.capIdx || box.dataset.done !== '1') {
    S.capIdx = idx;
    var cur = S.captionSents[idx], prev = S.captionSents[idx - 1], nxt = S.captionSents[idx + 1];
    box.innerHTML = (prev ? '<span class="lw-cap-dim">' + esc(prev.text) + '</span> ' : '') + '<span class="lw-cap-cur">' + esc(cur.text) + '</span>' + (nxt ? ' <span class="lw-cap-dim">' + esc(nxt.text) + '</span>' : '') + '<span class="lw-capbar"><i id="lw-cap-fill"></i></span>';
    box.dataset.done = '1';
  }
  updateCapBar(pos, idx);
}
function updateCapBar(pos, idx) {
  var fill = $('lw-cap-fill'), cur = S.captionSents && S.captionSents[idx];
  if (!fill || !cur) return;
  fill.style.width = Math.min(100, Math.max(0, (pos - cur.start) / Math.max(1, cur.end - cur.start) * 100)) + '%';
}
function toggleCaptions() {
  S.capOn = !S.capOn;
  try { localStorage.setItem(CAP_KEY, S.capOn ? '1' : '0'); } catch (e) {}
  var box = $('lw-caption'); if (box) box.hidden = !S.capOn;
  var b = $('lw-cap'); if (b) { b.classList.toggle('on', S.capOn); b.setAttribute('aria-pressed', S.capOn ? 'true' : 'false'); }
  if (S.capOn) renderCaptions(currentFrac());
}
function updateRail() {
  var rail = $('lw-rail'); if (!rail || !S.lec) return;
  var btns = rail.querySelectorAll('.lec-rail-it');
  for (var i = 0; i < btns.length; i++) {
    btns[i].classList.toggle('cur', i === S.idx);
    btns[i].classList.toggle('done', i < S.idx || !!(G && G.visited && G.visited[i]));
  }
}
function audioUrl(i) { return 'audio/lectures/living-world-' + pad2(i + 1) + '.mp3'; }
function txtUrl(i) { return 'audio/lectures/living-world-' + pad2(i + 1) + '.txt'; }
function stopTimers() { if (S.timer) { clearInterval(S.timer); S.timer = null; } if (S.endTimer) { clearTimeout(S.endTimer); S.endTimer = null; } }
function setProgress(f) { var b = $('lw-prog-bar'); if (b) b.style.width = Math.round(Math.min(1, Math.max(0, f)) * 100) + '%'; }
function setTime(t) { var el = $('lw-time'); if (el) el.textContent = t; }
function setCount() { var el = $('lw-count'); if (el) el.textContent = 'Scene ' + (S.idx + 1) + ' / ' + S.lec.scenes.length; }
function setPlayIcon() {
  var b = $('lw-play'); if (!b) return;
  b.innerHTML = S.playing ? '<i class=\"fa-solid fa-pause\"></i>' : '<i class=\"fa-solid fa-play\"></i>';
  b.setAttribute('aria-label', S.playing ? 'Pause lecture' : 'Play lecture');
}
function saveProgress() {
  try {
    var old = parseInt(localStorage.getItem(PROG_KEY) || '0', 10) || 0;
    if (S.idx > old) localStorage.setItem(PROG_KEY, String(S.idx));
  } catch (e) {}
}
function savedProgress() { try { return parseInt(localStorage.getItem(PROG_KEY) || '0', 10) || 0; } catch (e) { return 0; } }

/* weighted line starts: each line appears when narration reaches its share */
function computeStarts(sc) {
  var ws = [], tot = 0, i;
  for (i = 0; i < sc.lines.length; i++) { var w = 6 + plainLen(sc.lines[i]); ws.push(w); tot += w; }
  var starts = [], acc = 0;
  for (i = 0; i < ws.length; i++) { starts.push(tot ? acc / tot : 0); acc += ws[i]; }
  return starts;
}
function lineEls() { return D.querySelectorAll('#lw-lines .lw-line'); }
function pointEls() { return D.querySelectorAll('#lw-points .lw-point'); }
function revealWordsTo(f) {
  var sc = S.lec.scenes[S.idx]; if (!sc || !S.words) return;
  var cap = (sc.poll && !S.pollDone) ? sc.pre : 999;
  var last = null;
  while (S.wordShown < S.words.length) {
    var wd = S.words[S.wordShown];
    if (wd.line >= cap) break;
    if (f < wd.at - 0.001) break;
    wd.el.classList.add('on'); last = wd; S.wordShown++;
  }
  var els = lineEls(), li;
  for (li = 0; li < els.length; li++) {
    if (li >= cap) break;
    if (f >= (S.starts[li] || 0) - 0.001) els[li].classList.remove('lw-hide');
  }
  if (last) placeMarker(last.el, last.line);
}
function revealLinesTo(f) { revealWordsTo(f); }
function revealPointsTo(f) {
  var els = pointEls(), n = els.length, i;
  if (!n) return;
  /* points stagger in across the second half of the scene */
  var want = 0;
  for (i = 0; i < n; i++) { var th = n === 1 ? 0.4 : 0.3 + 0.55 * (i / (n - 1)); if (f >= th) want = i + 1; }
  while (S.shownPts < want && S.shownPts < n) { els[S.shownPts].classList.remove('lw-hide'); S.shownPts++; }
}
function revealAll() {
  var els = lineEls(), i;
  for (i = 0; i < els.length; i++) els[i].classList.remove('lw-hide');
  if (S.words) { for (i = 0; i < S.words.length; i++) S.words[i].el.classList.add('on'); S.wordShown = S.words.length; if (S.words.length) placeMarker(S.words[S.words.length - 1].el, S.words[S.words.length - 1].line); }
  var ps = pointEls();
  for (i = 0; i < ps.length; i++) ps[i].classList.remove('lw-hide');
  S.shownPts = ps.length;
}
function setImage(f) {
  var sc = S.lec.scenes[S.idx]; if (!sc || !sc.images) return;
  var card = $('lw-imgcard'); if (!card) return;
  var pick = -1, i;
  for (i = 0; i < sc.images.length; i++) if (f >= sc.images[i].at - 0.001) pick = i;
  if (pick === S.imgIdx) return;
  S.imgIdx = pick;
  if (pick < 0) { card.hidden = true; card.classList.remove('show'); return; }
  var im = sc.images[pick];
  card.hidden = false;
  var img = $('lw-img'), cap = $('lw-imgcap');
  if (img && img.getAttribute('src') !== im.src) img.src = im.src;
  if (cap) cap.textContent = im.cap;
  /* re-trigger fade */
  card.classList.remove('show');
  try { void card.offsetWidth; } catch (e) {}
  card.classList.add('show');
}
function currentFrac() {
  var sc = S.lec.scenes[S.idx]; if (!sc) return 0;
  if (S.audioOK && S.audio && S.audio.duration) return Math.min(1, S.audio.currentTime / S.audio.duration);
  return sc.dur ? Math.min(1, S.timedElapsed / sc.dur) : 0;
}
function revealTo(f) {
  revealLinesTo(f); revealPointsTo(f); setImage(f); renderCaptions(f);
  setProgress((S.idx + Math.min(1, Math.max(0, f))) / S.lec.scenes.length);
  var sc = S.lec.scenes[S.idx];
  if (sc && sc.poll && !S.pollDone && !S.pollGate && f >= sc.poll.at) openPollGate();
}

/* ---------------- timed fallback ---------------- */
function startTimed() {
  stopTimers();
  S.timedBase = S.timedElapsed || 0; S.timedT0 = Date.now();
  S.timer = setInterval(function () {
    if (S.gatePaused) { S.timedBase = S.timedElapsed; S.timedT0 = Date.now(); return; }
    if (!S.playing) return;
    if (S.audioOK) return; /* real audio took over */
    var sc = S.lec.scenes[S.idx]; if (!sc) return;
    S.timedElapsed = (S.timedBase || 0) + (S.timedT0 ? (Date.now() - S.timedT0) / 1000 * S.speed : 0);
    var f = sc.dur ? S.timedElapsed / sc.dur : 1;
    if (f >= 1) {
      revealAll(); setProgress((S.idx + 1) / S.lec.scenes.length);
      setTime(fmtT(sc.dur) + ' / ' + fmtT(sc.dur));
      if (sc.poll && !S.pollDone) { openPollGate(); return; }
      stopTimers();
      if (sc.kind === 'quiz') { S.playing = false; setPlayIcon(); return; }
      S.endTimer = setTimeout(function () { if (S.playing) advance(); }, 1500 / S.speed);
      return;
    }
    revealTo(f);
    setTime(fmtT(S.timedElapsed) + ' / ' + fmtT(sc.dur));
  }, 200);
}

/* ---------------- transport ---------------- */
function playLecture() {
  var sc = S.lec.scenes[S.idx];
  if (sc && sc.poll && S.pollGate && !S.pollDone) { nudgePoll(); return; }
  S.playing = true; S.wantPlay = true; setPlayIcon();
  ensureCtx(); startFaceLoop();
  var a = S.audio;
  if (a) {
    var p = null;
    try { p = a.play(); } catch (e) { p = null; }
    if (p && p.catch) p.catch(function () { startTimed(); });
    if (!S.audioOK) startTimed();
  } else startTimed();
}
function pauseLecture() {
  S.playing = false; S.wantPlay = false; stopTimers(); stopFaceLoop();
  if (S.audio) { try { S.audio.pause(); } catch (e) {} }
  setPlayIcon();
}
function stopLecture() {
  S.playing = false; S.wantPlay = false; S.gatePaused = false; stopTimers(); stopTurbo(); stopFaceLoop();
  if (S.audio) { try { S.audio.pause(); } catch (e) {} }
  setPlayIcon();
}
function resumeAfterGate() {
  S.gatePaused = false;
  if (S.playing) startFaceLoop();
  if (!S.playing) return;
  if (S.audioOK && S.audio) { var p = null; try { p = S.audio.play(); } catch (e) {} if (p && p.catch) p.catch(function () {}); }
  /* timed mode: interval is still running and gatePaused=false resumes it */
  revealTo(currentFrac());
}
function advance() {
  if (!S.lec) return;
  if (S.idx >= S.lec.scenes.length - 1) { pauseLecture(); setProgress(1); unlockBadge('lecture-hero'); setExpression('excited'); say('🏆 Chapter clear! Tum Living World Legend bante ja rahe ho!'); spawnConfetti($('lw-board'), 60); sfx('badge'); return; }
  if (S.autoplay === false) { pauseLecture(); return; }
  buildScene(S.idx + 1, S.playing);
}

/* ---------------- polls ---------------- */
function pollCardHtml(sc) {
  var p = sc.poll;
  return '<div class=\"lec-poll\" id=\"lw-poll\">' +
    '<div class=\"lec-poll-h\">🗳️ Live Poll <small>' + esc(p.src) + ' · pehle socho, phir vote!</small></div>' +
    '<div class=\"lec-poll-q\">' + esc(p.q) + '</div>' +
    '<div class=\"lec-opts\">' + p.opts.map(function (o, i) {
      return '<button type=\"button\" class=\"lec-opt\" data-poll=\"' + i + '\" disabled>' + esc(o) + '</button>';
    }).join('') + '</div>' +
    '<div class=\"lec-poll-status wait\" id=\"lw-poll-status\">🎧 Audio suno… sahi time par poll khulega!</div>' +
    '<div class="lec-turbo" id="lw-turbo"><i id="lw-turbo-bar"></i></div>' +
    '<div class="lec-poll-status wait" id="lw-turbo-txt">⏱️ Poll khulte hi turbo timer shuru hoga!</div>' +
    '<div class=\"lec-why\" id=\"lw-poll-why\" hidden>' + p.why + '</div>' +
    '<button type=\"button\" class=\"lec-poll-skip\" id=\"lw-poll-skip\" hidden>⏭ Bina jawab aage badhao</button>' +
  '</div>';
}
function openPollGate() {
  var sc = S.lec.scenes[S.idx];
  if (!sc || !sc.poll || S.pollGate || S.pollDone) return;
  S.pollGate = true; S.gatePaused = true;
  revealLinesTo(sc.poll.at);
  if (S.audioOK && S.audio) { try { S.audio.pause(); } catch (e) {} }
  var card = $('lw-poll');
  if (card) {
    card.classList.add('ready');
    var btns = card.querySelectorAll('.lec-opt');
    for (var i = 0; i < btns.length; i++) btns[i].disabled = false;
    var skip = $('lw-poll-skip'); if (skip) skip.hidden = false;
    try { card.scrollIntoView({ behavior: 'smooth', block: 'center' }); } catch (e) {}
  }
  var st = $('lw-poll-status');
  if (st) { st.className = 'lec-poll-status'; st.textContent = '🗳️ Ab tumhari baari! Apna jawab choose karo — audio ruk gaya hai.'; }
  startTurbo();
  say('🗳️ Poll khula hai! Turbo timer chal raha hai — bonus XP ke liye jaldi jawab do! ⚡');
  stopFaceLoop(); setExpression('excited');
}
function nudgePoll() {
  var card = $('lw-poll'); if (!card) return;
  try { card.scrollIntoView({ behavior: 'smooth', block: 'center' }); } catch (e) {}
  var st = $('lw-poll-status');
  if (st) st.textContent = '👇 Pehle poll ka jawab do — phir audio aage badhega!';
}
function markPoll(picked, revealOnly) {
  var sc = S.lec.scenes[S.idx]; if (!sc || !sc.poll || S.pollDone) return;
  S.pollDone = true; S.pollGate = false;
  var turboMs = S.turboLeft || 0; stopTurbo();
  var card = $('lw-poll');
  if (card) {
    card.classList.remove('ready');
    var btns = card.querySelectorAll('.lec-opt');
    for (var i = 0; i < btns.length; i++) {
      btns[i].disabled = true;
      if (i === sc.poll.ans) btns[i].classList.add('correct');
      else if (i === picked) btns[i].classList.add('wrong');
    }
  }
  var why = $('lw-poll-why'); if (why) why.hidden = false;
  var skip = $('lw-poll-skip'); if (skip) skip.hidden = true;
  var st = $('lw-poll-status');
  if (st) {
    st.className = 'lec-poll-status';
    st.textContent = revealOnly ? '👀 Sahi jawab upar green mein hai — explanation padho, audio aage badhega.'
      : (picked === sc.poll.ans ? '✅ Sahi jawab! Bahut badhiya — audio aage badhega.' : '❌ Galat — koi baat nahi, sahi jawab green mein hai. Audio aage badhega.');
  }
  /* ---- fun layer: XP, streak/combo, badges ---- */
  if (!revealOnly && picked >= 0) {
    var okPoll = picked === sc.poll.ans;
    var newStreak = okPoll ? G.streak + 1 : 0;
    G.streak = newStreak; if (newStreak > G.best) G.best = newStreak;
    var turboBonus = okPoll ? Math.round(turboMs / 15000 * 20) : 0;
    var comboBonus = (okPoll && newStreak >= 3) ? 25 : 0;
    var gained = (okPoll ? 50 : 10) + turboBonus + comboBonus;
    unlockBadge('first-vote');
    if (okPoll) {
      G.pollsCorrect[S.idx] = 1;
      if (Object.keys(G.pollsCorrect).length >= 4) unlockBadge('poll-master');
      if (turboMs >= 10000) unlockBadge('speedster');
      if (newStreak >= 3) unlockBadge('hat-trick');
    }
    saveG();
    addXP(gained, $('lw-poll'), '+' + gained + ' XP ' + (okPoll ? '🎉' : '💪'));
    if (okPoll) { setExpression('happy'); spawnConfetti($('lw-poll'), 26); sfx('correct'); say(pick(PRAISE_CORRECT) + (newStreak >= 3 ? ' 🔥 Streak x' + newStreak + ' — COMBO bonus +25 XP!' : '')); }
    else { setExpression('encourage'); sfx('wrong'); say(pick(PRAISE_WRONG)); }
  }
  resumeAfterGate();
}
function wirePoll() {
  var card = $('lw-poll'); if (!card) return;
  var btns = card.querySelectorAll('.lec-opt');
  for (var i = 0; i < btns.length; i++) {
    btns[i].onclick = (function (k) { return function () { markPoll(k, false); }; })(i);
  }
  var skip = $('lw-poll-skip');
  if (skip) skip.onclick = function () { markPoll(-1, true); };
}

/* ---------------- quiz ---------------- */
function quizCardHtml() { return '<div class=\"lec-quiz\" id=\"lw-quiz\"></div>'; }
function renderQuiz() {
  var box = $('lw-quiz'); if (!box) return;
  var sc = S.lec.scenes[S.idx]; if (!sc || !sc.quiz) return;
  if (S.quizIdx >= sc.quiz.length) {
    var stars = '';
    for (var sI = 0; sI < 5; sI++) stars += (sI < S.quizScore ? '★' : '☆');
    var msg = S.quizScore >= 5 ? 'Perfect! Chapter tumhaare control mein hai 🏆'
      : S.quizScore >= 4 ? 'Bahut badhiya! Ek-du sawal aur practice karo, pakka ho jayega 💪'
      : S.quizScore >= 3 ? 'Achha start! Galat sawalon ke notes dobara padho 📚'
      : 'Koi baat nahi! Upar wale scenes dobara dekho, phir quiz khelo 🎯';
    box.innerHTML = '<div class=\"lec-quiz-h\">🏁 Rapid Fire · Result</div>' +
      '<div class=\"lec-quiz-final\"><span class=\"lec-quiz-stars\">' + stars + '</span><br>Score: ' + S.quizScore + ' / ' + sc.quiz.length + '<br>' + esc(msg) + '<br>Is quiz se kamao XP: +' + (S.quizXp || 0) + ' ⭐</div>' +
      '<button type=\"button\" class=\"lec-quiz-next\" id=\"lw-quiz-again\">🔁 Dobara khelo</button> ' +
      '<button type=\"button\" class=\"lec-quiz-restart\" id=\"lw-quiz-next-scene\">Agla scene →</button>';
    var ag = $('lw-quiz-again');
    if (ag) ag.onclick = function () { S.quizIdx = 0; S.quizScore = 0; S.quizXp = 0; renderQuiz(); };
    var nx = $('lw-quiz-next-scene');
    if (nx) nx.onclick = function () { if (S.idx < S.lec.scenes.length - 1) buildScene(S.idx + 1, S.playing); };
    return;
  }
  var q = sc.quiz[S.quizIdx];
  box.innerHTML = '<div class=\"lec-quiz-h\">🏁 Rapid Fire <small>Sawal ' + (S.quizIdx + 1) + ' / ' + sc.quiz.length + ' · Score: ' + S.quizScore + '</small></div>' +
    '<div class=\"lec-quiz-q\">' + esc(q.q) + '</div>' +
    '<div class=\"lec-opts\">' + q.opts.map(function (o, i) {
      return '<button type=\"button\" class=\"lec-opt\" data-quiz=\"' + i + '\">' + esc(o) + '</button>';
    }).join('') + '</div>' +
    '<div class=\"lec-why\" id=\"lw-quiz-why\" hidden></div>' +
    '<button type=\"button\" class=\"lec-quiz-next\" id=\"lw-quiz-next-btn\" hidden>' + (S.quizIdx === sc.quiz.length - 1 ? 'Result dekho 🏁' : 'Agla sawal →') + '</button>';
  var btns = box.querySelectorAll('.lec-opt');
  for (var i = 0; i < btns.length; i++) {
    btns[i].onclick = (function (k) { return function () { answerQuiz(k); }; })(i);
  }
  var nb = $('lw-quiz-next-btn');
  if (nb) nb.onclick = function () { S.quizIdx++; renderQuiz(); };
}
function answerQuiz(picked) {
  var sc = S.lec.scenes[S.idx]; if (!sc || !sc.quiz || S.quizIdx >= sc.quiz.length) return;
  var q = sc.quiz[S.quizIdx];
  var box = $('lw-quiz'); if (!box) return;
  var btns = box.querySelectorAll('.lec-opt');
  for (var i = 0; i < btns.length; i++) {
    btns[i].disabled = true;
    if (i === q.ans) btns[i].classList.add('correct');
    else if (i === picked) btns[i].classList.add('wrong');
  }
  var ok = picked === q.ans;
  if (ok) S.quizScore++;
  /* ---- fun layer: quiz XP + shared streak ---- */
  var qStreak = ok ? G.streak + 1 : 0;
  G.streak = qStreak; if (qStreak > G.best) G.best = qStreak;
  var qXp = ok ? 30 + (qStreak >= 3 ? 20 : 0) : 5;
  S.quizXp = (S.quizXp || 0) + qXp;
  if (ok && qStreak >= 3) unlockBadge('hat-trick');
  saveG();
  addXP(qXp, box, '+' + qXp + ' XP 🏁');
  if (ok) { setExpression('happy'); spawnConfetti(box, 14); sfx('correct'); say(pick(PRAISE_CORRECT) + ' 🏁'); }
  else { setExpression('encourage'); sfx('wrong'); say('😅 Koi nahi! Explanation padho — agla pakka!'); }
  var why = $('lw-quiz-why');
  if (why) { why.innerHTML = (ok ? '✅ <b>Sahi jawab!</b> ' : '❌ <b>Sahi jawab upar green mein hai.</b> ') + esc(q.note); why.hidden = false; }
  var nb = $('lw-quiz-next-btn'); if (nb) nb.hidden = false;
}

/* ---------------- scene builder ---------------- */
function loadTranscript(i) {
  var box = $('lw-transcript'); if (!box) return;
  var sc = S.lec.scenes[i];
  box.innerHTML = '<div class=\"lec-trans-h\">' + esc(sc.t) + ' — Transcript</div><p class=\"lec-trans-loading\">Transcript load ho raha hai…</p>';
  var url = txtUrl(i);
  if (S.transCache[url]) { box.innerHTML = '<div class=\"lec-trans-h\">' + esc(sc.t) + ' — Transcript</div><p>' + esc(S.transCache[url]) + '</p>'; return; }
  fetch(url).then(function (r) { if (!r.ok) throw new Error('nf'); return r.text(); }).then(function (t) {
    S.transCache[url] = t;
    if (S.idx === i) box.innerHTML = '<div class=\"lec-trans-h\">' + esc(sc.t) + ' — Transcript</div><p>' + esc(t) + '</p>';
  }).catch(function () {
    if (S.idx === i) box.innerHTML = '<div class=\"lec-trans-h\">' + esc(sc.t) + ' — Transcript</div><p>Transcript jald hi aa raha hai — pehle audio suno, board par saare points likhe hain.</p>';
  });
}
function buildScene(i, autoplay) {
  stopTimers();
  if (S.audio) { try { S.audio.pause(); S.audio.src = ''; } catch (e) {} S.audio = null; }
  S.idx = i; S.shown = 0; S.shownPts = 0; S.audioOK = false;
  S.pollGate = false; S.pollDone = false; S.gatePaused = false; S.imgIdx = -1;
  S.quizIdx = 0; S.quizScore = 0; S.quizXp = 0; S.turboLeft = 0; stopTurbo(); S.timedElapsed = 0; S.timedBase = 0; S.timedT0 = null;
  var sc = S.lec.scenes[i];
  S.starts = computeStarts(sc);
  saveProgress();
  /* ---- fun layer: explorer XP, mascot tip/fact, HUD refresh ---- */
  if (!G.visited[i]) {
    G.visited[i] = 1;
    var exBonus = i >= 20 ? 15 : 5;
    saveG();
    addXP(exBonus, $('lw-points'), '+' + exBonus + ' XP 🧭');
  }
  var allBonus = true;
  for (var bi = 20; bi < 26; bi++) if (!G.visited[bi]) allBonus = false;
  if (allBonus) unlockBadge('explorer');
  say(FACTS[i] || pick(TIPS));
  renderHUD();
  var board = $('lw-board'); if (!board) return;
  board.innerHTML = '<div class=\"lw-title\">' + esc(sc.t) + '</div>' +
    (sc.sub ? '<p class=\"lw-sub\">' + esc(sc.sub) + '</p>' : '') +
    '<div id=\"lw-lines\">' + sc.lines.map(function (l) { return '<div class=\"lw-line lw-hide\">' + lineWordsHtml(l) + '</div>'; }).join('') + '</div>';
  /* board ke neeche poll / quiz slots */
  /* p41: word map for marker-hand writing */
  S.words = []; S.wordShown = 0;
  var lwLineEls = board.querySelectorAll('.lw-line'), lwLi;
  for (lwLi = 0; lwLi < lwLineEls.length; lwLi++) {
    var lwWEls = lwLineEls[lwLi].querySelectorAll('.lw-word');
    var lwStart = S.starts[lwLi] || 0;
    var lwEnd = (lwLi + 1 < S.starts.length ? S.starts[lwLi + 1] : 1);
    for (var lwWi = 0; lwWi < lwWEls.length; lwWi++) {
      S.words.push({ el: lwWEls[lwWi], line: lwLi, at: lwStart + (lwEnd - lwStart) * (lwWi / Math.max(1, lwWEls.length)) * 0.85 });
    }
  }
  var pollSlot = $('lw-poll-slot'), quizSlot = $('lw-quiz-slot');
  if (pollSlot) pollSlot.innerHTML = sc.poll ? pollCardHtml(sc) : '';
  if (quizSlot) quizSlot.innerHTML = sc.kind === 'quiz' ? quizCardHtml() : '';
  if (sc.poll) wirePoll();
  if (sc.kind === 'quiz') renderQuiz();
  /* side: image card (hidden until its cue) + exam points */
  var imgCard = $('lw-imgcard');
  if (imgCard) { imgCard.hidden = true; imgCard.classList.remove('show'); }
  var pts = $('lw-points');
  if (pts) {
    var list = sc.points && sc.points.length ? sc.points : ['Board par likhe saare points copy mein likho — wahi exam lines hain.'];
    pts.innerHTML = '<div class=\"lec-points-h\">⭐ Exam Points<small>copy mein likho — ye lines NEET mein aati hain</small></div><ul>' +
      list.map(function (p) { return '<li class=\"lw-point lw-hide\">' + fmtLine(p) + '</li>'; }).join('') + '</ul><button type="button" class="lec-pill lw-copypts" id="lw-copypts">📋 Points copy karo</button><div class="lw-noteslink"><a href="' + LW_NOTES_URL + '" target="_blank" rel="noopener">📖 NCERT notes — poora chapter PDF ↗</a></div>';
  }
  var lwCopyB = $('lw-copypts');
  if (lwCopyB) lwCopyB.onclick = function () {
    var ctxt = (S.lec.scenes[S.idx].points || []).join('\n');
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(ctxt).then(function () { say('📋 Points copy ho gaye! Notes mein paste kar do ✍️'); sfx('correct'); }, function () { say('😅 Copy nahi ho paya — points manually likh lo!'); }); }
      else say('😅 Is browser mein copy nahi chalta — manually likh lo!');
    } catch (e) { say('😅 Copy nahi ho paya — manually likh lo!'); }
  };
  setCount(); setProgress(i / S.lec.scenes.length); setTime('0:00 / ' + fmtT(sc.dur));
  stopFaceLoop();
  setExpression(sc.poll ? 'thinking' : (i === 16 ? 'surprised' : 'neutral'));
  var lwMk0 = $('lw-marker'); if (lwMk0) lwMk0.classList.remove('show');
  S.captionText = null; S.captionSents = []; S.capIdx = -1;
  var lwCapBox = $('lw-caption');
  if (lwCapBox) { lwCapBox.hidden = !S.capOn; lwCapBox.dataset.done = ''; lwCapBox.textContent = '🎧 Captions load ho rahe hain…'; }
  loadCaptionText(i);
  updateRail();
  if (S.transOn) loadTranscript(i);
  var a = new Audio(); a.preload = 'metadata'; a.playbackRate = S.speed; a.src = audioUrl(i);
  S.audio = a;
  a.addEventListener('loadedmetadata', function () { if (S.audio === a) setTime('0:00 / ' + fmtT(a.duration || sc.dur)); });
  a.addEventListener('playing', function () { if (S.audio === a) { S.audioOK = true; stopTimers(); } });
  a.addEventListener('timeupdate', function () {
    if (S.audio !== a || !S.playing) return;
    var f = a.duration ? a.currentTime / a.duration : 0;
    revealTo(f);
    setTime(fmtT(a.currentTime) + ' / ' + fmtT(a.duration || sc.dur));
  });
  a.addEventListener('ended', function () {
    if (S.audio !== a) return;
    if (sc.poll && !S.pollDone) { revealTo(1); openPollGate(); return; }
    revealAll(); setProgress((S.idx + 1) / S.lec.scenes.length);
    if (sc.kind === 'quiz') { S.playing = false; setPlayIcon(); return; }
    advance();
  });
  a.addEventListener('error', function () { if (S.audio === a) { S.audioOK = false; if (S.wantPlay) startTimed(); } });
  if (autoplay) playLecture(); else setPlayIcon();
}

/* ---------------- page render ---------------- */
function chipHtml(sc) { return sc.chip ? '<span class=\"lec-chip ' + esc(sc.chip[0]) + '\">' + esc(sc.chip[1]) + '</span>' : (sc.images ? '<span class=\"lec-chip img\">🖼️ Image</span>' : ''); }
function renderLectures() {
  var main = $('main-container'); if (!main) return;
  stopLecture();
  var lec = LECTURES[0];
  S.lec = lec;
  var saved = savedProgress();
  var chips = [[lec.mins, 1], ['26 scenes'], ['🗳️ 4 live polls'], ['🏁 5-Q quiz'], ['🎮 XP + Badges'], ['Hinglish'], [lec.tag]];
  main.innerHTML =
    '<div class=\"lec-wrap\" id=\"lw-wrap\">' +
      '<section class=\"lec-head\">' +
        '<img class=\"lec-heroimg\" src=\"images/lectures/biodiversity.jpg\" alt=\"Rainforest biodiversity — ek scarlet macaw\">' +
        '<div class=\"lec-head-in\">' +
          '<span class=\"lec-kicker\"><i class=\"fa-solid fa-chalkboard-user\" aria-hidden=\"true\"></i> EduPulse Lectures · Interactive</span>' +
          '<h2>' + esc(lec.title) + '</h2>' +
          '<p>Ek board, ek marker, poora chapter — Hinglish mein, NCERT extracts aur Allen PYQs ke saath. Ab sirf sunna nahi: <b>vote karo, quiz khelo, points likho!</b></p>' +
          '<div class=\"lec-how\"><span>🎧 1 · Suno</span><span>🗳️ 2 · Poll mein vote karo</span><span>✍️ 3 · Exam Points likho</span><span>🏁 4 · Quiz khelo</span></div>' +
          '<div class=\"lec-chips\">' + chips.map(function (c) { return '<span' + (c[1] ? ' class=\"hot\"' : '') + '>' + esc(c[0]) + '</span>'; }).join('') + '</div>' +
          (saved > 0 ? '<button type=\"button\" class=\"lec-resume\" id=\"lw-resume\">▶ Scene ' + (saved + 1) + ' se continue karo</button>' : '') +
        '</div>' +
      '</section>' +
      '<section class=\"lec-pick\" aria-label=\"Lectures\">' +
        '<button type=\"button\" class=\"lec-card on\" aria-current=\"true\">' +
          '<span class=\"lec-card-ic\"><i class=\"fa-solid fa-chalkboard-user\" aria-hidden=\"true\"></i></span>' +
          '<span class=\"lec-card-tx\"><b>The Living World</b><small>Biology · Class XI · Chapter 1</small></span>' +
          '<span class=\"lec-live\">Board par live</span>' +
        '</button>' +
        UPCOMING.map(function (u) {
          return '<button type=\"button\" class=\"lec-card\" disabled>' +
            '<span class=\"lec-card-ic\"><i class=\"fa-solid fa-lock\" aria-hidden=\"true\"></i></span>' +
            '<span class=\"lec-card-tx\"><b>' + esc(u.title) + '</b><small>' + esc(u.sub) + '</small></span>' +
            '<span class=\"lec-soon\">Jald aa raha hai</span></button>';
        }).join('') +
      '</section>' +
      '<section class=\"lec-stage\" id=\"lw-stage\">' +
        '<div class=\"lec-main\">' +
          '<div class=\"lec-board-shell\">' +
            '<div class=\"lec-board\" id=\"lw-board\" aria-live=\"polite\"></div>' +
          '<div class="lw-facewrap" id="lw-facewrap" data-expr="neutral" aria-hidden="true"><div class="lw-facecircle">' + FACE_SVG + '</div><span class="lw-facename">Marker Sir 🎓</span></div>' +
          '<div class="lw-marker" id="lw-marker" aria-hidden="true">' + MARKER_SVG + '</div>' +
            '<div class=\"lec-tray\" aria-hidden=\"true\"><span class=\"mk mk-blue\"></span><span class=\"mk mk-black\"></span><span class=\"mk mk-red\"></span><span class=\"mk mk-green\"></span></div>' +
          '</div>' +
          '<div class="lw-caption" id="lw-caption" aria-hidden="true">🎧 Captions load ho rahe hain…</div>' +
          '<div id=\"lw-poll-slot\"></div>' +
          '<div id=\"lw-quiz-slot\"></div>' +
          '<div class=\"lec-controls\">' +
            '<button type=\"button\" class=\"lec-cbtn\" id=\"lw-prev\" aria-label=\"Pichhla scene\"><i class=\"fa-solid fa-backward-step\"></i></button>' +
            '<button type=\"button\" class=\"lec-play\" id=\"lw-play\" aria-label=\"Play lecture\"><i class=\"fa-solid fa-play\"></i></button>' +
            '<button type=\"button\" class=\"lec-cbtn\" id=\"lw-next\" aria-label=\"Agla scene\"><i class=\"fa-solid fa-forward-step\"></i></button>' +
            '<div class=\"lec-prog\"><i id=\"lw-prog-bar\"></i></div>' +
            '<span class=\"lec-count\" id=\"lw-count\"></span>' +
            '<span class=\"lec-time\" id=\"lw-time\">--:--</span>' +
          '<button type="button" class="lec-cbtn" id="lw-replay" title="Scene replay karo (R)" aria-label="Replay scene"><i class="fa-solid fa-rotate-left"></i></button>' +
            '<button type=\"button\" class=\"lec-pill\" id=\"lw-speed\" aria-label=\"Playback speed\">1×</button>' +
          '<button type="button" class="lec-pill on" id="lw-auto" aria-pressed="true" title="Agla scene auto-play hoga">⏭ Auto</button>' +
          '<button type="button" class="lec-pill on" id="lw-cap" aria-pressed="true" title="Captions on/off (C)">CC</button>' +
          '<button type="button" class="lec-cbtn" id="lw-fs" title="Fullscreen" aria-label="Fullscreen"><i class="fa-solid fa-expand"></i></button>' +
            '<button type=\"button\" class=\"lec-pill\" id=\"lw-theatre\" aria-pressed=\"false\">🎬 Theatre</button>' +
            '<button type=\"button\" class=\"lec-pill\" id=\"lw-transbtn\" aria-pressed=\"false\">Transcript</button>' +
          '</div>' +
          '<div class="lec-rail" id="lw-rail" aria-label="Scene navigator">' + lec.scenes.map(function (sc, ri) { return '<button type="button" class="lec-rail-it" data-scene="' + ri + '" title="' + esc(sc.t) + '">' + (ri + 1) + '</button>'; }).join('') + '</div>' +
          '<div class="lec-keys">⌨️ Space = Play/Pause · ← → = Scene · R = Replay · T = Theatre · C = Captions</div>' +
          '<div class=\"lec-transcript\" id=\"lw-transcript\" hidden></div>' +
        '</div>' +
        '<aside class=\"lec-side\">' +
          '<div class="lec-hud" id="lw-hud">' +
            '<div class="lec-hud-top"><span class="lw-mascot" id="lw-mascot" aria-hidden="true">🧑‍🏫</span><div class="lw-bubble" id="lw-mascot-say">Namaskar bachcho! Main hoon Marker Sir 😎 — XP kamao, badges unlock karo!</div></div>' +
            '<div class="lw-hud-row"><span id="lw-level">⭐ Lv1 · Naya Student 🌱</span><span id="lw-combo" class="lw-combo"></span><button type="button" class="lec-pill" id="lw-sound">🔊 Sound: ON</button></div>' +
            '<div class="lec-prog lw-xpbar"><i id="lw-xp-bar"></i></div>' +
            '<div class="lw-hud-meta" id="lw-hud-meta">0 XP</div>' +
            '<div class="lw-badges" id="lw-badges" aria-label="Badges"></div>' +
          '</div>' +
          '<div class=\"lec-imgcard\" id=\"lw-imgcard\" hidden><img id=\"lw-img\" alt=\"Lecture visual\"><p id=\"lw-imgcap\"></p></div>' +
          '<div class=\"lec-points\" id=\"lw-points\"></div>' +
          '<div class=\"lec-side-note\">💡 <b>Study loop:</b> pehle audio suno → poll aaye to ruk kar vote karo → Exam Points copy mein likho → end mein rapid-fire quiz khelo. Galat ho to wahi scene dobara dekho!</div>' +
        '</aside>' +
      '</section>' +
      '<section class=\"lec-road-sec\">' +
        '<h3>🗺️ Lecture Roadmap — 26 scenes</h3>' +
        '<p>Kisi bhi scene par tap karo — lecture wahi se shuru hoga. 🗳️ = live poll · 🏁 = quiz · ⭐ = bonus · 🖼️ = image scene</p>' +
        '<div class=\"lec-road\">' + lec.scenes.map(function (sc, i) {
          return '<button type=\"button\" class=\"lec-road-it\" data-scene=\"' + i + '\"><span class=\"lec-road-n\">' + (i + 1) + '</span><span class=\"lec-road-t\">' + esc(sc.t) + '</span>' + chipHtml(sc) + '</button>';
        }).join('') + '</div>' +
      '</section>' +
      '<div class="lw-fx" id="lw-fx" aria-hidden="true"></div>' +
    '</div>';
  wireControls();
  buildScene(0, false);
  var rb = $('lw-resume');
  if (rb) rb.onclick = function () { buildScene(saved, false); scrollStage(); };
  var road = D.querySelectorAll('.lec-road-it');
  for (var r = 0; r < road.length; r++) {
    road[r].onclick = (function (k) { return function () { buildScene(k, false); scrollStage(); }; })(r);
  }
  var st = $('main-container'); if (st) st.scrollTop = 0;
  try { S.transOn = S.transOn; } catch (e) {}
}
function scrollStage() {
  var el = $('lw-stage'); if (!el) return;
  try { el.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  catch (e) { try { el.scrollIntoView(); } catch (e2) {} }
}
function wireControls() {
  var play = $('lw-play'), prev = $('lw-prev'), next = $('lw-next'), speed = $('lw-speed'), trans = $('lw-transbtn'), theatre = $('lw-theatre'), replay = $('lw-replay'), autoB = $('lw-auto'), capB = $('lw-cap'), fsB = $('lw-fs');
  if (play) play.onclick = function () { if (S.playing && !S.gatePaused) pauseLecture(); else if (S.gatePaused && S.playing) playLecture(); else if (S.playing) pauseLecture(); else playLecture(); };
  if (prev) prev.onclick = function () { if (S.idx > 0) buildScene(S.idx - 1, S.playing); };
  if (next) next.onclick = function () {
    var sc = S.lec.scenes[S.idx];
    if (sc && sc.poll && !S.pollDone) S.pollDone = true; /* skip gate */
    if (S.idx < S.lec.scenes.length - 1) buildScene(S.idx + 1, S.playing);
  };
  if (speed) speed.onclick = function () {
    var seq = [1, 1.25, 1.5, 0.75], k = seq.indexOf(S.speed);
    S.speed = seq[(k + 1) % seq.length];
    speed.textContent = S.speed + '×';
    if (S.audio) S.audio.playbackRate = S.speed;
    if (S.playing && !S.audioOK) startTimed();
  };
  if (theatre) theatre.onclick = function () {
    var wrap = $('lw-wrap'); if (!wrap) return;
    var on = wrap.classList.toggle('theatre');
    theatre.setAttribute('aria-pressed', on ? 'true' : 'false');
    theatre.classList.toggle('on', on);
  };
  if (replay) replay.onclick = function () { buildScene(S.idx, true); };
  if (autoB) { autoB.classList.toggle('on', S.autoplay !== false); autoB.setAttribute('aria-pressed', S.autoplay === false ? 'false' : 'true'); autoB.onclick = function () { S.autoplay = S.autoplay === false ? true : false; autoB.classList.toggle('on', S.autoplay); autoB.setAttribute('aria-pressed', S.autoplay ? 'true' : 'false'); say(S.autoplay ? '⏭ Auto-play ON — agla scene khud aayega!' : '⏸ Auto-play OFF — scene khatam hone par ruk jayega'); }; }
  if (capB) { capB.classList.toggle('on', !!S.capOn); capB.setAttribute('aria-pressed', S.capOn ? 'true' : 'false'); capB.onclick = function () { toggleCaptions(); }; }
  if (fsB) fsB.onclick = function () { try { if (D.fullscreenElement) { D.exitFullscreen(); } else { var lwStg = $('lw-stage'); if (lwStg && lwStg.requestFullscreen) lwStg.requestFullscreen(); } } catch (e) {} };
  var lwRail = $('lw-rail');
  if (lwRail) { var lwRBtns = lwRail.querySelectorAll('.lec-rail-it'); for (var lwRi = 0; lwRi < lwRBtns.length; lwRi++) { lwRBtns[lwRi].onclick = (function (k) { return function () { buildScene(k, false); }; })(lwRi); } }
  var sndBtn = $('lw-sound');
  if (sndBtn) sndBtn.onclick = function () { G.sound = !G.sound; saveG(); renderHUD(); if (G.sound) { ensureCtx(); sfx('correct'); } };
  if (trans) trans.onclick = function () {
    S.transOn = !S.transOn;
    trans.setAttribute('aria-pressed', S.transOn ? 'true' : 'false');
    trans.classList.toggle('on', S.transOn);
    var box = $('lw-transcript');
    if (box) { box.hidden = !S.transOn; if (S.transOn) loadTranscript(S.idx); }
  };
}

/* p42: keyboard shortcuts (active only while Lectures page is shown) */
D.addEventListener('keydown', function (e) {
  if (!$('lw-wrap') || !S.lec) return;
  var tg = e.target, tag = tg && tg.tagName;
  if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;
  var k = e.key;
  if (k === ' ') { if (tag === 'BUTTON') return; e.preventDefault(); if (S.playing && !S.gatePaused) pauseLecture(); else playLecture(); }
  else if (k === 'ArrowRight') { var lwNx = $('lw-next'); if (lwNx) lwNx.click(); }
  else if (k === 'ArrowLeft') { var lwPv = $('lw-prev'); if (lwPv) lwPv.click(); }
  else if (k === 'r' || k === 'R') { buildScene(S.idx, true); }
  else if (k === 't' || k === 'T') { var lwTh = $('lw-theatre'); if (lwTh) lwTh.click(); }
  else if (k === 'c' || k === 'C') { toggleCaptions(); }
});
/* ---------------- nav + tab wiring (mirrors NCERT Library) ---------------- */
function injectNav() {
  var anchor = $('nav-ncertlib') || $('nav-ncert');
  if (anchor && !$('nav-lectures')) {
    var b = D.createElement('button'); b.id = 'nav-lectures';
    b.setAttribute('onclick', "switchTab('lectures')");
    b.innerHTML = '<i class=\"fa-solid fa-chalkboard-user w-5 text-teal-500\"></i> Lectures';
    anchor.after(b);
  }
  var bn = $('bottom-nav');
  if (bn && !bn.querySelector('[data-tab=\"lectures\"]')) {
    var i = D.createElement('button'); i.type = 'button'; i.className = 'bn-item'; i.dataset.tab = 'lectures';
    i.setAttribute('onclick', "switchTab('lectures')");
    i.innerHTML = '<i class=\"fa-solid fa-chalkboard-user\"></i><span>Lectures</span>';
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
W.epLectures = { render: renderLectures, stop: stopLecture, go: function (i) { if (S.lec) buildScene(i, false); } };
})();
