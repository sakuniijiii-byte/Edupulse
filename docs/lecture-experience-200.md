# EduPulse Lecture Experience — Deep Research: 200 Enhancement Points

**Date:** 2026-12-28 · **Scope:** EduPulse web lecture player (`Js/lectures.js`) for NCERT Class XI Biology Ch.1 "The Living World" (12 scenes, ~15 min), plus the wider app (Library/Reader).
**Method:** Five evidence streams — (1) retrieval practice & interactive video research, (2) learner-facing player/accessibility standards (WCAG 2.1 AA, university LMS players), (3) spaced-repetition science, (4) gamification/habit research, (5) whiteboard-animation learning science — mapped point-by-point onto EduPulse's real player.

### Legend
- ★ = implemented on this branch (p57–p60; batch noted) · ✓ = already shipped before p57 (p42–p55) · ○ = backlog — **P1** quick win (≤½ day), **P2** medium, **P3** big/platform.

### Evidence anchors (one line each)
- Interpolated quizzes cut mind-wandering from ~39% to ~19% and raised final scores (Szpunar et al., PNAS 2013; replicated N=703, 2025).
- Retrieval practice + feedback beats restudying at 1 week, 56% vs 42% recall (Roediger & Karpicke 2006; Dunlosky et al. 2013 rate only practice-testing & distributed practice "high utility").
- Distributed practice across 317 experiments: spaced 47.3% vs massed 36.7% (Cepeda et al. 2006); best gap ≈ 10–20% of the retention horizon (Cepeda et al. 2008).
- Digital flashcards: dose-dependent grade gains, ~3× pass odds in an 799-student quasi-experiment.
- Streaks work via loss aversion; 7-day streakers are 2.4× likelier to return tomorrow — but rewards must attach to *recall/review behaviour*, not app-opening, and need a "freeze" so one miss doesn't end the habit (Duolingo A/B +3.3% D14 retention when 1 lesson counts).
- Whiteboard/progressive drawing beats slides/text/audio on retention (3.8/5 vs 3.3–3.4) and still leads 1 week later (Brosnan & Hasso 2025, n=521); progressive drawing also lowers mental load and story-wrapping raises transfer (Schneider et al. 2023). Mayer: segmenting 1.36, synchronising 1.30, off-loading 1.17.
- Standard learner-player feature set (Video Studio/Kaltura/DCMP): resume, searchable+downloadable transcript, caption settings (size/colour/background), speed 0.5–2×, ±10s, knowledge-checks, pop-out/mini player, offline download.

---

## A. Player core & navigation (16)
1. **Draggable timeline, in-place seek** (no scene rebuild on scrub) — zero perceived lag. ✓
2. **±10s skip buttons + J/L keys.** ✓
3. **Number keys 0–9 seek to scene %** — jump to "alag chapter-portion" instantly. ★p58
4. **Chapter/scene list with tap-to-jump + done ticks.** ✓
5. **Prev/next scene buttons + ←/→ arrows.** ✓
6. **Autoplay-next with 3s countdown chip (tap to stay)** instead of abrupt cut. ★p58
7. **Loop-scene toggle** for drilling one concept. ★p57
8. **A–B segment loop** ([ ] keys, range label) for one dense line. ★p58
9. **Scrub tooltip: time + the caption sentence at that point** — "kya bola tha wahan?" without committing. ★p60
10. **Landscape fullscreen + in-page fake-fullscreen fallback** (iframe-safe). ✓
11. **Mini-dock floating player** — shrink stage to a corner tile and keep browsing the app. ★p60
12. **Theatre/focus mode** hides sidebar, widens stage. ★p57
13. **Auto-hide chrome** (YouTube-style minibar on idle). ✓
14. **Instant replay (R key).** ✓
15. **Continue-watching card** on the Lectures home (last scene + progress %). ○P1
16. **Full keyboard-only operation with visible focus rings** (WCAG 2.1.1/2.4.7). ○P1

## B. Touch gestures & mobile theatre (12)
17. **Tap = play/pause.** ✓
18. **Double-tap left/right third = ∓10s** (repeat taps accumulate; flash label confirms). ★p58
19. **Double-tap centre = fullscreen.** ★p58
20. **Horizontal swipe = prev/next scene.** ★p58
21. **Long-press right side = temporary 2×** (release restores) — the YouTube pattern. ★p60
22. **≥44px touch targets** on all controls (platform guideline). ○P1 audit
23. **Flash icon feedback** for every invisible gesture outcome. ✓
24. **Controls pinned to stage bottom, thumb-reach** (no mid-screen strip). ✓ (p55)
25. **Rotate-device nudge** when starting fullscreen in portrait on phones. ○P2
26. **Pinch-zoom on diagrams/tables** for dense PDF tables. ○P2
27. **Double-tap teacher face = audio-only toggle** (screen real-estate intuition). ★p60
28. **Edge-swipe back to Library** from player. ○P3

## C. Captions, transcript & accessibility (16)
29. **Synced captions with toggle (C key)** — 74% of learners use captions even without hearing loss. ✓
30. **Caption sizes A−/A/A+, persisted.** ★p57
31. **Clickable transcript (tap line → seek).** ★p57
32. **Transcript live search/filter.** ★p57
33. **Word-by-word (karaoke) caption highlighting** — board lines already highlight per-word; captions should too. ○P1
34. **Caption position top/bottom choice.** ○P2
35. **Caption background/contrast presets** (semi-transparent box = most reliable). ○P2
36. **Dyslexia-friendly font option** (letter-spacing, no italics). ○P2
37. **Audio-description of diagrams** ("ye table dikha raha hai…") — WCAG 1.2.5. ○P3
38. **ARIA slider semantics on timeline** (role/valueText "1 minute 24 seconds of 5 minutes") + labelled controls. ○P1
39. **aria-live announcements** for scene change / poll / quiz result. ○P1
40. **prefers-reduced-motion respected everywhere** (currently partial). ○P1
41. **Downloadable transcript (.txt/VTT)** for offline study & screen readers. ○P1
42. **Bilingual caption lines (EN + HI toggle).** ○P3
43. **Caption sync offset ±0.5s** user trim. ○P2
44. **High-contrast board theme + light-board theme** toggle. ○P2

## D. Interactivity, polls & retrieval practice (16)
45. **Gated PYQ poll mid-lecture** (must answer to continue) — EchoVideo/VidKavach pattern. ✓
46. **Poll timer + instant right/wrong + explanation.** ✓
47. **Per-scene Quick-Check MCQ with why-feedback** at scene end. ★p59
48. **Auto-open quiz at segment end** (interpolated retrieval — Szpunar effect). ★p59
49. **Wrong answer auto-flags scene into revision.** ★p59
50. **Always-skippable** (except the one PYQ gate) — autonomy protects motivation. ★p59
51. **Question bank per scene** (rotate Allen ex1/ex2/ex3 items; 2–3 per scene). ○P1
52. **Free-recall prompt before MCQ** ("3 defining features bina dekhe batao") — Roediger: production > recognition. ○P2
53. **Confidence tap before reveal** (Sure/Half/Guessing) to train calibration. ○P2
54. **Wrong → auto-jump back to the explaining timestamp** after feedback. ○P1
55. **Progressive hints** (pehle chhota hint, phir bada) before locking an answer. ○P1
56. **Pause-and-predict prompts** mid-scene ("Van den… isko kya kahenge?"). ○P2
57. **Cloze board words** — narration blanks a key term, learner types/taps it. ○P2
58. **Timed rapid-fire round** (60s chapter facts) after lecture complete. ○P2
59. **Quiz history per scene** feeds mastery analytics. ○P1 (data already saved)
60. **Flashcard flip-mode** built from the same quiz items. ○P1 (see F)

## E. Memory, resume & personalization (14)
61. **Resume position (scene + fraction), restored with status hint.** ★p57
62. **Playback speed remembered across visits.** ★p57
63. **Caption size + loop preference remembered.** ★p57
64. **Scene done-set (green ticks) persisted.** ✓
65. **"Where was I" card** — last scene title + last caption line on reopen. ○P1
66. **Last-opened lecture auto-focus** in Library continue row. ○P2
67. **Exam-date aware plan** ("NEET 2026 tak 88 chapters — roz 1 scene"). ○P2
68. **Per-mode prefs**: audio-only default on metered data. ○P2
69. **Board theme memory** (with #44). ○P2
70. **Smart rewatch**: on replay, offer "skip recap / seedha quiz". ○P3
71. **Multiple local profiles** (shared family phone). ○P3
72. **Server sync of progress** across devices. ○P3
73. **Session restore** of last app tab. ✓ (app shell)
74. **Per-subject speed presets** (Bio slow, revision fast). ○P3

## F. Revision, flashcards & spaced repetition (16)
75. **Revision queue (flagged moments tap-to-jump).** ★p59
76. **Bookmarks (B, ≤50) with jump/delete.** ★p57
77. **Leitner boxes for flagged scenes** — review after 1d → 3d → 7d → 14d, wrong resets to box 1. ○P1
78. **Auto-flashcards from board points** (term → definition, both directions). ○P1
79. **Glossary terms become cards** (16 terms already defined). ○P1
80. **Cloze-deletion cards** ("Linnaeus ne ___ naam diya"). ○P1
81. **Daily 5-min "Aaj ka revision"** session mixing due flags + cards. ○P1
82. **Wrong-quiz pool re-tests until 2 clean passes** (Rawson & Dunlosky spacing protocol). ○P1
83. **Forgetting-curve mini-viz** on revision card ("kal bhool jaoge — aaj dekho"). ○P2
84. **Interleaved revision** (mix chapters/topics, not blocked). ○P2
85. **Audio revision mode** — cards read aloud by TTS for commute walks. ○P2
86. **Exam-eve rapid mode** — only trap tables + mnemonics + summary scenes. ○P1
87. **Printable one-page revision sheet per chapter** (print stylesheet from notes export). ○P2
88. **Weak-scene detector**: wrong quizzes + flags aggregated → "kamzor scenes" list. ○P1
89. **Revision-due badge** on Lectures nav (auto-expires when done). ○P1
90. **Feynman check**: "apne shabdon mein samjhao" (typed, self-rated). ○P3

## G. Notes, bookmarks & export (14)
91. **Per-scene important-points panel** synced to playback. ✓
92. **Copy current-scene points.** ✓
93. **Copy full-lecture notes** (points + quiz answers + flags + bookmarks + score). ★p59
94. **Download notes .txt.** ★p59
95. **Bookmarks with timestamps in export.** ★p59
96. **Bookmark pins on the timeline** (visible dots while scrubbing). ○P1
97. **Personal note text per bookmark** ("ye doubt tha"). ○P1
98. **Global find** across notes/bookmarks/transcript. ○P1
99. **Scene auto-summary** (top-3 points) pinned in Notes. ○P1
100. **Markdown export variant** (paste into Obsidian/Notion). ○P1
101. **PDF export** of notes. ○P2
102. **Share via WhatsApp/Share sheet** (timestamped scene link). ○P2
103. **Pause-screen sketchpad** (draw over paused board). ○P3
104. **Report-a-mistake** per line (feeds content fixes). ○P3

## H. Motivation & gamification (14)
105. **Daily goal = smallest valid unit** (1 scene OR 5 revision cards — floor, not ceiling). ○P1
106. **Study streak counter** attached to *recall/review* days, not app-opens. ○P1
107. **Streak freeze** — 1 free miss/week, auto-applied, no explanation. ○P1
108. **XP for mastery only** (correct quiz, scenes completed, revisions) — never for watching. ○P2
109. **Levels** (Learner → Scholar → Achiever) from XP thresholds. ○P2
110. **Badges**: chapter complete, 7-day streak, perfect quiz, revision-warrior. ○P2
111. **Weekly goal ring** in Lectures header (visual progress, no punishment). ○P2
112. **Kind reminder** (≤1/day, never blame; opt-in Notifications). ○P2
113. **Celebration on lecture complete** (face + status). ✓
114. **Chapter progress bar** from done-set. ✓
115. **8-week re-commit cycle** with gentle restart prompt. ○P3
116. **Shared streak with 2–5 buddies** (link-based, no feed). ○P3
117. **No hearts/lives locking content** (overjustification research: rewards can crowd out intrinsic drive). ○P3 design rule
118. **Streak salience**: intact streak shown prominently same-day ("aaj ka din bacha lo"). ○P2

## I. Visual teaching — board, diagrams, tables (14)
119. **Word-by-word board writing synced to narration.** ✓
120. **Chalk draw-in diagrams** (stroke animation, not card blocks). ✓
121. **Diagram ↔ table switch** per scene (visual → tabular compression). ✓
122. **Diagram spotlight** (board dims when table/diagram is the content). ★p58
123. **Teacher face: lip-sync + expressions** (social agency cue). ✓
124. **Progressive disclosure cues** (Mayer segmenting — small reveals, not walls). ✓
125. **Story wrapper per scene** (problem/person first, concept second — ↑transfer in Schneider 2023). ○P2
126. **Cueing: arrow/highlight pulses** on the exact diagram part being narrated (de Koning). ○P1
127. **Row-by-row table filling** synced to cues. ✓
128. **Misconception callouts** ("exam me ye galti hoti hai") trap tables. ✓
129. **Uniform 16:9 stage** (board + diagram + face, no jumpy ratios). ✓
130. **Consistent term colour-coding** (Genus teal, Species amber…) across all scenes. ○P1 systematise
131. **Auto-zoom to narrated diagram region** for dense tables. ○P2
132. **Blank-board recall animation** (board erases → learner recalls → reveal). ○P2

## J. Audio, voice & A/V sync (12)
133. **Chunk-aligned narration scripts** (per-paragraph cues, measured durations). ✓
134. **Near-zero A/V drift** (weighted cue starts + gates). ✓
135. **Timed-clock fallback** if audio file fails. ✓
136. **Audio-only mode** (board hides, face + captions stay; saves battery/data). ★p60
137. **Pitch-preserved speed** (playbackRate native). ✓
138. **Replay-last-sentence button** (seek to current caption start). ○P1
139. **Tap-a-term pronunciation** (glossary term → TTS speaks it). ○P2
140. **Per-scene loudness normalization.** ○P2
141. **Auto slower speed on dense scenes** (user can override). ○P2
142. **Soft background bed toggle** under narration. ○P3
143. **Media Session API** (lockscreen play/pause/next + title). ○P1
144. **Pause on headphone disconnect** (media-session behaviour). ○P3

## K. Speed & study efficiency (12)
145. **Speed cycle 0.5–2×** button. ✓
146. **< / > keys step speed down/up.** ★p60
147. **Hold-L / long-press = temporary 2×**, release restores. ★p60
148. **Variable-speed guidance**: 1× new material, 1.5× revision (in-app hint). ○P2
149. **Skip-intro on rewatch.** ○P2
150. **Jump chips**: "Table yahan hai →" / "Quiz yahan hai →" in Notes. ○P1
151. **Autoplay-next toggle.** ✓
152. **Multi-scene batch play** (scenes 3–5 continuous). ○P2
153. **Command palette (Ctrl+K)** — jump to scene/term/bookmark by typing. ○P2
154. **<2-min daily revision speedrun** (due cards at 1.5×). ○P2
155. **Voice control** ("agla scene") via Web Speech. ○P3
156. **Silence-skip** in revision audio mode. ○P3

## L. Analytics, progress & insights (12)
157. **Per-scene completion ticks.** ✓
158. **Quiz score line** (correct/total + attempted). ★p59
159. **Weak-scene list** (wrong quiz + flags aggregated). ○P1
160. **Weekly summary card** (scenes done, quiz %, streak, revision due). ○P1
161. **Contribution heatmap** (GitHub-style study grid). ○P2
162. **Syllabus % + exam countdown planner.** ○P2
163. **Confusion hotspots** (most-replayed 10s windows tracked from seeks). ○P2
164. **Drop-off self-awareness** ("tum aksar yahan rukte ho"). ○P2
165. **Mastery estimate per scene** (quiz + flags + completion → 0–100%). ○P2
166. **Streak/XP history sparkline.** ○P3
167. **Export progress JSON** (backup/transfer). ○P3
168. **Shareable progress card** (image/text for parents/friends). ○P3

## M. Content enrichment & exam mastery (14)
169. **Every NCERT line covered** in board/narration. ✓
170. **Popular one-shot & PDF tricks** (trap tables, mnemonics, × tables). ✓
171. **Allen PYQ as gated poll** (DL0014). ✓
172. **Full Allen practice mode** (ex1/ex2/ex3 Q-banks as in-app timed sets). ○P1
173. **NEET-tagged points** ("NEET 2021 me poocha gaya") markers. ○P2
174. **Mnemonic flashcards** (MRS GREN, King Philip…) into revision deck. ○P1
175. **Trap-of-the-day** surfaced in Notes (rotating). ○P2
176. **Diagram-label recall** (labels blanked, guess-then-reveal). ○P2
177. **Compare/contrast card pairs** (Flora vs Manual, living vs non-living). ○P1
178. **NCERT Exemplar question mode.** ○P2
179. **Forward-link callouts** ("ye Evolution ch. me wapas aayega"). ○P2
180. **Hindi-medium glossary** (Devanagari terms + meanings). ○P2
181. **15-minute one-shot cut** auto-compiled (summary + trap scenes). ○P3
182. **Distractor explanations** on practice MCQs (why each wrong option is wrong). ○P2

## N. Platform, offline & ecosystem (10)
183. **Fully on-device** (no account/server needed to study). ✓
184. **Offline lecture audio** (local files, works without network). ✓
185. **PWA installable + offline shell.** ○P2
186. **Data-saver default** (audio-only auto-on metered/2G). ○P2
187. **Real PiP via Document-Picture-in-Picture** where available (mini-dock fallback shipped). ○P2
188. **Lazy scene loading** (fetch caption/audio per scene, preload next only). ✓
189. **Battery-saver in audio-only** (face animation pauses). ○P2
190. **Cast/AirPlay** support. ○P3
191. **Keyboard+touch parity audit** pass. ○P1
192. **Large-text UI mode** (app-wide font scale). ○P2

## O. Community, sharing & accountability (8)
193. **Share-this-moment** (copies app link + scene + timestamp). ○P2
194. **Share quiz score card** (text/image). ○P2
195. **Buddy streak link** (2–5 people, absence-visible only). ○P3
196. **Personalised face greeting** on streak milestones ("7 din ho gaye!"). ○P2
197. **Quote-of-the-lecture share card** (nice line → pretty card). ○P3
198. **Classroom/shared-device mode** (teacher picks chapter, students self-pace). ○P3
199. **Local discussion prompt** per scene (self-note, no backend). ○P3
200. **Family leaderboard** on one device (opt-in names). ○P3

---

## Top-10 quick wins (P1, do next)
1. #77–82, #88–89 — **Revision engine**: Leitner boxes + auto-cards + daily revision + weak-scene list (biggest evidence-backed gap).
2. #172 + #51 — **Allen practice mode** & per-scene question rotation (banks already in repo).
3. #33 — **Karaoke captions** (board words already tracked).
4. #96–100 — **Timeline bookmark pins + personal notes + global find + markdown export**.
5. #105–107 — **Daily goal floor + streak + freeze** (habit loop v1).
6. #143 — **Media Session API** (lockscreen controls; one-file change).
7. #65, #160 — **Where-was-I card + weekly summary**.
8. #38–40 — **ARIA slider/live regions + reduced-motion completion** (a11y audit pass).
9. #54–55 — **Wrong → jump-to-explanation + progressive hints**.
10. #126 — **Diagram cueing highlights** synced to narration.

## Suggested batching
- **p61 Revision engine** (#77–82, #88–89, #174, #177): Leitner scheduling over flags+quiz-wrong+glossary cards.
- **p62 Practice sets** (#172, #51, #182): Allen ex1/ex2/ex3 timed modes reusing quiz UI.
- **p63 Habits** (#105–112, #160–161, #165): daily goal, streak+freeze, XP-lite, heatmap.
- **p64 Polish/a11y** (#33, #38–41, #143, #96–100): karaoke captions, ARIA pass, media session, pins.

## Sources
- Retrieval practice & in-video quizzing: Annoto research digest (Szpunar 2013; Roediger & Karpicke 2006; Butler & Roediger 2008) — https://www.annoto.net/blog-posts/retrieval-practice-video · PMC 2025 in-lecture quizzes (N=703) — https://pmc.ncbi.nlm.nih.gov/articles/PMC11965562/ · PMC 2025 interpolated retrieval — https://pmc.ncbi.nlm.nih.gov/articles/PMC12109270/
- Player feature standards & accessibility: Blackboard Video Studio playback/accessibility — https://help.anthology.com/blackboard/student/en/course-content-and-materials/video-studio/video-studio-playback-and-accessibility.html · DCMP streaming & caption settings — https://dcmp.org/learn/391 · WCAG player best practices — https://accessible.org/video-player-accessibility-best-practices/ · Kaltura V7 player (pop-out, searchable transcript) — https://blogs.northampton.ac.uk/learntech/2024/09/03/the-new-v7-video-player-on-nile/
- Spaced repetition: Cepeda et al. 2006/2008 reviews — https://memormore.app/blogs/spaced-repetition-research · flashcard dose-response (Physiology, Leitner) — https://journals.physiology.org/doi/pdf/10.1152/advan.00138.2023 · 2026 guide & intervals — https://www.classlecture.ai/blog/spaced-repetition-flashcards · PubMed systematic review — https://pubmed.ncbi.nlm.nih.gov/42866698/
- Gamification/habits: Duolingo streak mechanics & freeze — https://www.therr.app/blog/2026/8_25_2026_gamification_of_habits.html · study-app gamification & overjustification — https://trophy.so/blog/how-to-gamify-study-revision-app · AnkiQuest evidence review (#240) — https://github.com/AnkiQuest/AnkiQuest-Server/issues/240 · gamification meta-analyses — https://lingoat.app/en/blog/gamification-language-learning-apps/
- Whiteboard animation: Brosnan & Hasso 2025 (n=521, 1-week retention) — https://blog.videoscribe.co/whiteboard-animation-beats-slides-for-retention-new-research · MTurk physics study — https://www.sciencedirect.com/science/article/abs/pii/S0360131516300550 · progressive drawing + story wrapper (Schneider 2023) — https://huddleiq.com/visual-storytelling-digital-whiteboards/
