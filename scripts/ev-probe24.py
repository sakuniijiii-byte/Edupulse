import json, os, random, re, secrets, sys, time, traceback, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

CAP = "eduvibe-capture"
os.makedirs(CAP, exist_ok=True)
BID = "678b4cf5a3a368218a2b16e7"
INF_URL = "https://pw.eduvibe.cc.cd/infinite-practice?batchId=" + BID
MUA = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"
FP = secrets.token_hex(32)
AUTH = "https://auth.penpencil.cc.cd"
API = "https://api.penpencil.cc.cd"
SEED = ["http://161.248.176.17:8080", "http://103.97.46.10:8080", "http://121.241.64.115:8080",
        "http://202.160.174.83:8080", "http://103.122.60.241:8080", "http://161.248.176.2:8080"]


def log(*a):
    print(*a)
    sys.stdout.flush()


def full_h(fp=None, token=None):
    h = {"User-Agent": MUA, "Origin": "https://pw.eduvibe.cc.cd", "Referer": "https://pw.eduvibe.cc.cd/",
         "Content-Type": "application/json", "Accept": "application/json"}
    if fp:
        h["x-device-fp"] = fp
    if token:
        h["Authorization"] = "bearer " + token
    return h


def http_call(proxy, method, url, headers=None, body=None, timeout=10):
    req = urllib.request.Request(url, data=body, headers=headers or full_h(fp=FP), method=method)
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({"http": proxy, "https": proxy}))
    try:
        with opener.open(req, timeout=timeout) as r:
            return r.status, dict(r.headers), r.read(), proxy
    except urllib.error.HTTPError as e:
        try:
            return e.code, dict(e.headers or {}), e.read(), proxy
        except Exception:
            return e.code, {}, b"", proxy
    except Exception as e:
        return -1, {}, repr(e).encode()[:160], None


def classify(b):
    if isinstance(b, str):
        b = b.encode("utf-8", "ignore")
    if b"Request signature" in b:
        return "REACHED"
    if b.strip().startswith(b"{"):
        return "JSON-OTHER"
    if b"<!DOCTYPE" in b or b"Cloudflare" in b or b"Just a moment" in b:
        return "CFBLOCK"
    return "OTHER"


def get_text(url, timeout=25):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": MUA})
        with urllib.request.build_opener().open(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "ignore")
    except Exception:
        return -1, ""


log("=== Phase 1: metadata-rich fresh proxy pools ===")
sources = [
    "https://raw.githubusercontent.com/proxyscrape/free-proxy-list/main/proxies/http/data.txt",
    "https://raw.githubusercontent.com/proxyscrape/free-proxy-list/main/proxies/socks5/data.txt",
    "https://raw.githubusercontent.com/proxmint/free-proxy-list/main/proxies/http.txt",
    "https://raw.githubusercontent.com/proxmint/free-proxy-list/main/proxies/socks5.txt",
    "https://raw.githubusercontent.com/litportnet/free-proxy-list/live/proxies/http.txt",
    "https://raw.githubusercontent.com/stormsia/proxy-list/main/socks5.txt",
    "https://raw.githubusercontent.com/Thordata/awesome-free-proxy-list/main/proxies/all.txt",
    "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt",
    "https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/protocols/http/data.txt",
    "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt",
]
pool = []
for u in sources:
    st, b = get_text(u, 20)
    n = 0
    for x in b.splitlines():
        x = x.strip()
        if not x or ":" not in x:
            continue
        if "://" in x:
            scheme, host = x.split("://", 1)
            p = ("socks5h://" if "socks" in scheme else "http://") + host.split()[0]
        else:
            p = "http://" + x.split()[0]
        if p.startswith(("http://", "socks5h://")) and p not in pool:
            pool.append(p)
            n += 1
    log(f"  {u.split('/')[3]}/{u.split('/')[4]} -> {st} +{n}")
log("total unique pool:", len(pool))

# socks5h not supported by urllib ProxyHandler -> convert to http-style for scan; keep flagged
http_only = [p for p in pool if p.startswith("http://")]
socks_only = [p for p in pool if p.startswith("socks5h://")]
log("http:", len(http_only), "socks5:", len(socks_only))

random.Random(int(time.time()) % 99999).shuffle(http_only)
cand = http_only[:2500] + [p for p in SEED if p not in http_only[:4000]]
log("=== Phase 2: auth /count scan (cap 4000, 8s) ===")
t_start = time.time()
winners = []
with ThreadPoolExecutor(max_workers=120) as ex:
    futs = {ex.submit(http_call, p, "GET", AUTH + "/count", full_h(fp=FP), None, 8): p for p in cand}
    for f in as_completed(futs):
        try:
            st, rh, rb, used = f.result()
            if classify(rb) in ("REACHED", "JSON-OTHER"):
                winners.append(used)
        except Exception:
            pass
log(f"auth winners: {len(winners)} in {round(time.time()-t_start,1)}s :: {winners[:15]}")
ranked = [p for p in SEED if p in winners] + [p for p in winners if p not in SEED]

log("=== Phase 3: mint bypass + test API subjects egress ===")
fast = []
for p in ranked[:12]:
    tok = None
    for _ in range(2):
        st, rh, rb, _ = http_call(p, "POST", AUTH + "/bypass", full_h(fp=FP), b"{}", 15)
        if st == 200:
            try:
                tok = json.loads(rb).get("Auth Token")
            except Exception:
                pass
            if tok:
                break
    if not tok:
        log(f"  bypass FAIL {p}")
        continue
    t0 = time.time()
    st, rh, rb, _ = http_call(p, "GET", f"{API}/infinite-practice/subjects?batchId={BID}", full_h(fp=FP, token=tok), None, 10)
    el = round(time.time() - t0, 2)
    log(f"  API {p} -> {st} {classify(rb)} {el}s {rb[:80]!r}")
    if st == 403 and b"Request signature" in rb:
        fast.append((el, p))
fast.sort()
proxies = [p for _, p in fast]
log("VERIFIED API PROXIES:", proxies[:8])
open(CAP + "/_verified_proxies.json", "w").write(json.dumps({"api": proxies, "auth": ranked}, indent=2))

log("=== Phase 4: Chromium direct, in-process forward via verified API proxy ===")
from playwright.sync_api import sync_playwright

saved = {"n": 0, "ok": 0}
sigs = []
counts = {"penpencil": 0, "subjects": 0, "chapters": 0, "start": 0, "submitq": 0, "submit": 0, "solution": 0}


def save_body(path, body_bytes):
    try:
        j = json.loads(body_bytes.decode("utf-8", "ignore"))
        if not isinstance(j, dict):
            return None
    except Exception:
        return None
    saved["n"] += 1
    name = re.sub(r'[^A-Za-z0-9._-]+', '_', path)[:80].strip("_") or "resp"
    fn = os.path.join(CAP, f"px-{saved['n']:02d}-{name}.json")
    open(fn, "wb").write(body_bytes)
    if not j.get("error"):
        saved["ok"] += 1
    log(f"  SAVED {r_status} {fn} len={len(body_bytes)} keys={list(j.keys())[:8]} -> {fn}")
    return j


def handle_pen(route):
    global r_status
    req = route.request
    url = req.url
    counts["penpencil"] += 1
    path = url.split("penpencil.cc.cd")[-1]
    hdrs = req.headers or {}
    hs = {k: v for k, v in hdrs.items() if k.lower() not in ("host", "content-length", "accept-encoding")}
    body_bytes = None
    if req.method != "GET":
        try:
            body_bytes = req.post_data_buffer
        except Exception:
            body_bytes = (req.post_data or "").encode()
    for key, needle in [("subjects", "subjects"), ("chapters", "chapters"), ("start", "start-test"),
                        ("submitq", "submit-question"), ("submit", "submit-test"), ("solution", "test-solution")]:
        if needle in url:
            counts[key] += 1
    sig = {k: v[:70] for k, v in hs.items() if any(s in k.lower() for s in ("sig", "nonce", "timestamp"))}
    if sig:
        sigs.append({"method": req.method, "url": url, "headers": dict(hs), "body": (req.post_data or "")[:3000]})
        log(f"REQSIG {req.method} {path[:110]} {sig}")
    t0 = time.time()
    st, rh, rb, used = -1, {}, b"", None
    for p in proxies[:4]:
        st, rh, rb, used = http_call(p, req.method, url, hs, body_bytes, 14)
        # JSON response means proxy reached the API; no need to try other proxies
        if rb.lstrip().startswith(b"{") or rb.lstrip().startswith(b"["):
            break
    el = round(time.time() - t0, 2)
    log(f"FWD {req.method} {path[:100]} -> {st} {classify(rb)} {el}s via={used} {rb[:110]!r}")
    if st == -1:
        route.abort()
        return
    r_status = st
    if "infinite-practice" in url and "/count" not in url and "bypass" not in url and "/me" not in url:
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
        btns = page.evaluate("""() => Array.from(document.querySelectorAll('button, a')).slice(0,120).map(e => (e.innerText||e.textContent||'').trim().slice(0,80)).filter(Boolean)""")
        log(f"[{label}] buttons/links: {btns}")
    except Exception as e:
        log(f"[{label}] dump err {repr(e)[:150]}")


def click_guest(page):
    for pat in ["guest", "bypass", "instant"]:
        try:
            loc = page.get_by_role("button", name=re.compile(pat, re.I))
            if loc.count() > 0:
                loc.first.click(timeout=8000)
                log(f"clicked by role /{pat}/")
                return True
        except Exception as e:
            log(f"role click {pat} err {repr(e)[:120]}")
    try:
        page.get_by_text(re.compile("guest", re.I)).first.click(timeout=8000)
        log("clicked guest by text")
        return True
    except Exception as e:
        log("text click err:", repr(e)[:160])
        return False


def load_saved(kind):
    out = []
    for fn in sorted(os.listdir(CAP)):
        if fn.startswith("px-") and kind in fn:
            try:
                out.append(json.load(open(os.path.join(CAP, fn))))
            except Exception:
                pass
    return out


try:
    from playwright.sync_api import sync_playwright
    from playwright_stealth import Stealth

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=False, args=["--no-sandbox", "--disable-dev-shm-usage",
                                                           "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        ctx = browser.new_context(user_agent=MUA, viewport={"width": 1280, "height": 900},
                                  service_workers="block")
        ctx.route("**penpencil.cc.cd**", handle_pen)
        page = ctx.new_page()
        Stealth().apply_stealth_sync(page)
        page.on("pageerror", lambda e: log(f"PAGEERROR {str(e)[:250]}"))
        log("goto home")
        page.goto("https://pw.eduvibe.cc.cd/", timeout=120000, wait_until="load")
        for i in range(6):
            page.wait_for_timeout(3000)
            t = body_text(page)
            log(f"home poll{i} ls={ls_keys(page)} text={t[:140]!r}")
            if "guest" in t.lower():
                break
        log("waiting 8s for fp")
        page.wait_for_timeout(8000)
        click_guest(page)
        for i in range(8):
            page.wait_for_timeout(3000)
            keys = ls_keys(page)
            log(f"post-guest poll{i} ls={keys} pen={counts['penpencil']}")
            if keys:
                break
        dump_buttons(page, "post-guest")
        log("goto infinite:", INF_URL)
        page.goto(INF_URL, timeout=120000, wait_until="load")
        for i in range(14):
            page.wait_for_timeout(2500)
            log(f"inf poll{i} counts={counts} saved.ok={saved['ok']} text={body_text(page)[:220]!r}")
            if saved["ok"] >= 1:
                break
        dump_buttons(page, "infinite")
        log("infinite text:", body_text(page)[:2500].replace("\n", " | "))
        if saved["ok"] >= 1:
            # Drive subjects -> chapters -> start-test via UI
            subj_names = []
            for d in load_saved("subjects"):
                for s in ((d.get("data") or {}).get("subjects") or []):
                    subj_names.append(s.get("englishName"))
            log("subject names:", subj_names)
            if subj_names:
                try:
                    page.get_by_text(subj_names[0], exact=False).first.click(timeout=8000)
                    log("clicked subject:", subj_names[0])
                except Exception as e:
                    log("subject click err:", repr(e)[:250])
                for i in range(12):
                    page.wait_for_timeout(2500)
                    log(f"post-subject poll{i} counts={counts} saved.ok={saved['ok']} text={body_text(page)[:200]!r}")
                    if saved["ok"] >= 2:
                        break
                dump_buttons(page, "post-subject")
                log("post-subject text:", body_text(page)[:2500].replace("\n", " | "))
                first_chapter = None
                for d in load_saved("chapters"):
                    chs = d.get("data") or []
                    if chs:
                        first_chapter = chs[0]
                        break
                log("first chapter:", (first_chapter or {}).get("englishName"))
                if first_chapter:
                    cname = first_chapter.get("englishName") or ""
                    try:
                        page.get_by_text(cname, exact=False).first.click(timeout=8000)
                        log("clicked chapter:", cname)
                    except Exception as e:
                        log("chapter click err:", repr(e)[:250])
                    page.wait_for_timeout(2500)
                    dump_buttons(page, "post-chapter")
                    log("post-chapter text:", body_text(page)[:2500].replace("\n", " | "))
            for pat in ["start test", "start practice", "next", "^start", "begin", "proceed", "continue"]:
                if saved["ok"] >= 3:
                    break
                try:
                    loc = page.get_by_role("button", name=re.compile(pat, re.I))
                    if loc.count() > 0:
                        log(f"clicking /{pat}/ count={loc.count()}")
                        loc.first.click(timeout=8000)
                        log(f"clicked /{pat}/")
                        page.wait_for_timeout(4000)
                except Exception as e:
                    log(f"button {pat} err {repr(e)[:150]}")
            dump_buttons(page, "post-start")
            log("post-start text:", body_text(page)[:2500].replace("\n", " | "))
        browser.close()
    open(CAP + "/_browser-sigs.jsonl", "w").write("\n".join(json.dumps(s) for s in sigs))
except Exception as e:
    log("OUTER EXCEPTION:", repr(e)[:600])
    traceback.print_exc()

log("final counts:", counts, "saved:", saved, "sigs:", len(sigs))
log("DONE")
