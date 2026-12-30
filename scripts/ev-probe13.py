import json, os, random, re, sys, time, urllib.request, urllib.error

CAP = "eduvibe-capture"
os.makedirs(CAP, exist_ok=True)
BID = "678b4cf5a3a368218a2b16e7"
INF_URL = "https://pw.eduvibe.cc.cd/infinite-practice?batchId=" + BID
MUA = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"
AUTH_COUNT = "https://auth.penpencil.cc.cd/count"


def log(*a):
    print(*a)
    sys.stdout.flush()


def raw_get(url, timeout=40):
    req = urllib.request.Request(url, headers={"User-Agent": MUA})
    try:
        with urllib.request.build_opener().open(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "ignore")
    except Exception as e:
        return -1, repr(e)[:200]


def ctx(body, pos, a=600, b=900, label=""):
    s = max(0, pos - a)
    e = min(len(body), pos + b)
    log(f"---CTX {label} @{pos} [{s}:{e}]---")
    chunk = body[s:e]
    for i in range(0, len(chunk), 1000):
        log(chunk[i:i+1000].replace("\n", " "))
    log("---ENDCTX---")


# ---------- S1: decoder + signature structure in auth bundle ----------
log("=== S1 signature/decoder recon ===")
st, auth = raw_get("https://auth.pw.eduvibe.cc.cd/remoteEntry.js")
log("auth remoteEntry ->", st, "len", len(auth))
low = auth.lower()
for pat in ["x-request-signature", "x-request-timestamp", "x-puzzle-nonce", "igiaYk".lower(), "djgpow".lower(), "ggnHIQ".lower()]:
    idxs = [m.start() for m in re.finditer(re.escape(pat), low)]
    log(f"pat {pat!r} count={len(idxs)} at={idxs[:6]}")
sigpos = low.find("x-request-signature")
if sigpos > 0:
    ctx(auth, sigpos, a=9000, b=1500, label="WIDE-signature")
# decoder definition around cache prop
for pat in ["igIaYK", "dJgpOw"]:
    p = auth.find(pat)
    if p > 0:
        ctx(auth, p, a=2500, b=2500, label=f"decoder-{pat}")
# string array literals: find largest [...] of short quoted strings
best = None
for m in re.finditer(r'\[(?:"[^"\\]{1,60}",){20,}"[^"\\]{1,60}"\]', auth):
    if best is None or len(m.group(0)) > len(best.group(0)):
        best = m
if best:
    arr = best.group(0)
    elems = re.findall(r'"([^"\\]{1,60})"', arr)
    log(f"biggest string array @{best.start()} len={len(arr)} elems={len(elems)} first={elems[:12]}")
    ctx(auth, best.start(), a=800, b=1200, label="array-head")
else:
    log("no big string array regex match")
# host bundle quick counts
st, host = raw_get("https://pw.eduvibe.cc.cd/assets/index-DJNTPB7B.js")
log("host ->", st, "len", len(host))
hlow = host.lower()
for pat in ["x-request-signature", "x-puzzle-nonce", "x-device-fp", "puzzle"]:
    log(f"host pat {pat!r} count={hlow.count(pat)}")
sys.stdout.flush()

# ---------- S2: proxy scan (bigger) ----------
log("=== S2 proxy scan (auth/count) ===")


def classify(body):
    if "Request signature" in body:
        return "REACHED"
    if body.strip().startswith("{"):
        return "JSON-OTHER"
    if "<!DOCTYPE html" in body or "Cloudflare" in body or "Just a moment" in body:
        return "CFBLOCK"
    return "OTHER"


def raw_proxy_get(p):
    req = urllib.request.Request(AUTH_COUNT, headers={"User-Agent": MUA, "Origin": "https://pw.eduvibe.cc.cd"})
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({"http": p, "https": p}))
    t0 = time.time()
    try:
        with opener.open(req, timeout=8) as r:
            body = r.read().decode("utf-8", "ignore")
            return p, r.status, classify(body), round(time.time() - t0, 1)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "ignore")
        return p, e.code, classify(body), round(time.time() - t0, 1)
    except Exception:
        return p, -1, "ERR", round(time.time() - t0, 1)


proxy_urls = [
    "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt",
    "https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/protocols/http/data.txt",
    "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt",
]
proxies = []
for pu in proxy_urls:
    st, b = raw_get(pu, timeout=30)
    for x in b.splitlines():
        x = x.strip()
        if x and ":" in x:
            p = x if "://" in x else "http://" + x.split()[0]
            if p not in proxies:
                proxies.append(p)
for p in ["http://157.20.229.225:8080", "http://103.60.136.41:8080", "http://103.255.146.238:8080", "http://103.153.250.1:83"]:
    if p not in proxies:
        proxies.insert(0, p)
log("unique proxies:", len(proxies))
random.Random(23).shuffle(proxies)
proxies = proxies[:2000]

from concurrent.futures import ThreadPoolExecutor, as_completed
winners = []
counts = {}
with ThreadPoolExecutor(max_workers=60) as ex:
    futs = {ex.submit(raw_proxy_get, p): p for p in proxies}
    for f in as_completed(futs):
        p, st, c, el = f.result()
        counts[c] = counts.get(c, 0) + 1
        if c in ("REACHED", "JSON-OTHER"):
            log(f"WINNER {p} -> {st} :: {c} {el}s")
            winners.append((el, p))
winners.sort()
log("counts:", counts)
log("winners:", [p for _, p in winners[:12]])
sys.stdout.flush()

# ---------- S3: headed browser through proxy ----------
log("=== S3 browser via proxy ===")
if not winners:
    log("NO WINNERS - abort browser")
    print("DONE")
    sys.exit(0)

from playwright.sync_api import sync_playwright

BLOCK = ["fonts.googleapis.com", "www.googletagmanager.com", "www.clarity.ms",
         "static.cloudflareinsights.com", "google-analytics.com", "connect.facebook.net"]


def body_text(page):
    try:
        return page.evaluate("() => document.body ? document.body.innerText : ''") or ""
    except Exception:
        return ""


def ls_keys(page):
    try:
        return page.evaluate("() => Object.keys(localStorage)")
    except Exception:
        return []


def dump_buttons(page, label):
    try:
        btns = page.evaluate("""() => Array.from(document.querySelectorAll('button, a')).slice(0,60).map(e => (e.innerText||e.textContent||'').trim().slice(0,80)).filter(Boolean)""")
        log(f"[{label}] buttons/links: {btns}")
    except Exception as e:
        log(f"[{label}] dump err {repr(e)[:150]}")


def attempt(proxy):
    log(f"--- browser attempt via {proxy} ---")
    saved = {"n": 0}

    def on_response(resp):
        try:
            url = resp.url
            if "penpencil.cc.cd" not in url:
                return
            path = url.split("penpencil.cc.cd")[-1][:90]
            log(f"RESP {resp.status} {resp.request.method} {path}")
            if "infinite-practice" in url and "/bypass" not in url and "/count" not in url:
                try:
                    body = resp.text()
                except Exception:
                    body = ""
                if body and body.strip().startswith("{"):
                    saved["n"] += 1
                    name = re.sub(r'[^A-Za-z0-9._-]+', '_', path)[:110].strip("_") or "resp"
                    fn = os.path.join(CAP, f"browser-{saved['n']:02d}-{name}.json")
                    open(fn, "w").write(body)
                    log(f"  saved {fn} len={len(body)}")
        except Exception as e:
            log("resp handler err:", repr(e)[:150])

    def on_request(req):
        try:
            url = req.url
            if "penpencil.cc.cd" not in url:
                return
            path = url.split("penpencil.cc.cd")[-1][:90]
            hdrs = req.headers or {}
            names = sorted(hdrs.keys())
            siginfo = ""
            for k in names:
                if any(s in k.lower() for s in ("sig", "hmac", "nonce", "device", "timestamp", "puzzle")):
                    siginfo += f" {k}=len{len(hdrs[k])}({hdrs[k][:12]}...)"
            log(f"REQ {req.method} {path} headers={names}{siginfo}")
        except Exception:
            pass

    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            headless=False,
            args=["--no-sandbox", "--disable-dev-shm-usage"],
            proxy={"server": proxy, "bypass": "*.eduvibe.cc.cd,eduvibe.cc.cd"},
        )
        ctx2 = browser.new_context(user_agent=MUA, viewport={"width": 1280, "height": 900})
        ctx2.route("**/*", lambda r: r.abort() if any(b in r.request.url for b in BLOCK) else r.continue_())
        page = ctx2.new_page()
        page.on("response", on_response)
        page.on("request", on_request)
        try:
            log("goto homepage")
            page.goto("https://pw.eduvibe.cc.cd/", timeout=120000, wait_until="domcontentloaded")
            for i in range(8):
                page.wait_for_timeout(4000)
                t = body_text(page)
                log(f"home poll{i} title={page.title()!r} ls={ls_keys(page)} text={t[:160]!r}")
                if "guest" in t.lower() or "bypass" in t.lower() or "instant" in t.lower():
                    break
            dump_buttons(page, "homepage")
            clicked = False
            for name_pat in ["guest", "bypass", "instant"]:
                try:
                    loc = page.get_by_role("button", name=re.compile(name_pat, re.I))
                    if loc.count() > 0:
                        loc.first.click(timeout=8000)
                        log(f"clicked guest-ish by role /{name_pat}/")
                        clicked = True
                        break
                except Exception as e:
                    log(f"role click {name_pat} err {repr(e)[:150]}")
            if not clicked:
                try:
                    page.get_by_text(re.compile("guest", re.I)).first.click(timeout=8000)
                    log("clicked guest by text")
                    clicked = True
                except Exception as e:
                    log("text click err:", repr(e)[:200])
            for i in range(10):
                page.wait_for_timeout(3000)
                keys = ls_keys(page)
                log(f"post-guest poll{i} ls={keys}")
                if keys:
                    break
            dump_buttons(page, "post-guest")
            log("goto infinite:", INF_URL)
            page.goto(INF_URL, timeout=120000, wait_until="domcontentloaded")
            for i in range(10):
                page.wait_for_timeout(4000)
                t = body_text(page)
                log(f"inf poll{i} ls={ls_keys(page)} saved={saved['n']} text={t[:220]!r}")
                if saved["n"] >= 1:
                    break
            dump_buttons(page, "infinite")
            subj_names = []
            for fn in sorted(os.listdir(CAP)):
                if "subjects" in fn:
                    try:
                        d = json.load(open(os.path.join(CAP, fn)))
                        for s in ((d.get("data") or {}).get("subjects") or []):
                            subj_names.append(s.get("englishName"))
                    except Exception:
                        pass
            log("subject names:", subj_names[:8])
            if subj_names:
                try:
                    page.get_by_text(subj_names[0], exact=False).first.click(timeout=8000)
                    log("clicked subject:", subj_names[0])
                except Exception as e:
                    log("subject click err:", repr(e)[:200])
                for i in range(6):
                    page.wait_for_timeout(3000)
                    log(f"post-subject poll{i} saved={saved['n']} text={body_text(page)[:220]!r}")
                    if saved["n"] >= 2:
                        break
                dump_buttons(page, "post-subject")
            log("page text before start:", body_text(page)[:1500].replace("\n", " | "))
            for pat in ["start test", "start practice", "^start", "begin"]:
                try:
                    loc = page.get_by_role("button", name=re.compile(pat, re.I))
                    if loc.count() > 0:
                        loc.first.click(timeout=8000)
                        log(f"clicked start /{pat}/")
                        break
                except Exception as e:
                    log(f"start click {pat} err {repr(e)[:150]}")
            for i in range(8):
                page.wait_for_timeout(4000)
                log(f"post-start poll{i} saved={saved['n']} text={body_text(page)[:220]!r}")
                if saved["n"] >= 3:
                    break
            dump_buttons(page, "post-start")
            log("page text after start:", body_text(page)[:1800].replace("\n", " | "))
        except Exception as e:
            log("attempt exception:", repr(e)[:400])
        finally:
            try:
                browser.close()
            except Exception:
                pass
    return saved["n"]


for el, p in winners[:4]:
    try:
        n = attempt(p)
    except Exception as e:
        log("attempt outer err:", repr(e)[:300])
        n = 0
    log(f"attempt via {p} saved={n}")
    if n >= 2:
        log("BROWSER CAPTURE OK via", p)
        break
    sys.stdout.flush()

log("DONE")
