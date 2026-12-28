/* EduPulse Lectures — whiteboard lessons in Hinglish.
   Source of the #ep-lectures-js block in index.html.
   A lecture = ordered scenes; each scene has board lines + one audio clip
   (audio/lectures/<lecture>-NN.mp3) + transcript (…-NN.txt).
   Player reveals board lines in sync with the clip; if audio is missing
   it falls back to timed reveals so the board still teaches. */
(function () {
'use strict';
var D = document, W = window;
function $(id) { return D.getElementById(id); }
function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
function pad2(n) { return (n < 10 ? '0' : '') + n; }
function fmtT(sec) { if (!isFinite(sec) || sec < 0) sec = 0; var m = Math.floor(sec / 60), s = Math.floor(sec % 60); return m + ':' + pad2(s); }

/* ---------------- lecture data ---------------- */
var LECTURES = [{
  id: 'the-living-world', title: 'The Living World', sub: 'Biology · Class XI · Chapter 1',
  mins: '~17 min', tag: 'NCERT + Allen PYQs',
  scenes: [
    { t: 'Swagat Hai!', lines: ['The Living World', 'Class 11 Biology — Chapter 1', 'Aaj: poora chapter, ek saath!', '**NCERT concepts + NEET PYQs**', 'Board pen ready hai? Chaliye shuru!'] },
    { t: 'Living World Kitna Bada Hai?', lines: ['Zindagi har jagah hai!', 'Estimated **8.7 million** species', 'Discover hue abhi sirf ~1.7 million', 'Living vs Non-living — farak kya hai?'] },
    { t: 'Growth — Andar Se Badhna', lines: ['**Growth** = size / mass mein badhotari', 'Living mein growth andar se — **intrinsic**', 'Pahaad / barf = **extrinsic** (bahar se jama)', 'Plants mein growth **indeterminate** hoti hai', 'Ek cell wale mein growth = **cell division**'] },
    { t: 'Reproduction', lines: ['Reproduction = naye jeev banana', '**Asexual:** ek parent — Amoeba, budding', '**Sexual:** gametes ka fusion', 'Exception: **mule, worker honeybee** (sterile!)', 'Isliye reproduction **essential nahi** hai'] },
    { t: 'Metabolism', lines: ['**Metabolism** = saari chemical reactions ka total', '**Anabolism:** banna (photosynthesis)', '**Catabolism:** tootna (respiration)', 'Liver = metabolic factory', 'Test-tube reactions = living metabolism **nahi**'] },
    { t: 'Cellular Organisation', lines: ['**Cell** = life ki sabse chhoti unit', 'Bacteria = 1 cell, hum = trillions', '**Prokaryote:** nucleus nahi | **Eukaryote:** nucleus hai', 'Har living body cells se bani hai'] },
    { t: 'Consciousness', lines: ['**Consciousness** = surroundings ko feel karna', 'Light, temperature, touch, chemicals = **stimuli**', 'Plants bhi respond karte hain!', 'Insaan mein hai **self-consciousness**'] },
    { t: 'Recap + PYQ', lines: ['Growth ✓  Reproduction ✓  Metabolism ✓', 'Cellular organisation ✓  Consciousness ✓', '**PYQ (Allen):** Reproduction defining property kyun nahi?', 'A) Unicellular mein cell division hota hai', 'B) Multicellular dono methods use karte hain', 'C) **Kuch jeev sterile hote hain**', 'D) Reproduction sab living mein hota hai'] },
    { t: 'Classification Kyun Zaroori?', lines: ['Itni zyada diversity — yaad kaise rakhein?', 'Har jeev ko **naam** dena zaroori hai', 'Pehchan (identification) chahiye', 'Isiliye aayi **taxonomy**'] },
    { t: 'Taxonomy & Systematics', lines: ['**Taxonomy** = classification ka science', 'Father of Taxonomy = **Linnaeus**', '**Systematics** = taxonomy + evolutionary history', 'Binomial naam: **Mangifera indica**', 'Genus capital letter, species chhota letter'] },
    { t: 'Hierarchy Ki Seedhi', lines: ['Kingdom → Phylum → Class → Order', '→ Family → Genus → **Species**', 'Mnemonic: **K**ing **P**hilip **C**ame **O**ver', '**F**or **G**ood **S**paghetti', 'Hum: genus **Homo**, species **sapiens**', 'Upar = bada group | Neeche = zyada similarities'] },
    { t: 'Taxonomical Aids — I', lines: ['**Herbarium:** sookhi plant sheet + label', 'Label = jagah + date + local naam', '**Botanical Garden:** living plants', 'Example: **Kew Garden**, London'] },
    { t: 'Taxonomical Aids — II', lines: ['**Zoological Park:** living animals', 'Natural jaise mahol mein study', '**Museum:** preserved specimens', '**Key:** dichotomous — haan / naa steps', 'Key se koi bhi pehchan kar sakta hai'] },
    { t: 'PYQ — Metabolism', lines: ['**PYQ (Allen):** Metabolism can be defined as?', 'A) Body ke bahar ki saari reactions', 'B) Sirf kuch khaas cells ki reactions', 'C) **Living body ki saari reactions ka total**', 'D) Cells ke bahar hone wali reactions'] },
    { t: 'PYQ — Hierarchy', lines: ['**PYQ (Allen):** Hierarchy ke baare mein sahi kya hai?', 'A) Upar jaane par common characters badhte hain', 'B) Upar jaane par common characters ghatte hain', 'C) Neeche taxa mein shared characters zyada hote hain', 'D) **B aur C dono**'] },
    { t: 'PYQ — Galat Statement Chuno', lines: ['**PYQ (Allen):** Find the incorrect statement', 'A) Growth, reproduction, consciousness = features', 'B) Growth-reproduction = defining characters ✗', 'C) Metabolism, cellular org., consciousness = defining', 'D) Living = self-replicating, evolving, regulating'] },
    { t: 'Traps Board', lines: ['Trap 1: Reproduction **≠ essential** characteristic', 'Trap 2: Test-tube reaction **≠ metabolism**', 'Trap 3: Pahaad ki growth **≠ living growth**', 'Trap 4: Lowest rank = **Species**', 'Trap 5: Genus hamesha **capital** letter se'] },
    { t: 'Rapid Revision', lines: ['Growth — andar se badhna', 'Metabolism — reactions ka total', 'Consciousness — feel karna', 'Hierarchy — **7 steps** yaad rakho', 'King Philip Came Over For Good Spaghetti'] },
    { t: 'Exam Strategy', lines: ['NEET style: **statement-based** questions', 'NCERT lines se seedhe questions', 'Assertion-Reason bhi aata hai', '**1–2 Qs pakke** — scoring chapter hai'] },
    { t: 'Wrap-Up', lines: ['Aaj: characteristics + taxonomy + aids', 'Ab app mein **practice set** lagao', 'Galtiyon ko notebook mein likho', 'Next lecture: **Biological Classification**'] }
  ]
}];
var UPCOMING = [
  { title: 'Biological Classification', sub: 'Biology · Class XI · Chapter 2' },
  { title: 'Plant Kingdom', sub: 'Biology · Class XI · Chapter 3' }
];

/* ---------------- player state ---------------- */
var S = { lec: null, idx: 0, playing: false, wantPlay: false, audio: null, audioOK: false, timer: null, endTimer: null, shown: 0, speed: 1, transOn: false, transCache: {} };
function audioUrl(i) { var n = i + 1; return 'audio/lectures/living-world-' + pad2(n) + '.mp3'; }
function txtUrl(i) { var n = i + 1; return 'audio/lectures/living-world-' + pad2(n) + '.txt'; }
function fmtLine(s) {
  return esc(s).replace(/\*\*([^*]+)\*\*/g, '<span class="lw-hl">$1</span>');
}
function stopTimers() { if (S.timer) { clearInterval(S.timer); S.timer = null; } if (S.endTimer) { clearTimeout(S.endTimer); S.endTimer = null; } }
function stopLecture() {
  S.playing = false; S.wantPlay = false; stopTimers();
  if (S.audio) { try { S.audio.pause(); } catch (e) {} }
  setPlayIcon();
}
function lineEls() { return D.querySelectorAll('#lw-lines .lw-line'); }
function revealNext() {
  var els = lineEls(); if (S.shown < els.length) { els[S.shown].classList.remove('lw-hide'); S.shown++; }
  return S.shown < els.length;
}
function revealAll() { var els = lineEls(); for (var k = 0; k < els.length; k++) els[k].classList.remove('lw-hide'); S.shown = els.length; }
function revealFrac(f) {
  var els = lineEls(), want = Math.floor(f * els.length);
  while (S.shown < want && S.shown < els.length) { els[S.shown].classList.remove('lw-hide'); S.shown++; }
  setProgress((S.idx + Math.min(1, Math.max(0, f))) / S.lec.scenes.length);
}
function setProgress(f) { var b = $('lw-prog-bar'); if (b) b.style.width = Math.round(Math.min(1, Math.max(0, f)) * 100) + '%'; }
function setTime(t) { var el = $('lw-time'); if (el) el.textContent = t; }
function setCount() { var el = $('lw-count'); if (el) el.textContent = 'Scene ' + (S.idx + 1) + ' / ' + S.lec.scenes.length; }
function setPlayIcon() {
  var b = $('lw-play'); if (!b) return;
  b.innerHTML = S.playing ? '<i class="fa-solid fa-pause"></i>' : '<i class="fa-solid fa-play"></i>';
  b.setAttribute('aria-label', S.playing ? 'Pause lecture' : 'Play lecture');
}
function startFallback() {
  stopTimers();
  S.timer = setInterval(function () {
    if (!S.playing) return;
    if (revealNext()) { setProgress((S.idx + 0.05) / S.lec.scenes.length); }
    else { stopTimers(); S.endTimer = setTimeout(function () { if (S.playing) advance(); }, 1700 / S.speed); }
  }, Math.round(1150 / S.speed));
}
function playLecture() {
  S.playing = true; S.wantPlay = true; setPlayIcon();
  var a = S.audio;
  if (a) {
    var p = null;
    try { p = a.play(); } catch (e) { p = null; }
    if (p && p.catch) p.catch(function () {});
    if (!S.audioOK) startFallback();
  } else startFallback();
}
function pauseLecture() {
  S.playing = false; S.wantPlay = false; setPlayIcon(); stopTimers();
  if (S.audio) { try { S.audio.pause(); } catch (e) {} }
}
function advance() {
  if (!S.lec) return;
  if (S.idx >= S.lec.scenes.length - 1) { pauseLecture(); setProgress(1); return; }
  buildScene(S.idx + 1, S.playing);
}
function loadTranscript(i) {
  var box = $('lw-transcript'); if (!box) return;
  var sc = S.lec.scenes[i];
  box.innerHTML = '<div class="lec-trans-h">' + esc(sc.t) + ' — Transcript</div><p class="lec-trans-loading">Transcript load ho raha hai…</p>';
  var url = txtUrl(i);
  if (S.transCache[url]) { box.innerHTML = '<div class="lec-trans-h">' + esc(sc.t) + ' — Transcript</div><p>' + esc(S.transCache[url]) + '</p>'; return; }
  fetch(url).then(function (r) { if (!r.ok) throw new Error('nf'); return r.text(); }).then(function (t) {
    S.transCache[url] = t;
    if (S.idx === i) box.innerHTML = '<div class="lec-trans-h">' + esc(sc.t) + ' — Transcript</div><p>' + esc(t) + '</p>';
  }).catch(function () {
    if (S.idx === i) box.innerHTML = '<div class="lec-trans-h">' + esc(sc.t) + ' — Transcript</div><p>Transcript jald hi aa raha hai — pehle audio suno, board par saare points likhe hain.</p>';
  });
}
function buildScene(i, autoplay) {
  stopTimers();
  if (S.audio) { try { S.audio.pause(); S.audio.src = ''; } catch (e) {} S.audio = null; }
  S.idx = i; S.shown = 0; S.audioOK = false;
  var sc = S.lec.scenes[i];
  var board = $('lw-board'); if (!board) return;
  board.innerHTML = '<div class="lw-title">' + esc(sc.t) + '</div><div id="lw-lines">' +
    sc.lines.map(function (l) { return '<div class="lw-line lw-hide">' + fmtLine(l) + '</div>'; }).join('') + '</div>';
  setCount(); setProgress(i / S.lec.scenes.length); setTime('--:--');
  if (S.transOn) loadTranscript(i);
  var a = new Audio(); a.preload = 'metadata'; a.playbackRate = S.speed; a.src = audioUrl(i);
  S.audio = a;
  a.addEventListener('loadedmetadata', function () { if (S.audio === a) setTime('0:00 / ' + fmtT(a.duration)); });
  a.addEventListener('playing', function () { if (S.audio === a) { S.audioOK = true; stopTimers(); } });
  a.addEventListener('timeupdate', function () {
    if (S.audio !== a || !S.playing) return;
    var f = a.duration ? a.currentTime / a.duration : 0;
    revealFrac(f); setTime(fmtT(a.currentTime) + ' / ' + fmtT(a.duration));
  });
  a.addEventListener('ended', function () { if (S.audio !== a) return; revealAll(); setProgress((S.idx + 1) / S.lec.scenes.length); advance(); });
  a.addEventListener('error', function () { if (S.audio === a) { S.audioOK = false; if (S.wantPlay) startFallback(); } });
  if (autoplay) playLecture(); else setPlayIcon();
}

/* ---------------- page render ---------------- */
function renderLectures() {
  var main = $('main-container'); if (!main) return;
  stopLecture();
  var lec = LECTURES[0];
  S.lec = lec;
  var chips = [[lec.mins], ['Hinglish'], [lec.scenes.length + ' scenes'], [lec.tag]];
  main.innerHTML =
    '<div class="lec-wrap">' +
      '<section class="lec-head">' +
        '<span class="lec-kicker"><i class="fa-solid fa-chalkboard-user" aria-hidden="true"></i> EduPulse Lectures</span>' +
        '<h2>' + esc(lec.title) + '</h2>' +
        '<p>Ek board, ek marker, poora chapter — Hinglish mein, NCERT extracts aur Allen PYQs ke saath.</p>' +
        '<div class="lec-chips">' + chips.map(function (c) { return '<span>' + esc(c[0]) + '</span>'; }).join('') + '</div>' +
      '</section>' +
      '<section class="lec-pick" aria-label="Lectures">' +
        '<button type="button" class="lec-card on" aria-current="true">' +
          '<span class="lec-card-ic"><i class="fa-solid fa-chalkboard-user" aria-hidden="true"></i></span>' +
          '<span class="lec-card-tx"><b>The Living World</b><small>Biology · Class XI · Chapter 1</small></span>' +
          '<span class="lec-live">Board par live</span>' +
        '</button>' +
        UPCOMING.map(function (u) {
          return '<button type="button" class="lec-card" disabled>' +
            '<span class="lec-card-ic"><i class="fa-solid fa-lock" aria-hidden="true"></i></span>' +
            '<span class="lec-card-tx"><b>' + esc(u.title) + '</b><small>' + esc(u.sub) + '</small></span>' +
            '<span class="lec-soon">Jald aa raha hai</span></button>';
        }).join('') +
      '</section>' +
      '<section class="lec-stage">' +
        '<div class="lec-board-shell">' +
          '<div class="lec-board" id="lw-board" aria-live="polite"></div>' +
          '<div class="lec-tray" aria-hidden="true"><span class="mk mk-blue"></span><span class="mk mk-black"></span><span class="mk mk-red"></span><span class="mk mk-green"></span></div>' +
        '</div>' +
        '<div class="lec-controls">' +
          '<button type="button" class="lec-cbtn" id="lw-prev" aria-label="Pichhla scene"><i class="fa-solid fa-backward-step"></i></button>' +
          '<button type="button" class="lec-play" id="lw-play" aria-label="Play lecture"><i class="fa-solid fa-play"></i></button>' +
          '<button type="button" class="lec-cbtn" id="lw-next" aria-label="Agla scene"><i class="fa-solid fa-forward-step"></i></button>' +
          '<div class="lec-prog"><i id="lw-prog-bar"></i></div>' +
          '<span class="lec-count" id="lw-count"></span>' +
          '<span class="lec-time" id="lw-time">--:--</span>' +
          '<button type="button" class="lec-pill" id="lw-speed" aria-label="Playback speed">1×</button>' +
          '<button type="button" class="lec-pill" id="lw-transbtn" aria-pressed="false">Transcript</button>' +
        '</div>' +
        '<div class="lec-transcript" id="lw-transcript" hidden></div>' +
      '</section>' +
    '</div>';
  wireControls();
  buildScene(0, false);
  var st = $('main-container'); if (st) st.scrollTop = 0;
}
function wireControls() {
  var play = $('lw-play'), prev = $('lw-prev'), next = $('lw-next'), speed = $('lw-speed'), trans = $('lw-transbtn');
  if (play) play.onclick = function () { if (S.playing) pauseLecture(); else playLecture(); };
  if (prev) prev.onclick = function () { if (S.idx > 0) buildScene(S.idx - 1, S.playing); };
  if (next) next.onclick = function () { if (S.idx < S.lec.scenes.length - 1) { revealAll(); buildScene(S.idx + 1, S.playing); } };
  if (speed) speed.onclick = function () {
    var seq = [1, 1.25, 1.5, 0.75], k = seq.indexOf(S.speed);
    S.speed = seq[(k + 1) % seq.length];
    speed.textContent = S.speed + '×';
    if (S.audio) S.audio.playbackRate = S.speed;
    if (S.playing && !S.audioOK) startFallback();
  };
  if (trans) trans.onclick = function () {
    S.transOn = !S.transOn;
    trans.setAttribute('aria-pressed', S.transOn ? 'true' : 'false');
    trans.classList.toggle('on', S.transOn);
    var box = $('lw-transcript');
    if (box) { box.hidden = !S.transOn; if (S.transOn) loadTranscript(S.idx); }
  };
}

/* ---------------- nav + tab wiring (mirrors NCERT Library) ---------------- */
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
W.epLectures = { render: renderLectures, stop: stopLecture };
})();
