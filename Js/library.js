/* EduPulse NEET Pulse Tests + Revision Notes library.
 * Catalog data comes from Js/library-data.js. An imported snapshot in
 * /data/neetpulse is preferred; the same-origin allow-listed proxy is only a
 * fallback when no local manifest exists. No upstream URL is accepted from the UI. */
(function () {
  'use strict';

  const catalog = window.EduPulseCatalog || { batches: [], subjects: [], chapters: {}, fallbackTests: {}, seriesDatabase: [] };
  const ATTEMPTS_KEY = 'edupulse_neet_pulse_attempts_v1';
  const state = {
    view: null, testMode: 'library', batch: '', test: '', subject: '', chapter: '', material: '',
    batches: catalog.batches.slice(), subjects: catalog.subjects.slice(), tests: null,
    chapters: null, chapterData: null
  };
  const cache = { batches: null, subjects: null, tests: {}, chapters: {}, chapterDetails: {} };
  const LOCAL_ROOT = '/data/neetpulse';
  const LOCAL_FORMAT = 'edupulse-neetpulse-local-v1';
  const localData = { manifest: null, promise: null };
  const contentAssets = { archives: {}, resolved: {}, urls: {}, preparing: {} };
  const CONTENT_PLACEHOLDER = `${LOCAL_ROOT}/assets/content/unavailable.svg`;
  let serial = 0;
  let initialized = false;

  const esc = (value) => String(value == null ? '' : value)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#039;');
  const icon = (name) => `<i class="fa-solid ${name}" aria-hidden="true"></i>`;
  const mainElement = () => document.getElementById('main-container');

  function notify(message, type) {
    if (typeof showToast === 'function') showToast(message, type || 'info');
  }

  function setTab(tab) {
    try {
      if (typeof currentTab !== 'undefined') currentTab = tab;
      else window.currentTab = tab;
    } catch (_) { window.currentTab = tab; }
  }

  function syncNav(tab) {
    document.querySelectorAll('.nav button').forEach((button) => button.classList.remove('active'));
    document.querySelectorAll('.bn-item').forEach((button) => button.classList.toggle('active', button.dataset.tab === tab));
    const button = document.getElementById(`nav-${tab}`);
    if (button) button.classList.add('active');
    if (tab === 'mock') document.getElementById('nav-neet-library')?.classList.add('active');
    if (tab === 'notes') document.getElementById('nav-notes')?.classList.add('active');
  }

  function refresh() {
    if (typeof renderView === 'function') renderView();
  }

  function clearRoute() {
    const url = new URL(window.location.href);
    ['view', 'batch', 'test', 'subject', 'chapter', 'material', 'mode'].forEach((key) => url.searchParams.delete(key));
    window.history.replaceState({}, '', `${url.pathname}${url.search}${url.hash}`);
  }

  function writeRoute(mode) {
    const url = new URL(window.location.href);
    ['view', 'batch', 'test', 'subject', 'chapter', 'material', 'mode'].forEach((key) => url.searchParams.delete(key));
    if (state.view === 'tests') {
      url.searchParams.set('view', 'tests');
      if (state.testMode === 'classic') url.searchParams.set('mode', 'classic');
      if (state.batch) url.searchParams.set('batch', state.batch);
      if (state.test) url.searchParams.set('test', state.test);
    } else if (state.view === 'notes') {
      url.searchParams.set('view', 'notes');
      if (state.subject) url.searchParams.set('subject', state.subject);
      if (state.chapter) url.searchParams.set('chapter', state.chapter);
      if (state.material) url.searchParams.set('material', state.material);
    }
    const target = `${url.pathname}${url.search}${url.hash}`;
    if (mode === 'push') window.history.pushState({}, '', target);
    else window.history.replaceState({}, '', target);
  }

  function readRoute() {
    const params = new URLSearchParams(window.location.search);
    const view = params.get('view');
    state.view = view === 'tests' || view === 'notes' ? view : null;
    state.testMode = params.get('mode') === 'classic' ? 'classic' : 'library';
    state.batch = state.view === 'tests' ? params.get('batch') || '' : '';
    state.test = state.view === 'tests' ? params.get('test') || '' : '';
    state.subject = state.view === 'notes' ? params.get('subject') || '' : '';
    state.chapter = state.view === 'notes' ? params.get('chapter') || '' : '';
    state.material = state.view === 'notes' ? params.get('material') || '' : '';
    state.tests = null;
    state.chapters = state.subject
      ? (cache.chapters[state.subject] || (localData.manifest ? null : catalog.chapters[state.subject] || null))
      : null;
    state.chapterData = state.chapter ? cache.chapterDetails[state.chapter] || null : null;
    state.batches = cache.batches || catalog.batches.slice();
    state.subjects = cache.subjects || catalog.subjects.slice();
  }

  function proxyUrl(path, params) {
    const query = new URLSearchParams({ path });
    Object.entries(params || {}).forEach(([key, value]) => {
      if (value !== undefined && value !== null && value !== '') query.set(key, String(value));
    });
    return `/api/neetpulse?${query.toString()}`;
  }

  // The importer writes a small manifest containing route templates. Keeping
  // the templates in the manifest lets an export retain PDF/media extensions
  // without making the UI accept arbitrary URLs.
  function localRoute(path, params) {
    const manifest = localData.manifest;
    const template = manifest && manifest.routes && manifest.routes[path];
    if (typeof template !== 'string') return '';
    let relative = template;
    Object.entries(params || {}).forEach(([key, value]) => {
      if (value === undefined || value === null || value === '') return;
      relative = relative.split(`{${key}}`).join(encodeURIComponent(String(value)));
    });
    if (/\{[^{}]+\}/.test(relative) || relative.startsWith('/') || relative.includes('\\')) return '';
    const parts = relative.split('/');
    if (!relative || parts.some((part) => !part || part === '.' || part === '..')) return '';
    return `${LOCAL_ROOT}/${relative}`;
  }

  function localFileUrl(relative) {
    if (typeof relative !== 'string' || !relative || relative.startsWith('/') || relative.includes('\\')) return '';
    const parts = relative.split('/');
    if (parts.some((part) => !part || part === '.' || part === '..')) return '';
    return `${LOCAL_ROOT}/${relative}`;
  }

  function contentArchiveUrl(kind, batchId) {
    if (!localData.manifest) return '';
    const archives = localData.manifest.contentArchives || {};
    if (kind === 'notes') return localFileUrl(archives.notes) || localRoute('/api/content-notes', {});
    const parts = archives.testParts?.[batchId];
    if (Array.isArray(parts)) return parts.map(localFileUrl).filter(Boolean);
    return localRoute('/api/content-tests', { batch: batchId });
  }

  function contentFilename(source) {
    const raw = String(source || '').trim();
    if (!raw || /^(?:data:|https?:|\/\/|\/data\/neetpulse\/)/i.test(raw) || raw.includes('\\') || raw.includes(':')) return '';
    const name = raw.split('/').pop() || '';
    if (!/^[A-Za-z0-9._-]+\.(?:png|jpe?g|gif|webp|svg|avif)$/i.test(name)) return '';
    if (/^[a-f0-9-]{36}\.(?:webp|png|jpe?g|gif)$/i.test(name)) return '';
    return name;
  }

  function collectContentFilenames(value, output = new Set()) {
    if (Array.isArray(value)) {
      value.forEach((item) => collectContentFilenames(item, output));
      return output;
    }
    if (value && typeof value === 'object') {
      Object.values(value).forEach((item) => collectContentFilenames(item, output));
      return output;
    }
    if (typeof value !== 'string') return output;
    const decoded = decodeText(value).replace(/\\+(?=["'])/g, '');
    const image = /<img\b[^>]*?\bsrc\s*=\s*(["'])(.*?)\1/gi;
    let match;
    while ((match = image.exec(decoded))) {
      const name = contentFilename(match[2]);
      if (name) output.add(name);
    }
    const direct = contentFilename(decoded.trim());
    if (direct) output.add(direct);
    return output;
  }

  function parseContentZip(buffer) {
    const bytes = new Uint8Array(buffer), view = new DataView(buffer);
    if (bytes.length < 22 || bytes[0] !== 0x50 || bytes[1] !== 0x4b) return null;
    let end = bytes.length - 22;
    while (end >= 0 && view.getUint32(end, true) !== 0x06054b50) end -= 1;
    if (end < 0) return null;
    const count = view.getUint16(end + 10, true);
    let cursor = view.getUint32(end + 16, true);
    const decoder = new TextDecoder(), files = new Map();
    for (let index = 0; index < count && cursor + 46 <= bytes.length; index += 1) {
      if (view.getUint32(cursor, true) !== 0x02014b50) break;
      const method = view.getUint16(cursor + 10, true), compressedSize = view.getUint32(cursor + 20, true);
      const nameLength = view.getUint16(cursor + 28, true), extraLength = view.getUint16(cursor + 30, true);
      const commentLength = view.getUint16(cursor + 32, true), offset = view.getUint32(cursor + 42, true);
      const name = decoder.decode(bytes.subarray(cursor + 46, cursor + 46 + nameLength));
      cursor += 46 + nameLength + extraLength + commentLength;
      const filename = name.split('/').pop();
      if (!contentFilename(filename) || files.has(filename)) continue;
      files.set(filename, { method, compressedSize, offset });
    }
    return { bytes, view, files };
  }

  async function contentZipBlob(archive, filename) {
    const file = archive.files.get(filename);
    if (!file) return '';
    const { bytes, view } = archive;
    const offset = file.offset;
    if (offset + 30 > bytes.length) return '';
    const start = offset + 30 + view.getUint16(offset + 26, true) + view.getUint16(offset + 28, true);
    let data = bytes.subarray(start, start + file.compressedSize);
    if (file.method === 8) {
      if (typeof DecompressionStream === 'undefined') return '';
      try {
        data = new Uint8Array(await new Response(new Blob([data]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer());
      } catch (_) { return ''; }
    } else if (file.method !== 0) return '';
    const extension = filename.split('.').pop().toLowerCase();
    const type = { png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', gif: 'image/gif', webp: 'image/webp', svg: 'image/svg+xml', avif: 'image/avif' }[extension] || 'application/octet-stream';
    return URL.createObjectURL(new Blob([data], { type }));
  }

  async function getContentArchive(key, url) {
    if (!url) return null;
    if (contentAssets.resolved[key]) return contentAssets.resolved[key];
    if (!contentAssets.archives[key]) {
      contentAssets.archives[key] = (async () => {
        try {
          const response = await fetch(url, { cache: 'no-store' });
          if (!response.ok) return null;
          const zip = parseContentZip(await response.arrayBuffer());
          const resolved = { zip, urls: new Map(), preparing: null };
          contentAssets.resolved[key] = resolved;
          return resolved;
        } catch (_) { return null; }
      })();
    }
    return contentAssets.archives[key];
  }

  async function prepareContentAssets(key, url, value) {
    const urls = (Array.isArray(url) ? url : [url]).filter(Boolean);
    if (!urls.length) return;
    const needed = collectContentFilenames(value);
    if (!needed.size) return;
    if (contentAssets.preparing[key]) return contentAssets.preparing[key];
    contentAssets.preparing[key] = (async () => {
      const archives = await Promise.all(urls.map((item, index) => getContentArchive(`${key}:${index}`, item)));
      const available = archives.filter((archive) => archive?.zip);
      if (!available.length) return;
      if (!contentAssets.urls[key]) contentAssets.urls[key] = new Map();
      const pending = [];
      needed.forEach((name) => {
        const archive = available.find((item) => item.zip.files.has(name));
        if (archive && !contentAssets.urls[key].has(name)) pending.push({ name, archive });
      });
      // Keep decompression work bounded on mobile devices.
      for (let start = 0; start < pending.length; start += 8) {
        await Promise.all(pending.slice(start, start + 8).map(async ({ name, archive }) => {
          const blob = await contentZipBlob(archive.zip, name);
          if (blob) contentAssets.urls[key].set(name, blob);
        }));
      }
    })();
    return contentAssets.preparing[key];
  }

  function zippedContentUrl(source, key) {
    const name = contentFilename(source);
    return name && key ? contentAssets.urls[key]?.get(name) || '' : '';
  }

  async function readLocalManifest() {
    if (localData.promise) return localData.promise;
    localData.promise = (async () => {
      try {
        const response = await fetch(`${LOCAL_ROOT}/manifest.json`, {
          headers: { Accept: 'application/json' }, cache: 'no-store',
        });
        if (!response.ok) return null;
        const manifest = await response.json();
        if (manifest.format !== LOCAL_FORMAT || !manifest.routes || typeof manifest.routes !== 'object') return null;
        localData.manifest = manifest;
        return manifest;
      } catch (_) {
        return null;
      }
    })();
    return localData.promise;
  }

  async function localApi(path, params) {
    const manifest = await readLocalManifest();
    if (!manifest) return { found: false };
    const url = localRoute(path, params);
    if (!url) throw new Error(`The local export does not include ${path}.`);
    const response = await fetch(url, { headers: { Accept: 'application/json' }, cache: 'no-store' });
    if (!response.ok) {
      const error = await response.json().catch(() => ({}));
      throw new Error(error.error || `Local data request failed (${response.status}).`);
    }
    try {
      return { found: true, data: await response.json() };
    } catch (_) {
      throw new Error(`The local data file for ${path} is not valid JSON.`);
    }
  }

  async function liveApi(path, params) {
    const response = await fetch(proxyUrl(path, params), { headers: { Accept: 'application/json' } });
    const data = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(data.error || `Catalog request failed (${response.status}).`);
    return data;
  }

  async function api(path, params) {
    const local = await localApi(path, params);
    if (local.found) return local.data;
    return liveApi(path, params);
  }

  async function loadBatches() {
    if (cache.batches) return cache.batches;
    try {
      const data = await api('/api/batches');
      if (!Array.isArray(data.batches)) throw new Error('The batch catalog is not readable.');
      cache.batches = data.batches;
      state.batches = data.batches;
    } catch (error) {
      if (localData.manifest) throw error;
      cache.batches = catalog.batches.slice();
      state.batches = cache.batches;
    }
    return cache.batches;
  }

  async function loadSubjects() {
    if (cache.subjects) return cache.subjects;
    try {
      const data = await api('/api/revision-subjects');
      if (!Array.isArray(data.subjects)) throw new Error('The revision subject catalog is not readable.');
      cache.subjects = data.subjects;
      state.subjects = data.subjects;
    } catch (error) {
      if (localData.manifest) throw error;
      cache.subjects = catalog.subjects.slice();
      state.subjects = cache.subjects;
    }
    return cache.subjects;
  }

  async function loadTests(batchId) {
    if (cache.tests[batchId]) return cache.tests[batchId];
    try {
      const data = await api('/api/tests', { batch: batchId });
      if (!Array.isArray(data.tests)) throw new Error('This batch has no readable test catalog.');
      const sourceTests = data.tests.slice();
      // Some source catalogs contain multiple attempts under one slug. The
      // static route addresses one document by (batch, slug), so show it once
      // while retaining sourceRows in the catalog for auditing.
      const uniqueTests = localData.manifest
        ? [...new Map(sourceTests.map((test) => [test.slug || test.id, test])).values()]
        : sourceTests;
      const tests = uniqueTests.sort((a, b) => String(a.name || '').localeCompare(String(b.name || ''), undefined, { numeric: true, sensitivity: 'base' }));
      cache.tests[batchId] = tests;
      return tests;
    } catch (error) {
      const series = window.EduPulseCatalog?.seriesDatabase?.find((s) => s.id === batchId);
      if (series && Array.isArray(series.tests) && series.tests.length) {
        const tests = series.tests.map((t) => ({
          ...t,
          name: t.title || t.name,
          questionCount: t.questions || t.questionCount || 180,
          pageCount: 10
        }));
        cache.tests[batchId] = tests;
        return tests;
      }
      if (!localData.manifest && catalog.fallbackTests[batchId]) return catalog.fallbackTests[batchId];
      throw error;
    }
  }

  async function loadChapters(subjectId) {
    if (cache.chapters[subjectId]) return cache.chapters[subjectId];
    try {
      const data = await api('/api/revision-chapters', { subject: subjectId });
      if (!Array.isArray(data.chapters)) throw new Error('This subject has no readable chapter catalog.');
      cache.chapters[subjectId] = data.chapters;
      return data.chapters;
    } catch (error) {
      if (localData.manifest) throw error;
      const fallback = catalog.chapters[subjectId] || null;
      if (fallback) {
        cache.chapters[subjectId] = fallback;
        return fallback;
      }
      throw new Error('Revision chapters are unavailable right now. Reconnect and try again.');
    }
  }

  async function loadChapter(chapterId) {
    if (cache.chapterDetails[chapterId]) return cache.chapterDetails[chapterId];
    const data = await api('/api/revision-chapter', { chapter: chapterId });
    if (!data || !data.chapter || !Array.isArray(data.materials)) throw new Error('This chapter has no readable revision materials.');
    if (localData.manifest) await prepareContentAssets('notes', contentArchiveUrl('notes'), data.materials);
    cache.chapterDetails[chapterId] = data;
    return data;
  }

  function readAttempts() {
    try {
      const value = JSON.parse(localStorage.getItem(ATTEMPTS_KEY) || '{}');
      return value && typeof value === 'object' && !Array.isArray(value) ? value : {};
    } catch (_) { return {}; }
  }

  function attemptKey(batchId, slug) { return `${batchId}:${slug}`; }
  function attemptStatus(batchId, slug) { return readAttempts()[attemptKey(batchId, slug)] || null; }
  function saveAttempt(batchId, slug, value) {
    try {
      const attempts = readAttempts();
      attempts[attemptKey(batchId, slug)] = { ...(attempts[attemptKey(batchId, slug)] || {}), ...value };
      localStorage.setItem(ATTEMPTS_KEY, JSON.stringify(attempts));
    } catch (_) { /* Storage can be disabled; the test still works for this session. */ }
  }

  function recordTestAttempt(quiz, attempt) {
    const marker = quiz && quiz.libraryTest;
    if (!marker || !attempt) return;
    saveAttempt(marker.batchId, marker.slug, {
      submitted: true, finishedAt: attempt.finishedAt || Date.now(), attemptId: attempt.id,
      score: attempt.score, accuracy: attempt.accuracy, questions: attempt.total
    });
  }

  function safeExternalUrl(value) {
    try {
      const raw = String(value || '');
      const url = new URL(raw.startsWith('//') ? `https:${raw}` : raw);
      if (url.protocol !== 'https:' || url.username || url.password) return '';
      return url.href;
    } catch (_) { return ''; }
  }

  function localAssetUrl(value) {
    const raw = String(value || '');
    if (!raw.startsWith(`${LOCAL_ROOT}/`) || raw.includes('..') || raw.includes('\\')) return '';
    return raw;
  }

  function imageUrlFrom(value, assetKey = '') {
    const rawValue = value && typeof value === 'object' ? value.imageUrl || value.image || value.url || value.text || value.content : value;
    const directLocal = localAssetUrl(rawValue);
    if (directLocal) return directLocal;
    const raw = decodeText(rawValue);
    let source = String(rawValue || '').trim();
    if (typeof DOMParser === 'function') {
      const doc = new DOMParser().parseFromString(raw, 'text/html');
      source = doc.querySelector('img')?.getAttribute('src') || source;
    } else {
      const match = raw.match(/<img\b[^>]*?\bsrc\s*=\s*(["'])(.*?)\1/i);
      if (match) source = match[2];
    }
    const localSource = localAssetUrl(source);
    if (localSource) return localSource;
    if (localData.manifest) {
      // A local snapshot must never silently contact an expired signed URL or
      // the public content host. ZIP entries are resolved before normalization;
      // everything else gets an explicit local placeholder.
      const zipped = zippedContentUrl(source, assetKey);
      if (zipped) return zipped;
      if (contentFilename(source) || /^(?:https?:|\/\/)/i.test(source)) return CONTENT_PLACEHOLDER;
      return '';
    }
    const absolute = safeExternalUrl(source);
    if (absolute) return absolute;
    // Live fallback for snapshots which do not include a local manifest.
    const filename = source.replace(/^[/\\]+/, '').split(/[/\\]/).pop();
    if (!filename || filename === '.' || filename === '..' || !/^[A-Za-z0-9._-]+$/.test(filename)) return '';
    return `https://d2lbh14zkcqlst.cloudfront.net/content_data/content_images/${encodeURIComponent(filename)}`;
  }

  function imagesFrom(value, assetKey = '') {
    const values = value && typeof value === 'object'
      ? [value.imageUrl, value.image, value.url, value.text, value.content].filter((item) => typeof item === 'string')
      : [value];
    const sources = [];
    values.forEach((item) => {
      const before = sources.length;
      const raw = decodeText(item);
      if (typeof DOMParser === 'function') {
        const doc = new DOMParser().parseFromString(raw, 'text/html');
        doc.querySelectorAll('img').forEach((image) => sources.push(image.getAttribute('src') || ''));
      } else {
        const image = /<img\b[^>]*?\bsrc\s*=\s*(["'])(.*?)\1/gi;
        let match;
        while ((match = image.exec(raw))) sources.push(match[2]);
      }
      if (sources.length === before && contentFilename(item)) sources.push(String(item).trim());
      if (sources.length === before && /^(?:https?:|\/\/|\/data\/neetpulse\/)/i.test(String(item || '').trim())) sources.push(String(item).trim());
    });
    return [...new Set(sources.map((source) => imageUrlFrom(source, assetKey)).filter(Boolean))];
  }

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
      .replace(/\\\//g, '/').replace(/\\u([0-9a-f]{4})/gi, (_, hex) => String.fromCharCode(parseInt(hex, 16)))
      .replace(/\\U([0-9a-f]{8})/gi, (_, hex) => String.fromCodePoint(parseInt(hex, 16)))
      .replace(/\\n/g, '\n').replace(/\\r/g, '').replace(/\\t/g, ' ')
      .replace(/[\u00a0\u200b\ufeff]/g, ' ');
  }

  function plainText(value) {
    const text = decodeText(value);
    if (typeof DOMParser === 'function') {
      const doc = new DOMParser().parseFromString(text, 'text/html');
      doc.querySelectorAll('script,style,iframe,object,embed,link,form,input,button').forEach((node) => node.remove());
      doc.querySelectorAll('br').forEach((node) => node.replaceWith('\n'));
      doc.querySelectorAll('p,div,tr,li,h1,h2,h3,h4,h5,h6').forEach((node) => node.append('\n'));
      doc.querySelectorAll('td,th').forEach((node) => node.append(' | '));
      return (doc.body.textContent || '').replace(/[ \t]+/g, ' ').replace(/\n{3,}/g, '\n\n').trim();
    }
    return text.replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').trim();
  }

  function subjectName(value) {
    const name = String(value || 'General').toLowerCase();
    return name.charAt(0).toUpperCase() + name.slice(1);
  }

  function testQuestionParts(question) {
    const content = question && typeof question.content === 'object' && question.content ? question.content : question;
    const options = content && Array.isArray(content.options) ? content.options : question && Array.isArray(question.options) ? question.options : [];
    return { content, options, answer: content?.answer ?? question?.answer };
  }

  function testAnswerInfo(question) {
    const { options, answer: rawAnswer } = testQuestionParts(question);
    if (rawAnswer == null && Number.isInteger(question?.correct)) return { correct: question.correct, kind: 'index' };
    const answer = decodeText(rawAnswer ?? '').trim();
    if (answer === '[]') return { skipped: true, reason: 'empty-answer' };
    if (answer.startsWith('[[')) {
      try {
        const value = JSON.parse(answer);
        const flags = Array.isArray(value) && value.length === 1 && Array.isArray(value[0]) ? value[0] : null;
        if (!flags || flags.length !== options.length) return { skipped: true, reason: 'invalid-answer' };
        const correct = flags.map((flag) => String(flag).toLowerCase() === 'true').reduce((indices, flag, index) => flag ? [...indices, index] : indices, []);
        if (correct.length === 1) return { correct: correct[0], kind: 'boolean-single' };
        return { skipped: true, reason: correct.length ? 'multi-answer' : 'empty-answer' };
      } catch (_) { return { skipped: true, reason: 'invalid-answer' }; }
    }
    const bracket = answer.match(/^\[(\d+)\]$/);
    if (bracket) return { correct: Number(bracket[1]), kind: 'index' };
    if (/^\[\d+(?:\s*,\s*\d+)+\]$/.test(answer)) return { skipped: true, reason: 'multi-answer' };
    const number = answer.match(/\d+/);
    if (number) return { correct: Number(number[0]) > 0 ? Number(number[0]) - 1 : 0, kind: 'number' };
    const textIndex = options.findIndex((option) => {
      const text = option && typeof option === 'object' ? option.text ?? option.content ?? option.value : option;
      return plainText(text) === answer;
    });
    return textIndex >= 0 ? { correct: textIndex, kind: 'text' } : { skipped: true, reason: 'invalid-answer' };
  }

  function normaliseTestQuestion(question, index, test, assetKey = '') {
    if (!question || typeof question !== 'object') return null;
    const { content, options: rawOptions } = testQuestionParts(question);
    const rawStem = content.qns_content?.text || content.text || question.question || question.prompt || '';
    const stem = plainText(rawStem);
    const stemImages = imagesFrom(content.imageUrl || content.image || rawStem, assetKey);
    const optionImages = rawOptions.map((option) => imagesFrom(option, assetKey));
    const options = rawOptions.map((option, optionIndex) => {
      const text = plainText(option && typeof option === 'object' ? option.text ?? option.content ?? option.value : option);
      const images = optionImages[optionIndex] || [];
      const unavailable = images.length > 0 && images.every((source) => source === CONTENT_PLACEHOLDER);
      return text || (images.length && !unavailable ? `Option ${String.fromCharCode(65 + optionIndex)} (diagram)` : `Option ${String.fromCharCode(65 + optionIndex)} (image unavailable)`);
    });
    const answer = testAnswerInfo(question);
    if (answer.skipped) return null;
    const correct = answer.correct;
    if ((!stem && !stemImages.length) || options.length < 2 || !Number.isInteger(correct) || correct < 0 || correct >= options.length) return null;
    const solutions = question.solution?.text_solutions;
    const solution = Array.isArray(solutions) ? solutions.find((item) => item.language === 'ENGLISH') || solutions[0] : solutions;
    return {
      qKey: `neet-pulse:${test.id || test.slug}:${question.id || question.unique_identifier || index}`,
      id: question.id || question.unique_identifier || '', question: stem || 'Question diagram', options, correct,
      acceptedCorrect: [correct], explanation: plainText(solution?.text || question.explanation || ''),
      note: '', topic: question.topic || question.sub_topic || test.name || 'NEET Pulse',
      difficulty: question.difficulty || 'Medium', year: '', exam: '', sourceChapter: question.topic || test.name || 'NEET Pulse',
      section: '', source: 'NEET Pulse', alsoIn: [], no: index + 1, img: stemImages.length === 1 ? stemImages[0] : stemImages,
      figureLabels: [], imgAuto: '', needsImage: false, table: null, lockOrder: false,
      sourcePdf: '', sourcePage: 0, pdfReviewComplete: false, hint: '', why: [], ncert: null,
      optionImages: optionImages.map((images) => images.length === 1 ? images[0] : images), subject: subjectName(question.subject_name), type: question.type || 'mcq'
    };
  }

  async function requestTest(batchId, slug, page) {
    return api('/api/test', { batch: batchId, test: slug, ...(page ? { page } : {}) });
  }

  async function loadTest(batchId, slug) {
    let first = null;
    try { first = await requestTest(batchId, slug); }
    catch (_) {
      try { first = await requestTest(batchId, slug, 1); } catch (e) {}
    }
    if (!first || !Array.isArray(first.questions) || !first.questions.length) {
      try {
        const directRes = await fetch(`/data/neetpulse/test/${encodeURIComponent(batchId)}/${encodeURIComponent(slug)}.json`, { cache: 'no-store' });
        if (directRes.ok) first = await directRes.json();
      } catch (_) {}
    }
    if (!first) throw new Error('Test paper data could not be loaded.');
    if (first.exportComplete === false) {
      throw new Error('This local test export is incomplete. Import the missing question pages before starting it.');
    }
    let rows = Array.isArray(first.questions) ? first.questions.slice() : [];
    const total = Number(first.test?.totalQuestions) || 0;
    const needsPages = total > rows.length && (typeof first.page === 'number' || rows.length === 0);
    if (needsPages) {
      rows = [];
      const maxPages = Math.min(100, Math.max(Number(first.test?.totalPages) || 0, Math.ceil(total / 20) || 1));
      for (let page = 1; page <= maxPages; page += 1) {
        const data = await requestTest(batchId, slug, page);
        const pageRows = Array.isArray(data.questions) ? data.questions : [];
        rows.push(...pageRows);
        if (!pageRows.length || rows.length >= total) break;
      }
    }
    const test = first.test || { id: slug, name: slug, batchId, slug };
    const assetKey = `test:${batchId}`;
    await prepareContentAssets(assetKey, contentArchiveUrl('tests', batchId), rows);
    const skippedReasons = {};
    const questions = [];
    rows.forEach((question, index) => {
      const answer = question && typeof question === 'object' ? testAnswerInfo(question) : { skipped: true, reason: 'unreadable' };
      if (answer.skipped) skippedReasons[answer.reason] = (skippedReasons[answer.reason] || 0) + 1;
      const normalized = normaliseTestQuestion(question, index, test, assetKey);
      if (normalized) questions.push(normalized);
      else if (!answer.skipped) skippedReasons.unreadable = (skippedReasons.unreadable || 0) + 1;
    });
    if (!questions.length) throw new Error('This test does not contain readable questions.');
    return { meta: test, questions, skipped: rows.length - questions.length, skippedReasons };
  }

  function pageHeader(eyebrow, title, description, backAction, backLabel, extra) {
    return `<header class="ep-lib-head">
      <div class="ep-lib-head-copy">
        ${backAction ? `<button type="button" class="ep-lib-back" data-ep-lib="${backAction}">${icon('fa-arrow-left')}<span>${esc(backLabel || 'Back')}</span></button>` : ''}
        <span class="ep-lib-kicker">${esc(eyebrow)}</span>
        <h2>${esc(title)}</h2>
        <p>${esc(description)}</p>
      </div>
      <div class="ep-lib-head-actions">${extra || ''}</div>
    </header>`;
  }

  function errorCard(message, backAction, backLabel) {
    return `<div class="ep-lib-error" role="alert">${icon('fa-circle-exclamation')}<div><h3>Could not open this catalog</h3><p>${esc(message)}</p><div class="ep-lib-actions"><button type="button" class="ep-lib-button secondary" data-ep-lib="retry">Try again</button>${backAction ? `<button type="button" class="ep-lib-button" data-ep-lib="${backAction}">${esc(backLabel || 'Back to library')}</button>` : ''}</div></div></div>`;
  }

  function loadingCard(label) {
    return `<div class="ep-lib-loading" role="status"><span class="ep-lib-spinner"></span><span>${esc(label || 'Loading catalog…')}</span></div>`;
  }

  function batchCard(batch) {
    return `<button type="button" class="ep-lib-card ep-lib-batch" data-ep-lib="batch" data-id="${esc(batch.id)}">
      <span class="ep-lib-card-icon">${icon('fa-layer-group')}</span>
      <span class="ep-lib-card-copy"><small>Batch folder</small><strong>${esc(batch.name)}</strong><span>${Number(batch.testCount || 0)} CBT tests</span></span>
      <span class="ep-lib-card-arrow">${icon('fa-arrow-right')}</span>
    </button>`;
  }

  function testCard(test, batch) {
    const saved = attemptStatus(batch.id, test.slug);
    const status = saved?.submitted ? 'Completed' : saved ? 'In progress' : 'Ready';
    const selected = state.test === test.slug || state.test === test.id;
    const subjects = Object.entries(test.subjects || {}).map(([name, count]) => `${subjectName(name)} ${Number(count || 0)}`).join(' · ');
    return `<article class="ep-lib-card ep-lib-test${selected ? ' selected' : ''}">
      <div class="ep-lib-test-top"><span class="ep-lib-status ${saved?.submitted ? 'done' : saved ? 'progress' : ''}">${esc(status)}</span><span>CBT practice</span></div>
      <h3>${esc(test.name)}</h3>
      <p class="ep-lib-meta">${Number(test.questionCount || 0).toLocaleString('en-IN')} questions · ${Number(test.pageCount || 0)} pages${subjects ? ` · ${esc(subjects)}` : ''}</p>
      <p class="ep-lib-description">${saved?.submitted ? 'Your submitted attempt is saved in EduPulse history.' : saved ? 'Start a fresh timed attempt when you are ready.' : 'A fresh timed attempt will be saved in this browser.'}</p>
      <div class="ep-lib-actions">
        <button type="button" class="ep-lib-button" data-ep-lib="start-test" data-batch="${esc(batch.id)}" data-test="${esc(test.slug)}">${icon(saved?.submitted ? 'fa-rotate-right' : 'fa-play')}${saved?.submitted ? 'Retake CBT' : 'Start CBT'}</button>
        ${test.syllabusAvailable !== false ? `<button type="button" class="ep-lib-button secondary" data-ep-lib="syllabus" data-batch="${esc(batch.id)}" data-test="${esc(test.slug)}">${icon('fa-file-lines')}Syllabus</button>` : ''}
        ${saved?.submitted ? `<button type="button" class="ep-lib-button ghost" data-ep-lib="classic-completed">View history</button>` : ''}
      </div>
    </article>`;
  }

  function drawTests(main, ticket) {
    if (ticket !== serial || state.view !== 'tests' || state.testMode === 'classic') return;
    if (!state.batch) {
      main.innerHTML = `<div class="ep-lib-shell">
        ${pageHeader('NEET Pulse · CBT library', 'Your batches', 'Open a batch folder to choose a full CBT test. EduPulse keeps your existing test tools one click away.', '', '', `<button type="button" class="ep-lib-button secondary" data-ep-lib="classic-tests">${icon('fa-sliders')}EduPulse test tools</button><button type="button" class="ep-lib-button ghost" data-ep-lib="notes-home">${icon('fa-note-sticky')}Revision Notes</button>`)}
        <div class="ep-lib-section-title"><h3>Batch folders</h3><span>${state.batches.length} batches</span></div>
        <div class="ep-lib-grid">${state.batches.map(batchCard).join('') || errorCard('No batches are available.', 'retry', 'Try again')}</div>
        <p class="ep-lib-footnote">Catalog IDs are used for every folder and deep link. Imported questions and notes load directly from repository files; the live proxy is only a fallback when no local export is present.</p>
      </div>`;
      if (!cache.batches) loadBatches().then(() => { if (ticket === serial && !state.batch) drawTests(main, ticket); }).catch(() => {});
      return;
    }
    const batch = state.batches.find((item) => item.id === state.batch);
    if (!batch) {
      main.innerHTML = `<div class="ep-lib-shell">${pageHeader('Tests', 'Batch not found', 'Use a catalog batch ID, not a display name.', 'tests-home', 'All batches')}${errorCard(`No batch matches “${state.batch}”.`, 'tests-home', 'All batches')}</div>`;
      return;
    }
    if (!state.tests) {
      main.innerHTML = `<div class="ep-lib-shell">${pageHeader('Tests · ' + batch.name, 'Choose a test', 'Loading the CBT catalog for this batch.', 'tests-home', 'All batches')}${loadingCard('Loading ' + batch.name + ' tests…')}</div>`;
      loadTests(batch.id).then((tests) => {
        if (ticket !== serial || state.batch !== batch.id) return;
        state.tests = tests;
        drawTests(main, ticket);
      }).catch((error) => {
        if (ticket !== serial) return;
        main.innerHTML = `<div class="ep-lib-shell">${pageHeader('Tests · ' + batch.name, 'Could not load tests', 'The catalog could not be opened.', 'tests-home', 'All batches')}${errorCard(error.message, 'retry', 'Try again')}</div>`;
      });
      return;
    }
    main.innerHTML = `<div class="ep-lib-shell">
      ${pageHeader('Tests · ' + batch.name, 'Choose a test', `${state.tests.length} CBT tests · Select a paper to begin a timed EduPulse attempt.`, 'tests-home', 'All batches', `<button type="button" class="ep-lib-button secondary" data-ep-lib="classic-tests">${icon('fa-sliders')}EduPulse test tools</button>`)}
      <div class="ep-lib-section-title"><h3>${esc(batch.name)}</h3><span>${state.tests.length} tests</span></div>
      <div class="ep-lib-grid ep-lib-test-grid">${state.tests.map((test) => testCard(test, batch)).join('') || errorCard('This batch has no readable tests.', 'tests-home', 'All batches')}</div>
    </div>`;
  }

  function subjectCard(subject) {
    return `<button type="button" class="ep-lib-card ep-lib-subject" data-ep-lib="subject" data-id="${esc(subject.id)}">
      <span class="ep-lib-subject-letter">${esc(String(subject.name || '?').charAt(0))}</span>
      <span class="ep-lib-card-copy"><small>Revision subject</small><strong>${esc(subject.name)}</strong><span>${Number(subject.chapterCount || 0)} chapters</span></span>
      <span class="ep-lib-card-arrow">${icon('fa-arrow-right')}</span>
    </button>`;
  }

  function chapterCard(chapter) {
    return `<button type="button" class="ep-lib-card ep-lib-chapter" data-ep-lib="chapter" data-subject="${esc(chapter.subjectId || state.subject)}" data-id="${esc(chapter.id)}">
      <span class="ep-lib-order">${String(chapter.order || 0).padStart(2, '0')}</span>
      <span class="ep-lib-card-copy"><small>Chapter ${Number(chapter.order || 0)}</small><strong>${esc(chapter.title)}</strong><span>${Number(chapter.materialCount || 0)} materials${chapter.durationMinutes ? ` · ${Number(chapter.durationMinutes)} min` : ''}</span></span>
      <span class="ep-lib-card-arrow">${icon('fa-arrow-right')}</span>
    </button>`;
  }

  function materialCard(material, index) {
    const labels = [...new Set([material.noteType, ...(Array.isArray(material.tags) ? material.tags : [])].filter(Boolean))].slice(0, 5);
    return `<button type="button" class="ep-lib-card ep-lib-material" data-ep-lib="material" data-subject="${esc(state.subject)}" data-chapter="${esc(state.chapter)}" data-id="${esc(material.id)}">
      <span class="ep-lib-order">${String(index + 1).padStart(2, '0')}</span>
      <span class="ep-lib-card-copy"><small>Revision material</small><strong>${esc(material.name)}</strong><span>${esc(material.description || material.subtype || 'Notes, diagrams and PYQs')}</span><span class="ep-lib-tags">${labels.map((label) => `<span>${esc(String(label).replaceAll('_', ' '))}</span>`).join('') || '<span>Revision notes</span>'}</span></span>
      <span class="ep-lib-material-count">${Array.isArray(material.blocks) ? material.blocks.length : 0}<small>blocks</small></span>
    </button>`;
  }

  function sanitizeNoteHtml(value) {
    const allowed = new Set(['p', 'br', 'strong', 'b', 'em', 'i', 'u', 'ul', 'ol', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'table', 'thead', 'tbody', 'tfoot', 'tr', 'th', 'td', 'div', 'span', 'sub', 'sup', 'blockquote', 'hr']);
    if (typeof DOMParser !== 'function') return esc(value);
    const doc = new DOMParser().parseFromString(String(value == null ? '' : value), 'text/html');
    doc.querySelectorAll('script,style,iframe,object,embed,link,form,input,button,img,video,audio,svg,math').forEach((node) => node.remove());
    doc.querySelectorAll('*').forEach((node) => {
      const tag = node.tagName.toLowerCase();
      if (tag === 'html' || tag === 'head' || tag === 'body') return;
      if (!allowed.has(tag)) {
        node.replaceWith(...Array.from(node.childNodes));
        return;
      }
      Array.from(node.attributes).forEach((attribute) => {
        if (!((tag === 'td' || tag === 'th') && /^(colspan|rowspan)$/i.test(attribute.name) && /^\d{1,3}$/.test(attribute.value))) node.removeAttribute(attribute.name);
      });
    });
    return doc.body.innerHTML;
  }

  function noteTextHtml(value) {
    const text = String(value == null ? '' : value);
    if (typeof epRichText === 'function') return epRichText(text, (part) => sanitizeNoteHtml(part).replace(/\n/g, '<br>'));
    return sanitizeNoteHtml(text).replace(/\n/g, '<br>');
  }

  function noteTable(table) {
    const columns = Array.isArray(table.columns) ? table.columns : [];
    const rows = Array.isArray(table.rows) ? table.rows : [];
    const annotations = Array.isArray(table.annotations) ? table.annotations : [];
    return `<div class="ep-lib-table-wrap">${annotations.map((item) => `<p>${esc(item)}</p>`).join('')}<table><thead><tr>${columns.map((column) => `<th>${esc(column)}</th>`).join('')}</tr></thead><tbody>${rows.map((row) => `<tr>${columns.map((_, index) => `<td>${esc(Array.isArray(row) ? row[index] ?? '' : index === 0 ? row : '')}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
  }

  function noteImage(block) {
    const hasMediaFile = /^[a-f0-9-]{36}\.(?:webp|png|jpe?g|gif)$/i.test(String(block.mediaFile || ''));
    const local = hasMediaFile ? localRoute('/api/revision-media', { file: block.mediaFile }) : '';
    const live = hasMediaFile && !localData.manifest ? proxyUrl('/api/revision-media', { file: block.mediaFile }) : '';
    const localAsset = localAssetUrl(block.imageUrl);
    const resolved = imageUrlFrom(block.imageUrl || '', 'notes');
    const source = local || localAsset || resolved || live || (!localData.manifest ? safeExternalUrl(block.imageUrl) : '');
    if (!source) return `<div class="ep-lib-media-missing">${icon('fa-image')}Diagram preview is unavailable in this export.</div>`;
    return `<figure class="ep-lib-figure"><img src="${esc(source)}" alt="${esc(block.title || 'Revision diagram')}" loading="lazy" data-ep-note-image><figcaption>${esc(block.title || (block.kind === 'model' ? '3D visual preview' : 'Diagram'))}</figcaption></figure>`;
  }

  function noteBlock(block, index) {
    const kind = String(block.kind || block.subtype || 'text').toLowerCase();
    const tags = Array.isArray(block.tags) ? block.tags.slice(0, 3).map((tag) => `<span>${esc(String(tag).replaceAll('_', ' '))}</span>`).join('') : '';
    let body = '';
    if (kind === 'table') {
      body = `${block.text ? noteTextHtml(block.text) : ''}${Array.isArray(block.tables) ? block.tables.map(noteTable).join('') : ''}`;
    } else if (kind === 'image' || kind === 'model') {
      body = noteImage(block);
    } else if (kind === 'question') {
      const qText = block.question || 'Question text unavailable.';
      const ansText = block.answer || '';
      const matchOpt = ansText.match(/(?:Option|Answer|Ans)\s*[-=:\s]*([1-4A-Da-d])/i);
      const correctOpt = matchOpt ? matchOpt[1].toUpperCase() : null;
      const optRegex = /(?:^|\n|[ \t])(?:\(([1-4A-Da-d])\)|([1-4A-Da-d])[\)\.])[ \t]+([^\n]+)/g;
      const options = [];
      let m;
      while ((m = optRegex.exec(qText)) !== null) {
        options.push({ num: (m[1] || m[2]).toUpperCase(), text: m[3].trim() });
      }
      let stem = qText;
      if (options.length >= 2) {
        const firstOpt = '(' + options[0].num + ')';
        const idx = qText.indexOf(firstOpt);
        if (idx > 0) stem = qText.slice(0, idx).trim();
      }
      const optsHtml = options.length >= 2 ? `
        <div class="ep-lib-question-options" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:0.5rem;margin:0.75rem 0;">
          ${options.map((opt) => `
            <button type="button" class="ep-lib-opt-btn" onclick="
              const isCorrect = '${correctOpt || ''}' && '${opt.num}' === '${correctOpt || ''}';
              this.style.borderColor = isCorrect ? '#10b981' : '#f43f5e';
              this.style.background = isCorrect ? 'rgba(16,185,129,0.1)' : 'rgba(244,63,94,0.1)';
              const det = this.closest('.ep-lib-question').querySelector('details');
              if (det) det.open = true;
            " style="padding:0.6rem 0.75rem;border-radius:0.75rem;border:1px solid var(--border,#e2e8f0);background:var(--card,#fff);text-align:left;font-size:0.8rem;cursor:pointer;display:flex;align-items:flex-start;gap:0.5rem;transition:all 0.2s;">
              <b style="width:1.35rem;height:1.35rem;border-radius:0.35rem;background:#e2e8f0;display:inline-flex;align-items:center;justify-content:center;font-size:0.75rem;flex-shrink:0;">${opt.num}</b>
              <span>${esc(opt.text)}</span>
            </button>
          `).join('')}
        </div>
      ` : '';
      body = `<div class="ep-lib-question">${noteTextHtml(stem)}${optsHtml}<details style="margin-top:0.75rem;"><summary style="cursor:pointer;font-weight:800;color:#0d9488;">Show answer & solution</summary><div style="margin-top:0.5rem;">${noteTextHtml(ansText || 'Answer not available.')}</div></details></div>`;
    } else {
      body = noteTextHtml(block.text || 'No readable text was included for this material.');
    }
    return `<section class="ep-lib-note-block"><div class="ep-lib-note-block-head"><span>${String(index + 1).padStart(2, '0')}</span><h3>${esc(block.title || kind)}</h3><div class="ep-lib-tags">${tags}</div></div><div class="ep-lib-note-body">${body}</div></section>`;
  }

  function bindNoteImages(root) {
    root.querySelectorAll('img[data-ep-note-image]').forEach((image) => {
      image.addEventListener('error', () => {
        const fallback = document.createElement('div');
        fallback.className = 'ep-lib-media-missing';
        fallback.textContent = 'Diagram preview could not be loaded.';
        image.replaceWith(fallback);
      }, { once: true });
    });
  }

  function drawNotes(main, ticket) {
    if (ticket !== serial || state.view !== 'notes') return;
    if (!state.subject) {
      main.innerHTML = `<div class="ep-lib-shell">
        ${pageHeader('NEET Pulse · Revision library', 'Revision Notes', 'Choose a subject, open a chapter, and read organised notes, diagrams, tables, and PYQs.', '', '', `<a href="/notes.html" class="ep-lib-button primary">${icon('fa-arrow-up-right-from-square')}Dedicated Notes Page</a><button type="button" class="ep-lib-button secondary" data-ep-lib="tests-home">${icon('fa-layer-group')}Test library</button>`)}
        <div class="ep-lib-section-title"><h3>Subjects</h3><span>${state.subjects.length} subjects · 82 chapters</span></div>
        <div class="ep-lib-grid">${state.subjects.map(subjectCard).join('') || errorCard('No revision subjects are available.', 'retry', 'Try again')}</div>
      </div>`;
      if (!cache.subjects) loadSubjects().then(() => { if (ticket === serial && !state.subject) drawNotes(main, ticket); }).catch(() => {});
      return;
    }
    const subject = state.subjects.find((item) => item.id === state.subject);
    if (!subject) {
      main.innerHTML = `<div class="ep-lib-shell">${pageHeader('Revision Notes', 'Subject not found', 'Use a catalog subject ID, not a display name.', 'notes-home', 'All subjects')}${errorCard(`No subject matches “${state.subject}”.`, 'notes-home', 'All subjects')}</div>`;
      return;
    }
    if (!state.chapter) {
      if (!state.chapters) {
        main.innerHTML = `<div class="ep-lib-shell">${pageHeader(subject.name, 'Choose a chapter', 'Loading chapter notes and materials.', 'notes-home', 'All subjects')}${loadingCard('Loading chapters…')}</div>`;
        loadChapters(subject.id).then((chapters) => {
          if (ticket !== serial || state.subject !== subject.id) return;
          state.chapters = chapters;
          drawNotes(main, ticket);
        }).catch((error) => { if (ticket === serial) main.innerHTML = `<div class="ep-lib-shell">${pageHeader(subject.name, 'Could not load chapters', '', 'notes-home', 'All subjects')}${errorCard(error.message, 'retry', 'Try again')}</div>`; });
        return;
      }
      main.innerHTML = `<div class="ep-lib-shell">
        ${pageHeader(subject.name, 'Choose a chapter', 'Each chapter groups its revision materials by topic and note type.', 'notes-home', 'All subjects')}
        <div class="ep-lib-section-title"><h3>${esc(subject.name)} chapters</h3><span>${state.chapters.length} chapters</span></div>
        <div class="ep-lib-grid ep-lib-chapter-grid">${state.chapters.map(chapterCard).join('') || errorCard('No chapters are available for this subject.', 'notes-home', 'All subjects')}</div>
      </div>`;
      if (!cache.chapters[subject.id]) loadChapters(subject.id).then((chapters) => {
        if (ticket !== serial || state.subject !== subject.id || state.chapter) return;
        state.chapters = chapters;
        drawNotes(main, ticket);
      }).catch(() => {});
      return;
    }
    const knownChapter = Array.isArray(state.chapters) ? state.chapters.find((item) => item.id === state.chapter) : null;
    if (Array.isArray(state.chapters) && !knownChapter) {
      main.innerHTML = `<div class="ep-lib-shell">${pageHeader(subject.name, 'Chapter not found', 'Use the chapter catalog ID.', 'notes-chapters', subject.name)}${errorCard(`No chapter matches “${state.chapter}”.`, 'notes-chapters', subject.name)}</div>`;
      return;
    }
    if (!state.chapterData) {
      const requestedChapter = state.chapter;
      main.innerHTML = `<div class="ep-lib-shell">${pageHeader(subject.name, knownChapter?.title || 'Chapter', 'Loading organised revision materials.', 'notes-chapters', subject.name)}${loadingCard('Loading revision materials…')}</div>`;
      loadChapter(requestedChapter).then((data) => {
        if (ticket !== serial || state.chapter !== requestedChapter) return;
        state.chapterData = data;
        drawNotes(main, ticket);
      }).catch((error) => { if (ticket === serial && state.chapter === requestedChapter) main.innerHTML = `<div class="ep-lib-shell">${pageHeader(subject.name, 'Could not load chapter', '', 'notes-chapters', subject.name)}${errorCard(error.message, 'retry', 'Try again')}</div>`; });
      return;
    }
    const chapterData = state.chapterData;
    const chapter = chapterData.chapter || knownChapter || { title: 'Chapter' };
    const materials = Array.isArray(chapterData.materials) ? chapterData.materials : [];
    if (!state.material) {
      main.innerHTML = `<div class="ep-lib-shell">
        ${pageHeader(`${subject.name} · ${chapter.title || 'Chapter'}`, chapter.title || 'Chapter', `${materials.length} organised revision notes${chapter.durationMinutes ? ` · ${chapter.durationMinutes} minutes` : ''}. Select one to read its notes, diagrams, and PYQs.`, 'notes-chapters', subject.name)}
        <div class="ep-lib-section-title"><h3>Revision materials</h3><span>${materials.length} materials</span></div>
        <div class="ep-lib-grid ep-lib-material-grid">${materials.map(materialCard).join('') || errorCard('The chapter metadata is available, but it contains no material entries.', 'notes-chapters', 'All chapters')}</div>
      </div>`;
      return;
    }
    const material = materials.find((item) => item.id === state.material);
    if (!material) {
      main.innerHTML = `<div class="ep-lib-shell">${pageHeader(subject.name, 'Material not found', 'The material ID is not in this chapter catalog.', 'notes-materials', 'Revision materials')}${errorCard(`No material matches “${state.material}”.`, 'notes-materials', 'Revision materials')}</div>`;
      return;
    }
    const blocks = Array.isArray(material.blocks) ? material.blocks : [];
    main.innerHTML = `<div class="ep-lib-shell ep-lib-reader">
      ${pageHeader(`${subject.name} · ${chapter.title || 'Chapter'}`, material.name, `${blocks.length} learning blocks${material.durationMinutes ? ` · ${material.durationMinutes} minutes` : ''}. Text, diagrams, and PYQs are arranged in the original note order.`, 'notes-materials', 'Revision materials', `<button type="button" class="ep-lib-button secondary" data-ep-lib="tests-home">${icon('fa-layer-group')}Tests</button>`)}
      <div class="ep-lib-reader-meta"><span>${icon('fa-book-open')}${esc(material.name)}</span><span>${blocks.length} blocks</span></div>
      <div class="ep-lib-note-list">${blocks.map(noteBlock).join('') || errorCard('This material contains no readable blocks.', 'notes-materials', 'Revision materials')}</div>
    </div>`;
    bindNoteImages(main);
  }

  function renderTests(main) {
    if (state.view !== 'tests' || state.testMode === 'classic') return false;
    const ticket = ++serial;
    drawTests(main, ticket);
    return true;
  }

  function renderNotes(main) {
    if (state.view !== 'notes') return false;
    const ticket = ++serial;
    drawNotes(main, ticket);
    return true;
  }

  function openTests(options) {
    const opts = options || {};
    state.view = 'tests';
    state.testMode = opts.classic ? 'classic' : 'library';
    if (!opts.keepBatch) { state.batch = ''; state.test = ''; state.tests = null; }
    setTab('mock');
    writeRoute(opts.push ? 'push' : 'replace');
    syncNav('mock');
    refresh();
  }

  function openNotes(options) {
    const opts = options || {};
    state.view = 'notes';
    state.testMode = 'library';
    if (!opts.keep) { state.subject = ''; state.chapter = ''; state.material = ''; state.chapters = null; state.chapterData = null; }
    setTab('notes');
    writeRoute(opts.push ? 'push' : 'replace');
    syncNav('notes');
    refresh();
  }

  function showClassicTests(subtab) {
    state.view = 'tests';
    state.testMode = 'classic';
    state.batch = ''; state.test = ''; state.tests = null;
    if (typeof mockSubTab !== 'undefined') mockSubTab = subtab || 'batch';
    setTab('mock');
    writeRoute('push');
    syncNav('mock');
    refresh();
  }

  function onTab(tab) {
    if (tab === 'mock') {
      state.view = 'tests'; state.testMode = 'classic'; state.batch = ''; state.test = ''; state.tests = null;
      writeRoute('replace');
    } else if (tab === 'notes') {
      state.view = 'notes'; state.subject = ''; state.chapter = ''; state.material = ''; state.chapters = null; state.chapterData = null;
      writeRoute('replace');
    } else {
      state.view = null;
      if (new URLSearchParams(window.location.search).has('view')) clearRoute();
    }
  }

  async function selectBatch(batchId) {
    if (!state.batches.some((item) => item.id === batchId)) return;
    state.batch = batchId; state.test = ''; state.tests = null;
    writeRoute('push');
    refresh();
  }

  async function selectSubject(subjectId) {
    if (!state.subjects.some((item) => item.id === subjectId)) return;
    state.subject = subjectId; state.chapter = ''; state.material = '';
    state.chapters = cache.chapters[subjectId] || (localData.manifest ? null : catalog.chapters[subjectId] || null);
    state.chapterData = null;
    writeRoute('push');
    refresh();
  }

  async function selectChapter(subjectId, chapterId) {
    if (state.subject !== subjectId) state.subject = subjectId;
    state.chapter = chapterId; state.material = ''; state.chapterData = cache.chapterDetails[chapterId] || null;
    writeRoute('push');
    refresh();
  }

  function selectMaterial(subjectId, chapterId, materialId) {
    state.subject = subjectId; state.chapter = chapterId; state.material = materialId;
    writeRoute('push');
    refresh();
  }

  async function startTest(batchId, slug) {
    try {
      let tests = (state.batch === batchId && Array.isArray(state.tests) && state.tests.length) ? state.tests : null;
      if (!tests) {
        tests = await loadTests(batchId).catch(() => null);
      }
      if (!tests || !tests.length) {
        const series = window.EduPulseCatalog?.seriesDatabase?.find((s) => s.id === batchId || s.title === batchId);
        if (series && Array.isArray(series.tests)) {
          tests = series.tests.map((t) => ({
            ...t,
            name: t.title || t.name,
            questionCount: t.questions || t.questionCount || 180,
            pageCount: 10
          }));
        }
      }
      if (!tests || !tests.length) {
        tests = catalog.fallbackTests?.[batchId] || [];
      }

      const cleanSlug = String(slug || '').toLowerCase();
      const test = (tests || []).find((item) => {
        if (!item) return false;
        const s = String(item.slug || '').toLowerCase();
        const id = String(item.id || '').toLowerCase();
        return s === cleanSlug || id === cleanSlug || id.endsWith(`--${cleanSlug}`) || s.endsWith(`--${cleanSlug}`);
      }) || {
        id: `${batchId}--${slug}`,
        batchId: batchId,
        slug: slug,
        name: slug.replace(/-/g, ' ').toUpperCase()
      };
      state.batch = batchId; state.test = test.slug; state.tests = tests;
      writeRoute('push');
      const button = Array.from(document.querySelectorAll('[data-ep-lib="start-test"]')).find((item) => item.dataset.batch === batchId && item.dataset.test === test.slug);
      if (button) button.disabled = true;
      const result = await loadTest(batchId, test.slug);
      if (state.batch !== batchId || state.test !== test.slug) return;
      const count = result.questions.length;
      const duration = [45, 90].includes(count) ? 60 : 195;
      if (typeof launchTestSession !== 'function') throw new Error('The EduPulse test engine is unavailable.');
      launchTestSession('Mixed', `${result.meta.batchName || state.batches.find((item) => item.id === batchId)?.name || batchId} — ${result.meta.name || test.name}`, result.questions, duration);
      if (typeof quizState !== 'undefined') quizState.libraryTest = { batchId, slug: test.slug, testId: result.meta.id || test.id, name: result.meta.name || test.name };
      saveAttempt(batchId, test.slug, { submitted: false, startedAt: Date.now(), questions: count });
      if (result.skipped) {
        const reasons = Object.entries(result.skippedReasons || {}).map(([reason, count]) => `${count} ${reason.replaceAll('-', ' ')}`).join(', ');
        notify(`${result.skipped} question(s) were skipped${reasons ? ` (${reasons})` : ''}. See the snapshot validation report.`, 'warning');
      }
    } catch (error) {
      notify(error.message || 'Could not prepare this test.', 'error');
      refresh();
      throw error;
    }
  }

  async function openSyllabus(batchId, slug) {
    if (localData.manifest) {
      const local = localRoute('/api/syllabus', { batch: batchId, test: slug });
      if (!local) {
        notify('This syllabus PDF is not included in the offline snapshot.', 'warning');
        return;
      }
      try {
        const response = await fetch(local, { method: 'HEAD' });
        const contentType = response.headers.get('content-type') || '';
        if (!response.ok || (!contentType.includes('pdf') && !contentType.includes('octet-stream'))) throw new Error('not included');
        const opened = window.open(local, '_blank', 'noopener,noreferrer');
        if (!opened) notify('Allow pop-ups to open the syllabus, or use the browser address bar.', 'warning');
      } catch (_) {
        notify('This syllabus PDF is not included in the offline snapshot.', 'warning');
      }
      return;
    }
    // Live fallback is used only when there is no local manifest.
    const url = proxyUrl('/api/syllabus', { batch: batchId, test: slug });
    const opened = window.open(url, '_blank', 'noopener,noreferrer');
    if (!opened) notify('Allow pop-ups to open the syllabus, or use the browser address bar.', 'warning');
  }

  function ensureNavigation() {
    const anchor = document.getElementById('nav-mock');
    if (anchor && !document.getElementById('nav-neet-library')) {
      const button = document.createElement('button');
      button.type = 'button'; button.id = 'nav-neet-library'; button.dataset.tab = 'mock'; button.dataset.epLib = 'tests-home';
      button.innerHTML = `${icon('fa-layer-group w-5')} Batch Library`;
      anchor.after(button);
    }
    if (anchor && !document.getElementById('nav-notes') && !document.getElementById('nav-notes-page')) {
      const link = document.createElement('a');
      link.id = 'nav-notes'; link.href = '/notes.html';
      link.className = anchor.className || '';
      link.innerHTML = `${icon('fa-note-sticky w-5')} Revision Notes`;
      const notesAnchor = document.getElementById('nav-neet-library') || anchor;
      notesAnchor.after(link);
    }
  }

  function ensureClassicLink() {
    const main = mainElement();
    if (!main || state.view !== 'tests' || state.testMode !== 'classic') return;
    const head = main.querySelector('.tp-head');
    if (!head || head.querySelector('[data-ep-lib="tests-home"]')) return;
    const button = document.createElement('button');
    button.type = 'button'; button.dataset.epLib = 'tests-home'; button.className = 'ep-lib-classic-link';
    button.innerHTML = `${icon('fa-layer-group')} NEET batch library`;
    head.appendChild(button);
    const notesButton = document.createElement('button');
    notesButton.type = 'button'; notesButton.dataset.epLib = 'notes-home'; notesButton.className = 'ep-lib-classic-link';
    notesButton.innerHTML = `${icon('fa-note-sticky')} Revision Notes`;
    head.appendChild(notesButton);
  }

  function injectStyles() {
    if (document.getElementById('ep-library-css')) return;
    const style = document.createElement('style');
    style.id = 'ep-library-css';
    style.textContent = `
      .ep-lib-shell{max-width:1180px;margin:0 auto;display:flex;flex-direction:column;gap:22px;padding:4px 0 24px;color:var(--text-primary)}
      .ep-lib-head{display:flex;align-items:flex-start;justify-content:space-between;gap:20px;padding:clamp(20px,3vw,32px);border:1px solid var(--border-color);border-radius:26px;background:linear-gradient(125deg,color-mix(in srgb,var(--teal) 12%,var(--card-bg)),var(--card-bg) 62%);box-shadow:0 18px 45px -32px rgba(15,23,42,.35)}
      .ep-lib-head-copy{min-width:0}.ep-lib-kicker{display:block;margin-bottom:8px;color:var(--teal);font-size:11px;font-weight:900;letter-spacing:.12em;text-transform:uppercase}
      .ep-lib-head h2{margin:0;color:var(--text-primary);font-size:clamp(25px,4vw,38px);font-weight:950;letter-spacing:-.04em;line-height:1.12}.ep-lib-head p{max-width:720px;margin:10px 0 0;color:var(--text-muted);font-size:13px;line-height:1.65}
      .ep-lib-head-actions{display:flex;flex-wrap:wrap;justify-content:flex-end;gap:8px;max-width:290px}.ep-lib-back{display:inline-flex;align-items:center;gap:7px;margin:0 0 14px;padding:0;border:0;background:none;color:var(--teal);font-size:12px;font-weight:800;cursor:pointer}
      .ep-lib-button{display:inline-flex;align-items:center;justify-content:center;gap:7px;min-height:40px;padding:9px 14px;border:1px solid transparent;border-radius:12px;background:linear-gradient(120deg,#0d9488,#14b8a6);color:#fff;font-size:12px;font-weight:850;cursor:pointer;text-decoration:none}.ep-lib-button:hover{filter:brightness(1.06);transform:translateY(-1px)}.ep-lib-button:disabled{opacity:.55;cursor:wait;transform:none}.ep-lib-button.secondary{border-color:var(--border-color);background:var(--card-bg);color:var(--text-primary)}.ep-lib-button.ghost{border-color:var(--border-color);background:transparent;color:var(--text-muted)}
      .ep-lib-section-title{display:flex;align-items:center;justify-content:space-between;gap:12px}.ep-lib-section-title h3{margin:0;font-size:17px;font-weight:900}.ep-lib-section-title span{color:var(--text-muted);font-size:12px;font-weight:700}
      .ep-lib-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}.ep-lib-test-grid{grid-template-columns:repeat(3,minmax(0,1fr))}.ep-lib-chapter-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.ep-lib-material-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
      .ep-lib-card{position:relative;display:flex;align-items:center;gap:14px;width:100%;min-width:0;padding:18px;border:1px solid var(--border-color);border-radius:20px;background:var(--card-bg);color:var(--text-primary);text-align:left;cursor:pointer;box-shadow:0 8px 24px -22px rgba(15,23,42,.4);transition:transform .2s,border-color .2s,box-shadow .2s}.ep-lib-card:hover{transform:translateY(-3px);border-color:var(--teal);box-shadow:0 16px 30px -24px rgba(13,148,136,.55)}.ep-lib-card.selected{border-color:var(--teal);box-shadow:0 0 0 2px color-mix(in srgb,var(--teal) 18%,transparent)}
      .ep-lib-card-icon,.ep-lib-subject-letter{display:grid;place-items:center;flex:none;width:46px;height:46px;border-radius:15px;background:color-mix(in srgb,var(--teal) 13%,var(--card-bg));color:var(--teal);font-size:18px}.ep-lib-subject-letter{font-size:21px;font-weight:950}.ep-lib-card-copy{display:flex;flex:1;min-width:0;flex-direction:column;gap:4px}.ep-lib-card-copy small{color:var(--text-muted);font-size:10px;font-weight:850;letter-spacing:.08em;text-transform:uppercase}.ep-lib-card-copy strong{overflow-wrap:anywhere;font-size:15px;line-height:1.35}.ep-lib-card-copy>span{color:var(--text-muted);font-size:11px;line-height:1.45}.ep-lib-card-arrow{flex:none;color:var(--text-muted);font-size:13px}.ep-lib-card:hover .ep-lib-card-arrow{color:var(--teal)}
      .ep-lib-test{display:flex;flex-direction:column;align-items:stretch;gap:10px;padding:19px}.ep-lib-test-top{display:flex;align-items:center;justify-content:space-between;gap:8px;color:var(--text-muted);font-size:10px;font-weight:800;text-transform:uppercase;letter-spacing:.06em}.ep-lib-status{padding:4px 8px;border-radius:999px;background:color-mix(in srgb,var(--teal) 12%,transparent);color:var(--teal)}.ep-lib-status.done{background:rgba(16,185,129,.13);color:#059669}.ep-lib-status.progress{background:rgba(245,158,11,.14);color:#b45309}.ep-lib-test h3{margin:0;font-size:17px;line-height:1.3}.ep-lib-meta{margin:0;color:var(--text-muted);font-size:11px;line-height:1.55}.ep-lib-description{margin:0;color:var(--text-muted);font-size:11px;line-height:1.55}.ep-lib-test .ep-lib-actions{margin-top:auto;padding-top:5px}
      .ep-lib-actions{display:flex;flex-wrap:wrap;gap:8px}.ep-lib-order{display:grid;place-items:center;flex:none;width:42px;height:42px;border-radius:13px;background:color-mix(in srgb,var(--teal) 12%,var(--card-bg));color:var(--teal);font-size:13px;font-weight:900}.ep-lib-tags{display:flex;flex-wrap:wrap;gap:4px;margin-top:3px}.ep-lib-tags span{padding:3px 6px;border-radius:6px;background:color-mix(in srgb,var(--teal) 9%,transparent);color:var(--text-muted);font-size:9px;font-weight:750}.ep-lib-material-count{display:flex;flex:none;flex-direction:column;align-items:center;color:var(--teal);font-size:20px;font-weight:950}.ep-lib-material-count small{color:var(--text-muted);font-size:9px;font-weight:700}.ep-lib-footnote{margin:0;color:var(--text-muted);font-size:11px;line-height:1.6}
      .ep-lib-loading,.ep-lib-error{display:flex;align-items:center;gap:14px;padding:22px;border:1px solid var(--border-color);border-radius:18px;background:var(--card-bg);color:var(--text-muted)}.ep-lib-spinner{width:20px;height:20px;flex:none;border:3px solid color-mix(in srgb,var(--teal) 20%,transparent);border-top-color:var(--teal);border-radius:50%;animation:ep-lib-spin .8s linear infinite}@keyframes ep-lib-spin{to{transform:rotate(360deg)}}.ep-lib-error{align-items:flex-start;border-color:rgba(244,63,94,.3);color:#e11d48}.ep-lib-error>div{flex:1}.ep-lib-error h3{margin:0 0 5px;font-size:15px}.ep-lib-error p{margin:0 0 14px;color:var(--text-muted);font-size:12px;line-height:1.5}
      .ep-lib-reader{max-width:940px}.ep-lib-reader-meta{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px;padding:12px 16px;border:1px solid var(--border-color);border-radius:14px;background:var(--card-bg);color:var(--text-muted);font-size:11px;font-weight:700}.ep-lib-reader-meta span{display:inline-flex;align-items:center;gap:7px}.ep-lib-note-list{display:flex;flex-direction:column;gap:16px}.ep-lib-note-block{overflow:hidden;border:1px solid var(--border-color);border-radius:20px;background:var(--card-bg)}.ep-lib-note-block-head{display:flex;align-items:center;flex-wrap:wrap;gap:9px;padding:15px 18px;border-bottom:1px solid var(--border-color);background:color-mix(in srgb,var(--teal) 5%,var(--card-bg))}.ep-lib-note-block-head>span{color:var(--teal);font-size:11px;font-weight:900}.ep-lib-note-block-head h3{flex:1;min-width:180px;margin:0;font-size:14px;line-height:1.4}.ep-lib-note-body{padding:18px;color:var(--text-primary);font-size:14px;line-height:1.8}.ep-lib-note-body p{margin:0 0 12px}.ep-lib-note-body p:last-child{margin-bottom:0}.ep-lib-note-body ul,.ep-lib-note-body ol{margin:8px 0;padding-left:24px}.ep-lib-note-body li{margin:5px 0}.ep-lib-note-body table{width:100%;border-collapse:collapse;font-size:12px}.ep-lib-note-body th,.ep-lib-note-body td{padding:9px;border:1px solid var(--border-color);text-align:left;vertical-align:top}.ep-lib-note-body th{background:color-mix(in srgb,var(--teal) 9%,var(--card-bg))}.ep-lib-table-wrap{overflow-x:auto;margin:12px 0}.ep-lib-figure{margin:12px 0}.ep-lib-figure img{display:block;max-width:100%;max-height:620px;margin:0 auto;border-radius:14px;object-fit:contain}.ep-lib-figure figcaption{margin-top:7px;color:var(--text-muted);font-size:11px;text-align:center}.ep-lib-media-missing{padding:18px;border:1px dashed var(--border-color);border-radius:14px;color:var(--text-muted);font-size:12px;text-align:center}.ep-lib-question{padding:15px;border-radius:14px;background:color-mix(in srgb,var(--teal) 5%,transparent)}.ep-lib-question details{margin-top:14px}.ep-lib-question summary{cursor:pointer;color:var(--teal);font-size:12px;font-weight:850}.ep-lib-question details>div{margin-top:10px;padding-top:10px;border-top:1px solid var(--border-color)}
      .ep-lib-classic-link{display:inline-flex;align-items:center;gap:6px;margin-left:auto;padding:8px 11px;border:1px solid var(--border-color);border-radius:10px;background:var(--card-bg);color:var(--teal);font-size:11px;font-weight:850;cursor:pointer}
      html.dark .ep-lib-head,body.dark .ep-lib-head{background:linear-gradient(125deg,color-mix(in srgb,var(--teal) 15%,var(--card-bg)),var(--card-bg) 65%)}html.dark .ep-lib-error,body.dark .ep-lib-error{color:#fb7185}
      @media(max-width:1100px){.ep-lib-test-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
      @media(max-width:700px){.ep-lib-shell{gap:16px}.ep-lib-head{flex-direction:column;padding:20px;border-radius:20px}.ep-lib-head-actions{max-width:none;justify-content:flex-start}.ep-lib-grid,.ep-lib-test-grid,.ep-lib-chapter-grid,.ep-lib-material-grid{grid-template-columns:1fr}.ep-lib-card{padding:15px}.ep-lib-note-body{padding:15px;font-size:13px}.ep-lib-note-block-head{padding:13px 15px}.ep-lib-classic-link{margin:10px 0 0}}
      @media(prefers-reduced-motion:reduce){.ep-lib-card,.ep-lib-button{transition:none}.ep-lib-spinner{animation:none}}
    `;
    document.head.appendChild(style);
  }

  function handleAction(event) {
    const target = event.target.closest?.('[data-ep-lib]');
    if (!target) return;
    const action = target.dataset.epLib;
    if (action === 'tests-home') openTests();
    else if (action === 'classic-tests') showClassicTests('batch');
    else if (action === 'classic-completed') showClassicTests('completed');
    else if (action === 'notes-home') openNotes();
    else if (action === 'batch') selectBatch(target.dataset.id);
    else if (action === 'subject') selectSubject(target.dataset.id);
    else if (action === 'chapter') selectChapter(target.dataset.subject, target.dataset.id);
    else if (action === 'material') selectMaterial(target.dataset.subject, target.dataset.chapter, target.dataset.id);
    else if (action === 'start-test') startTest(target.dataset.batch, target.dataset.test);
    else if (action === 'syllabus') openSyllabus(target.dataset.batch, target.dataset.test);
    else if (action === 'notes-chapters') { state.chapter = ''; state.material = ''; state.chapterData = null; writeRoute('push'); refresh(); }
    else if (action === 'notes-materials') { state.material = ''; writeRoute('push'); refresh(); }
    else if (action === 'retry') refresh();
  }

  function onPopState() {
    readRoute();
    if (document.getElementById('appModal')?.classList.contains('open')) {
      try { if (typeof closeModal === 'function') closeModal(); } catch (_) {}
    }
    if (state.view === 'tests') { setTab('mock'); syncNav('mock'); }
    else if (state.view === 'notes') { setTab('notes'); syncNav('notes'); }
    else { setTab('dashboard'); syncNav('dashboard'); }
    refresh();
  }

  function init() {
    if (initialized) return;
    initialized = true;
    try {
      const raw = localStorage.getItem(ATTEMPTS_KEY);
      if (raw) {
        const obj = JSON.parse(raw);
        if (obj && typeof obj === 'object') {
          let changed = false;
          Object.keys(obj).forEach(k => {
            if (obj[k]?.attemptId && String(obj[k].attemptId).startsWith('att_np_')) {
              delete obj[k];
              changed = true;
            }
          });
          if (changed) localStorage.setItem(ATTEMPTS_KEY, JSON.stringify(obj));
        }
      }
    } catch (_) {}
    injectStyles();
    ensureNavigation();
    readRoute();
    document.addEventListener('click', handleAction);
    window.addEventListener('popstate', onPopState);
    if (state.view === 'tests') { setTab('mock'); syncNav('mock'); refresh(); }
    else if (state.view === 'notes') { setTab('notes'); syncNav('notes'); refresh(); }
    if (typeof MutationObserver === 'function') {
      const main = mainElement();
      if (main) new MutationObserver(ensureClassicLink).observe(main, { childList: true, subtree: true });
    }
    setTimeout(ensureNavigation, 700);
  }

  window.EduPulseLibrary = {
    init, openTests, openNotes, showClassicTests, onTab, renderTests, renderNotes,
    startTest, openSyllabus,
    recordTestAttempt, proxyUrl, localRoute,
    // Exposed for lightweight local verification and future catalog tooling.
    _state: state, _catalog: catalog, _localData: localData, _contentAssets: contentAssets,
    _loadTest: loadTest, _normaliseTestQuestion: normaliseTestQuestion
  };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init, { once: true });
  else init();
})();
