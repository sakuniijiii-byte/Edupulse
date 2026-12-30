import json, os, random, re, sys, time, urllib.request, urllib.error

CAP = "eduvibe-capture"
os.makedirs(CAP, exist_ok=True)
BID = "678b4cf5a3a368218a2b16e7"
INF_URL = "https://pw.eduvibe.cc.cd/infinite-practice?batchId=" + BID
MUA = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"
AUTH_COUNT = "https://auth.penpencil.cc.cd/count"
KNOWN = ["http://157.20.229.225:8080", "http://103.60.136.41:8080", "http://103.255.146.238:8080", "http://103.153.250.1:83"]


def log(*a):
    print(*a)
    sys.stdout.flush()


def raw_get(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": MUA})
    try:
        with urllib.request.build_opener().open(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "ignore")
    except Exception as e:
        return -1, repr(e)[:200]


def classify(body):
    if "Request signature" in body:
        return "REACHED"
    if body.strip().startswith("{"):
        return "JSON-OTHER"
    if "<!DOCTYPE html" in body or "Cloudflare" in body or "Just a moment" in body:
        return "CFBLOCK"
    return "OTHER"


def test_one_proxy(p, timeout=8):
    req = urllib.request.Request(AUTH_COUNT, headers={"User-Agent": MUA, "Origin": "https://pw.eduvibe.cc.cd"})
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({"http": p, "https": p}))
    t0 = time.time()
    try:
        with opener.open(req, timeout=timeout) as r:
            body = r.read().decode("utf-8", "ignore")
            return p, r.status, classify(body), round(time.time() - t0, 1)
    except urllib.error.HTTPError as e:
        try:
            body = e.read().decode("utf-8", "ignore")
        except Exception:
            return p, e.code, "ERR", round(time.time() - t0, 1)
        return p, e.code, classify(body), round(time.time() - t0, 1)
    except Exception:
        return p, -1, "ERR", round(time.time() - t0, 1)


# ---------- proxy scan with retries ----------
log("=== proxy scan rounds ===")
proxy_urls = [
    "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt",
    "https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/protocols/http/data.txt",
    "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt",
]
all_proxies = []
for pu in proxy_urls:
    st, b = raw_get(pu, timeout=30)
    for x in b.splitlines():
        x = x.strip()
        if x and ":" in x:
            p = x if "://" in x else "http://" + x.split()[0]
            if p not in all_proxies:
                all_proxies.append(p)
log("unique proxies:", len(all_proxies))

from concurrent.futures import ThreadPoolExecutor, as_completed

winners = []
for rnd, seed in enumerate([31, 32, 33, 34]):
    cand = list(KNOWN) + list(all_proxies)
    random.Random(seed).shuffle(cand)
    cand = cand[:700]
    ws = []
    counts = {}
    with ThreadPoolExecutor(max_workers=60) as ex:
        futs = {ex.submit(test_one_proxy, p): p for p in cand}
        for f in as_completed(futs):
            p, st, c, el = f.result()
            counts[c] = counts.get(c, 0) + 1
            if c in ("REACHED", "JSON-OTHER"):
                ws.append((el, p))
    ws.sort()
    log(f"round {rnd} counts={counts} winners={[p for _, p in ws[:8]]}")
    winners = [p for _, p in ws]
    if winners:
        break

if not winners:
    log("NO WINNERS after rounds")
    print("DONE")
    sys.exit(0)

log("winners:", winners[:8])

# ---------- forwarding via winning proxy ----------
def forward(method, url, headers, body_bytes):
    hs = {k: v for k, v in (headers or {}).items() if k.lower() not in ("host", "content-length", "accept-encoding")}
    last = (-1, {}, b"")
    for p in winners[:3]:
        for attempt_i in range(2):
            req = urllib.request.Request(url, data=body_bytes, headers=hs, method=method)
            opener = urllib.request.build_opener(urllib.request.ProxyHandler({"http": p, "https": p}))
            try:
                with opener.open(req, timeout=45) as r:
                    return r.status, dict(r.headers), r.read()
            except urllib.error.HTTPError as e:
                try:
                    return e.code, dict(e.headers or {}), e.read()
                except Exception as ex:
                    last = (-1, {}, repr(ex).encode()[:200])
                    continue
            except Exception as ex:
                last = (-1, {}, repr(ex).encode()[:200])
                time.sleep(1)
    return last


# ---------- browser with route fulfill ----------
log("=== browser route-fulfill via proxy ===")
from playwright.sync_api import sync_playwright

BLOCK = ["fonts.googleapis.com", "www.googletagmanager.com", "www.clarity.ms",
         "static.cloudflareinsights.com", "google-analytics.com", "connect.facebook.net"]

saved = {"n": 0}
sig_samples = open(os.path.join(CAP, "_sig-samples.jsonl"), "a")


def save_body(path, body_bytes):
    try:
        text = body_bytes.decode("utf-8", "ignore")
    except Exception:
        return
    if not text.strip().startswith("{"):
        return
    saved["n"] += 1
    name = re.sub(r'[^A-Za-z0-9._-]+', '_', path)[:100].strip("_") or "resp"
    fn = os.path.join(CAP, f"browser-{saved['n']:02d}-{name}.json")
    open(fn, "wb").write(body_bytes)
    log(f"  SAVED {fn} len={len(body_bytes)}")


def handle_route(route):
    req = route.request
    url = req.url
    if any(b in url for b in BLOCK):
        route.abort()
        return
    if "penpencil.cc.cd" not in url:
        route.continue_()
        return
    path = url.split("penpencil.cc.cd")[-1]
    hdrs = req.headers or {}
    # log signature-relevant headers (never authorization/cookie values)
    interesting = {}
    for k, v in hdrs.items():
        lk = k.lower()
        if lk in ("authorization", "cookie"):
            interesting[k] = f"<{lk} len={len(v)}>"
        else:
            interesting[k] = v
    body_preview = ""
    try:
        pd = req.post_data
        body_preview = (pd or "")[:1500]
    except Exception:
        pass
    sample = {"method": req.method, "url": url, "headers": interesting, "body": body_preview}
    sig_samples.write(json.dumps(sample) + "\n")
    sig_samples.flush()
    sig_names = [k for k in hdrs if any(s in k.lower() for s in ("sig", "nonce", "timestamp", "device", "puzzle"))]
    log(f"FWD {req.method} {path[:90]} sigHdrs={ {k: hdrs[k][:40] for k in sig_names} }")
    body_bytes = None
    try:
        body_bytes = req.post_data_buffer
    except Exception:
        body_bytes = None
    if req.method == "GET":
        body_bytes = None
    st, rh, rb = forward(req.method, url, hdrs, body_bytes)
    log(f"  -> {st} len={len(rb)}")
    if st == -1:
        log(f"  forward failed: {rb[:200]!r}")
        route.abort()
        return
    if "infinite-practice" in url and "/count" not in url and "bypass" not in url:
        save_body(path, rb)
    ct = rh.get("Content-Type") or rh.get("content-type") or "application/json"
    try:
        route.fulfill(status=st, headers={"content-type": ct}, body=rb)
    except Exception as e:
        log("fulfill err:", repr(e)[:200])
        route.abort()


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


with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=False, args=["--no-sandbox", "--disable-dev-shm-usage"])
    ctx = browser.new_context(user_agent=MUA, viewport={"width": 1280, "height": 900})
    ctx.route("**/*", handle_route)
    page = ctx.new_page()
    try:
        log("goto homepage")
        page.goto("https://pw.eduvibe.cc.cd/", timeout=120000, wait_until="domcontentloaded")
        for i in range(8):
            page.wait_for_timeout(4000)
            t = body_text(page)
            log(f"home poll{i} ls={ls_keys(page)} text={t[:160]!r}")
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
            log(f"inf poll{i} ls={ls_keys(page)} saved={saved['n']} text={t[:240]!r}")
            if saved["n"] >= 1:
                break
        dump_buttons(page, "infinite")
        subj_names = []
        for fn in sorted(os.listdir(CAP)):
            if "subjects" in fn and fn.startswith("browser-"):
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
                log(f"post-subject poll{i} saved={saved['n']} text={body_text(page)[:240]!r}")
                if saved["n"] >= 2:
                    break
            dump_buttons(page, "post-subject")
        log("page text before start:", body_text(page)[:1800].replace("\n", " | "))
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
            log(f"post-start poll{i} saved={saved['n']} text={body_text(page)[:240]!r}")
            if saved["n"] >= 3:
                break
        dump_buttons(page, "post-start")
        log("page text after start:", body_text(page)[:2000].replace("\n", " | "))
    except Exception as e:
        log("browser exception:", repr(e)[:500])
    finally:
        try:
            sig_samples.close()
        except Exception:
            pass
        try:
            browser.close()
        except Exception:
            pass

log("saved total:", saved["n"])
log("DONE")
