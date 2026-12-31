import json

index_data = json.load(open('data/neetpulse/all-chapters-index.json'))
subjects_json = json.dumps(index_data['subjects'])
chapters_json = json.dumps(index_data['chapters'])

html_template = """<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
  <title>NEET Pulse Revision Notes — EduPulse</title>
  <meta name="description" content="Comprehensive NEET revision notes library across Physics, Chemistry, Botany, and Zoology. 82 chapters, 915 revision topics, diagrams, formulas, and PYQs.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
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
            teal: { 500: '#14b8a6', 600: '#0d9488', 700: '#0f766e' }
          },
          fontFamily: {
            sans: ['"Plus Jakarta Sans"', 'system-ui', 'sans-serif']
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
      --card-bg: #ffffff;
      --border-color: #e2e8f0;
      --text-main: #0f172a;
      --text-muted: #64748b;
    }
    html.dark {
      --teal: #14b8a6;
      --teal-light: #2dd4bf;
      --bg: #090d16;
      --card-bg: #111827;
      --border-color: #1e293b;
      --text-main: #f8fafc;
      --text-muted: #94a3b8;
    }
    body {
      background-color: var(--bg);
      color: var(--text-main);
      font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
      transition: background-color 0.2s, color 0.2s;
    }
    .note-content p { margin-bottom: 0.85rem; line-height: 1.8; }
    .note-content p:last-child { margin-bottom: 0; }
    .note-content strong { color: var(--teal); font-weight: 800; }
    .note-content ul { list-style-type: disc; padding-left: 1.5rem; margin-bottom: 0.85rem; }
    .note-content li { margin-bottom: 0.4rem; line-height: 1.7; }
    .note-table-wrap { overflow-x: auto; margin: 1.25rem 0; border-radius: 0.75rem; border: 1px solid var(--border-color); }
    .note-table { width: 100%; border-collapse: collapse; font-size: 0.875rem; }
    .note-table th { background: color-mix(in srgb, var(--teal) 12%, var(--card-bg)); padding: 0.75rem 1rem; text-align: left; font-weight: 800; border-bottom: 1px solid var(--border-color); }
    .note-table td { padding: 0.75rem 1rem; border-bottom: 1px solid var(--border-color); vertical-align: top; }
    .note-table tr:last-child td { border-bottom: none; }
    .badge-botany { background: rgba(16, 185, 129, 0.12); color: #10b981; border: 1px solid rgba(16, 185, 129, 0.25); }
    .badge-chemistry { background: rgba(245, 158, 11, 0.12); color: #f59e0b; border: 1px solid rgba(245, 158, 11, 0.25); }
    .badge-physics { background: rgba(59, 130, 246, 0.12); color: #3b82f6; border: 1px solid rgba(59, 130, 246, 0.25); }
    .badge-zoology { background: rgba(168, 85, 247, 0.12); color: #a855f7; border: 1px solid rgba(168, 85, 247, 0.25); }
    @media print {
      header, .no-print, .reader-toolbar { display: none !important; }
      body { background: white !important; color: black !important; }
      .note-block { border: 1px solid #ccc !important; break-inside: avoid; margin-bottom: 1rem; }
    }
  </style>
</head>
<body class="min-h-screen flex flex-col antialiased selection:bg-teal-500 selection:text-white">

  <!-- Sticky Top Navigation -->
  <header class="sticky top-0 z-40 backdrop-blur-md bg-white/80 dark:bg-slate-900/80 border-b border-slate-200 dark:border-slate-800 transition-colors">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between gap-4">
      <div class="flex items-center gap-3">
        <a href="/" class="flex items-center gap-2 group">
          <div class="w-9 h-9 rounded-xl bg-gradient-to-tr from-teal-600 to-emerald-400 flex items-center justify-center text-white shadow-md shadow-teal-500/20 group-hover:scale-105 transition-transform">
            <i class="fa-solid fa-bolt-lightning text-lg"></i>
          </div>
          <div class="flex flex-col">
            <div class="flex items-center gap-1.5">
              <span class="font-black text-lg tracking-tight text-slate-900 dark:text-white">Edu<span class="text-teal-500">Pulse</span></span>
              <span class="text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded-full bg-teal-500/10 text-teal-600 dark:text-teal-400 border border-teal-500/20">NEET Pulse</span>
            </div>
            <span class="text-[10px] font-bold text-slate-400 dark:text-slate-500">Revision Notes Library</span>
          </div>
        </a>
      </div>

      <!-- Quick Nav Links -->
      <div class="hidden md:flex items-center gap-1 text-xs font-bold text-slate-600 dark:text-slate-300">
        <a href="/" class="px-3 py-2 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors flex items-center gap-1.5">
          <i class="fa-solid fa-house"></i> Home
        </a>
        <a href="/index.html?view=tests" class="px-3 py-2 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors flex items-center gap-1.5">
          <i class="fa-solid fa-layer-group text-teal-500"></i> Test Library
        </a>
        <a href="/index.html?tab=directory" class="px-3 py-2 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors flex items-center gap-1.5">
          <i class="fa-solid fa-vault text-indigo-500"></i> Resource Vault
        </a>
      </div>

      <!-- Right Actions: Dark Mode & Home Button -->
      <div class="flex items-center gap-2">
        <button id="theme-toggle" type="button" aria-label="Toggle dark mode" class="w-9 h-9 rounded-xl border border-slate-200 dark:border-slate-800 hover:border-teal-500 flex items-center justify-center text-slate-500 dark:text-slate-400 hover:text-teal-500 transition-colors">
          <i class="fa-solid fa-moon dark:hidden"></i>
          <i class="fa-solid fa-sun hidden dark:inline"></i>
        </button>
        <a href="/" class="inline-flex items-center gap-2 px-3 py-2 rounded-xl text-xs font-bold bg-teal-500/10 text-teal-600 dark:text-teal-400 hover:bg-teal-500 hover:text-white border border-teal-500/20 transition-all">
          <i class="fa-solid fa-arrow-left"></i>
          <span class="hidden sm:inline">EduPulse App</span>
        </a>
      </div>
    </div>
  </header>

  <!-- Main View Container -->
  <main id="app" class="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-6"></main>

  <!-- Footer -->
  <footer class="border-t border-slate-200 dark:border-slate-800 py-6 text-center text-xs text-slate-400 dark:text-slate-600">
    <div class="max-w-7xl mx-auto px-4 flex flex-col sm:flex-row items-center justify-between gap-3">
      <div class="flex items-center gap-2">
        <span>EduPulse PRO · NEET Pulse Revision Archive</span>
        <span class="px-2 py-0.5 rounded-full bg-slate-100 dark:bg-slate-800 font-mono text-[10px]">82 Chapters · 915 Topics · 5,188 Notes</span>
      </div>
      <div class="flex items-center gap-4">
        <a href="/index.html?view=tests" class="hover:text-teal-500 transition-colors">Mock Tests (312)</a>
        <a href="/index.html?tab=directory" class="hover:text-teal-500 transition-colors">Free Courses & Vault</a>
        <a href="https://t.me/Sarvaminstitutekota" target="_blank" rel="noopener noreferrer" class="hover:text-teal-500 transition-colors">Community</a>
      </div>
    </div>
  </footer>

  <!-- App Logic & Embedded Catalog -->
  <script>
    (function () {
      'use strict';

      const SUBJECTS = __SUBJECTS_JSON__;
      const ALL_CHAPTERS = __CHAPTERS_JSON__;

      // State Management
      const state = {
        subject: '',
        chapterId: '',
        materialId: '',
        search: '',
        chapterData: null,
        loading: false,
        error: null,
        fontSize: 'md'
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
        text = text.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
        text = text.replace(/\\*\\*(.*?)\\*\\*/g, '<strong>$1</strong>');
        text = text.replace(/^[ \\t]*[•\\-]\\s*(.+)$/gm, '<li class="ml-4">$1</li>');
        text = text.replace(/(<li class="ml-4">.*?<\\/li>(\\n)?)+/gs, '<ul class="list-disc my-2">$&</ul>');
        text = text.replace(/\\n{2,}/g, '</p><p class="mt-3">');
        text = text.replace(/\\n/g, '<br>');
        return '<p>' + text + '</p>';
      }

      function getSubjectColor(subjName) {
        const lower = String(subjName || '').toLowerCase();
        if (lower.includes('botany')) return { badge: 'badge-botany', border: 'hover:border-emerald-500', text: 'text-emerald-500', bg: 'bg-emerald-500/10' };
        if (lower.includes('chem')) return { badge: 'badge-chemistry', border: 'hover:border-amber-500', text: 'text-amber-500', bg: 'bg-amber-500/10' };
        if (lower.includes('phys')) return { badge: 'badge-physics', border: 'hover:border-blue-500', text: 'text-blue-500', bg: 'bg-blue-500/10' };
        return { badge: 'badge-zoology', border: 'hover:border-purple-500', text: 'text-purple-500', bg: 'bg-purple-500/10' };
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
          render();
        } catch (err) {
          state.loading = false;
          state.error = err.message || 'Error loading chapter notes';
          render();
        }
      }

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

      window.openChapter = function (chId) {
        state.chapterId = chId;
        state.materialId = '';
        state.chapterData = chapterCache[chId] || null;
        syncUrl();
        if (!state.chapterData) loadChapterData(chId);
        else render();
      };

      window.openMaterial = function (matId) {
        state.materialId = matId;
        syncUrl();
        render();
        window.scrollTo({ top: 0, behavior: 'smooth' });
      };

      window.changeFontSize = function (delta) {
        if (delta === 'sm') state.fontSize = 'sm';
        else if (delta === 'lg') state.fontSize = 'lg';
        else state.fontSize = 'md';
        render();
      };

      window.copyNoteText = function () {
        const reader = document.getElementById('note-reader-body');
        if (!reader) return;
        navigator.clipboard.writeText(reader.innerText).then(() => {
          alert('Note text copied to clipboard!');
        });
      };

      function render() {
        const container = document.getElementById('app');
        if (!container) return;

        if (state.loading) {
          container.innerHTML = `
            <div class="py-24 flex flex-col items-center justify-center text-center gap-4 animate-pulse">
              <div class="w-12 h-12 rounded-2xl bg-teal-500/20 text-teal-500 flex items-center justify-center text-2xl">
                <i class="fa-solid fa-spinner fa-spin"></i>
              </div>
              <h3 class="text-lg font-bold text-slate-800 dark:text-slate-200">Loading Revision Notes...</h3>
              <p class="text-xs text-slate-400">Fetching high-yield learning blocks, diagrams, and PYQs</p>
            </div>
          `;
          return;
        }

        if (state.error) {
          container.innerHTML = `
            <div class="max-w-md mx-auto my-16 p-8 rounded-2xl border border-rose-500/20 bg-rose-500/5 text-center space-y-4">
              <div class="w-12 h-12 mx-auto rounded-full bg-rose-500/10 text-rose-500 flex items-center justify-center text-xl">
                <i class="fa-solid fa-triangle-exclamation"></i>
              </div>
              <h3 class="text-base font-black text-rose-600 dark:text-rose-400">Could not load notes</h3>
              <p class="text-xs text-slate-500 dark:text-slate-400">${esc(state.error)}</p>
              <button onclick="navToHome()" class="px-4 py-2 rounded-xl text-xs font-bold bg-slate-200 dark:bg-slate-800 hover:bg-teal-500 hover:text-white transition-all">
                <i class="fa-solid fa-arrow-left mr-1.5"></i> Back to Chapters
              </button>
            </div>
          `;
          return;
        }

        if (state.chapterId && state.materialId && state.chapterData) {
          renderMaterialReader(container);
          return;
        }

        if (state.chapterId && state.chapterData) {
          renderChapterTopics(container);
          return;
        }

        renderChapterCatalog(container);
      }

      function renderChapterCatalog(container) {
        const filtered = ALL_CHAPTERS.filter(c => {
          if (state.subject && c.subjectId !== state.subject && c.subjectName.toLowerCase() !== state.subject.toLowerCase()) return false;
          if (state.search) {
            const q = state.search.toLowerCase();
            return c.title.toLowerCase().includes(q) || c.subjectName.toLowerCase().includes(q);
          }
          return true;
        });

        const activeSubjObj = SUBJECTS.find(s => s.id === state.subject || s.name.toLowerCase() === state.subject.toLowerCase());

        container.innerHTML = `
          <div class="space-y-8 animate-fadeIn">
            
            <div class="relative overflow-hidden rounded-3xl p-6 sm:p-10 border border-slate-200 dark:border-slate-800 bg-gradient-to-br from-teal-500/10 via-slate-50 to-indigo-500/5 dark:from-teal-950/30 dark:via-slate-900 dark:to-indigo-950/20 shadow-sm">
              <div class="max-w-3xl space-y-3">
                <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-teal-500/10 text-teal-600 dark:text-teal-400 text-xs font-black uppercase tracking-wider border border-teal-500/20">
                  <i class="fa-solid fa-graduation-cap"></i> Complete Offline Revision Vault
                </div>
                <h1 class="text-2xl sm:text-4xl font-black tracking-tight text-slate-900 dark:text-white">
                  NEET Pulse <span class="bg-gradient-to-r from-teal-500 to-emerald-400 bg-clip-text text-transparent">Revision Notes</span>
                </h1>
                <p class="text-xs sm:text-sm text-slate-600 dark:text-slate-300 leading-relaxed">
                  High-yield chapter notes, definitions, comparison tables, and previous year questions organized by topic for rapid NEET 2026/2027 preparation.
                </p>
                <div class="flex flex-wrap items-center gap-2 pt-2 text-[11px] font-bold text-slate-500 dark:text-slate-400">
                  <span class="px-2.5 py-1 rounded-lg bg-white/70 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700/60"><i class="fa-solid fa-layer-group text-teal-500 mr-1.5"></i>4 Subjects</span>
                  <span class="px-2.5 py-1 rounded-lg bg-white/70 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700/60"><i class="fa-solid fa-book-bookmark text-indigo-500 mr-1.5"></i>82 Chapters</span>
                  <span class="px-2.5 py-1 rounded-lg bg-white/70 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700/60"><i class="fa-solid fa-list-check text-emerald-500 mr-1.5"></i>915 Revision Topics</span>
                  <span class="px-2.5 py-1 rounded-lg bg-white/70 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700/60"><i class="fa-solid fa-bolt text-amber-500 mr-1.5"></i>5,188 Learning Blocks</span>
                </div>
              </div>
            </div>

            <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
              <div class="flex items-center gap-2 overflow-x-auto pb-2 md:pb-0 scrollbar-none">
                <button onclick="filterSubject('')" class="px-4 py-2 rounded-xl text-xs font-black transition-all ${!state.subject ? 'bg-teal-600 text-white shadow-md shadow-teal-500/20' : 'bg-slate-100 dark:bg-slate-800/80 text-slate-600 dark:text-slate-300 hover:bg-slate-200 dark:hover:bg-slate-700'}">
                  All (82)
                </button>
                ${SUBJECTS.map(s => {
                  const isActive = state.subject === s.id || state.subject.toLowerCase() === s.name.toLowerCase();
                  return `
                    <button onclick="filterSubject('${s.id}')" class="px-4 py-2 rounded-xl text-xs font-black transition-all whitespace-nowrap ${isActive ? 'bg-teal-600 text-white shadow-md shadow-teal-500/20' : 'bg-slate-100 dark:bg-slate-800/80 text-slate-600 dark:text-slate-300 hover:bg-slate-200 dark:hover:bg-slate-700'}">
                      ${esc(s.name)} (${s.chapterCount})
                    </button>
                  `;
                }).join('')}
              </div>

              <div class="relative min-w-[280px] sm:min-w-[340px]">
                <i class="fa-solid fa-magnifying-glass absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400 text-xs"></i>
                <input id="notes-search" type="text" value="${esc(state.search)}" placeholder="Search chapters (e.g. Genetics, Optics)..." class="w-full pl-9 pr-8 py-2 rounded-xl text-xs border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 focus:outline-none focus:border-teal-500 text-slate-800 dark:text-slate-200 placeholder:text-slate-400 transition-colors">
                ${state.search ? `<button id="clear-search" class="absolute right-3 top-1/2 -translate-y-1/2 text-slate-400 hover:text-slate-600 dark:hover:text-slate-200 text-xs"><i class="fa-solid fa-xmark"></i></button>` : ''}
              </div>
            </div>

            <div>
              <div class="flex items-center justify-between mb-4">
                <h3 class="text-sm font-black uppercase tracking-wider text-slate-500 dark:text-slate-400">
                  ${activeSubjObj ? `${activeSubjObj.name} Chapters` : 'All NEET Chapters'} · <span class="text-teal-500">${filtered.length} found</span>
                </h3>
              </div>

              ${filtered.length === 0 ? `
                <div class="py-16 text-center border border-dashed border-slate-300 dark:border-slate-800 rounded-3xl space-y-2">
                  <i class="fa-solid fa-magnifying-glass text-2xl text-slate-400"></i>
                  <p class="text-sm font-bold text-slate-600 dark:text-slate-400">No chapters matched your search</p>
                  <p class="text-xs text-slate-400">Try checking spelling or clear your filters.</p>
                </div>
              ` : `
                <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
                  ${filtered.map(ch => {
                    const col = getSubjectColor(ch.subjectName);
                    return `
                      <div onclick="openChapter('${ch.id}')" class="group relative p-5 rounded-2xl border border-slate-200 dark:border-slate-800/80 bg-white dark:bg-slate-900/60 hover:shadow-xl hover:shadow-teal-500/5 ${col.border} transition-all duration-200 cursor-pointer flex flex-col justify-between">
                        <div class="space-y-3">
                          <div class="flex items-center justify-between">
                            <span class="text-[10px] font-black uppercase px-2 py-0.5 rounded-full ${col.badge}">${esc(ch.subjectName)}</span>
                            <span class="text-[11px] font-bold text-slate-400 flex items-center gap-1"><i class="fa-regular fa-clock"></i> ${ch.durationMinutes || 30}m</span>
                          </div>
                          <h4 class="font-black text-sm text-slate-900 dark:text-slate-100 group-hover:text-teal-500 transition-colors line-clamp-2 leading-snug">
                            ${esc(ch.title)}
                          </h4>
                        </div>
                        <div class="mt-4 pt-3 border-t border-slate-100 dark:border-slate-800/60 flex items-center justify-between text-xs text-slate-400">
                          <span class="font-bold flex items-center gap-1.5"><i class="fa-solid fa-file-lines text-teal-500"></i> ${ch.materialCount} Topics</span>
                          <span class="font-black text-teal-500 group-hover:translate-x-1 transition-transform inline-flex items-center gap-1">Read <i class="fa-solid fa-arrow-right text-[10px]"></i></span>
                        </div>
                      </div>
                    `;
                  }).join('')}
                </div>
              `}
            </div>

          </div>
        `;

        const searchInput = document.getElementById('notes-search');
        if (searchInput) {
          searchInput.addEventListener('input', (e) => {
            state.search = e.target.value;
            render();
            setTimeout(() => {
              const el = document.getElementById('notes-search');
              if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); }
            }, 0);
          });
        }
        const clearBtn = document.getElementById('clear-search');
        if (clearBtn) {
          clearBtn.addEventListener('click', () => {
            state.search = '';
            render();
          });
        }
      }

      function renderChapterTopics(container) {
        const chData = state.chapterData;
        const chapter = chData.chapter || {};
        const materials = chData.materials || [];
        const col = getSubjectColor(chapter.subject || state.subject);

        container.innerHTML = `
          <div class="space-y-6 animate-fadeIn">
            
            <div class="flex items-center gap-2 text-xs font-bold text-slate-400">
              <button onclick="navToHome()" class="hover:text-teal-500 transition-colors"><i class="fa-solid fa-house"></i> Chapters</button>
              <i class="fa-solid fa-chevron-right text-[10px]"></i>
              <span class="text-teal-500 font-black">${esc(chapter.title || 'Chapter Details')}</span>
            </div>

            <div class="p-6 sm:p-8 rounded-3xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-sm flex flex-col md:flex-row md:items-center justify-between gap-6">
              <div class="space-y-2">
                <div class="flex items-center gap-2">
                  <span class="text-[10px] font-black uppercase px-2.5 py-0.5 rounded-full ${col.badge}">${esc(chapter.subject || 'NEET')}</span>
                  <span class="text-xs font-bold text-slate-400"><i class="fa-regular fa-clock mr-1"></i> ${chapter.durationMinutes || 40} minutes total</span>
                </div>
                <h1 class="text-xl sm:text-3xl font-black text-slate-900 dark:text-white">${esc(chapter.title)}</h1>
                <p class="text-xs sm:text-sm text-slate-500 dark:text-slate-400 max-w-2xl">
                  Select a topic below to read concise theory notes, diagrams, comparison tables, and test your understanding with practice questions.
                </p>
              </div>
              <div class="flex items-center gap-3">
                <button onclick="navToHome()" class="px-4 py-2.5 rounded-xl text-xs font-bold border border-slate-200 dark:border-slate-800 hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-600 dark:text-slate-300 transition-all">
                  <i class="fa-solid fa-arrow-left mr-1.5"></i> All Chapters
                </button>
                ${materials.length > 0 ? `
                  <button onclick="openMaterial('${materials[0].id}')" class="px-4 py-2.5 rounded-xl text-xs font-bold bg-teal-600 hover:bg-teal-500 text-white shadow-md shadow-teal-500/20 transition-all">
                    Start Topic 1 <i class="fa-solid fa-play ml-1.5 text-[10px]"></i>
                  </button>
                ` : ''}
              </div>
            </div>

            <div>
              <div class="flex items-center justify-between mb-4">
                <h3 class="text-xs font-black uppercase tracking-wider text-slate-400">
                  Topics in this chapter · <span class="text-teal-500">${materials.length} topics</span>
                </h3>
              </div>

              <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                ${materials.map((m, idx) => {
                  const blocks = m.blocks || [];
                  const tags = m.tags || [];
                  return `
                    <div onclick="openMaterial('${m.id}')" class="group p-5 rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900/60 hover:border-teal-500 hover:shadow-lg hover:shadow-teal-500/5 transition-all cursor-pointer flex items-center justify-between gap-4">
                      <div class="flex items-start gap-3.5">
                        <div class="w-8 h-8 rounded-xl bg-teal-500/10 text-teal-600 dark:text-teal-400 font-black text-xs flex items-center justify-center shrink-0 border border-teal-500/20">
                          ${String(idx + 1).padStart(2, '0')}
                        </div>
                        <div class="space-y-1">
                          <h4 class="font-black text-sm text-slate-900 dark:text-slate-100 group-hover:text-teal-500 transition-colors leading-snug">
                            ${esc(m.name)}
                          </h4>
                          <div class="flex flex-wrap items-center gap-2 text-[10px] font-bold text-slate-400">
                            <span><i class="fa-regular fa-clock mr-1"></i>${m.durationMinutes || 5} min</span>
                            <span>•</span>
                            <span><i class="fa-solid fa-layer-group mr-1"></i>${blocks.length} blocks</span>
                            ${tags.length > 0 ? `<span>•</span><span class="text-teal-500">${esc(tags[0])}</span>` : ''}
                          </div>
                        </div>
                      </div>
                      <div class="shrink-0 w-8 h-8 rounded-lg bg-slate-100 dark:bg-slate-800 flex items-center justify-center text-slate-400 group-hover:bg-teal-500 group-hover:text-white transition-all">
                        <i class="fa-solid fa-arrow-right text-xs"></i>
                      </div>
                    </div>
                  `;
                }).join('')}
              </div>
            </div>

          </div>
        `;
      }

      function renderMaterialReader(container) {
        const chData = state.chapterData;
        const chapter = chData.chapter || {};
        const materials = chData.materials || [];
        const currentMatIdx = materials.findIndex(m => m.id === state.materialId);
        const material = materials[currentMatIdx] || materials[0] || {};
        const blocks = material.blocks || [];
        const col = getSubjectColor(chapter.subject || state.subject);

        const prevMat = currentMatIdx > 0 ? materials[currentMatIdx - 1] : null;
        const nextMat = currentMatIdx < materials.length - 1 ? materials[currentMatIdx + 1] : null;

        const textSizeClass = state.fontSize === 'sm' ? 'text-xs' : state.fontSize === 'lg' ? 'text-base' : 'text-sm';

        container.innerHTML = `
          <div class="space-y-6 max-w-4xl mx-auto animate-fadeIn">
            
            <div class="flex flex-wrap items-center justify-between gap-3 text-xs font-bold no-print">
              <div class="flex items-center gap-2 text-slate-400 truncate">
                <button onclick="navToHome()" class="hover:text-teal-500 transition-colors"><i class="fa-solid fa-house"></i> Chapters</button>
                <i class="fa-solid fa-chevron-right text-[10px]"></i>
                <button onclick="openChapter('${state.chapterId}')" class="hover:text-teal-500 transition-colors truncate max-w-[150px] sm:max-w-xs">${esc(chapter.title)}</button>
                <i class="fa-solid fa-chevron-right text-[10px]"></i>
                <span class="text-teal-500 font-black truncate max-w-[180px]">${esc(material.name)}</span>
              </div>

              <div class="flex items-center gap-1.5">
                <div class="flex items-center rounded-lg border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 p-0.5">
                  <button onclick="changeFontSize('sm')" title="Smaller text" class="px-2 py-1 rounded text-xs font-bold ${state.fontSize === 'sm' ? 'bg-teal-500 text-white' : 'text-slate-400 hover:text-slate-600 dark:hover:text-slate-200'}">A-</button>
                  <button onclick="changeFontSize('md')" title="Default text" class="px-2 py-1 rounded text-xs font-bold ${state.fontSize === 'md' ? 'bg-teal-500 text-white' : 'text-slate-400 hover:text-slate-600 dark:hover:text-slate-200'}">A</button>
                  <button onclick="changeFontSize('lg')" title="Larger text" class="px-2 py-1 rounded text-xs font-bold ${state.fontSize === 'lg' ? 'bg-teal-500 text-white' : 'text-slate-400 hover:text-slate-600 dark:hover:text-slate-200'}">A+</button>
                </div>
                <button onclick="copyNoteText()" title="Copy note text" class="w-8 h-8 rounded-lg border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 hover:border-teal-500 text-slate-500 dark:text-slate-400 hover:text-teal-500 flex items-center justify-center transition-colors">
                  <i class="fa-regular fa-copy text-xs"></i>
                </button>
                <button onclick="window.print()" title="Print or Save as PDF" class="w-8 h-8 rounded-lg border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 hover:border-teal-500 text-slate-500 dark:text-slate-400 hover:text-teal-500 flex items-center justify-center transition-colors">
                  <i class="fa-solid fa-print text-xs"></i>
                </button>
              </div>
            </div>

            <div class="p-6 sm:p-8 rounded-3xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-sm space-y-4">
              <div class="flex flex-wrap items-center justify-between gap-2">
                <span class="text-[10px] font-black uppercase px-2.5 py-0.5 rounded-full ${col.badge}">${esc(chapter.subject || 'NEET')}</span>
                <span class="text-xs font-bold text-slate-400"><i class="fa-regular fa-clock mr-1"></i> ~${material.durationMinutes || 6} min read · Topic ${currentMatIdx + 1} of ${materials.length}</span>
              </div>
              <h1 class="text-xl sm:text-2xl font-black text-slate-900 dark:text-white leading-tight">${esc(material.name)}</h1>
              <div class="flex items-center gap-2 pt-1 border-t border-slate-100 dark:border-slate-800 text-xs font-bold text-slate-400">
                <span><i class="fa-solid fa-book-open text-teal-500 mr-1.5"></i>${esc(chapter.title)}</span>
                <span>•</span>
                <span>${blocks.length} Learning Blocks</span>
              </div>
            </div>

            <div id="note-reader-body" class="space-y-6 ${textSizeClass}">
              ${blocks.length === 0 ? `
                <div class="p-8 text-center border border-slate-200 dark:border-slate-800 rounded-2xl bg-white dark:bg-slate-900 text-slate-400 text-sm">
                  No blocks available for this material.
                </div>
              ` : blocks.map((b, bIdx) => {
                const kind = String(b.kind || b.subtype || 'text').toLowerCase();
                const tags = Array.isArray(b.tags) ? b.tags : [];
                
                let bodyHtml = '';

                if (kind === 'text' || (!b.tables && !b.question && !b.imageUrl && !b.mediaFile)) {
                  bodyHtml = `<div class="note-content text-slate-700 dark:text-slate-300">${formatNoteText(b.text)}</div>`;
                }
                else if (kind === 'table' || b.tables) {
                  const tables = b.tables || [];
                  bodyHtml = `
                    ${b.text ? `<div class="note-content text-slate-700 dark:text-slate-300 mb-4">${formatNoteText(b.text)}</div>` : ''}
                    ${tables.map(tbl => {
                      const cols = tbl.columns || [];
                      const rows = tbl.rows || [];
                      return `
                        <div class="note-table-wrap">
                          <table class="note-table">
                            <thead>
                              <tr>${cols.map(c => `<th>${esc(c)}</th>`).join('')}</tr>
                            </thead>
                            <tbody>
                              ${rows.map(row => `
                                <tr>${cols.map((_, i) => `<td>${esc(Array.isArray(row) ? row[i] ?? '' : (i === 0 ? row : ''))}</td>`).join('')}</tr>
                              `).join('')}
                            </tbody>
                          </table>
                        </div>
                      `;
                    }).join('')}
                  `;
                }
                else if (kind === 'question' || b.question) {
                  bodyHtml = `
                    <div class="p-5 rounded-2xl border border-teal-500/20 bg-teal-500/5 space-y-4">
                      <div class="flex items-center gap-2 text-xs font-black uppercase tracking-wider text-teal-600 dark:text-teal-400">
                        <i class="fa-solid fa-circle-question"></i> Practice Question
                      </div>
                      <div class="note-content font-medium text-slate-800 dark:text-slate-200">
                        ${formatNoteText(b.question)}
                      </div>
                      <details class="group/ans mt-3 pt-3 border-t border-teal-500/20">
                        <summary class="cursor-pointer text-xs font-black text-teal-600 dark:text-teal-400 hover:underline inline-flex items-center gap-1.5 select-none">
                          <i class="fa-solid fa-key text-[10px]"></i> Show Answer & Detailed Solution
                        </summary>
                        <div class="mt-3 p-4 rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 text-xs text-slate-600 dark:text-slate-300 leading-relaxed note-content">
                          ${formatNoteText(b.answer || 'Answer not provided.')}
                        </div>
                      </details>
                    </div>
                  `;
                }
                else if (kind === 'image' || kind === 'model' || b.imageUrl || b.mediaFile) {
                  const src = b.mediaFile ? `/data/neetpulse/media/${b.mediaFile}` : (b.imageUrl || '/data/neetpulse/assets/content/unavailable.svg');
                  bodyHtml = `
                    <div class="my-4 text-center space-y-2">
                      <img src="${esc(src)}" alt="${esc(b.title || 'Diagram')}" loading="lazy" onerror="this.onerror=null;this.src='/data/neetpulse/assets/content/unavailable.svg'" class="max-h-[500px] w-auto mx-auto rounded-xl border border-slate-200 dark:border-slate-800 object-contain shadow-sm">
                      ${b.title ? `<p class="text-xs text-slate-400 italic">${esc(b.title)}</p>` : ''}
                    </div>
                    ${b.text ? `<div class="note-content text-slate-700 dark:text-slate-300 mt-3">${formatNoteText(b.text)}</div>` : ''}
                  `;
                } else {
                  bodyHtml = `<div class="note-content text-slate-700 dark:text-slate-300">${formatNoteText(b.text)}</div>`;
                }

                return `
                  <article class="p-6 rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-sm space-y-4">
                    <div class="flex items-center justify-between pb-3 border-b border-slate-100 dark:border-slate-800/80">
                      <div class="flex items-center gap-2">
                        <span class="w-6 h-6 rounded-full bg-slate-100 dark:bg-slate-800 text-teal-500 font-mono text-[10px] font-black flex items-center justify-center">
                          ${String(bIdx + 1).padStart(2, '0')}
                        </span>
                        <h3 class="font-black text-sm text-slate-900 dark:text-white">${esc(b.title || 'Concept')}</h3>
                      </div>
                      ${tags.length > 0 ? `
                        <div class="flex items-center gap-1.5">
                          ${tags.slice(0, 2).map(t => `
                            <span class="text-[9px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-md bg-slate-100 dark:bg-slate-800 text-slate-500 dark:text-slate-400">
                              ${esc(String(t).replace(/_/g, ' '))}
                            </span>
                          `).join('')}
                        </div>
                      ` : ''}
                    </div>
                    <div>${bodyHtml}</div>
                  </article>
                `;
              }).join('')}
            </div>

            <div class="py-8 border-t border-slate-200 dark:border-slate-800 grid grid-cols-1 sm:grid-cols-2 gap-4 no-print">
              ${prevMat ? `
                <button onclick="openMaterial('${prevMat.id}')" class="p-4 rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 hover:border-teal-500 transition-all text-left flex items-center gap-3 group">
                  <div class="w-8 h-8 rounded-xl bg-slate-100 dark:bg-slate-800 group-hover:bg-teal-500 group-hover:text-white flex items-center justify-center text-slate-400 transition-all">
                    <i class="fa-solid fa-arrow-left text-xs"></i>
                  </div>
                  <div class="truncate">
                    <div class="text-[10px] font-bold uppercase text-slate-400">Previous Topic</div>
                    <div class="font-black text-xs text-slate-800 dark:text-slate-200 group-hover:text-teal-500 truncate">${esc(prevMat.name)}</div>
                  </div>
                </button>
              ` : `<div></div>`}

              ${nextMat ? `
                <button onclick="openMaterial('${nextMat.id}')" class="p-4 rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 hover:border-teal-500 transition-all text-right flex items-center justify-end gap-3 group">
                  <div class="truncate">
                    <div class="text-[10px] font-bold uppercase text-slate-400">Next Topic</div>
                    <div class="font-black text-xs text-slate-800 dark:text-slate-200 group-hover:text-teal-500 truncate">${esc(nextMat.name)}</div>
                  </div>
                  <div class="w-8 h-8 rounded-xl bg-teal-500/10 text-teal-600 dark:text-teal-400 group-hover:bg-teal-500 group-hover:text-white flex items-center justify-center transition-all">
                    <i class="fa-solid fa-arrow-right text-xs"></i>
                  </div>
                </button>
              ` : `
                <button onclick="openChapter('${state.chapterId}')" class="p-4 rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 hover:border-teal-500 transition-all text-right flex items-center justify-end gap-3 group">
                  <div class="truncate">
                    <div class="text-[10px] font-bold uppercase text-emerald-500">Chapter Finished!</div>
                    <div class="font-black text-xs text-slate-800 dark:text-slate-200 group-hover:text-teal-500 truncate">Return to Chapter Topics</div>
                  </div>
                  <div class="w-8 h-8 rounded-xl bg-emerald-500/10 text-emerald-500 group-hover:bg-emerald-500 group-hover:text-white flex items-center justify-center transition-all">
                    <i class="fa-solid fa-check text-xs"></i>
                  </div>
                </button>
              `}
            </div>

          </div>
        `;
      }

      const themeToggle = document.getElementById('theme-toggle');
      if (themeToggle) {
        themeToggle.addEventListener('click', () => {
          const isDark = document.documentElement.classList.toggle('dark');
          localStorage.setItem('theme', isDark ? 'dark' : 'light');
        });
      }
      if (localStorage.getItem('theme') === 'light') {
        document.documentElement.classList.remove('dark');
      }

      window.addEventListener('popstate', () => {
        readUrl();
        if (state.chapterId && !chapterCache[state.chapterId]) {
          loadChapterData(state.chapterId);
        } else {
          state.chapterData = chapterCache[state.chapterId] || null;
          render();
        }
      });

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

html_final = html_template.replace('__SUBJECTS_JSON__', subjects_json).replace('__CHAPTERS_JSON__', chapters_json)

with open('notes.html', 'w', encoding='utf-8') as f:
    f.write(html_final)

print(f"Generated notes.html successfully, length: {len(html_final)} characters.")
