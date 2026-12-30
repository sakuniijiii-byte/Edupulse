import base64, json, os, re, sys, time, uuid

CAP = "eduvibe-capture"
os.makedirs(CAP, exist_ok=True)
BID = "678b4cf5a3a368218a2b16e7"
INF_URL = "https://pw.eduvibe.cc.cd/infinite-practice?batchId=" + BID
STANDALONE_INF = "https://infinite-practice.pw.eduvibe.cc.cd/infinite-practice?batchId=" + BID
MUA = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"


def log(*a):
    print(*a)
    sys.stdout.flush()


def b64u(obj):
    raw = json.dumps(obj, separators=(",", ":")).encode()
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()


def fake_token():
    now = int(time.time())
    header = {"alg": "HS256", "typ": "JWT"}
    payload = {
        "id": -1, "name": "Guest", "email": "guest@eduvibe.cc.cd",
        "tv": 0, "jti": uuid.uuid4().hex, "ctx": {},
        "iat": now, "exp": now + 6 * 3600,
    }
    return b64u(header) + "." + b64u(payload) + "." + "x" * 43


def bypass_body():
    return json.dumps({
        "success": True,
        "message": "Guest login successful",
        "Auth Token": fake_token(),
        "Auth Refresh Token": uuid.uuid4().hex + uuid.uuid4().hex,
        "user": {"id": -1, "name": "Guest", "email": "guest@eduvibe.cc.cd"},
    }).encode()


log("=== browser v3: standalone sub-app + patient host-app load ===")
from playwright.sync_api import sync_playwright

BLOCK = ["fonts.googleapis.com", "www.googletagmanager.com", "www.clarity.ms",
         "static.cloudflareinsights.com", "google-analytics.com", "connect.facebook.net"]

samples_path = os.path.join(CAP, "_sig-samples.jsonl")
if os.path.exists(samples_path):
    os.remove(samples_path)
sf = open(samples_path, "a")
counts = {"penpencil": 0, "subjects": 0}


def handle_route(route):
    req = route.request
    url = req.url
    if any(b in url for b in BLOCK):
        route.abort()
        return
    if "penpencil.cc.cd" not in url:
        route.continue_()
        return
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
        body_preview = (req.post_data or "")[:2000]
    except Exception:
        pass
    if "subjects" in url:
        counts["subjects"] += 1
    sample = {"method": req.method, "url": url, "headers": interesting, "body": body_preview}
    sf.write(json.dumps(sample) + "\n")
    sf.flush()
    sig = {k: v[:70] for k, v in hdrs.items() if any(s in k.lower() for s in ("sig", "nonce", "timestamp", "device", "puzzle"))}
    log(f"PEN {req.method} {path[:100]} sig={sig}")
    try:
        if path.rstrip("/").endswith("/bypass") or "refresh" in path:
            log("  fulfill fabricated bypass/refresh")
            route.fulfill(status=200, content_type="application/json", body=bypass_body())
        elif "/count" in path:
            route.fulfill(status=200, content_type="application/json",
                          body=json.dumps({"success": True, "data": {"count": 99999}}).encode())
        elif path.rstrip("/").endswith("/me"):
            route.fulfill(status=200, content_type="application/json",
                          body=json.dumps({"success": True, "data": {"id": -1, "name": "Guest", "email": "guest@eduvibe.cc.cd"}}).encode())
        else:
            route.abort()
    except Exception as e:
        log("  route err:", repr(e)[:200])
        try:
            route.abort()
        except Exception:
            pass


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


def wait_subjects(page, label, max_polls=18, reload_at=None):
    for i in range(max_polls):
        page.wait_for_timeout(5000)
        t = body_text(page)
        log(f"{label} poll{i} pen={counts['penpencil']} subjReq={counts['subjects']} text={t[:180]!r}")
        if counts["subjects"] >= 1:
            return True
        if reload_at is not None and i == reload_at:
            log(f"{label}: reloading once...")
            try:
                page.reload(timeout=90000, wait_until="load")
            except Exception as e:
                log("reload err:", repr(e)[:160])
    return counts["subjects"] >= 1


with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=False, args=[
        "--no-sandbox", "--disable-dev-shm-usage",
        "--use-angle=swiftshader", "--enable-unsafe-swiftshader",
    ])
    # Phase A: standalone sub-app
    log("=== Phase A standalone sub-app ===")
    ctxA = browser.new_context(user_agent=MUA, viewport={"width": 1280, "height": 900})
    ctxA.route("**/*", handle_route)
    pageA = ctxA.new_page()
    pageA.on("requestfailed", lambda r: log(f"A-REQFAILED {r.method} {r.url[:150]} err={r.failure}") if "infinite-practice.pw" in r.url or "429" in r.url else None)
    pageA.on("response", lambda r: log(f"A-RESP {r.status} {r.url[:150]}") if ("remoteEntry" in r.url or ".css" in r.url or "429" in r.url) else None)
    try:
        pageA.goto("https://infinite-practice.pw.eduvibe.cc.cd/", timeout=120000, wait_until="load")
        for i in range(4):
            pageA.wait_for_timeout(3000)
            t = body_text(pageA)
            log(f"A home poll{i} ls={ls_keys(pageA)} text={t[:200]!r}")
            if "guest" in t.lower() or "sign" in t.lower() or "login" in t.lower():
                break
        dump_buttons(pageA, "A-home")
        if click_guest(pageA):
            for i in range(6):
                pageA.wait_for_timeout(3000)
                log(f"A post-guest poll{i} ls={ls_keys(pageA)} pen={counts['penpencil']}")
                if ls_keys(pageA):
                    break
        log("A goto standalone infinite:", STANDALONE_INF)
        pageA.goto(STANDALONE_INF, timeout=120000, wait_until="load")
        wait_subjects(pageA, "A-inf", max_polls=12)
        dump_buttons(pageA, "A-infinite")
        log("A page text:", body_text(pageA)[:1200].replace("\n", " | "))
    except Exception as e:
        log("Phase A exception:", repr(e)[:500])
    try:
        ctxA.close()
    except Exception:
        pass

    # Phase B: host app, patient load
    if counts["subjects"] < 1:
        log("=== Phase B host app ===")
        ctx = browser.new_context(user_agent=MUA, viewport={"width": 1280, "height": 900})
        ctx.route("**/*", handle_route)
        page = ctx.new_page()
        page.on("requestfailed", lambda r: log(f"B-REQFAILED {r.method} {r.url[:150]} err={r.failure}") if ("remoteEntry" in r.url or "429" in r.url or ".css" in r.url) else None)
        page.on("response", lambda r: log(f"B-RESP {r.status} {r.url[:150]}") if ("remoteEntry" in r.url or ".css" in r.url or "429" in r.url) else None)
        page.on("pageerror", lambda e: log(f"B-PAGEERROR {str(e)[:250]}"))
        try:
            log("B goto homepage")
            page.goto("https://pw.eduvibe.cc.cd/", timeout=120000, wait_until="load")
            for i in range(6):
                page.wait_for_timeout(3000)
                t = body_text(page)
                log(f"B home poll{i} ls={ls_keys(page)} text={t[:140]!r}")
                if "guest" in t.lower():
                    break
            log("B waiting 10s for fp precompute")
            page.wait_for_timeout(10000)
            click_guest(page)
            for i in range(6):
                page.wait_for_timeout(3000)
                keys = ls_keys(page)
                log(f"B post-guest poll{i} ls={keys} pen={counts['penpencil']}")
                if keys:
                    break
            dump_buttons(page, "B-post-guest")
            log("B goto infinite (single, patient):", INF_URL)
            page.goto(INF_URL, timeout=120000, wait_until="load")
            wait_subjects(page, "B-inf", max_polls=16, reload_at=9)
            dump_buttons(page, "B-infinite")
            log("B page text:", body_text(page)[:1500].replace("\n", " | "))
        except Exception as e:
            log("Phase B exception:", repr(e)[:500])
        try:
            ctx.close()
        except Exception:
            pass

    try:
        sf.close()
    except Exception:
        pass
    try:
        browser.close()
    except Exception:
        pass

log("penpencil requests:", counts)
log("DONE")
