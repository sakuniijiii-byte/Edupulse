import json, os, re, secrets, sys, time, urllib.request, urllib.error

CAP = "eduvibe-capture"
os.makedirs(CAP, exist_ok=True)
BID = "678b4cf5a3a368218a2b16e7"
INF_URL = "https://pw.eduvibe.cc.cd/infinite-practice?batchId=" + BID
MUA = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"
FP = secrets.token_hex(32)
AUTH = "https://auth.penpencil.cc.cd"
API = "https://api.penpencil.cc.cd"
KNOWN = ["http://161.248.176.17:8080", "http://103.97.46.10:8080",
         "http://103.122.60.241:8080", "http://103.48.70.200:82",
         "http://103.135.189.2:83", "http://157.20.229.225:8080"]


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


def http_call(proxy, method, url, headers=None, body=None, timeout=45):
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
        return -1, {}, repr(e).encode()[:200], None


def forward(method, url, headers, body_bytes):
    hs = {k: v for k, v in (headers or {}).items() if k.lower() not in ("host", "content-length", "accept-encoding")}
    for p in KNOWN:
        for _ in range(2):
            st, rh, rb, used = http_call(p, method, url, hs, body_bytes, 50)
            if st > 0 and not rb.startswith(b"<!DOCTYPE"):
                return st, rh, rb, used
    return -1, {}, b"", None


log("=== browser signs + proxy forwards ===")
from playwright.sync_api import sync_playwright

samples_path = os.path.join(CAP, "_sig-samples.jsonl")
if os.path.exists(samples_path):
    os.remove(samples_path)
sf = open(samples_path, "a")
saved = {"n": 0}
counts = {"penpencil": 0, "subjects": 0, "chapters": 0, "start": 0, "submitq": 0, "submit": 0, "solution": 0}


def save_body(path, body_bytes):
    try:
        text = body_bytes.decode("utf-8", "ignore")
    except Exception:
        return
    j = None
    try:
        j = json.loads(text)
    except Exception:
        return
    if not isinstance(j, dict):
        return
    saved["n"] += 1
    name = re.sub(r'[^A-Za-z0-9._-]+', '_', path)[:80].strip("_") or "resp"
    fn = os.path.join(CAP, f"browser-{saved['n']:02d}-{name}.json")
    open(fn, "wb").write(body_bytes)
    log(f"  SAVED {fn} len={len(body_bytes)} keys={list(j.keys())[:6]}")
    return j


def handle_pen(route):
    req = route.request
    url = req.url
    counts["penpencil"] += 1
    path = url.split("penpencil.cc.cd")[-1]
    hdrs = req.headers or {}
    interesting = {}
    for k, v in hdrs.items():
        lk = k.lower()
        if lk == "authorization":
            interesting[k] = f"<len={len(v)}>"
        elif lk == "cookie":
            names = [c.split("=")[0].strip() for c in v.split(";") if c.strip()]
            interesting[k] = f"<cookies={names}>"
        else:
            interesting[k] = v
    body_preview = ""
    try:
        body_preview = (req.post_data or "")[:3000]
    except Exception:
        pass
    for key, needle in [("subjects", "subjects"), ("chapters", "chapters"), ("start", "start-test"),
                        ("submitq", "submit-question"), ("submit", "submit-test"), ("solution", "test-solution")]:
        if needle in url:
            counts[key] += 1
    sig = {k: v[:70] for k, v in hdrs.items() if any(s in k.lower() for s in ("sig", "nonce", "timestamp", "device", "puzzle"))}
    sf.write(json.dumps({"method": req.method, "url": url, "headers": interesting, "body": body_preview}) + "\n")
    sf.flush()
    log(f"FWD {req.method} {path[:110]} sig={sig}")
    body_bytes = None
    if req.method != "GET":
        try:
            body_bytes = req.post_data_buffer
        except Exception:
            pass
    st, rh, rb, used = forward(req.method, url, hdrs, body_bytes)
    log(f"  -> {st} len={len(rb)} via={used}")
    if st == -1:
        route.abort()
        return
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
        btns = page.evaluate("""() => Array.from(document.querySelectorAll('button, a')).slice(0,100).map(e => (e.innerText||e.textContent||'').trim().slice(0,80)).filter(Boolean)""")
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
        if fn.startswith("browser-") and kind in fn:
            try:
                out.append(json.load(open(os.path.join(CAP, fn))))
            except Exception:
                pass
    return out


with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=False, args=["--no-sandbox", "--disable-dev-shm-usage",
                                                       "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    ctx = browser.new_context(user_agent=MUA, viewport={"width": 1280, "height": 900}, service_workers="block")
    ctx.route("**penpencil.cc.cd**", handle_pen)
    page = ctx.new_page()
    page.on("pageerror", lambda e: log(f"PAGEERROR {str(e)[:250]}"))
    try:
        log("goto homepage")
        page.goto("https://pw.eduvibe.cc.cd/", timeout=120000, wait_until="load")
        for i in range(6):
            page.wait_for_timeout(3000)
            t = body_text(page)
            log(f"home poll{i} ls={ls_keys(page)} text={t[:140]!r}")
            if "guest" in t.lower():
                break
        log("waiting 10s for fp precompute")
        page.wait_for_timeout(10000)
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
        for i in range(15):
            page.wait_for_timeout(4000)
            log(f"inf poll{i} pen={counts['penpencil']} subj={counts['subjects']} saved={saved['n']} text={body_text(page)[:200]!r}")
            if counts["subjects"] >= 1 and saved["n"] >= 1:
                break
        dump_buttons(page, "infinite")
        log("page text:", body_text(page)[:2500].replace("\n", " | "))

        subj_names = []
        for d in load_saved("subjects"):
            for s in ((d.get("data") or {}).get("subjects") or []):
                subj_names.append(s.get("englishName"))
        log("subject names:", subj_names[:8])
        first_chapter = None
        if subj_names:
            try:
                page.get_by_text(subj_names[0], exact=False).first.click(timeout=8000)
                log("clicked subject:", subj_names[0])
            except Exception as e:
                log("subject click err:", repr(e)[:250])
            for i in range(12):
                page.wait_for_timeout(3000)
                log(f"post-subject poll{i} chapters={counts['chapters']} saved={saved['n']} text={body_text(page)[:200]!r}")
                if counts["chapters"] >= 1 and saved["n"] >= 2:
                    break
            dump_buttons(page, "post-subject")
            log("page text post-subject:", body_text(page)[:2500].replace("\n", " | "))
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
                page.wait_for_timeout(3000)
                dump_buttons(page, "post-chapter-click")
                log("page text post-chapter:", body_text(page)[:2500].replace("\n", " | "))
        for pat in ["start test", "start practice", "next", "^start", "begin", "proceed"]:
            if counts["start"] >= 1:
                break
            try:
                loc = page.get_by_role("button", name=re.compile(pat, re.I))
                if loc.count() > 0:
                    log(f"clicking button /{pat}/ count={loc.count()}")
                    loc.first.click(timeout=8000)
                    log(f"clicked /{pat}/")
                    page.wait_for_timeout(5000)
            except Exception as e:
                log(f"button {pat} err {repr(e)[:150]}")
        for i in range(8):
            page.wait_for_timeout(3000)
            log(f"post-start poll{i} start={counts['start']} saved={saved['n']} text={body_text(page)[:300]!r}")
            if counts["start"] >= 1 and saved["n"] >= 3:
                break
        dump_buttons(page, "post-start")
        log("page text post-start:", body_text(page)[:2500].replace("\n", " | "))
        starts = load_saved("start-test")
        if starts:
            qs = ((starts[0].get("data") or {}).get("questions") or [])
            log("start-test questions:", len(qs))
            if qs:
                q0 = qs[0]
                log("q0 keys:", list(q0.keys())[:30])
                opts = q0.get("options") or []
                opt_text = ""
                if opts:
                    raw = str(opts[0].get("text") or opts[0].get("content") or "")
                    opt_text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw)).strip()[:40]
                log("q0 opt0 text:", opt_text)
                if opt_text:
                    try:
                        page.get_by_text(opt_text[:25], exact=False).first.click(timeout=8000)
                        log("clicked option0")
                    except Exception as e:
                        log("option click err:", repr(e)[:250])
                    page.wait_for_timeout(3000)
                    dump_buttons(page, "post-option")
                    for pat in ["submit", "next", "save"]:
                        try:
                            loc = page.get_by_role("button", name=re.compile(pat, re.I))
                            if loc.count() > 0:
                                loc.first.click(timeout=8000)
                                log(f"clicked post-option /{pat}/")
                                break
                        except Exception as e:
                            log(f"post-option button {pat} err {repr(e)[:150]}")
                    for i in range(8):
                        page.wait_for_timeout(3000)
                        log(f"post-submit-q poll{i} submitq={counts['submitq']} saved={saved['n']} text={body_text(page)[:250]!r}")
                        if counts["submitq"] >= 1:
                            break
    except Exception as e:
        log("browser exception:", repr(e)[:600])
    finally:
        try:
            sf.close()
        except Exception:
            pass
        try:
            browser.close()
        except Exception:
            pass

log("counts:", counts, "saved:", saved["n"])
log("DONE")
