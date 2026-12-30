#!/usr/bin/env python3
"""Deep probe of pikachu-export.json for importer design (temporary, GH Actions)."""
import json, collections, urllib.request, os, sys

SRC = sys.argv[1]
OUT = 'probe-pikachu-out2'
os.makedirs(OUT, exist_ok=True)
data = json.load(open(SRC, encoding='utf-8'))

stats = {}
cat = data.get('catalog') or {}
cat_list = []
if isinstance(cat, dict):
    for v in cat.values():
        if isinstance(v, list): cat_list += v
elif isinstance(cat, list):
    cat_list = cat
stats['catalog_subjects'] = dict(collections.Counter(b.get('subject') for b in cat_list))
stats['catalog_classes'] = dict(collections.Counter(b.get('class') for b in cat_list))
stats['errors_by_step_status'] = dict(collections.Counter(
    f"{e.get('step')}:{e.get('status')}" for e in (data.get('errors') or []) if isinstance(e, dict)))

books = data.get('books') or {}
type_c = collections.Counter()
co_len = collections.Counter()
opt_len = collections.Counter()
opt_text_class = collections.Counter()
opt_text_samples = collections.Counter()
opt_img_nonempty = 0
stem_present = 0
stem_unique = set()
stem_by_lang = collections.Counter()
numeric_by_type = collections.Counter()
topic_present = 0
sol_keys = collections.Counter()
qids = set()
dup_qid = 0
total_q = 0
chapter_inv = {}  # (subject,title) -> {questions, exercises, books:set}
book_subject_q = collections.Counter()
img_samples = []

def en_text(v):
    if isinstance(v, dict): return v.get('en') or next(iter(v.values()), None)
    return v

for bid, book in books.items():
    if not isinstance(book, dict): continue
    ch_map = {}
    chs_obj = book.get('chapters') or {}
    ch_list = chs_obj.get('chapters') if isinstance(chs_obj, dict) else chs_obj
    for c in (ch_list or []):
        if isinstance(c, dict): ch_map[c.get('id')] = c
    exs = book.get('exercises') or {}
    for eid, ex in exs.items():
        if not isinstance(ex, dict): continue
        ch = ch_map.get(ex.get('chapterId')) or {}
        ctitle = ch.get('title') or '?'
        csubj = ch.get('subject') or (book.get('catalogEntry') or {}).get('subject') or '?'
        key = (csubj, ctitle)
        inv = chapter_inv.setdefault(key, {'questions': 0, 'exercises': 0, 'books': set()})
        inv['exercises'] += 1
        inv['books'].add(bid)
        for sec in (ex.get('sections') or []):
            for q in (sec.get('questions') or []):
                if not isinstance(q, dict): continue
                total_q += 1
                inv['questions'] += 1
                book_subject_q[csubj] += 1
                qid = q.get('id')
                if qid in qids: dup_qid += 1
                qids.add(qid)
                type_c[q.get('type')] += 1
                co = q.get('correctOptionIds') or []
                co_len[len(co)] += 1
                opts = q.get('options') or []
                opt_len[len(opts)] += 1
                for o in opts:
                    if not isinstance(o, dict): continue
                    t = en_text(o.get('text')) or ''
                    if len(t) == 1 and t.isalpha(): opt_text_class['single-letter'] += 1
                    elif t.strip() == '': opt_text_class['empty'] += 1
                    else:
                        opt_text_class['real-text'] += 1
                        if len(opt_text_samples) < 200: opt_text_samples[t[:60]] += 1
                    oi = o.get('images') or {}
                    if isinstance(oi, dict) and oi: opt_img_nonempty += 1
                    elif isinstance(oi, list) and oi: opt_img_nonempty += 1
                imgs = q.get('images') or {}
                if isinstance(imgs, dict):
                    for lang, url in imgs.items():
                        stem_by_lang[lang] += 1
                        if url:
                            stem_present += 1
                            stem_unique.add(url)
                            if len(img_samples) < 12: img_samples.append(url)
                if q.get('numericAnswer') is not None:
                    numeric_by_type[q.get('type')] += 1
                if q.get('topic'): topic_present += 1
                sols = q.get('solutions') or []
                if sols and isinstance(sols[0], dict):
                    for k in sols[0].keys(): sol_keys[k] += 1

stats['total_questions'] = total_q
stats['unique_question_ids'] = len(qids)
stats['duplicate_question_id_occurrences'] = dup_qid
stats['type_counts'] = dict(type_c)
stats['correct_option_ids_len'] = dict(co_len)
stats['options_len'] = dict(opt_len)
stats['option_text_class_per_option'] = dict(opt_text_class)
stats['option_text_real_samples'] = dict(opt_text_samples.most_common(15))
stats['options_with_images'] = opt_img_nonempty
stats['stem_image_present'] = stem_present
stats['stem_image_unique_urls'] = len(stem_unique)
stats['stem_by_lang'] = dict(stem_by_lang)
stats['numeric_answer_by_type'] = dict(numeric_by_type)
stats['topic_present'] = topic_present
stats['solution_first_keys'] = dict(sol_keys)
stats['questions_by_subject'] = dict(book_subject_q)

inv_out = [{'subject': s, 'title': t, 'questions': v['questions'], 'exercises': v['exercises'], 'books': sorted(v['books'])}
           for (s, t), v in sorted(chapter_inv.items())]
stats['chapter_inventory_size'] = len(inv_out)
stats['chapter_inventory_top'] = inv_out[:25]
json.dump(stats, open(f'{OUT}/stats2.json', 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
json.dump(inv_out, open(f'{OUT}/chapters.json', 'w', encoding='utf-8'), indent=2, ensure_ascii=False)

# fetch-test a few stem images
fetch_tests = []
for url in img_samples[:6]:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read(2048)
            fetch_tests.append({'url': url[:90], 'status': r.status, 'ct': r.headers.get('content-type'),
                                'len_header': r.headers.get('content-length'), 'sample_bytes': len(body)})
    except Exception as e:
        fetch_tests.append({'url': url[:90], 'error': f'{type(e).__name__}: {str(e)[:120]}'})
json.dump(fetch_tests, open(f'{OUT}/img-fetch-test.json', 'w', encoding='utf-8'), indent=2)
print('DONE total_q=', total_q, 'chapters=', len(inv_out))
print(json.dumps(stats['type_counts']), json.dumps(stats['correct_option_ids_len']), json.dumps(fetch_tests)[:600])
