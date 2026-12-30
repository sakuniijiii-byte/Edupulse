import re, urllib.request, urllib.parse, sys

UA = {"User-Agent": "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"}
BATCH = "678b4cf5a3a368218a2b16e7"


def get(url, headers=None, timeout=30):
    h = dict(UA); h.update(headers or {})
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read()


def snippets(blob, kw, ctx=240, maxn=8):
    out = []
    for m in re.finditer(re.escape(kw), blob, re.I):
        s = max(0, m.start() - ctx); e = min(len(blob), m.end() + ctx)
        out.append(blob[s:e].replace("\n", " ")[:2 * ctx + len(kw) + 40])
        if len(out) >= maxn:
            break
    return out


def analyze(label, texts):
    blob = "\n".join(t for _, t in texts)
    print(f"##### {label}: {len(texts)} JS files, {len(blob)} chars")
    for u, t in texts:
        print(f"  file {len(t)} chars  {u}")
    urls = set()
    for m in re.finditer(r"https?://[^\s\"'`<>\\]+", blob):
        urls.add(m.group(0).rstrip("),;]}")[:300])
    apiish = sorted(u for u in urls if re.search(r"api|worker|penpencil|pw\.live|eduvibe", u, re.I))
    print(f"--- api-ish urls ({len(apiish)})")
    for u in apiish[:120]:
        print("URL:", u)
    paths = set()
    for m in re.finditer(r"[\"'`]([^\"'`\s]{2,160})[\"'`]", blob):
        s = m.group(1)
        if re.search(r"infinitePractice|start-test|submit-test|test-solution|test-service|/auth/|login|guest|bypass|device|refresh|/v[123]/", s, re.I):
            paths.add(s)
    print(f"--- interesting path strings ({len(paths)})")
    for p in sorted(paths)[:160]:
        print("PATH:", p)
    for kw in ["infinitePractice", "start-test", "test-service", "submit-test", "test-solution",
               "Bypass", "guest", "deviceId", "penpencil", "Authorization", "localStorage"]:
        sn = snippets(blob, kw)
        print(f"--- snippets {kw!r}: {len(sn)}")
        for s in sn:
            print("SNIP:", s)
    return blob


def probe_root(root):
    print(f"\n========== ROOT {root} ==========")
    try:
        st, raw = get(root + "/")
    except Exception as e:
        print("root fetch failed:", repr(e)); return
    html = raw.decode("utf-8", "ignore")
    print("root status", st, "bytes", len(raw))
    assets = re.findall(r'(?:src|href)="([^"]+)"', html)
    print("HTML assets:", assets)
    js_urls = []
    for a in assets:
        if ".js" in a and "beacon" not in a:
            js_urls.append(urllib.parse.urljoin(root + "/", a))
    # always include remoteEntry.js
    re_url = root + "/remoteEntry.js"
    if re_url not in js_urls:
        js_urls.append(re_url)
    texts = []
    seen = set()
    queue = list(js_urls)
    while queue:
        url = queue.pop(0)
        if url in seen:
            continue
        seen.add(url)
        try:
            st, data = get(url)
            txt = data.decode("utf-8", "ignore")
            texts.append((url, txt))
            print("JS", st, len(data), url)
        except Exception as e:
            print("JS failed", url, repr(e)); continue
        if len(texts) >= 40:
            print("... chunk cap reached")
            break
        # discover more chunk references inside this file
        for m in re.finditer(r"[\"']([\w./-]+\.js)[\"']", txt):
            cand = m.group(1)
            full = urllib.parse.urljoin(root + "/", cand)
            if full not in seen and full not in queue and "beacon" not in full:
                queue.append(full)
    analyze(root, texts)


for root in ["https://infinite-practice.pw.eduvibe.cc.cd", "https://auth.pw.eduvibe.cc.cd"]:
    try:
        probe_root(root)
    except Exception as e:
        print("ROOT ERROR", root, repr(e))

print("\n========== DONE ==========")
