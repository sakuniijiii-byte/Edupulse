#!/usr/bin/env python3
"""Probe pikachu-export.json schema/stats (temporary; runs in GH Actions)."""
import json, re, urllib.request, collections, os, sys

SRC = sys.argv[1] if len(sys.argv) > 1 else '/tmp/pikachu-export.json'
OUT = 'probe-pikachu-out'
os.makedirs(OUT, exist_ok=True)

print('loading', SRC, os.path.getsize(SRC))
data = json.load(open(SRC, encoding='utf-8'))
print('top keys:', list(data.keys()))

stats = {'top_keys': list(data.keys())}
for k in ('exportedAt', 'source', 'version'):
    if k in data: stats[k] = data[k]

cat = data.get('catalog')
stats['catalog_type'] = type(cat).__name__
stats['catalog_len'] = len(cat) if hasattr(cat, '__len__') else None
if isinstance(cat, list) and cat:
    stats['catalog_sample'] = cat[0]
elif isinstance(cat, dict) and cat:
    stats['catalog_sample'] = cat[next(iter(cat))]

books = data.get('books') or {}
stats['books_type'] = type(books).__name__
stats['books_len'] = len(books)

book_items = books.items() if isinstance(books, dict) else [(b.get('id'), b) for b in books]
first_id, first_book = next(iter(book_items))
stats['book_keys'] = list(first_book.keys()) if isinstance(first_book, dict) else None
stats['first_book_id'] = first_id
if isinstance(first_book, dict):
    for kk in ('catalogEntry', 'detail', 'readerManifest'):
        v = first_book.get(kk)
        stats[f'first_{kk}_type'] = type(v).__name__
        if isinstance(v, dict):
            stats[f'first_{kk}_keys'] = list(v.keys())[:30]
    chs = first_book.get('chapters')
    stats['first_chapters_type'] = type(chs).__name__
    stats['first_chapters_len'] = len(chs) if hasattr(chs, '__len__') else None
    if isinstance(chs, list) and chs:
        stats['first_chapter_sample'] = chs[0]
    exs = first_book.get('exercises')
    stats['first_exercises_type'] = type(exs).__name__
    stats['first_exercises_len'] = len(exs) if hasattr(exs, '__len__') else None

errs = data.get('errors')
stats['errors_len'] = len(errs) if hasattr(errs, '__len__') else errs
if isinstance(errs, list) and errs:
    stats['errors_sample'] = errs[:3]

# iterate all exercises/questions
qkeys = collections.Counter()
opt_types = collections.Counter()
ans_samples = collections.Counter()
img_hosts = collections.Counter()
img_fields = collections.Counter()
data_uri_count = 0
total_ex = 0
total_q = 0
total_q_sampled = 0
samples = []
exercise_ids = set()
per_book_q = {}

URL_RE = re.compile(r'https?://([^/\s\'"<>]+)')

def scan_strings(obj, depth=0):
    global data_uri_count
    if depth > 4: return
    if isinstance(obj, str):
        if obj.startswith('data:image'): data_uri_count += 1
        for h in URL_RE.findall(obj)[:3]: img_hosts[h] += 1
    elif isinstance(obj, dict):
        for v in obj.values(): scan_strings(v, depth+1)
    elif isinstance(obj, list):
        for v in obj: scan_strings(v, depth+1)

for bid, book in book_items:
    if not isinstance(book, dict): continue
    exs = book.get('exercises') or {}
    ex_iter = exs.items() if isinstance(exs, dict) else [(e.get('id') if isinstance(e, dict) else None, e) for e in exs]
    bq = 0
    for eid, ex in ex_iter:
        total_ex += 1
        exercise_ids.add(eid)
        if not isinstance(ex, dict): continue
        for sec in (ex.get('sections') or []):
            if not isinstance(sec, dict): continue
            for q in (sec.get('questions') or []):
                if not isinstance(q, dict): continue
                total_q += 1; bq += 1
                if total_q % 997 == 0:  # sampled deep stats
                    total_q_sampled += 1
                    for k in q.keys(): qkeys[k] += 1
                    o = q.get('options') or q.get('choices') or q.get('opts')
                    if isinstance(o, list) and o:
                        opt_types[type(o[0]).__name__] += 1
                    for ak in ('answer', 'correctAnswer', 'correct', 'key', 'answerIndex'):
                        if ak in q:
                            ans_samples[f'{ak}:{type(q[ak]).__name__}'] += 1
                    for k, v in q.items():
                        if 'img' in k.lower() or 'image' in k.lower() or 'fig' in k.lower():
                            img_fields[k] += 1
                    scan_strings(q)
                    if len(samples) < 4:
                        samples.append(q)
    per_book_q[str(bid)] = bq

stats['total_exercises_entries'] = total_ex
stats['unique_exercise_ids'] = len(exercise_ids)
stats['total_questions'] = total_q
stats['sampled_questions'] = total_q_sampled
stats['question_key_counts_sampled'] = dict(qkeys)
stats['option_elem_types_sampled'] = dict(opt_types)
stats['answer_fields_sampled'] = dict(ans_samples)
stats['image_field_names_sampled'] = dict(img_fields)
stats['data_uri_images_sampled'] = data_uri_count
stats['image_hosts_sampled'] = dict(img_hosts.most_common(15))
stats['question_samples'] = samples
stats['per_book_questions_top'] = dict(sorted(per_book_q.items(), key=lambda kv: -kv[1])[:10])
stats['books_with_zero_questions'] = sum(1 for v in per_book_q.values() if v == 0)

json.dump(stats, open(f'{OUT}/stats.json', 'w', encoding='utf-8'), indent=2, ensure_ascii=False)

# truncated sample of first book
sample_book = {}
if isinstance(first_book, dict):
    for kk, vv in first_book.items():
        if kk == 'exercises':
            if isinstance(vv, dict):
                sample_book[kk] = {}
                for eid, ex in list(vv.items())[:2]:
                    ex2 = dict(ex) if isinstance(ex, dict) else ex
                    if isinstance(ex2, dict) and isinstance(ex2.get('sections'), list):
                        ex2['sections'] = [dict(s, questions=(s.get('questions') or [])[:3]) if isinstance(s, dict) else s for s in ex2['sections'][:1]]
                    sample_book[kk][eid] = ex2
            elif isinstance(vv, list):
                sample_book[kk] = vv[:2]
            else:
                sample_book[kk] = vv
        elif kk == 'chapters' and isinstance(vv, list):
            sample_book[kk] = vv[:2]
        else:
            sample_book[kk] = vv
json.dump({'book_id': first_id, 'book': sample_book}, open(f'{OUT}/sample.json', 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
print('DONE', OUT, 'total_q=', total_q)
print(json.dumps({k: stats[k] for k in ('books_len','total_exercises_entries','unique_exercise_ids','total_questions','errors_len')}, indent=2))
