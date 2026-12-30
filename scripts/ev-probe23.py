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
cand = http_only[:4000] + [p for p in SEED if p not in http_only[:4000]]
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
for p in ranked[:16]:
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

log("=== Phase 4: Chromium with context-level proxy (zero skew) ===")
try:
    from playwright.sync_api import sync_playwright

    saved = {"n": 0, "ok": 0}
    sigs = []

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

    def on_req(req):
        u = req.url
        if "penpencil.cc.cd" in u and "infinite-practice" in u:
            h = req.headers or {}
            sig = {k: v[:70] for k, v in h.items() if any(s in k.lower() for s in ("sig", "nonce", "timestamp"))}
            if sig:
                sigs.append({"method": req.method, "url": u, "headers": dict(h), "body": req.post_data or ""})
                log(f"REQSIG {req.method} {u.split('penpencil.cc.cd')[-1][:100]} {sig}")

    def on_resp(r):
        u = r.url
        if "auth.penpencil.cc.cd/remoteEntry.js" in u:
            try:
                open(CAP + "/auth-remoteEntry.js", "wb").write(r.body())
                log("SAVED auth-remoteEntry.js")
            except Exception as e:
                log("save auth bundle err:", repr(e)[:120])
        if "penpencil.cc.cd" in u and ("infinite-practice" in u):
            try:
                rb = r.body()
                if rb.startswith(b"{"):
                    saved["n"] += 1
                    name = re.sub(r'[^A-Za-z0-9._-]+', '_', u.split("penpencil.cc.cd")[-1])[:80].strip("_")
                    fn = os.path.join(CAP, f"px-{saved['n']:02d}-{name}.json")
                    open(fn, "wb").write(rb)
                    j = json.loads(rb.decode("utf-8", "ignore"))
                    if not j.get("error"):
                        saved["ok"] += 1
                    log(f"RESP {r.status} {name[:80]} len={len(rb)} keys={list(j.keys())[:8] if isinstance(j,dict) else type(j)} -> {fn}")
            except Exception as e:
                log("resp save err:", repr(e)[:150])

    def load_saved(kind):
        out = []
        for fn in sorted(os.listdir(CAP)):
            if fn.startswith("px-") and kind in fn:
                try:
                    out.append(json.load(open(os.path.join(CAP, fn))))
                except Exception:
                    pass
        return out

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=False, args=["--no-sandbox", "--disable-dev-shm-usage",
                                                           "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        for p in proxies[:3]:
            log(f"--- launching browser via proxy {p} ---")
            try:
                ctx = browser.new_context(user_agent=MUA, viewport={"width": 1280, "height": 900},
                                          service_workers="block", proxy={"server": p})
            except Exception as e:
                log("context proxy err:", repr(e)[:200])
                continue
            ctx.on("request", on_req)
            ctx.on("response", on_resp)
            page = ctx.new_page()
            page.on("pageerror", lambda e: log(f"PAGEERROR {str(e)[:250]}"))
            try:
                page.goto("https://pw.eduvibe.cc.cd/", timeout=60000, wait_until="load")
                for i in range(5):
                    page.wait_for_timeout(2500)
                    t = body_text(page)
                    log(f"  home poll{i} ls={ls_keys(page)} text={t[:130]!r}")
                    if "guest" in t.lower():
                        break
                log("  waiting 8s for fp")
                page.wait_for_timeout(8000)
                click_guest(page)
                for i in range(5):
                    page.wait_for_timeout(2500)
                    log(f"  post-guest poll{i} ls={ls_keys(page)}")
                    if ls_keys(page):
                        break
                dump_buttons(page, "post-guest")
                log("  goto infinite:", INF_URL)
                page.goto(INF_URL, timeout=90000, wait_until="load")
                for i in range(10):
                    page.wait_for_timeout(2500)
                    log(f"  inf poll{i} saved.ok={saved['ok']} text={body_text(page)[:220]!r}")
                    if saved["ok"] >= 1:
                        break
                dump_buttons(page, "infinite")
                log("  page text:", body_text(page)[:2500].replace("\n", " | "))
                if saved["ok"] >= 1:
                    # Drive subjects -> chapters -> start-test
                    subj_names = []
                    for d in load_saved("subjects"):
                        for s in ((d.get("data") or {}).get("subjects") or []):
                            subj_names.append(s.get("englishName"))
                    log("  subject names:", subj_names[:8])
                    first_chapter = None
                    if subj_names:
                        try:
                            page.get_by_text(subj_names[0], exact=False).first.click(timeout=8000)
                            log("  clicked subject:", subj_names[0])
                        except Exception as e:
                            log("  subject click err:", repr(e)[:250])
                        for i in range(12):
                            page.wait_for_timeout(2500)
                            log(f"  post-subject poll{i} saved.ok={saved['ok']} text={body_text(page)[:200]!r}")
                            if saved["ok"] >= 2:
                                break
                        dump_buttons(page, "post-subject")
                        log("  page text post-subject:", body_text(page)[:2500].replace("\n", " | "))
                        for d in load_saved("chapters"):
                            chs = d.get("data") or []
                            if chs:
                                first_chapter = chs[0]
                                break
                        log("  first chapter:", (first_chapter or {}).get("englishName"))
                        if first_chapter:
                            cname = first_chapter.get("englishName") or ""
                            try:
                                page.get_by_text(cname, exact=False).first.click(timeout=8000)
                                log("  clicked chapter:", cname)
                            except Exception as e:
                                log("  chapter click err:", repr(e)[:250])
                            page.wait_for_timeout(2000)
                            dump_buttons(page, "post-chapter")
                            log("  page text post-chapter:", body_text(page)[:2500].replace("\n", " | "))
                    for pat in ["start test", "start practice", "next", "^start", "begin", "proceed"]:
                        if saved["ok"] >= 3:
                            break
                        try:
                            loc = page.get_by_role("button", name=re.compile(pat, re.I))
                            if loc.count() > 0:
                                log(f"  clicking /{pat}/ count={loc.count()}")
                                loc.first.click(timeout=8000)
                                log(f"  clicked /{pat}/")
                                page.wait_for_timeout(4000)
                        except Exception as e:
                            log(f"  button {pat} err {repr(e)[:150]}")
                    dump_buttons(page, "post-start")
                    log("  page text post-start:", body_text(page)[:2500].replace("\n", " | "))
                    break
            except Exception as e:
                log(f"  browser proxy {p} error:", repr(e)[:400])
            finally:
                try:
                    ctx.close()
                except Exception:
                    pass
        try:
            browser.close()
        except Exception:
            pass
    open(CAP + "/_browser-sigs.jsonl", "w").write("\n".join(json.dumps(s) for s in sigs))
except Exception as e:
    log("OUTER EXCEPTION:", repr(e)[:600])
    traceback.print_exc()

log("final saved:", saved, "sigs:", len(sigs))
log("DONE")
