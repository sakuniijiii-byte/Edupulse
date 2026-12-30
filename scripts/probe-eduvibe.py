import re, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"}
BASE = "https://infinite-practice.pw.eduvibe.cc.cd/"


def get(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read()


def snippets(blob, kw, ctx=650, maxn=10):
    out = []
    for m in re.finditer(re.escape(kw), blob, re.I):
        s = max(0, m.start() - ctx); e = min(len(blob), m.end() + ctx)
        out.append(blob[s:e].replace("\n", " "))
        if len(out) >= maxn:
            break
    return out


files = ["main.20dd9d8a.js", "remoteEntry.js"]
texts = []
for f in files:
    try:
        st, data = get(BASE + f)
        txt = data.decode("utf-8", "ignore")
        texts.append((f, txt))
        print("fetched", st, len(data), f)
    except Exception as e:
        print("FAILED", f, repr(e))

head_blob = "\n".join(t for _, t in texts)
# enumerate webpack chunk map: id -> hash
chunkmap = {}
for m in re.finditer(r'(\d+):"([0-9a-f]{6,10})"', head_blob):
    chunkmap[m.group(1)] = m.group(2)
for m in re.finditer(r'"([\w.-]+)":\s*(?:\{[^}]*\}|"([0-9a-f]{6,10})")', head_blob):
    pass
print("CHUNK MAP from main/remoteEntry:", chunkmap)

# snippets around chunk id 379 references
for s in snippets(head_blob, "379", ctx=160, maxn=6):
    print("SNIP379:", s[:420])

candidates = set()
for cid, h in chunkmap.items():
    if cid == "488":
        candidates.add("__federation_expose_InfinitePractice." + h + ".chunk.js")
    candidates.add(f"{cid}.{h}.chunk.js")
# known from earlier probe
candidates.update([
    "130.74a7ef1b.chunk.js", "237.2633955c.chunk.js", "311.370310bc.chunk.js",
    "429.2e988389.chunk.js", "433.28f55ff6.chunk.js", "717.06f41bf3.chunk.js",
    "98.2dbdbb87.chunk.js", "__federation_expose_InfinitePractice.abdd2907.chunk.js",
])
print("CANDIDATE CHUNKS:", sorted(candidates))

all_texts = list(texts)
for f in sorted(candidates):
    try:
        st, data = get(BASE + f)
        txt = data.decode("utf-8", "ignore")
        all_texts.append((f, txt))
        print("chunk fetched", st, len(data), f)
    except Exception as e:
        print("chunk FAILED", f, repr(e))

blob = "\n".join(t for _, t in all_texts)
print("TOTAL chars:", len(blob))

urls = set()
for m in re.finditer(r"https?://[^\s\"'`<>\\]+", blob):
    urls.add(m.group(0).rstrip("),;]}")[:300])
print("--- absolute urls")
for u in sorted(urls)[:120]:
    print("URL:", u)

segs = set()
for m in re.finditer(r"[\"'`]([^\"'`\s]{2,180})[\"'`]", blob):
    s = m.group(1)
    if re.search(r"infinitePractice|test-service|start-test|submit-test|test-solution|/v3/|batches|subjects|chapters|difficulty", s, re.I):
        segs.add(s)
print(f"--- interesting strings ({len(segs)})")
for s in sorted(segs)[:200]:
    print("STR:", s)

# template-literal-ish path fragments
frags = set()
for m in re.finditer(r"/[A-Za-z0-9_.\-/${}]{3,140}", blob):
    s = m.group(0)
    if re.search(r"infinitePractice|test-service|start-test|submit-test|test-solution|subjects|chapters|v3", s):
        frags.add(s[:180])
print(f"--- path fragments ({len(frags)})")
for s in sorted(frags)[:200]:
    print("FRAG:", s)

for kw in ["/infinite-practice/subjects", "/infinite-practice/chapters", "fetchSubjects", "fetchChapters",
           "startPracticeTest", "submitPracticeTest", "submitQuestion", "test-solution", "solution",
           "Content-Type", "application/json", "client-id", "device-type", "token"]:
    sn = snippets(blob, kw)
    print(f"--- snippets {kw!r}: {len(sn)}")
    for s in sn:
        print("SNIP:", s[:1600])

print("DONE")
