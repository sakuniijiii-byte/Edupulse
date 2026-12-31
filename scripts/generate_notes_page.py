import json
import os

index_data = json.load(open('data/neetpulse/all-chapters-index.json'))
subjects_json = json.dumps(index_data['subjects'])
chapters_json = json.dumps(index_data['chapters'])

# Load models manifest if available
models_manifest_json = '{}'
if os.path.exists('models/manifest.json'):
    models_manifest_json = open('models/manifest.json', encoding='utf-8').read()

html_template = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
  <title>NEET Pulse Revision Notes — EduPulse PRO</title>
  <meta name="description" content="High-yield NEET revision notes library across Physics, Chemistry, Botany, and Zoology. 82 chapters, 915 revision topics, interactive 3D models, KaTeX formulas, and interactive PYQs.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
  <link rel="stylesheet" href="/assets/vendor/katex/katex.min.css">
  <script defer src="/assets/vendor/katex/katex.min.js"></script>
  <script src="https://cdn.tailwindcss.com/3.4.17"></script>
  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          colors: {
            teal: { 400: '#2dd4bf', 500: '#14b8a6', 600: '#0d9488', 700: '#0f766e' },
            slate: { 850: '#0f172a', 900: '#0b1120', 950: '#070a13' }
          },
          fontFamily: {
            sans: ['"Plus Jakarta Sans"', 'system-ui', 'sans-serif'],
            mono: ['"JetBrains Mono"', 'monospace']
          }
        }
      }
    };
  </script>
  <style>
    :root {
      --teal: #0d9488;
      --teal-light: #14b8a6;
      --bg: #f8fafc;
      --sidebar-bg: #f1f5f9;
      --card-bg: #ffffff;
      --border: #e2e8f0;
      --text: #0f172a;
      --text-muted: #64748b;
    }
    html.dark {
      --teal: #14b8a6;
      --teal-light: #2dd4bf;
      --bg: #070a13;
      --sidebar-bg: #0b1120;
      --card-bg: #0f172a;
      --border: #1e293b;
      --text: #f8fafc;
      --text-muted: #94a3b8;
    }
    body {
      background-color: var(--bg);
      color: var(--text);
      font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
      transition: background-color 0.2s, color 0.2s;
    }
    /* Scrollbar */
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb { background: rgba(148, 163, 184, 0.25); border-radius: 999px; }
    ::-webkit-scrollbar-thumb:hover { background: rgba(148, 163, 184, 0.45); }
    /* Prose styling */
    .note-prose p { margin-bottom: 0.85rem; line-height: 1.8; }
    .note-prose p:last-child { margin-bottom: 0; }
    .note-prose strong { color: var(--teal); font-weight: 800; }
    .note-prose ul { list-style: none; padding-left: 0; margin: 0.75rem 0; }
    .note-prose li { position: relative; padding-left: 1.4rem; margin-bottom: 0.4rem; line-height: 1.7; }
    .note-prose li::before {
      content: '';
      position: absolute;
      left: 0.3rem;
      top: 0.65rem;
      width: 5px;
      height: 5px;
      border-radius: 50%;
      background: var(--teal);
    }
    /* Tables */
    .note-table-wrap { overflow-x: auto; margin: 1.25rem 0; border-radius: 1rem; border: 1px solid var(--border); box-shadow: 0 4px 12px -4px rgba(0,0,0,0.04); }
    .note-table { width: 100%; border-collapse: collapse; font-size: 0.875rem; }
    .note-table th { background: color-mix(in srgb, var(--teal) 14%, var(--card-bg)); padding: 0.85rem 1.15rem; text-align: left; font-weight: 800; border-bottom: 1px solid var(--border); color: var(--text); }
    .note-table td { padding: 0.85rem 1.15rem; border-bottom: 1px solid var(--border); vertical-align: top; line-height: 1.6; }
    .note-table tr:last-child td { border-bottom: none; }
    .note-table tr:nth-child(even) td { background: color-mix(in srgb, var(--teal) 3%, transparent); }
    /* Subject Badges */
    .badge-botany { background: rgba(16, 185, 129, 0.12); color: #10b981; border: 1px solid rgba(16, 185, 129, 0.25); }
    .badge-chemistry { background: rgba(245, 158, 11, 0.12); color: #f59e0b; border: 1px solid rgba(245, 158, 11, 0.25); }
    .badge-physics { background: rgba(59, 130, 246, 0.12); color: #3b82f6; border: 1px solid rgba(59, 130, 246, 0.25); }
    .badge-zoology { background: rgba(168, 85, 247, 0.12); color: #a855f7; border: 1px solid rgba(168, 85, 247, 0.25); }
    /* Reading progress top bar */
    #reading-progress-bar { height: 3px; background: linear-gradient(90deg, #14b8a6, #6366f1, #a855f7); position: fixed; top: 0; left: 0; width: 0%; z-index: 60; transition: width 0.1s ease-out; }
    /* Focus mode */
    body.focus-mode header, body.focus-mode #reader-sidebar { display: none !important; }
    body.focus-mode #reader-main-stage { max-width: 860px !important; margin: 0 auto !important; }
    /* KaTeX typography boost */
    .katex { font-size: 1.05em; }
    /* 3D Model interactive canvas container */
    .model-3d-stage {
      perspective: 1000px;
      user-select: none;
      touch-action: none;
    }
    .model-3d-viewport {
      transition: transform 0.05s ease-out;
      transform-style: preserve-3d;
    }
    /* Print */
    @media print {
      header, .no-print, #reader-sidebar, #reading-progress-bar, #model-studio-modal { display: none !important; }
      body { background: white !important; color: black !important; font-size: 11pt !important; }
      .note-card { break-inside: avoid; border: 1px solid #ccc !important; box-shadow: none !important; margin-bottom: 1.5rem !important; }
    }
  </style>
</head>
<body class="min-h-screen flex flex-col antialiased selection:bg-teal-500 selection:text-white">

  <!-- Reading Progress Bar -->
  <div id="reading-progress-bar"></div>

  <!-- Global Header -->
  <header class="sticky top-0 z-40 backdrop-blur-xl bg-white/90 dark:bg-slate-900/90 border-b border-slate-200/80 dark:border-slate-800 transition-colors">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between gap-3">
      
      <!-- Brand Logo -->
      <div class="flex items-center gap-3">
        <a href="/" class="flex items-center gap-2.5 group">
          <div class="w-10 h-10 rounded-2xl bg-gradient-to-tr from-teal-600 via-teal-500 to-emerald-400 flex items-center justify-center text-white shadow-lg shadow-teal-500/25 group-hover:scale-105 transition-all">
            <i class="fa-solid fa-bolt-lightning text-lg"></i>
          </div>
          <div class="flex flex-col">
            <div class="flex items-center gap-1.5">
              <span class="font-black text-lg tracking-tight text-slate-900 dark:text-white">Edu<span class="text-teal-500">Pulse</span></span>
              <span class="text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded-full bg-teal-500/10 text-teal-600 dark:text-teal-400 border border-teal-500/20">PRO</span>
            </div>
            <span class="text-[10px] font-bold text-slate-400 dark:text-slate-500">Revision Notes</span>
          </div>
        </a>
      </div>

      <!-- Center: Live Search Bar in Header -->
      <div class="flex-1 max-w-md hidden sm:block relative">
        <i class="fa-solid fa-magnifying-glass absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400 text-xs"></i>
        <input id="header-search" type="text" placeholder="Search 82 chapters (e.g. Optics, Genetics)... [Press /]" class="w-full pl-9 pr-8 py-2 rounded-xl text-xs border border-slate-200 dark:border-slate-800 bg-slate-50 dark:bg-slate-950/80 focus:outline-none focus:border-teal-500 focus:ring-1 focus:ring-teal-500 text-slate-800 dark:text-slate-200 placeholder:text-slate-400 transition-all">
        <span class="absolute right-3 top-1/2 -translate-y-1/2 text-[10px] font-mono font-bold px-1.5 py-0.5 rounded bg-slate-200 dark:bg-slate-800 text-slate-400">/</span>
      </div>

      <!-- Right Navigation & Theme Toggle -->
      <div class="flex items-center gap-2">
        <div class="hidden lg:flex items-center gap-1 text-xs font-bold text-slate-600 dark:text-slate-300 mr-2">
          <a href="/" class="px-3 py-2 rounded-xl hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors flex items-center gap-1.5">
            <i class="fa-solid fa-house text-slate-400"></i> Home
          </a>
          <a href="/index.html?view=tests" class="px-3 py-2 rounded-xl hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors flex items-center gap-1.5">
            <i class="fa-solid fa-wand-magic-sparkles text-teal-500"></i> 180Q Tests
          </a>
          <a href="/index.html?tab=directory" class="px-3 py-2 rounded-xl hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors flex items-center gap-1.5">
            <i class="fa-solid fa-vault text-indigo-500"></i> Vault
          </a>
        </div>

        <!-- Light / Dark Mode Switcher -->
        <button id="theme-toggle" type="button" aria-label="Toggle visual theme" class="w-9 h-9 rounded-xl border border-slate-200 dark:border-slate-800 hover:border-teal-500 flex items-center justify-center text-slate-600 dark:text-slate-400 hover:text-teal-500 transition-colors">
          <i class="fa-solid fa-moon dark:hidden text-sm"></i>
          <i class="fa-solid fa-sun hidden dark:inline text-sm"></i>
        </button>

        <a href="/" class="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs font-bold bg-teal-500/10 text-teal-600 dark:text-teal-400 hover:bg-teal-500 hover:text-white border border-teal-500/20 transition-all">
          <i class="fa-solid fa-arrow-left"></i>
          <span class="hidden sm:inline">Back</span>
        </a>
      </div>
    </div>
  </header>

  <!-- Main View Container -->
  <main id="app" class="flex-1 w-full"></main>

  <!-- Diagram Lightbox Modal -->
  <div id="lightbox-modal" class="fixed inset-0 z-50 bg-black/80 backdrop-blur-md hidden items-center justify-center p-4">
    <div class="relative max-w-4xl w-full max-h-[90vh] flex flex-col items-center">
      <button onclick="closeLightbox()" class="absolute -top-12 right-0 text-white/80 hover:text-white text-2xl p-2 transition-colors">
        <i class="fa-solid fa-xmark"></i>
      </button>
      <img id="lightbox-img" src="" alt="Zoomed diagram" class="max-h-[80vh] w-auto rounded-2xl shadow-2xl object-contain bg-white dark:bg-slate-900 border border-slate-700">
      <p id="lightbox-caption" class="mt-3 text-sm font-bold text-slate-300 text-center"></p>
    </div>
  </div>

  <!-- Interactive 3D Model Studio Modal -->
  <div id="model-studio-modal" class="fixed inset-0 z-50 bg-black/80 backdrop-blur-md hidden items-center justify-center p-4">
    <div class="relative max-w-4xl w-full h-[85vh] bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-3xl shadow-2xl flex flex-col overflow-hidden">
      <!-- Studio Header -->
      <div class="p-4 sm:p-5 border-b border-slate-200 dark:border-slate-800 flex items-center justify-between gap-3 bg-slate-50 dark:bg-slate-950">
        <div class="flex items-center gap-2.5">
          <div class="w-9 h-9 rounded-xl bg-teal-500/10 text-teal-600 dark:text-teal-400 flex items-center justify-center text-base">
            <i class="fa-solid fa-cube"></i>
          </div>
          <div>
            <h3 id="studio-3d-title" class="font-black text-sm text-slate-900 dark:text-white leading-snug">Interactive 3D Studio</h3>
            <p class="text-[10px] text-slate-400 font-bold">Drag to orbit 360° · Scroll / Pinch to zoom</p>
          </div>
        </div>
        <div class="flex items-center gap-2">
          <button onclick="toggleStudioAutoSpin()" id="studio-spin-btn" class="px-3 py-1.5 rounded-xl text-xs font-bold border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 hover:border-teal-500 text-slate-600 dark:text-slate-300 transition-all flex items-center gap-1.5">
            <i class="fa-solid fa-arrows-rotate"></i> Auto-Spin
          </button>
          <button onclick="resetStudioCamera()" class="px-3 py-1.5 rounded-xl text-xs font-bold border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 hover:border-teal-500 text-slate-600 dark:text-slate-300 transition-all flex items-center gap-1.5">
            <i class="fa-solid fa-arrow-rotate-left"></i> Reset
          </button>
          <button onclick="close3DStudio()" class="w-8 h-8 rounded-xl border border-slate-200 dark:border-slate-800 hover:bg-rose-500 hover:text-white flex items-center justify-center text-slate-400 transition-all">
            <i class="fa-solid fa-xmark"></i>
          </button>
        </div>
      </div>
      <!-- Studio 3D Canvas Body -->
      <div class="flex-1 relative bg-slate-100 dark:bg-slate-950 flex items-center justify-center overflow-hidden" id="studio-canvas-container">
        <canvas id="studio-3d-canvas" class="w-full h-full cursor-grab active:cursor-grabbing"></canvas>
        <div id="studio-3d-loading" class="absolute inset-0 flex flex-col items-center justify-center gap-3 bg-white/80 dark:bg-slate-900/80 backdrop-blur-sm">
          <div class="w-10 h-10 rounded-2xl bg-teal-500/10 text-teal-500 flex items-center justify-center text-xl animate-spin">
            <i class="fa-solid fa-circle-notch"></i>
          </div>
          <p class="text-xs font-bold text-slate-500 dark:text-slate-400">Loading 3D Anatomy Model…</p>
        </div>
      </div>
    </div>
  </div>

  <!-- App Script & Data -->
  <script>
    (function () {
      'use strict';

      const SUBJECTS = __SUBJECTS_JSON__;
      const ALL_CHAPTERS = __CHAPTERS_JSON__;
      const MODELS_MANIFEST = __MODELS_MANIFEST_JSON__;

      // State Management
      const state = {
        subject: '',
        chapterId: '',
        materialId: '',
        search: '',
        bookmarkOnly: false,
        chapterData: null,
        loading: false,
        error: null,
        fontSize: localStorage.getItem('ep_note_font') || 'md',
        focusMode: false,
        userAnswers: {},       // Block answers: { [blockId]: { selected, correct, isCorrect } }
        numericalAnswers: {},  // Numerical question scores
        sessionScore: 0,       // Session practice score (+4 / -1)
        sessionStreak: 0,      // Current question streak
        totalAnswered: 0,
        bookmarkedMaterials: JSON.parse(localStorage.getItem('ep_bookmarks') || '[]'),
        models3DState: {}      // Interactive 3D block rotation & scale states
      };

      const chapterCache = {};

      const esc = (s) => String(s == null ? '' : s)
        .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;').replace(/'/g, '&#039;');

      function decodeText(value) {
        if (value && typeof value === 'object') value = value.text ?? value.value ?? '';
        let text = String(value == null ? '' : value);
        for (let pass = 0; pass < 2; pass += 1) {
          const candidate = text.trim();
          if (!(candidate.startsWith('"') && candidate.endsWith('"'))) break;
          try {
            const decoded = JSON.parse(candidate);
            if (typeof decoded !== 'string' || decoded === text) break;
            text = decoded;
          } catch (_) { break; }
        }
        return text
          .replace(/^"|"$/g, '').replace(/\\"/g, '"').replace(/\\'/g, "'")
          .replace(/\\n/g, '\\n').replace(/\\r/g, '').replace(/\\t/g, '  ')
          .replace(/\\\\/g, '\\\\');
      }

      function formatNoteText(raw) {
        if (!raw) return '';
        let text = decodeText(raw);
        const mathTokens = [];

        // 1. Extract Display Math \\[ ... \\] or $$ ... $$
        text = text.replace(/\\\\\\[([\\s\\S]*?)\\\\\\]|\\$\\$([\\s\\S]*?)\\$\\$/g, (_, a, b) => {
          const expr = (a || b).trim();
          let rendered = expr;
          if (typeof window.katex !== 'undefined') {
            try {
              rendered = window.katex.renderToString(expr, { displayMode: true, throwOnError: false });
            } catch (e) { rendered = expr; }
          }
          const token = '@@MATH_TOKEN_' + mathTokens.length + '@@';
          mathTokens.push(rendered);
          return token;
        });

        // 2. Extract Inline Math \\( ... \\) or $ ... $
        text = text.replace(/\\\\\\(([\\s\\S]*?)\\\\\\)|\\$([^$\\n]+)\\$/g, (_, a, b) => {
          const expr = (a || b).trim();
          let rendered = expr;
          if (typeof window.katex !== 'undefined') {
            try {
              rendered = window.katex.renderToString(expr, { displayMode: false, throwOnError: false });
            } catch (e) { rendered = expr; }
          }
          const token = '@@MATH_TOKEN_' + mathTokens.length + '@@';
          mathTokens.push(rendered);
          return token;
        });

        // 3. Sanitize non-math text
        text = text.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

        // 4. Formatting Markdown Bold & Bullets
        text = text.replace(/\\*\\*(.*?)\\*\\*/g, '<strong>$1</strong>');
        text = text.replace(/^[ \\t]*[•\\-]\\s*(.+)$/gm, '<li>$1</li>');
        text = text.replace(/(<li>.*?<\\/li>(\\n)?)+/gs, '<ul class="space-y-1.5 my-3">$&</ul>');
        text = text.replace(/\\n{2,}/g, '</p><p class="mt-3">');
        text = text.replace(/\\n/g, '<br>');

        // 5. Restore rendered Math HTML
        text = text.replace(/@@MATH_TOKEN_(\\d+)@@/g, (_, idx) => mathTokens[Number(idx)] || '');

        return '<p>' + text + '</p>';
      }

      function getSubjectMeta(subjName) {
        const lower = String(subjName || '').toLowerCase();
        if (lower.includes('botany')) {
          return {
            name: 'Botany',
            icon: 'fa-seedling',
            badge: 'badge-botany',
            accentText: 'text-emerald-500',
            accentBg: 'bg-emerald-500/10',
            borderGlow: 'hover:border-emerald-500/50 hover:shadow-emerald-500/5',
            gradient: 'from-emerald-600 to-teal-500'
          };
        }
        if (lower.includes('chem')) {
          return {
            name: 'Chemistry',
            icon: 'fa-flask-vial',
            badge: 'badge-chemistry',
            accentText: 'text-amber-500',
            accentBg: 'bg-amber-500/10',
            borderGlow: 'hover:border-amber-500/50 hover:shadow-amber-500/5',
            gradient: 'from-amber-500 to-orange-500'
          };
        }
        if (lower.includes('phys')) {
          return {
            name: 'Physics',
            icon: 'fa-atom',
            badge: 'badge-physics',
            accentText: 'text-blue-500',
            accentBg: 'bg-blue-500/10',
            borderGlow: 'hover:border-blue-500/50 hover:shadow-blue-500/5',
            gradient: 'from-blue-600 to-indigo-500'
          };
        }
        return {
          name: 'Zoology',
          icon: 'fa-dna',
          badge: 'badge-zoology',
          accentText: 'text-purple-500',
          accentBg: 'bg-purple-500/10',
          borderGlow: 'hover:border-purple-500/50 hover:shadow-purple-500/5',
          gradient: 'from-purple-600 to-pink-500'
        };
      }

      function syncUrl(push = true) {
        const url = new URL(window.location.href);
        ['subject', 'chapter', 'material'].forEach(k => url.searchParams.delete(k));
        if (state.subject) url.searchParams.set('subject', state.subject);
        if (state.chapterId) url.searchParams.set('chapter', state.chapterId);
        if (state.materialId) url.searchParams.set('material', state.materialId);
        const target = url.pathname + url.search;
        if (push) history.pushState({}, '', target);
        else history.replaceState({}, '', target);
      }

      function readUrl() {
        const params = new URLSearchParams(window.location.search);
        state.subject = params.get('subject') || '';
        state.chapterId = params.get('chapter') || '';
        state.materialId = params.get('material') || '';
      }

      async function loadChapterData(chId) {
        if (chapterCache[chId]) return chapterCache[chId];
        state.loading = true;
        render();
        try {
          const res = await fetch('/data/neetpulse/revision-chapter/' + encodeURIComponent(chId) + '.json');
          if (!res.ok) throw new Error('HTTP ' + res.status + ' - Chapter could not be loaded');
          const data = await res.json();
          chapterCache[chId] = data;
          state.chapterData = data;
          state.loading = false;
          state.error = null;
          if (!state.materialId && data.materials && data.materials.length > 0) {
            state.materialId = data.materials[0].id;
          }
          render();
        } catch (err) {
          state.loading = false;
          state.error = err.message || 'Error loading chapter notes';
          render();
        }
      }

      // Actions
      window.navToHome = function () {
        state.subject = '';
        state.chapterId = '';
        state.materialId = '';
        state.chapterData = null;
        syncUrl();
        render();
      };

      window.filterSubject = function (subjId) {
        state.subject = subjId;
        state.chapterId = '';
        state.materialId = '';
        state.chapterData = null;
        syncUrl();
        render();
      };

      window.toggleMaterialBookmark = function (matId) {
        const idx = state.bookmarkedMaterials.indexOf(matId);
        if (idx === -1) {
          state.bookmarkedMaterials.push(matId);
          showToast('Topic saved to Bookmarks!');
        } else {
          state.bookmarkedMaterials.splice(idx, 1);
          showToast('Bookmark removed.');
        }
        localStorage.setItem('ep_bookmarks', JSON.stringify(state.bookmarkedMaterials));
        render();
      };

      window.openChapter = function (chId) {
        state.chapterId = chId;
        state.materialId = '';
        state.chapterData = chapterCache[chId] || null;
        syncUrl();
        if (!state.chapterData) loadChapterData(chId);
        else {
          if (state.chapterData.materials?.length > 0) {
            state.materialId = state.chapterData.materials[0].id;
          }
          render();
        }
      };

      window.selectMaterial = function (matId) {
        state.materialId = matId;
        syncUrl();
        render();
        window.scrollTo({ top: 0, behavior: 'smooth' });
      };

      window.changeFontSize = function (delta) {
        state.fontSize = delta;
        localStorage.setItem('ep_note_font', delta);
        render();
      };

      window.toggleFocusMode = function () {
        state.focusMode = !state.focusMode;
        document.body.classList.toggle('focus-mode', state.focusMode);
        render();
      };

      window.copyNoteText = function () {
        const reader = document.getElementById('note-prose-container');
        if (!reader) return;
        navigator.clipboard.writeText(reader.innerText).then(() => {
          showToast('Notes copied to clipboard!');
        });
      };

      // Interactive Question Checking & Gamification
      window.selectQuestionOption = function (blockId, optNum, correctNum) {
        const isCorrect = correctNum ? (String(optNum).toUpperCase() === String(correctNum).toUpperCase()) : true;
        const prev = state.userAnswers[blockId];
        
        // Update practice statistics
        if (!prev) {
          state.totalAnswered += 1;
          if (isCorrect) {
            state.sessionScore += 4;
            state.sessionStreak += 1;
            showToast('Correct! +4 Marks (Streak: ' + state.sessionStreak + '🔥)');
          } else {
            state.sessionScore = Math.max(0, state.sessionScore - 1);
            state.sessionStreak = 0;
            showToast('Incorrect option chosen (-1 Mark)');
          }
        }
        state.userAnswers[blockId] = { selected: optNum, correct: correctNum, isCorrect: isCorrect };
        render();
      };

      window.resetQuestion = function (blockId) {
        delete state.userAnswers[blockId];
        render();
      };

      window.scoreNumerical = function (blockId, marks) {
        if (!state.numericalAnswers[blockId]) {
          state.totalAnswered += 1;
          state.sessionScore = Math.max(0, state.sessionScore + marks);
          if (marks > 0) {
            state.sessionStreak += 1;
            showToast('Great self-assessment! +' + marks + ' Marks (Streak: ' + state.sessionStreak + '🔥)');
          } else {
            state.sessionStreak = 0;
            showToast('Recorded for revision review.');
          }
          state.numericalAnswers[blockId] = marks;
          render();
        }
      };

      window.openLightbox = function (imgSrc, caption) {
        const modal = document.getElementById('lightbox-modal');
        const img = document.getElementById('lightbox-img');
        const cap = document.getElementById('lightbox-caption');
        if (!modal || !img) return;
        img.src = imgSrc;
        cap.textContent = caption || '';
        modal.classList.remove('hidden');
        modal.classList.add('flex');
      };

      window.closeLightbox = function () {
        const modal = document.getElementById('lightbox-modal');
        if (modal) {
          modal.classList.add('hidden');
          modal.classList.remove('flex');
        }
      };

      // ==========================================
      // INTERACTIVE 3D MODEL STUDIO (WebGL / Canvas)
      // ==========================================
      let studio3D = {
        raf: 0,
        autoSpin: true,
        rotX: 0.2,
        rotY: 0.4,
        zoom: 1.0,
        isDragging: false,
        lastX: 0,
        lastY: 0,
        mesh: null
      };

      window.open3DStudio = function (blockId, title) {
        const modal = document.getElementById('model-studio-modal');
        const titleEl = document.getElementById('studio-3d-title');
        const loaderEl = document.getElementById('studio-3d-loading');
        if (!modal) return;
        modal.classList.remove('hidden');
        modal.classList.add('flex');
        if (titleEl) titleEl.textContent = title || 'Interactive 3D Model';
        if (loaderEl) loaderEl.classList.remove('hidden');

        // Determine best 3D OBJ model for this chapter
        let modelUrl = '/models/dna-helix.obj';
        const chEntry = ALL_CHAPTERS.find(c => c.id === state.chapterId);
        const chTitle = (chEntry?.title || '').toLowerCase();
        
        if (chTitle.includes('cell')) modelUrl = '/models/cell.obj';
        else if (chTitle.includes('bond') || chTitle.includes('chem') || chTitle.includes('water')) modelUrl = '/models/water-molecule.obj';
        else if (chTitle.includes('dna') || chTitle.includes('inherit') || chTitle.includes('genet')) modelUrl = '/models/dna-helix.obj';
        else {
          // Look up in manifest
          const slug = Object.keys(MODELS_MANIFEST).find(k => chTitle.includes(k.replace(/-/g, ' ')));
          if (slug && MODELS_MANIFEST[slug]?.model) modelUrl = '/' + MODELS_MANIFEST[slug].model;
        }

        initStudio3D(modelUrl);
      };

      window.close3DStudio = function () {
        const modal = document.getElementById('model-studio-modal');
        if (modal) {
          modal.classList.add('hidden');
          modal.classList.remove('flex');
        }
        if (studio3D.raf) cancelAnimationFrame(studio3D.raf);
        studio3D.raf = 0;
      };

      window.toggleStudioAutoSpin = function () {
        studio3D.autoSpin = !studio3D.autoSpin;
        const btn = document.getElementById('studio-spin-btn');
        if (btn) {
          btn.classList.toggle('bg-teal-500', studio3D.autoSpin);
          btn.classList.toggle('text-white', studio3D.autoSpin);
        }
      };

      window.resetStudioCamera = function () {
        studio3D.rotX = 0.2;
        studio3D.rotY = 0.4;
        studio3D.zoom = 1.0;
      };

      // Standalone High-Performance 3D OBJ Renderer
      function initStudio3D(modelUrl) {
        const canvas = document.getElementById('studio-3d-canvas');
        const loader = document.getElementById('studio-3d-loading');
        if (!canvas) return;

        fetch(modelUrl)
          .then(res => {
            if (!res.ok) throw new Error('HTTP ' + res.status);
            return res.text();
          })
          .then(objText => {
            studio3D.mesh = parseOBJMesh(objText);
            if (loader) loader.classList.add('hidden');
            setupStudioInteractions(canvas);
            startStudioLoop(canvas);
          })
          .catch(() => {
            // Fallback to DNA helix
            fetch('/models/dna-helix.obj')
              .then(r => r.text())
              .then(txt => {
                studio3D.mesh = parseOBJMesh(txt);
                if (loader) loader.classList.add('hidden');
                setupStudioInteractions(canvas);
                startStudioLoop(canvas);
              });
          });
      }

      function parseOBJMesh(str) {
        const lines = str.split('\\n');
        const rawVerts = [];
        const faces = [];
        let curGroup = 'default';

        for (let line of lines) {
          line = line.trim();
          if (!line || line.startsWith('#')) continue;
          if (line.startsWith('o ')) curGroup = line.slice(2).trim();
          else if (line.startsWith('v ')) rawVerts.push(line.slice(2).trim().split(/\\s+/).map(Number));
          else if (line.startsWith('f ')) {
            const parts = line.slice(2).trim().split(/\\s+/).map(p => {
              const v = parseInt(p.split('/')[0], 10);
              return v < 0 ? rawVerts.length + v : v - 1;
            });
            for (let i = 1; i < parts.length - 1; i++) {
              faces.push([parts[0], parts[i], parts[i + 1], curGroup]);
            }
          }
        }

        // Normalize model into unit sphere
        let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity, minZ = Infinity, maxZ = -Infinity;
        for (const [x, y, z] of rawVerts) {
          if (x < minX) minX = x; if (x > maxX) maxX = x;
          if (y < minY) minY = y; if (y > maxY) maxY = y;
          if (z < minZ) minZ = z; if (z > maxZ) maxZ = z;
        }
        const cx = (minX + maxX) / 2, cy = (minY + maxY) / 2, cz = (minZ + maxZ) / 2;
        const span = Math.max(maxX - minX, maxY - minY, maxZ - minZ) || 1;
        const scale = 2.2 / span;

        const verts = rawVerts.map(([x, y, z]) => [(x - cx) * scale, (y - cy) * scale, (z - cz) * scale]);
        return { verts, faces };
      }

      function setupStudioInteractions(canvas) {
        canvas.onpointerdown = (e) => {
          studio3D.isDragging = true;
          studio3D.lastX = e.clientX;
          studio3D.lastY = e.clientY;
          canvas.setPointerCapture(e.pointerId);
        };
        canvas.onpointermove = (e) => {
          if (!studio3D.isDragging) return;
          const dx = e.clientX - studio3D.lastX;
          const dy = e.clientY - studio3D.lastY;
          studio3D.rotY += dx * 0.012;
          studio3D.rotX += dy * 0.012;
          studio3D.lastX = e.clientX;
          studio3D.lastY = e.clientY;
        };
        canvas.onpointerup = (e) => {
          studio3D.isDragging = false;
          try { canvas.releasePointerCapture(e.pointerId); } catch (_) {}
        };
        canvas.onwheel = (e) => {
          e.preventDefault();
          studio3D.zoom = Math.max(0.4, Math.min(3.5, studio3D.zoom - e.deltaY * 0.0015));
        };
      }

      function startStudioLoop(canvas) {
        const ctx = canvas.getContext('2d');
        if (!ctx) return;

        function renderFrame() {
          if (document.getElementById('model-studio-modal')?.classList.contains('hidden')) return;

          const w = canvas.parentElement.clientWidth || 800;
          const h = canvas.parentElement.clientHeight || 500;
          if (canvas.width !== w || canvas.height !== h) {
            canvas.width = w;
            canvas.height = h;
          }

          if (studio3D.autoSpin && !studio3D.isDragging) {
            studio3D.rotY += 0.008;
          }

          ctx.clearRect(0, 0, w, h);

          const mesh = studio3D.mesh;
          if (!mesh) return;

          const cx = w / 2, cy = h / 2;
          const fov = Math.min(w, h) * 0.95 * studio3D.zoom;

          const cosY = Math.cos(studio3D.rotY), sinY = Math.sin(studio3D.rotY);
          const cosX = Math.cos(studio3D.rotX), sinX = Math.sin(studio3D.rotX);

          // Project vertices
          const pVerts = mesh.verts.map(([vx, vy, vz]) => {
            // Rot Y
            let x = vx * cosY + vz * sinY;
            let y = vy;
            let z = -vx * sinY + vz * cosY;
            // Rot X
            let y2 = y * cosX - z * sinX;
            let z2 = y * sinX + z * cosX;
            // Perspective
            const dist = 3.2;
            const pz = z2 + dist;
            const px = cx + (x / pz) * fov;
            const py = cy - (y2 / pz) * fov;
            return [px, py, z2];
          });

          // Group colors palette
          const colors = {
            strandA: '#0d9488', strandB: '#ec4899', rungs: '#f59e0b',
            oxygen: '#ef4444', hydrogen: '#38bdf8', bond: '#94a3b8',
            membrane: '#10b981', nucleus: '#8b5cf6', default: '#14b8a6'
          };

          // Sort faces by depth
          const sortedFaces = mesh.faces.map(f => {
            const z = (pVerts[f[0]][2] + pVerts[f[1]][2] + pVerts[f[2]][2]) / 3;
            return { f, z };
          }).sort((a, b) => a.z - b.z);

          // Draw faces with smooth flat shading
          for (const { f } of sortedFaces) {
            const p0 = pVerts[f[0]], p1 = pVerts[f[1]], p2 = pVerts[f[2]];
            // Backface culling
            const det = (p1[0] - p0[0]) * (p2[1] - p0[1]) - (p1[1] - p0[1]) * (p2[0] - p0[0]);
            if (det <= 0) continue;

            const baseColor = colors[f[3]] || colors.default;
            ctx.fillStyle = baseColor;
            ctx.strokeStyle = 'rgba(255,255,255,0.15)';
            ctx.lineWidth = 0.5;

            ctx.beginPath();
            ctx.moveTo(p0[0], p0[1]);
            ctx.lineTo(p1[0], p1[1]);
            ctx.lineTo(p2[0], p2[1]);
            ctx.closePath();
            ctx.fill();
            ctx.stroke();
          }

          studio3D.raf = requestAnimationFrame(renderFrame);
        }

        if (studio3D.raf) cancelAnimationFrame(studio3D.raf);
        studio3D.raf = requestAnimationFrame(renderFrame);
      }

      // In-card interactive 3D model controls
      window.initCard3D = function (blockId) {
        if (!state.models3DState[blockId]) {
          state.models3DState[blockId] = { rx: 0, ry: 0, scale: 1.0, isDragging: false, autoOrbit: false, speed: 1 };
        }
      };

      window.handle3DDrag = function (e, blockId) {
        const s = state.models3DState[blockId] || { rx: 0, ry: 0, scale: 1 };
        const rect = e.currentTarget.getBoundingClientRect();
        const normX = (e.clientX - rect.left) / rect.width - 0.5;
        const normY = (e.clientY - rect.top) / rect.height - 0.5;
        s.ry = normX * 45;
        s.rx = -normY * 45;
        applyCard3DTransform(blockId);
      };

      window.resetCard3D = function (blockId) {
        state.models3DState[blockId] = { rx: 0, ry: 0, scale: 1.0, isDragging: false, autoOrbit: false };
        applyCard3DTransform(blockId);
      };

      window.zoomCard3D = function (blockId, factor) {
        const s = state.models3DState[blockId] || { rx: 0, ry: 0, scale: 1 };
        s.scale = Math.max(0.6, Math.min(2.5, s.scale * factor));
        applyCard3DTransform(blockId);
      };

      function applyCard3DTransform(blockId) {
        const viewport = document.getElementById('viewport-3d-' + blockId);
        const readout = document.getElementById('angle-readout-' + blockId);
        const s = state.models3DState[blockId];
        if (viewport && s) {
          viewport.style.transform = `rotateX(${s.rx.toFixed(1)}deg) rotateY(${s.ry.toFixed(1)}deg) scale(${s.scale.toFixed(2)})`;
        }
        if (readout && s) {
          readout.textContent = `Pitch: ${s.rx.toFixed(0)}° · Yaw: ${s.ry.toFixed(0)}° · Zoom: ${Math.round(s.scale * 100)}%`;
        }
      }

      function showToast(msg) {
        const toast = document.createElement('div');
        toast.className = 'fixed bottom-6 right-6 z-50 px-4 py-2.5 rounded-2xl bg-slate-900 dark:bg-white text-white dark:text-slate-900 font-bold text-xs shadow-2xl flex items-center gap-2 border border-slate-700 animate-bounce';
        toast.innerHTML = '<i class="fa-solid fa-check text-teal-400"></i> ' + esc(msg);
        document.body.appendChild(toast);
        setTimeout(() => toast.remove(), 2600);
      }

      // Reading scroll progress listener
      window.addEventListener('scroll', () => {
        const bar = document.getElementById('reading-progress-bar');
        if (!bar) return;
        const total = document.documentElement.scrollHeight - window.innerHeight;
        if (total <= 0) { bar.style.width = '0%'; return; }
        const progress = (window.scrollY / total) * 100;
        bar.style.width = Math.min(100, Math.max(0, progress)) + '%';
      }, { passive: true });

      // Keyboard shortcuts
      window.addEventListener('keydown', (e) => {
        if (['input', 'textarea'].includes(document.activeElement.tagName.toLowerCase())) return;
        if (e.key === 'Escape') {
          closeLightbox();
          close3DStudio();
          if (state.focusMode) toggleFocusMode();
          return;
        }
        if (!state.chapterData || !state.chapterData.materials) return;
        const mats = state.chapterData.materials;
        const curIdx = mats.findIndex(m => m.id === state.materialId);
        if (e.key === 'ArrowRight' && curIdx < mats.length - 1) {
          selectMaterial(mats[curIdx + 1].id);
        } else if (e.key === 'ArrowLeft' && curIdx > 0) {
          selectMaterial(mats[curIdx - 1].id);
        }
      });

      // Render Switcher
      function render() {
        const container = document.getElementById('app');
        if (!container) return;

        if (state.loading) {
          container.innerHTML = `
            <div class="min-h-[60vh] flex flex-col items-center justify-center text-center gap-4 px-4">
              <div class="w-14 h-14 rounded-3xl bg-teal-500/10 border border-teal-500/20 text-teal-500 flex items-center justify-center text-2xl shadow-lg shadow-teal-500/5 animate-spin">
                <i class="fa-solid fa-circle-notch"></i>
              </div>
              <div class="space-y-1">
                <h3 class="text-base font-black text-slate-800 dark:text-slate-100">Loading High-Yield Revision Notes</h3>
                <p class="text-xs text-slate-400 max-w-sm">Synthesizing topic theories, formulas, diagrams, and PYQs...</p>
              </div>
            </div>
          `;
          return;
        }

        if (state.error) {
          container.innerHTML = `
            <div class="max-w-md mx-auto my-20 p-8 rounded-3xl border border-rose-500/20 bg-rose-500/5 text-center space-y-4">
              <div class="w-12 h-12 mx-auto rounded-2xl bg-rose-500/10 text-rose-500 flex items-center justify-center text-xl">
                <i class="fa-solid fa-triangle-exclamation"></i>
              </div>
              <h3 class="text-base font-black text-rose-600 dark:text-rose-400">Failed to load chapter notes</h3>
              <p class="text-xs text-slate-400">${esc(state.error)}</p>
              <button onclick="navToHome()" class="px-5 py-2.5 rounded-xl text-xs font-bold bg-slate-200 dark:bg-slate-800 hover:bg-teal-500 hover:text-white transition-all">
                <i class="fa-solid fa-arrow-left mr-1.5"></i> Back to Chapters
              </button>
            </div>
          `;
          return;
        }

        if (state.chapterId && state.chapterData) {
          renderReaderLayout(container);
          return;
        }

        renderCatalogLayout(container);
      }

      // ==========================================
      // 1. MODERN READER LAYOUT
      // ==========================================
      function renderReaderLayout(container) {
        const chData = state.chapterData;
        const chapter = chData.chapter || {};
        const materials = chData.materials || [];
        
        let currentMatIdx = materials.findIndex(m => m.id === state.materialId);
        if (currentMatIdx === -1 && materials.length > 0) currentMatIdx = 0;
        const currentMaterial = materials[currentMatIdx] || {};
        const blocks = currentMaterial.blocks || [];
        const isBookmarked = state.bookmarkedMaterials.includes(currentMaterial.id);

        const chapterEntry = ALL_CHAPTERS.find(c => c.id === state.chapterId);
        const subjName = chapterEntry?.subjectName || 'NEET';
        const meta = getSubjectMeta(subjName);

        const prevMat = currentMatIdx > 0 ? materials[currentMatIdx - 1] : null;
        const nextMat = currentMatIdx < materials.length - 1 ? materials[currentMatIdx + 1] : null;

        const proseSize = state.fontSize === 'sm' ? 'text-sm' : state.fontSize === 'lg' ? 'text-lg leading-relaxed' : 'text-base leading-relaxed';

        container.innerHTML = `
          <div class="flex flex-col lg:flex-row min-h-[calc(100vh-4rem)]">

            <!-- LEFT SIDEBAR: Table of Contents Outline -->
            <aside id="reader-sidebar" class="w-full lg:w-80 lg:shrink-0 border-b lg:border-b-0 lg:border-r border-slate-200 dark:border-slate-800 bg-slate-50/70 dark:bg-slate-900/40 p-4 lg:p-6 lg:sticky lg:top-16 lg:h-[calc(100vh-4rem)] lg:overflow-y-auto">
              
              <!-- Subject & Return Badge -->
              <div class="flex items-center justify-between pb-4 border-b border-slate-200/80 dark:border-slate-800">
                <button onclick="navToHome()" class="inline-flex items-center gap-1.5 text-xs font-black text-slate-500 hover:text-teal-500 transition-colors">
                  <i class="fa-solid fa-arrow-left"></i> All Chapters
                </button>
                <span class="text-[10px] font-black uppercase tracking-wider px-2.5 py-0.5 rounded-full ${meta.badge}">
                  <i class="fa-solid ${meta.icon} mr-1"></i>${meta.name}
                </span>
              </div>

              <!-- Chapter Info -->
              <div class="py-4">
                <div class="text-[10px] font-bold uppercase tracking-wider text-slate-400">Current Chapter</div>
                <h2 class="text-sm font-black text-slate-900 dark:text-white leading-snug mt-1">${esc(chapter.title)}</h2>
                <div class="flex items-center gap-2 mt-2 text-[11px] font-bold text-slate-400">
                  <span><i class="fa-solid fa-list-check text-teal-500 mr-1"></i>${materials.length} Topics</span>
                  <span>•</span>
                  <span><i class="fa-regular fa-clock mr-1"></i>${chapter.durationMinutes || 40} mins</span>
                </div>
              </div>

              <!-- Chapter Topics Navigation List -->
              <div class="space-y-1.5 mt-2">
                <div class="text-[10px] font-black uppercase tracking-wider text-slate-400 px-2 py-1">Chapter Topics Outline</div>
                <nav class="space-y-1 max-h-[60vh] lg:max-h-none overflow-y-auto pr-1">
                  ${materials.map((m, idx) => {
                    const isSelected = m.id === currentMaterial.id;
                    const bookmarked = state.bookmarkedMaterials.includes(m.id);
                    return `
                      <button onclick="selectMaterial('${m.id}')" class="w-full text-left p-2.5 rounded-xl text-xs font-bold transition-all flex items-start gap-2.5 group ${isSelected ? 'bg-teal-500/10 dark:bg-teal-500/20 text-teal-600 dark:text-teal-300 border border-teal-500/30 shadow-sm' : 'text-slate-600 dark:text-slate-400 hover:bg-slate-200/60 dark:hover:bg-slate-800/60'}">
                        <span class="w-5 h-5 rounded-lg flex items-center justify-center text-[10px] font-mono shrink-0 font-black ${isSelected ? 'bg-teal-500 text-white' : 'bg-slate-200 dark:bg-slate-800 text-slate-400 group-hover:text-slate-600 dark:group-hover:text-slate-200'}">
                          ${idx + 1}
                        </span>
                        <div class="flex-1 truncate">
                          <div class="truncate flex items-center justify-between ${isSelected ? 'font-black' : ''}">
                            <span class="truncate">${esc(m.name)}</span>
                            ${bookmarked ? '<i class="fa-solid fa-star text-amber-400 text-[10px] ml-1"></i>' : ''}
                          </div>
                          <div class="text-[10px] text-slate-400 font-normal mt-0.5">${m.durationMinutes || 5}m · ${m.blocks?.length || 0} blocks</div>
                        </div>
                      </button>
                    `;
                  }).join('')}
                </nav>
              </div>

              <!-- Other Chapters in this Subject -->
              <div class="mt-8 pt-4 border-t border-slate-200/80 dark:border-slate-800">
                <label for="jump-chapter" class="block text-[10px] font-black uppercase tracking-wider text-slate-400 mb-2">Switch ${meta.name} Chapter</label>
                <select id="jump-chapter" onchange="openChapter(this.value)" class="w-full p-2.5 rounded-xl text-xs font-bold border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 text-slate-800 dark:text-slate-200 focus:outline-none focus:border-teal-500">
                  ${ALL_CHAPTERS.filter(c => c.subjectName === subjName).map(c => `
                    <option value="${c.id}" ${c.id === state.chapterId ? 'selected' : ''}>${esc(c.title)}</option>
                  `).join('')}
                </select>
              </div>

            </aside>

            <!-- RIGHT STAGE: Content Canvas -->
            <section id="reader-main-stage" class="flex-1 max-w-4xl w-full mx-auto p-4 sm:p-8 lg:p-10 space-y-6">

              <!-- Sticky Floating Toolbar with Gamified Scoreboard -->
              <div class="sticky top-16 z-30 -mx-4 sm:-mx-8 px-4 sm:px-8 py-3 backdrop-blur-md bg-white/80 dark:bg-slate-950/80 border-b border-slate-200 dark:border-slate-800 flex items-center justify-between gap-2 transition-all">
                
                <!-- Topic Breadcrumb & Live Score Tracker -->
                <div class="truncate text-xs font-bold text-slate-400 flex items-center gap-2">
                  <span class="text-teal-600 dark:text-teal-400 truncate font-black">${esc(currentMaterial.name)}</span>
                  <span class="hidden sm:inline text-slate-300 dark:text-slate-700">|</span>
                  <span class="hidden sm:inline px-2 py-0.5 rounded-lg bg-teal-500/10 text-teal-700 dark:text-teal-300 font-mono text-[11px] font-black">
                    <i class="fa-solid fa-bullseye mr-1 text-teal-500"></i>Score: ${state.sessionScore >= 0 ? '+' + state.sessionScore : state.sessionScore} · ${state.sessionStreak}🔥
                  </span>
                </div>

                <!-- Reading Controls -->
                <div class="flex items-center gap-1.5 shrink-0">
                  <!-- Bookmark button -->
                  <button onclick="toggleMaterialBookmark('${currentMaterial.id}')" title="${isBookmarked ? 'Remove Bookmark' : 'Bookmark Topic'}" class="w-8 h-8 rounded-xl border border-slate-200 dark:border-slate-800 bg-slate-50 dark:bg-slate-900 hover:border-amber-500 ${isBookmarked ? 'text-amber-400 border-amber-400/40 bg-amber-500/10' : 'text-slate-500 dark:text-slate-400'} flex items-center justify-center transition-all">
                    <i class="fa-${isBookmarked ? 'solid' : 'regular'} fa-star text-xs"></i>
                  </button>
                  <!-- Font size switch -->
                  <div class="flex items-center rounded-xl border border-slate-200 dark:border-slate-800 bg-slate-50 dark:bg-slate-900 p-0.5 text-xs font-bold">
                    <button onclick="changeFontSize('sm')" title="Smaller text" class="px-2 py-1 rounded-lg ${state.fontSize === 'sm' ? 'bg-teal-500 text-white' : 'text-slate-400 hover:text-slate-600 dark:hover:text-slate-200'}">A-</button>
                    <button onclick="changeFontSize('md')" title="Medium text" class="px-2 py-1 rounded-lg ${state.fontSize === 'md' ? 'bg-teal-500 text-white' : 'text-slate-400 hover:text-slate-600 dark:hover:text-slate-200'}">A</button>
                    <button onclick="changeFontSize('lg')" title="Large text" class="px-2 py-1 rounded-lg ${state.fontSize === 'lg' ? 'bg-teal-500 text-white' : 'text-slate-400 hover:text-slate-600 dark:hover:text-slate-200'}">A+</button>
                  </div>
                  <!-- Focus Mode button -->
                  <button onclick="toggleFocusMode()" title="Toggle Focus Mode" class="w-8 h-8 rounded-xl border border-slate-200 dark:border-slate-800 bg-slate-50 dark:bg-slate-900 hover:border-teal-500 text-slate-500 dark:text-slate-400 hover:text-teal-500 flex items-center justify-center transition-all">
                    <i class="fa-solid fa-expand text-xs"></i>
                  </button>
                  <!-- Copy Notes button -->
                  <button onclick="copyNoteText()" title="Copy text" class="w-8 h-8 rounded-xl border border-slate-200 dark:border-slate-800 bg-slate-50 dark:bg-slate-900 hover:border-teal-500 text-slate-500 dark:text-slate-400 hover:text-teal-500 flex items-center justify-center transition-all">
                    <i class="fa-regular fa-copy text-xs"></i>
                  </button>
                  <!-- Print / PDF button -->
                  <button onclick="window.print()" title="Print" class="w-8 h-8 rounded-xl border border-slate-200 dark:border-slate-800 bg-slate-50 dark:bg-slate-900 hover:border-teal-500 text-slate-500 dark:text-slate-400 hover:text-teal-500 flex items-center justify-center transition-all">
                    <i class="fa-solid fa-print text-xs"></i>
                  </button>
                </div>
              </div>

              <!-- Topic Banner Card -->
              <div class="relative overflow-hidden p-6 sm:p-8 rounded-3xl border border-slate-200 dark:border-slate-800/80 bg-gradient-to-br from-teal-500/5 via-white to-slate-50 dark:from-slate-900 dark:via-slate-900 dark:to-slate-950 shadow-sm space-y-3">
                <div class="flex flex-wrap items-center justify-between gap-2">
                  <div class="flex items-center gap-2">
                    <span class="text-[10px] font-black uppercase px-2.5 py-0.5 rounded-full ${meta.badge}">
                      ${meta.name} · Chapter ${chapter.order || ''}
                    </span>
                    <span class="text-xs font-bold text-slate-400"><i class="fa-regular fa-clock mr-1"></i>~${currentMaterial.durationMinutes || 6} min study</span>
                  </div>
                  <span class="text-xs font-black text-teal-600 dark:text-teal-400">Topic ${currentMatIdx + 1} of ${materials.length}</span>
                </div>
                <h1 class="text-2xl sm:text-3xl font-black text-slate-900 dark:text-white leading-tight">
                  ${esc(currentMaterial.name)}
                </h1>
                <div class="flex flex-wrap items-center gap-3 pt-2 border-t border-slate-100 dark:border-slate-800/80 text-xs text-slate-400">
                  <span class="font-bold flex items-center gap-1.5"><i class="fa-solid fa-book-bookmark text-teal-500"></i> ${esc(chapter.title)}</span>
                  <span>•</span>
                  <span>${blocks.length} High-Yield Learning Blocks</span>
                  <span class="ml-auto text-[11px] font-mono text-slate-400 hidden sm:inline"><kbd class="px-1.5 py-0.5 rounded bg-slate-200 dark:bg-slate-800">←</kbd> <kbd class="px-1.5 py-0.5 rounded bg-slate-200 dark:bg-slate-800">→</kbd> to navigate</span>
                </div>
              </div>

              <!-- Blocks Stream -->
              <div id="note-prose-container" class="space-y-6 ${proseSize}">
                ${blocks.length === 0 ? `
                  <div class="p-12 text-center rounded-3xl border border-dashed border-slate-300 dark:border-slate-800 text-slate-400">
                    No blocks available for this material.
                  </div>
                ` : blocks.map((b, bIdx) => renderBlockCard(b, bIdx, meta)).join('')}
              </div>

              <!-- Bottom Topic Navigation Bar -->
              <div class="pt-8 pb-16 border-t border-slate-200 dark:border-slate-800 grid grid-cols-1 sm:grid-cols-2 gap-4 no-print">
                ${prevMat ? `
                  <button onclick="selectMaterial('${prevMat.id}')" class="p-4 rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 hover:border-teal-500 hover:shadow-lg hover:shadow-teal-500/5 transition-all text-left flex items-center gap-3 group">
                    <div class="w-10 h-10 rounded-xl bg-slate-100 dark:bg-slate-800 group-hover:bg-teal-500 group-hover:text-white flex items-center justify-center text-slate-400 transition-all">
                      <i class="fa-solid fa-arrow-left text-sm"></i>
                    </div>
                    <div class="truncate">
                      <div class="text-[10px] font-bold uppercase tracking-wider text-slate-400">Previous Topic</div>
                      <div class="font-black text-xs sm:text-sm text-slate-800 dark:text-slate-200 group-hover:text-teal-500 truncate">${esc(prevMat.name)}</div>
                    </div>
                  </button>
                ` : `<div></div>`}

                ${nextMat ? `
                  <button onclick="selectMaterial('${nextMat.id}')" class="p-4 rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 hover:border-teal-500 hover:shadow-lg hover:shadow-teal-500/5 transition-all text-right flex items-center justify-end gap-3 group">
                    <div class="truncate">
                      <div class="text-[10px] font-bold uppercase tracking-wider text-slate-400">Next Topic</div>
                      <div class="font-black text-xs sm:text-sm text-slate-800 dark:text-slate-200 group-hover:text-teal-500 truncate">${esc(nextMat.name)}</div>
                    </div>
                    <div class="w-10 h-10 rounded-xl bg-teal-500/10 text-teal-600 dark:text-teal-400 group-hover:bg-teal-500 group-hover:text-white flex items-center justify-center transition-all">
                      <i class="fa-solid fa-arrow-right text-sm"></i>
                    </div>
                  </button>
                ` : `
                  <button onclick="navToHome()" class="p-4 rounded-2xl border border-emerald-500/30 bg-emerald-500/5 hover:border-emerald-500 transition-all text-right flex items-center justify-end gap-3 group">
                    <div class="truncate">
                      <div class="text-[10px] font-black uppercase tracking-wider text-emerald-500">Chapter Completed!</div>
                      <div class="font-black text-xs sm:text-sm text-slate-800 dark:text-slate-200 truncate">Explore Next Chapter</div>
                    </div>
                    <div class="w-10 h-10 rounded-xl bg-emerald-500 text-white flex items-center justify-center shadow-lg shadow-emerald-500/20">
                      <i class="fa-solid fa-check text-sm"></i>
                    </div>
                  </button>
                `}
              </div>

            </section>

          </div>
        `;
      }

      // Render individual Learning Block Card with high-yield styling
      function renderBlockCard(b, bIdx, meta) {
        const kind = String(b.kind || b.subtype || 'text').toLowerCase();
        const tags = Array.isArray(b.tags) ? b.tags : [];
        const isQuestion = kind === 'question' || b.question;
        const isTable = kind === 'table' || (b.tables && b.tables.length > 0);
        const isModel = kind === 'model' || b.subtype === 'MODEL_3D';
        const isImage = !isModel && (kind === 'image' || b.imageUrl || b.mediaFile);
        const isKeyPoint = tags.some(t => String(t).toUpperCase().includes('KEY') || String(t).toUpperCase().includes('MINDMAP'));
        const isFormula = tags.some(t => String(t).toUpperCase().includes('FORMULA')) || (b.text && (b.text.includes('\\\\frac') || b.text.includes('\\\\int')));

        let cardTheme = 'border-slate-200 dark:border-slate-800/80 bg-white dark:bg-slate-900';
        let badgeIcon = 'fa-book-open';
        let badgeTitle = 'Core Concept';

        if (isQuestion) {
          cardTheme = 'border-teal-500/30 bg-teal-500/[0.03] dark:bg-teal-950/[0.15]';
          badgeIcon = 'fa-circle-question text-teal-500';
          badgeTitle = 'NEET Practice Challenge';
        } else if (isModel) {
          cardTheme = 'border-indigo-500/30 bg-indigo-500/[0.03] dark:bg-indigo-950/[0.15]';
          badgeIcon = 'fa-cube text-indigo-500';
          badgeTitle = 'Interactive 3D Model';
        } else if (isFormula) {
          cardTheme = 'border-blue-500/30 bg-blue-500/[0.03] dark:bg-blue-950/[0.15]';
          badgeIcon = 'fa-square-root-variable text-blue-500';
          badgeTitle = 'High-Yield Formula';
        } else if (isKeyPoint) {
          cardTheme = 'border-amber-500/30 bg-amber-500/[0.03] dark:bg-amber-950/[0.15]';
          badgeIcon = 'fa-star text-amber-500';
          badgeTitle = 'High-Yield Point';
        } else if (isTable) {
          badgeIcon = 'fa-table-cells';
          badgeTitle = 'Comparison Summary';
        } else if (isImage) {
          badgeIcon = 'fa-image';
          badgeTitle = 'Concept Diagram';
        }

        // Inner Body Generation
        let bodyHtml = '';

        if (isQuestion) {
          const qText = b.question || b.text || '';
          const ansText = b.answer || '';
          const userState = state.userAnswers[b.id] || null;
          const numScore = state.numericalAnswers[b.id] || null;

          let correctOpt = null;
          const matchOpt = ansText.match(/(?:Option|Answer|Ans)\\s*[-=:\\s]*([1-4A-Da-d])/i);
          if (matchOpt) correctOpt = matchOpt[1].toUpperCase();

          const optRegex = /(?:^|\\n|[ \\t])(?:\\(([1-4A-Da-d])\\)|([1-4A-Da-d])[\\)\\.])[ \\t]+([^\\n]+)/g;
          const optionsFound = [];
          let m;
          while ((m = optRegex.exec(qText)) !== null) {
            const num = (m[1] || m[2]).toUpperCase();
            optionsFound.push({ num, text: m[3].trim() });
          }

          let stemText = qText;
          if (optionsFound.length >= 2) {
            const optMarker = '(' + optionsFound[0].num + ')';
            const altMarker = optionsFound[0].num + ')';
            const altDot = optionsFound[0].num + '.';
            const idx1 = qText.indexOf(optMarker);
            const idx2 = qText.indexOf(altMarker);
            const idx3 = qText.indexOf(altDot);
            const indices = [idx1, idx2, idx3].filter(i => i > 0);
            if (indices.length > 0) {
              stemText = qText.slice(0, Math.min(...indices)).trim();
            }
          }

          bodyHtml = `
            <div class="space-y-4">
              <div class="note-prose text-slate-800 dark:text-slate-100 font-semibold leading-relaxed">
                ${formatNoteText(stemText)}
              </div>

              ${optionsFound.length >= 2 ? `
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-2.5 pt-2">
                  ${optionsFound.map(opt => {
                    const isSelected = userState && userState.selected === opt.num;
                    const isCorrect = userState && correctOpt && opt.num === correctOpt;
                    const isWrong = isSelected && correctOpt && opt.num !== correctOpt;

                    let optClass = 'border-slate-200 dark:border-slate-800 bg-slate-50 dark:bg-slate-950/60 hover:border-teal-500/50 hover:shadow-sm';
                    let feedbackBadge = '';

                    if (isCorrect) {
                      optClass = 'border-emerald-500 bg-emerald-500/10 text-emerald-700 dark:text-emerald-300 font-bold ring-2 ring-emerald-500/20';
                      feedbackBadge = '<span class="ml-auto text-[10px] font-black uppercase text-emerald-600 dark:text-emerald-400 bg-emerald-500/20 px-1.5 py-0.5 rounded">+4 Correct!</span>';
                    } else if (isWrong) {
                      optClass = 'border-rose-500 bg-rose-500/10 text-rose-700 dark:text-rose-300 font-bold';
                      feedbackBadge = '<span class="ml-auto text-[10px] font-black uppercase text-rose-600 dark:text-rose-400 bg-rose-500/20 px-1.5 py-0.5 rounded">-1 Wrong</span>';
                    } else if (isSelected) {
                      optClass = 'border-teal-500 bg-teal-500/10 text-teal-700 dark:text-teal-300 font-bold';
                    }

                    return `
                      <button type="button" onclick="selectQuestionOption('${b.id}', '${opt.num}', '${correctOpt || ''}')" class="p-3 rounded-xl border text-xs text-left transition-all flex items-start gap-2.5 ${optClass}">
                        <span class="w-6 h-6 rounded-lg font-mono font-black text-xs flex items-center justify-center shrink-0 ${isCorrect ? 'bg-emerald-500 text-white' : isWrong ? 'bg-rose-500 text-white' : 'bg-slate-200 dark:bg-slate-800 text-slate-500'}">
                          ${opt.num}
                        </span>
                        <span class="leading-snug pt-0.5 flex-1">${formatNoteText(opt.text)}</span>
                        ${feedbackBadge}
                      </button>
                    `;
                  }).join('')}
                </div>

                ${userState ? `
                  <div class="flex items-center justify-between pt-1 text-xs">
                    <button onclick="resetQuestion('${b.id}')" class="text-[11px] font-bold text-slate-400 hover:text-teal-500 transition-colors inline-flex items-center gap-1">
                      <i class="fa-solid fa-arrow-rotate-left"></i> Re-attempt Question
                    </button>
                    <span class="text-[11px] font-bold text-teal-600 dark:text-teal-400">
                      ${userState.isCorrect ? '🎉 Excellent work! Full explanation below:' : '💡 Review the solution below to master this concept:'}
                    </span>
                  </div>
                ` : ''}

              ` : `
                <!-- Numerical / Conceptual Problem Workspace -->
                <div class="p-4 rounded-2xl border border-slate-200 dark:border-slate-800 bg-slate-50 dark:bg-slate-950 space-y-3">
                  <div class="flex items-center justify-between text-xs text-slate-400 font-bold">
                    <span><i class="fa-solid fa-calculator text-teal-500 mr-1.5"></i>Problem Scratchpad</span>
                    <span>Self-Assessment Challenge</span>
                  </div>
                  <input type="text" placeholder="Type your calculated answer here..." class="w-full p-2.5 rounded-xl text-xs border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 focus:outline-none focus:border-teal-500">
                  <div class="flex flex-wrap items-center gap-2 pt-1">
                    <span class="text-[11px] font-bold text-slate-400">Rate your answer:</span>
                    <button onclick="scoreNumerical('${b.id}', 4)" class="px-3 py-1 rounded-xl text-xs font-bold bg-emerald-500/10 text-emerald-600 dark:text-emerald-400 hover:bg-emerald-500 hover:text-white border border-emerald-500/20 transition-all ${numScore === 4 ? 'ring-2 ring-emerald-500' : ''}">
                      <i class="fa-solid fa-check mr-1"></i> Got it (+4)
                    </button>
                    <button onclick="scoreNumerical('${b.id}', -1)" class="px-3 py-1 rounded-xl text-xs font-bold bg-rose-500/10 text-rose-600 dark:text-rose-400 hover:bg-rose-500 hover:text-white border border-rose-500/20 transition-all ${numScore === -1 ? 'ring-2 ring-rose-500' : ''}">
                      <i class="fa-solid fa-xmark mr-1"></i> Need Review (-1)
                    </button>
                  </div>
                </div>
              `}

              <!-- Reveal Explanation Accordion -->
              <details ${userState || numScore ? 'open' : ''} class="group/ans mt-4 pt-3 border-t border-slate-200/80 dark:border-slate-800">
                <summary class="cursor-pointer text-xs font-black text-teal-600 dark:text-teal-400 hover:underline inline-flex items-center gap-2 select-none py-1">
                  <i class="fa-solid fa-key text-[11px]"></i> Step-by-Step Solution & Rationale
                </summary>
                <div class="mt-3 p-5 rounded-2xl bg-white dark:bg-slate-950 border border-teal-500/20 text-xs sm:text-sm text-slate-700 dark:text-slate-300 leading-relaxed shadow-sm note-prose">
                  ${formatNoteText(ansText || 'Detailed solution not provided.')}
                </div>
              </details>
            </div>
          `;
        } else if (isModel) {
          // Interactive 3D Model Card
          const src = b.imageUrl || (b.mediaFile ? `/data/neetpulse/media/${b.mediaFile}` : '/data/neetpulse/assets/content/unavailable.svg');
          bodyHtml = `
            <div class="space-y-4">
              <!-- Interactive 3D Viewport Stage -->
              <div class="model-3d-stage relative rounded-2xl overflow-hidden border border-slate-200 dark:border-slate-800 bg-slate-50 dark:bg-slate-950 p-4" onmousemove="handle3DDrag(event, '${b.id}')" onmouseleave="resetCard3D('${b.id}')">
                
                <div id="viewport-3d-${b.id}" class="model-3d-viewport flex items-center justify-center p-2">
                  <img src="${esc(src)}" alt="${esc(b.title || '3D Model')}" loading="lazy" onerror="this.onerror=null;this.src='/data/neetpulse/assets/content/unavailable.svg'" class="max-h-[420px] w-auto mx-auto rounded-xl object-contain drop-shadow-xl pointer-events-none">
                </div>

                <!-- 3D Overlay Toolbar & Indicators -->
                <div class="flex items-center justify-between pt-3 border-t border-slate-200/80 dark:border-slate-800/80 mt-2">
                  <div class="flex items-center gap-1.5 text-xs text-slate-400 font-bold">
                    <span id="angle-readout-${b.id}" class="font-mono text-[10px] bg-slate-200 dark:bg-slate-800 px-2 py-0.5 rounded-md">
                      Drag to orbit · Pitch: 0° · Yaw: 0°
                    </span>
                  </div>
                  <div class="flex items-center gap-1">
                    <button onclick="zoomCard3D('${b.id}', 1.2)" title="Zoom In" class="w-7 h-7 rounded-lg border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 hover:border-teal-500 text-slate-600 dark:text-slate-300 flex items-center justify-center text-xs transition-colors">
                      <i class="fa-solid fa-plus"></i>
                    </button>
                    <button onclick="zoomCard3D('${b.id}', 0.8)" title="Zoom Out" class="w-7 h-7 rounded-lg border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 hover:border-teal-500 text-slate-600 dark:text-slate-300 flex items-center justify-center text-xs transition-colors">
                      <i class="fa-solid fa-minus"></i>
                    </button>
                    <button onclick="resetCard3D('${b.id}')" title="Reset View" class="w-7 h-7 rounded-lg border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 hover:border-teal-500 text-slate-600 dark:text-slate-300 flex items-center justify-center text-xs transition-colors">
                      <i class="fa-solid fa-arrow-rotate-left"></i>
                    </button>
                    <button onclick="open3DStudio('${b.id}', '${esc(b.title || '3D Model')}')" title="Open in 3D WebGL Studio" class="px-2.5 py-1 rounded-lg bg-teal-500 text-white text-xs font-bold hover:bg-teal-600 transition-colors flex items-center gap-1">
                      <i class="fa-solid fa-cube text-[10px]"></i> 3D Studio
                    </button>
                  </div>
                </div>
              </div>

              ${b.title ? `<p class="text-xs text-center font-bold text-slate-400 italic">${esc(b.title)}</p>` : ''}
              ${b.text ? `<div class="note-prose text-slate-700 dark:text-slate-300 mt-2">${formatNoteText(b.text)}</div>` : ''}
            </div>
          `;
        } else if (isImage) {
          const src = b.mediaFile ? `/data/neetpulse/media/${b.mediaFile}` : (b.imageUrl || '/data/neetpulse/assets/content/unavailable.svg');
          bodyHtml = `
            <div class="space-y-3">
              <div class="group relative rounded-2xl overflow-hidden border border-slate-200 dark:border-slate-800 bg-slate-50 dark:bg-slate-950 p-2 cursor-zoom-in" onclick="openLightbox('${esc(src)}', '${esc(b.title || 'Diagram')}')">
                <img src="${esc(src)}" alt="${esc(b.title || 'Diagram')}" loading="lazy" onerror="this.onerror=null;this.src='/data/neetpulse/assets/content/unavailable.svg'" class="max-h-[500px] w-auto mx-auto rounded-xl object-contain transition-transform group-hover:scale-[1.01]">
                <div class="absolute bottom-4 right-4 px-2.5 py-1 rounded-lg bg-black/60 backdrop-blur-md text-white text-[11px] font-bold opacity-0 group-hover:opacity-100 transition-opacity flex items-center gap-1.5">
                  <i class="fa-solid fa-magnifying-glass-plus"></i> Tap to Zoom
                </div>
              </div>
              ${b.title ? `<p class="text-xs text-center font-bold text-slate-400 italic">${esc(b.title)}</p>` : ''}
              ${b.text ? `<div class="note-prose text-slate-700 dark:text-slate-300 mt-3">${formatNoteText(b.text)}</div>` : ''}
            </div>
          `;
        } else if (isTable) {
          const tables = b.tables || [];
          bodyHtml = `
            <div>
              ${b.text ? `<div class="note-prose text-slate-700 dark:text-slate-300 mb-4">${formatNoteText(b.text)}</div>` : ''}
              ${tables.map(tbl => {
                const cols = tbl.columns || [];
                const rows = tbl.rows || [];
                return `
                  <div class="note-table-wrap">
                    <table class="note-table">
                      <thead>
                        <tr>${cols.map(c => `<th>${formatNoteText(c)}</th>`).join('')}</tr>
                      </thead>
                      <tbody>
                        ${rows.map(row => `
                          <tr>${cols.map((_, i) => `<td>${formatNoteText(Array.isArray(row) ? row[i] ?? '' : (i === 0 ? row : ''))}</td>`).join('')}</tr>
                        `).join('')}
                      </tbody>
                    </table>
                  </div>
                `;
              }).join('')}
            </div>
          `;
        } else {
          bodyHtml = `<div class="note-prose text-slate-700 dark:text-slate-300">${formatNoteText(b.text)}</div>`;
        }

        return `
          <article class="note-card p-6 sm:p-7 rounded-3xl border ${cardTheme} shadow-sm space-y-4 transition-all">
            <!-- Header bar of block -->
            <div class="flex items-center justify-between pb-3.5 border-b border-slate-100 dark:border-slate-800/80">
              <div class="flex items-center gap-2.5">
                <span class="w-7 h-7 rounded-xl bg-slate-100 dark:bg-slate-800 font-mono font-black text-xs flex items-center justify-center text-teal-500 shrink-0">
                  ${String(bIdx + 1).padStart(2, '0')}
                </span>
                <h3 class="font-black text-sm sm:text-base text-slate-900 dark:text-white leading-snug">
                  ${esc(b.title || badgeTitle)}
                </h3>
              </div>
              <div class="flex items-center gap-1.5 shrink-0">
                <span class="text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded-md bg-slate-100 dark:bg-slate-800 text-slate-400">
                  <i class="fa-solid ${badgeIcon} mr-1"></i>${badgeTitle}
                </span>
              </div>
            </div>
            
            <!-- Body of block -->
            <div>${bodyHtml}</div>
          </article>
        `;
      }

      // ==========================================
      // 2. MODERN CATALOG / EXPLORER LAYOUT
      // ==========================================
      function renderCatalogLayout(container) {
        const filtered = ALL_CHAPTERS.filter(c => {
          if (state.subject && c.subjectId !== state.subject && c.subjectName.toLowerCase() !== state.subject.toLowerCase()) return false;
          if (state.search) {
            const q = state.search.toLowerCase();
            return c.title.toLowerCase().includes(q) || c.subjectName.toLowerCase().includes(q);
          }
          return true;
        });

        container.innerHTML = `
          <div class="max-w-7xl mx-auto px-4 sm:px-6 py-8 space-y-10 animate-fadeIn">
            
            <!-- Hero Section -->
            <div class="relative overflow-hidden rounded-3xl p-8 sm:p-12 border border-slate-200 dark:border-slate-800 bg-gradient-to-br from-teal-500/10 via-slate-50 to-indigo-500/5 dark:from-teal-950/40 dark:via-slate-900 dark:to-indigo-950/20 shadow-sm">
              <div class="max-w-3xl space-y-4">
                <div class="inline-flex items-center gap-2 px-3.5 py-1 rounded-full bg-teal-500/10 text-teal-600 dark:text-teal-400 text-xs font-black uppercase tracking-wider border border-teal-500/20">
                  <i class="fa-solid fa-graduation-cap"></i> Complete NEET Revision System
                </div>
                <h1 class="text-3xl sm:text-5xl font-black tracking-tight text-slate-900 dark:text-white leading-tight">
                  Master Every Chapter with <br>
                  <span class="bg-gradient-to-r from-teal-500 via-emerald-400 to-indigo-500 bg-clip-text text-transparent">NEET Pulse Notes</span>
                </h1>
                <p class="text-xs sm:text-base text-slate-600 dark:text-slate-300 leading-relaxed max-w-2xl">
                  Streamlined, high-yield theory, summary tables, chemical mechanisms, physics formula sheets, and past examination challenges across 82 NEET chapters.
                </p>
                <div class="flex flex-wrap items-center gap-2 pt-2 text-xs font-bold text-slate-500 dark:text-slate-400">
                  <span class="px-3 py-1.5 rounded-xl bg-white/80 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700/60"><i class="fa-solid fa-layer-group text-teal-500 mr-1.5"></i>4 Subjects</span>
                  <span class="px-3 py-1.5 rounded-xl bg-white/80 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700/60"><i class="fa-solid fa-book-bookmark text-indigo-500 mr-1.5"></i>82 Chapters</span>
                  <span class="px-3 py-1.5 rounded-xl bg-white/80 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700/60"><i class="fa-solid fa-list-check text-emerald-500 mr-1.5"></i>915 Topics</span>
                  <span class="px-3 py-1.5 rounded-xl bg-white/80 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700/60"><i class="fa-solid fa-cube text-indigo-500 mr-1.5"></i>Interactive 3D</span>
                </div>
              </div>
            </div>

            <!-- Subject Interactive Cards Grid -->
            <div>
              <div class="flex items-center justify-between mb-4">
                <h3 class="text-xs font-black uppercase tracking-wider text-slate-400">Select Subject Track</h3>
              </div>
              <div class="grid grid-cols-2 lg:grid-cols-4 gap-4">
                ${SUBJECTS.map(s => {
                  const meta = getSubjectMeta(s.name);
                  const isSelected = state.subject === s.id;
                  return `
                    <button onclick="filterSubject('${isSelected ? '' : s.id}')" class="p-5 rounded-2xl border text-left transition-all group flex flex-col justify-between ${isSelected ? 'border-teal-500 bg-teal-500/10 shadow-lg shadow-teal-500/10 ring-2 ring-teal-500/20' : 'border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900/60 ' + meta.borderGlow}">
                      <div class="flex items-center justify-between mb-3">
                        <div class="w-10 h-10 rounded-xl bg-gradient-to-tr ${meta.gradient} flex items-center justify-center text-white shadow-md">
                          <i class="fa-solid ${meta.icon} text-base"></i>
                        </div>
                        <span class="text-[10px] font-black uppercase px-2 py-0.5 rounded-md ${meta.badge}">${s.chapterCount} Ch</span>
                      </div>
                      <div>
                        <h4 class="font-black text-sm text-slate-900 dark:text-white group-hover:text-teal-500 transition-colors">${esc(s.name)}</h4>
                        <p class="text-[11px] text-slate-400 font-bold mt-0.5">High-Yield Revision</p>
                      </div>
                    </button>
                  `;
                }).join('')}
              </div>
            </div>

            <!-- Search & Filter Controls -->
            <div class="flex flex-col sm:flex-row items-center justify-between gap-4 pt-2">
              <div class="flex items-center gap-2 overflow-x-auto w-full sm:w-auto pb-2 sm:pb-0 scrollbar-none">
                <button onclick="filterSubject('')" class="px-4 py-2 rounded-xl text-xs font-black transition-all ${!state.subject ? 'bg-teal-600 text-white shadow-md shadow-teal-500/20' : 'bg-slate-100 dark:bg-slate-800/80 text-slate-600 dark:text-slate-400 hover:bg-slate-200'}">
                  All (82)
                </button>
                ${SUBJECTS.map(s => {
                  const isActive = state.subject === s.id;
                  return `
                    <button onclick="filterSubject('${s.id}')" class="px-4 py-2 rounded-xl text-xs font-black transition-all whitespace-nowrap ${isActive ? 'bg-teal-600 text-white shadow-md shadow-teal-500/20' : 'bg-slate-100 dark:bg-slate-800/80 text-slate-600 dark:text-slate-400 hover:bg-slate-200'}">
                      ${esc(s.name)} (${s.chapterCount})
                    </button>
                  `;
                }).join('')}
              </div>

              <div class="relative w-full sm:w-80">
                <i class="fa-solid fa-magnifying-glass absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400 text-xs"></i>
                <input id="catalog-search" type="text" value="${esc(state.search)}" placeholder="Filter by chapter title..." class="w-full pl-9 pr-8 py-2 rounded-xl text-xs border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 focus:outline-none focus:border-teal-500 text-slate-800 dark:text-slate-200 placeholder:text-slate-400 transition-colors">
                ${state.search ? `<button onclick="clearSearch()" class="absolute right-3 top-1/2 -translate-y-1/2 text-slate-400 hover:text-slate-600 dark:hover:text-slate-200 text-xs"><i class="fa-solid fa-xmark"></i></button>` : ''}
              </div>
            </div>

            <!-- Chapters Grid -->
            <div>
              <div class="flex items-center justify-between mb-4">
                <h3 class="text-xs font-black uppercase tracking-wider text-slate-400">
                  Chapters List · <span class="text-teal-500">${filtered.length} found</span>
                </h3>
              </div>

              ${filtered.length === 0 ? `
                <div class="py-20 text-center rounded-3xl border border-dashed border-slate-300 dark:border-slate-800 space-y-3">
                  <i class="fa-solid fa-magnifying-glass text-2xl text-slate-400"></i>
                  <h4 class="text-sm font-black text-slate-700 dark:text-slate-300">No matching chapters</h4>
                  <p class="text-xs text-slate-400">Try clearing the search query or selecting a different subject.</p>
                </div>
              ` : `
                <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
                  ${filtered.map(ch => {
                    const meta = getSubjectMeta(ch.subjectName);
                    return `
                      <div onclick="openChapter('${ch.id}')" class="group p-5 rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900/60 hover:shadow-xl ${meta.borderGlow} transition-all duration-200 cursor-pointer flex flex-col justify-between">
                        <div class="space-y-3">
                          <div class="flex items-center justify-between">
                            <span class="text-[10px] font-black uppercase px-2.5 py-0.5 rounded-full ${meta.badge}">
                              <i class="fa-solid ${meta.icon} mr-1"></i>${esc(ch.subjectName)}
                            </span>
                            <span class="text-[11px] font-bold text-slate-400 flex items-center gap-1">
                              <i class="fa-regular fa-clock"></i> ${ch.durationMinutes || 30}m
                            </span>
                          </div>
                          <h4 class="font-black text-sm text-slate-900 dark:text-slate-100 group-hover:text-teal-500 transition-colors line-clamp-2 leading-snug">
                            ${esc(ch.title)}
                          </h4>
                        </div>
                        <div class="mt-4 pt-3 border-t border-slate-100 dark:border-slate-800/80 flex items-center justify-between text-xs text-slate-400">
                          <span class="font-bold flex items-center gap-1.5 text-slate-500 dark:text-slate-400">
                            <i class="fa-solid fa-list-check text-teal-500"></i> ${ch.materialCount} Topics
                          </span>
                          <span class="font-black text-teal-500 group-hover:translate-x-1 transition-transform inline-flex items-center gap-1">
                            Read Notes <i class="fa-solid fa-arrow-right text-[10px]"></i>
                          </span>
                        </div>
                      </div>
                    `;
                  }).join('')}
                </div>
              `}
            </div>

          </div>
        `;

        const catalogSearch = document.getElementById('catalog-search');
        if (catalogSearch) {
          catalogSearch.addEventListener('input', (e) => {
            state.search = e.target.value;
            render();
            setTimeout(() => {
              const el = document.getElementById('catalog-search');
              if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); }
            }, 0);
          });
        }
      }

      window.clearSearch = function () {
        state.search = '';
        render();
      };

      // Header search shortcut
      const headerSearch = document.getElementById('header-search');
      if (headerSearch) {
        headerSearch.addEventListener('input', (e) => {
          state.search = e.target.value;
          if (state.chapterId) {
            state.chapterId = '';
            state.materialId = '';
            syncUrl();
          }
          render();
        });
        window.addEventListener('keydown', (e) => {
          if (e.key === '/' && document.activeElement !== headerSearch && !['input', 'textarea'].includes(document.activeElement.tagName.toLowerCase())) {
            e.preventDefault();
            headerSearch.focus();
          }
        });
      }

      // Visual Theme Controller (Light Mode Default for every page)
      const themeToggle = document.getElementById('theme-toggle');
      if (themeToggle) {
        themeToggle.addEventListener('click', () => {
          const isDark = document.documentElement.classList.toggle('dark');
          const mode = isDark ? 'dark' : 'light';
          localStorage.setItem('theme', mode);
          localStorage.setItem('edupulse_theme', mode);
        });
      }

      // Default is LIGHT MODE unless explicitly set to 'dark'
      const savedTheme = localStorage.getItem('theme') || localStorage.getItem('edupulse_theme') || 'light';
      if (savedTheme === 'dark') {
        document.documentElement.classList.add('dark');
      } else {
        document.documentElement.classList.remove('dark');
      }

      // Back / Forward Browser Navigation
      window.addEventListener('popstate', () => {
        readUrl();
        if (state.chapterId && !chapterCache[state.chapterId]) {
          loadChapterData(state.chapterId);
        } else {
          state.chapterData = chapterCache[state.chapterId] || null;
          render();
        }
      });

      // Initial page boot
      readUrl();
      if (state.chapterId) {
        loadChapterData(state.chapterId);
      } else {
        render();
      }

    })();
  </script>
</body>
</html>
"""

html_final = html_template.replace('__SUBJECTS_JSON__', subjects_json).replace('__CHAPTERS_JSON__', chapters_json).replace('__MODELS_MANIFEST_JSON__', models_manifest_json)

with open('notes.html', 'w', encoding='utf-8') as f:
    f.write(html_final)

print(f"Generated enhanced notes.html successfully! Length: {len(html_final)} characters.")
