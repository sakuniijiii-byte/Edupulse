// Build data/books-catalog.json from EduVibe browser captures
// (scripts/books-export/*capture*.json, recorded by books-capture.user.js).
//
// Sources merged (all deduped by book _id):
//   - GET /books?classes=&exams=&page=&limit=  -> {data:[book], paginate}
//   - GET /search?q=...                        -> {data:[{title,data:[book]}]}
//   - POST /books/details (or GET variants)    -> {data:{...,chapterDetails}}
//
// Reader deep links (chapterId present -> chapter reader, else book page):
//   https://books.eduvibe.cc.cd/reader?bookId=<id>&chapterId=<chid>
//   https://books.eduvibe.cc.cd/?bookId=<id>
// (Per-chapter signed content URLs from /access expire in minutes and are
//  intentionally NOT stored; the EduVibe reader mints fresh ones itself.)

import fs from 'node:fs';
import path from 'node:path';

const files = process.argv.slice(2);
const inputs = files.length ? files : [
  'scripts/books-export/eduvibe-capture.json',
  'scripts/books-export/eduvibe-full-capture.json',
  'scripts/books-export/eduvibe-details-capture.json',
];

const books = new Map();   // id -> normalized book
const details = new Map(); // bookId -> raw detail data
let categories = null;
let listCalls = 0, searchCalls = 0, detailCalls = 0;

function addBook(raw) {
  if (!raw || !raw._id || books.has(raw._id)) return;
  books.set(raw._id, {
    id: raw._id,
    title: raw.title || '',
    subject: raw.subjectName || '',
    classes: raw.classes || [],
    exams: raw.exams || [],
    boards: raw.boards || [],
    year: String(raw.publicationYear || ''),
    publication: raw.publication || '',
    views: raw.views ?? null,
    isNew: !!raw.isNew,
    chapterCount: parseInt(raw.noOfChapters, 10) || null,
    coverImage: (raw.coverImage && raw.coverImage.fullUrl) || null,
    totalPages: null,
    chapters: null,
    bookUrl: `https://books.eduvibe.cc.cd/?bookId=${raw._id}`,
    readerUrl: `https://books.eduvibe.cc.cd/reader?bookId=${raw._id}`,
  });
}

for (const f of inputs) {
  if (!fs.existsSync(f)) { console.log('skip (missing):', f); continue; }
  const cap = JSON.parse(fs.readFileSync(f, 'utf8'));
  console.log('reading', f, '· calls:', (cap.calls || []).length);
  for (const c of cap.calls || []) {
    if (!c.body || c.status !== 200) continue;
    let j;
    try { j = JSON.parse(c.body); } catch { continue; }
    const url = c.url || '';
    if (url.includes('api-books.eduvibe.cc.cd/category') && j.data) {
      categories = j.data;
    } else if (url.includes('api-books.eduvibe.cc.cd/books/details') && j.data && j.data.bookId) {
      detailCalls++;
      details.set(j.data.bookId, j.data);
      addBook({ ...j.data, _id: j.data.bookId, noOfChapters: j.data.noOfChapters });
    } else if (url.includes('api-books.eduvibe.cc.cd/search')) {
      searchCalls++;
      const groups = Array.isArray(j.data) ? j.data : [];
      for (const g of groups) for (const b of (g.data || [])) addBook(b);
    } else if (url.includes('api-books.eduvibe.cc.cd/books') && Array.isArray(j.data)) {
      listCalls++;
      for (const b of j.data) addBook(b);
    }
  }
}

// merge details into books
let withChapters = 0;
for (const [bid, det] of details) {
  const b = books.get(bid);
  if (!b) continue;
  b.totalPages = parseInt(det.totalPageCount, 10) || null;
  if (Array.isArray(det.chapterDetails)) {
    withChapters++;
    b.chapters = det.chapterDetails
      .slice()
      .sort((x, y) => (x.displayOrder || 0) - (y.displayOrder || 0))
      .map(ch => ({
        id: ch._id,
        order: ch.displayOrder ?? null,
        title: ch.title || '',
        subtitle: ch.subtitle || '',
        pages: ch.totalPages ?? null,
        readerUrl: `https://books.eduvibe.cc.cd/reader?bookId=${bid}&chapterId=${ch._id}`,
      }));
  }
}

const list = [...books.values()].map(b => {
  // Prefer the self-hosted cover (images/books/<id>.jpg, fetched by
  // scripts/download-book-covers.mjs in GitHub Actions) over the PW CDN.
  const local = `images/books/${b.id}.jpg`;
  if (b.coverImage && fs.existsSync(local)) { b.coverRemote = b.coverImage; b.coverImage = local; }
  return b;
}).sort((a, b) =>
  a.subject.localeCompare(b.subject) || a.title.localeCompare(b.title));

const bySubject = {};
const byClass = {};
const byExam = {};
for (const b of list) {
  bySubject[b.subject || '(none)'] = (bySubject[b.subject || '(none)'] || 0) + 1;
  for (const c of b.classes) byClass[c] = (byClass[c] || 0) + 1;
  for (const e of b.exams) byExam[e] = (byExam[e] || 0) + 1;
}

const out = {
  generatedAt: new Date().toISOString(),
  source: 'api-books.eduvibe.cc.cd (browser capture via scripts/books-export/books-capture.user.js)',
  categories,
  stats: {
    books: list.length,
    withChapterLists: withChapters,
    listCalls, searchCalls, detailCalls,
    bySubject, byClass, byExam,
  },
  books: list,
};

const dest = 'data/books-catalog.json';
fs.mkdirSync(path.dirname(dest), { recursive: true });
fs.writeFileSync(dest, JSON.stringify(out, null, 1));
console.log('\nwrote', dest);

// Split outputs for fast first load: a light index (grid) + a details map
// (chapter lists, fetched on demand when a book is opened / searched).
const indexOut = {
  generatedAt: out.generatedAt,
  source: out.source,
  categories: out.categories,
  stats: out.stats,
  books: list.map(b => { const { chapters, ...rest } = b; return rest; }),
};
fs.writeFileSync('data/books-index.json', JSON.stringify(indexOut, null, 1));
const detailsOut = {};
for (const b of list) detailsOut[b.id] = { totalPages: b.totalPages, chapters: b.chapters || [] };
fs.writeFileSync('data/books-details.json', JSON.stringify(detailsOut, null, 1));
console.log('wrote data/books-index.json (' + Math.round(fs.statSync('data/books-index.json').size / 1024) + ' KB) + data/books-details.json (' + Math.round(fs.statSync('data/books-details.json').size / 1024) + ' KB)');
console.log('books:', list.length, '| with chapter lists:', withChapters);
console.log('bySubject:', JSON.stringify(bySubject));
console.log('byClass:', JSON.stringify(byClass));
console.log('byExam:', JSON.stringify(byExam));
console.log('missing covers:', list.filter(b => !b.coverImage).length);
