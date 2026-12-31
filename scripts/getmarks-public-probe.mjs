#!/usr/bin/env node
// Probe the PUBLIC surface around MARKS' NEET questions: sitemaps, listing
// pages, paper pages, the /ncert-book reader, and guessed API endpoints.
//
// Everything here is anonymous (no token, no login) and read-only: GET only.
// The point is to answer "what else is out there?" with evidence instead of
// guesses — status codes, titles, sizes, link/image counts, sitemap sizes and
// the first few URLs of every sitemap we find.
//
//   node scripts/getmarks-public-probe.mjs --out docs/getmarks-public/probe
//   node scripts/getmarks-public-probe.mjs --sitemap https://www.getmarks.app/exams/sitemap.xml
//   node scripts/getmarks-public-probe.mjs --guess https://www.getmarks.app/ncert-book/class-11/physics
//
// Writes <out>/probe-guesses.{json,md} and <out>/sitemaps/<name>.txt (URL lists).

import { mkdir, writeFile, readFile } from 'node:fs/promises';
import path from 'node:path';

const args = process.argv.slice(2);
const opt = (n, d) => { const i = args.indexOf('--' + n); return i >= 0 ? args[i + 1] : d; };
const OUT = opt('out', 'docs/getmarks-public/probe');
const GAP_MS = Number(opt('gap', '200'));
const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36';
const MAX_LOC = Number(opt('max-locs', '200000'));
const SAVE_HTML = opt('save-html', null);
const SAVE_JSON = opt('save-json', null);

const guesses = [];
for (let i = 0; i < args.length; i++) if (args[i] === '--guess' && args[i + 1]) guesses.push(args[i + 1]);
const sitemaps = [];
for (let i = 0; i < args.length; i++) if (args[i] === '--sitemap' && args[i + 1]) sitemaps.push(args[i + 1]);

// --guesses-file <path>: one URL per line, '#' comments, "sitemap <url>" lines are sitemaps
const guessesFile = opt('guesses-file', null);
if (guessesFile) {
  for (const line of (await readFile(guessesFile, 'utf8')).split(/\r?\n/)) {
    const t = line.trim();
    if (!t || t.startsWith('#')) continue;
    if (t.startsWith('sitemap ')) sitemaps.push(t.slice(8).trim());
    else guesses.push(t);
  }
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function get(url, maxBytes = 6 * 1024 * 1024) {
  for (let attempt = 0; attempt < 3; attempt++) {
    try {
      const res = await fetch(url, { headers: { 'user-agent': UA, accept: '*/*' }, redirect: 'follow' });
      const text = (await res.text()).slice(0, maxBytes);
      return { ok: res.ok, status: res.status, finalUrl: res.url, ct: (res.headers.get('content-type') || '').split(';')[0], text };
    } catch (e) {
      if (attempt === 2) return { ok: false, status: 0, finalUrl: url, ct: '', text: '', error: String((e && e.message) || e) };
      await sleep(500 * (attempt + 1));
    }
  }
}

const strip = (s) => String(s || '').replace(/<[^>]*>/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();

function inspectHtml(html, url) {
  const title = (html.match(/<title[^>]*>([^<]*)<\/title>/i) || [])[1];
  const h1 = (html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i) || [])[1];
  const questionLinks = new Set();
  for (const m of html.matchAll(/href="(\/exams\/questions\/[^"]+)"/g)) questionLinks.add(m[1]);
  const imgs = [...html.matchAll(/<img[^>]+src="([^"]+)"/gi)].map((m) => m[1]);
  const ldTypes = [...html.matchAll(/<script[^>]*application\/ld\+json[^>]*>([\s\S]*?)<\/script>/gi)]
    .map((m) => { try { const j = JSON.parse(m[1]); return j['@type'] || (j['@graph'] || []).map((g) => g['@type']).join('+'); } catch { return null; } })
    .filter(Boolean);
  // Next.js App Router embeds the rendered tree in self.__next_f.push([...]) —
  // anything the page server-renders (question ids, mappings, API paths) shows
  // up there as plain JSON, so count it rather than trusting the visible text.
  const flight = (html.match(/self\.__next_f\.push/g) || []).length;
  const hexIds = new Set((html.match(/\b[0-9a-f]{24}\b/g) || []));
  const apiPaths = new Set();
  for (const m of html.matchAll(/["'`](\/api\/[A-Za-z0-9_/\-\.{}:?=&]+)["'`]/g)) apiPaths.add(m[1]);
  for (const m of html.matchAll(/["'`](https?:\/\/[a-z0-9.\-]*getmarks\.app\/api\/[A-Za-z0-9_/\-\.{}:?=&]+)["'`]/g)) apiPaths.add(m[1]);
  const envVars = [...new Set((html.match(/NEXT_PUBLIC_[A-Z0-9_]+/g) || []))].slice(0, 10);
  return {
    title: title ? strip(title) : null,
    h1: h1 ? strip(h1) : null,
    questionLinks: questionLinks.size,
    hexIds: hexIds.size,
    flight,
    apiPaths: [...apiPaths].slice(0, 12),
    envVars,
    images: imgs.length,
    imageHosts: [...new Set(imgs.map((u) => { try { return new URL(u, url).host; } catch { return null; } }).filter(Boolean))].slice(0, 6),
    ldTypes: [...new Set(ldTypes)],
    nextData: /<script id="__NEXT_DATA__"/.test(html),
    hasPagination: /[?&]page=\d+/.test(html) || /rel="next"/i.test(html) || /pagination/i.test(html.slice(0, 200000)),
    hasSearch: /<input[^>]+type="search"/i.test(html),
    bytes: html.length,
  };
}

function parseSitemap(xml) {
  const locs = [...xml.matchAll(/<loc>\s*([^<\s]+)\s*<\/loc>/gi)].map((m) => m[1]);
  return { locs, isIndex: locs.length > 0 && locs.every((u) => /\.xml(\?|$)/i.test(u)) };
}

async function main() {
  await mkdir(path.join(OUT, 'sitemaps'), { recursive: true });
  if (SAVE_HTML) await mkdir(SAVE_HTML, { recursive: true });
  if (SAVE_JSON) await mkdir(SAVE_JSON, { recursive: true });

  // ---- sitemaps -----------------------------------------------------------
  const sitemapReport = [];
  const seenSitemap = new Set();
  const queue = [...sitemaps];
  while (queue.length) {
    const url = queue.shift();
    if (seenSitemap.has(url)) continue;
    seenSitemap.add(url);
    const r = await get(url, 64 * 1024 * 1024);
    if (!r.ok) { sitemapReport.push({ url, status: r.status, error: r.error || null }); continue; }
    const { locs, isIndex } = parseSitemap(r.text);
    const name = url.replace(/^https?:\/\//, '').replace(/[^a-z0-9]+/gi, '-').replace(/^-+|-+$/g, '').slice(0, 80);
    const entry = { url, status: r.status, ct: r.ct, bytes: r.text.length, locs: locs.length, isIndex, sample: locs.slice(0, 3), saved: null };
    if (locs.length) {
      const keep = locs.length <= MAX_LOC ? locs : locs.slice(0, MAX_LOC);
      entry.savedCount = keep.length;
      const file = path.join(OUT, 'sitemaps', `${name}.txt`);
      await writeFile(file, keep.join('\n') + '\n');
      entry.saved = path.relative(process.cwd(), file);
    }
    sitemapReport.push(entry);
    // one level of nesting is enough for sitemap indexes
    if (isIndex) for (const u of locs.slice(0, 12)) if (!seenSitemap.has(u)) queue.push(u);
    await sleep(GAP_MS);
  }

  // ---- guessed URLs -------------------------------------------------------
  const probe = [];
  for (const url of guesses) {
    const r = await get(url);
    const row = { url, status: r.status, ct: r.ct, finalUrl: r.finalUrl, error: r.error || null };
    if (r.ok && /html/i.test(r.ct)) {
      Object.assign(row, inspectHtml(r.text, r.finalUrl));
      if (SAVE_HTML) {
        const slug = url.replace(/^https?:\/\//, '').replace(/[^a-z0-9]+/gi, '-').replace(/^-+|-+$/g, '').slice(0, 110);
        const file = path.join(SAVE_HTML, `${slug}.html`);
        await writeFile(file, r.text);
        row.htmlSaved = path.relative(process.cwd(), file);
      }
    }
    else if (r.ok) {
      row.json = (() => { try { const j = JSON.parse(r.text); return { keys: Object.keys(j).slice(0, 12), success: j.success, message: j.message, dataType: Array.isArray(j.data) ? `array(${j.data.length})` : typeof j.data, size: r.text.length }; } catch { return { preview: r.text.slice(0, 160), size: r.text.length }; } })();
      if (SAVE_JSON) {
        const slug = url.replace(/^https?:\/\//, '').replace(/[^a-z0-9]+/gi, '-').replace(/^-+|-+$/g, '').slice(-90);
        const ext = /json/i.test(r.ct) ? '.json' : (/htm/i.test(r.ct) ? '.htm' : '.bin');
        const file = path.join(SAVE_JSON, slug + ext);
        await writeFile(file, r.text);
        row.saved = path.relative(process.cwd(), file);
      }
    }
    else row.body = r.text.slice(0, 160);
    probe.push(row);
    await sleep(GAP_MS);
  }

  await writeFile(path.join(OUT, 'probe-guesses.json'), JSON.stringify({ generatedAt: new Date().toISOString(), sitemaps: sitemapReport, guesses: probe }, null, 2));

  const md = [];
  md.push(`# MARKS public surface probe — ${new Date().toISOString()}`, '');
  md.push('## Sitemaps', '', '| sitemap | status | entries | index? | sample | saved |', '|---|---|---|---|---|---|');
  for (const s of sitemapReport) md.push(`| \`${s.url}\` | ${s.status}${s.error ? ' ' + s.error : ''} | ${s.locs ?? '—'} | ${s.isIndex ? 'yes' : 'no'} | ${(s.sample || []).map((u) => '`' + u.replace('https://www.getmarks.app', '') + '`').join(', ')} | ${s.saved ? '`' + s.saved + '`' + (s.savedCount && s.savedCount !== s.locs ? ' (' + s.savedCount + ')' : '') : '—'} |`);
  md.push('', '## Guessed URLs', '', '| url | status | type | title | Q links | imgs | ld+json | notes |', '|---|---|---|---|---|---|---|---|');
  for (const g of probe) {
    const notes = [];
    if (g.json) notes.push('json ' + JSON.stringify(g.json).slice(0, 120));
    if (g.nextData) notes.push('__NEXT_DATA__');
    if (g.hasPagination) notes.push('pagination');
    if (g.flight) notes.push('next_f x' + g.flight);
    if (g.hexIds) notes.push(g.hexIds + ' 24-hex ids');
    if (g.apiPaths && g.apiPaths.length) notes.push('api: ' + g.apiPaths.slice(0, 4).join(' '));
    if (g.envVars && g.envVars.length) notes.push('env: ' + g.envVars.join(','));
    if (g.htmlSaved) notes.push('html: `' + g.htmlSaved + '`');
    if (g.saved) notes.push('saved: `' + g.saved + '`');
    if (g.imageHosts && g.imageHosts.length) notes.push('img hosts: ' + g.imageHosts.join(','));
    if (g.error) notes.push(g.error);
    if (!g.ok && g.body) notes.push('body: ' + g.body.replace(/\s+/g, ' ').slice(0, 100));
    md.push(`| \`${g.url.replace('https://www.getmarks.app', '').replace('https://production.getmarks.app', '[api]')}\` | ${g.status} | ${g.ct || '—'} | ${(g.title || g.h1 || '—').toString().slice(0, 60).replace(/\|/g, '\\|')} | ${g.questionLinks ?? '—'} | ${g.images ?? '—'} | ${(g.ldTypes || []).join('+') || '—'} | ${notes.join('; ').slice(0, 160)} |`);
  }
  const mdText = md.join('\n') + '\n';
  await writeFile(path.join(OUT, 'probe-guesses.md'), mdText);

  const okGuesses = probe.filter((g) => g.ok);
  console.log(JSON.stringify({
    sitemaps: sitemapReport.map((s) => ({ url: s.url, status: s.status, locs: s.locs, isIndex: s.isIndex })),
    guesses: probe.length, ok: okGuesses.length,
    okUrls: okGuesses.map((g) => `${g.status} ${g.url.replace('https://www.getmarks.app', '')} [${g.questionLinks ?? 0} q, ${g.images ?? 0} img]`),
  }, null, 2));
  console.log('wrote', path.join(OUT, 'probe-guesses.md'));
}

main().catch((e) => { console.error(e); process.exitCode = 1; });