import base64, json, os, re, sys, time, uuid

CAP = "eduvibe-capture"
os.makedirs(CAP, exist_ok=True)
BID = "678b4cf5a3a368218a2b16e7"
INF_URL = "https://pw.eduvibe.cc.cd/infinite-practice?batchId=" + BID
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


log("=== fabricated-token browser: capture signed request samples ===")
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
    sig = {k: v[:60] for k, v in hdrs.items() if any(s in k.lower() for s in ("sig", "nonce", "timestamp", "device", "puzzle"))}
    log(f"PEN {req.method} {path[:100]} sig={sig}")
    # fabricate auth responses so the app proceeds to signed API calls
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


with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=False, args=["--no-sandbox", "--disable-dev-shm-usage"])
    ctx = browser.new_context(user_agent=MUA, viewport={"width": 1280, "height": 900})
    ctx.route("**/*", handle_route)
    page = ctx.new_page()
    try:
        log("goto homepage")
        page.goto("https://pw.eduvibe.cc.cd/", timeout=120000, wait_until="domcontentloaded")
        for i in range(8):
            page.wait_for_timeout(3000)
            t = body_text(page)
            log(f"home poll{i} ls={ls_keys(page)} text={t[:160]!r}")
            if "guest" in t.lower() or "bypass" in t.lower() or "instant" in t.lower():
                break
        dump_buttons(page, "homepage")
        clicked = False
        for pat in ["guest", "bypass", "instant"]:
            try:
                loc = page.get_by_role("button", name=re.compile(pat, re.I))
                if loc.count() > 0:
                    loc.first.click(timeout=8000)
                    log(f"clicked by role /{pat}/")
                    clicked = True
                    break
            except Exception as e:
                log(f"role click {pat} err {repr(e)[:150]}")
        if not clicked:
            try:
                page.get_by_text(re.compile("guest", re.I)).first.click(timeout=8000)
                log("clicked guest by text")
                clicked = True
            except Exception as e:
                log("text click err:", repr(e)[:200])
        for i in range(8):
            page.wait_for_timeout(3000)
            keys = ls_keys(page)
            log(f"post-guest poll{i} ls={keys} pen={counts['penpencil']}")
            if keys:
                break
        dump_buttons(page, "post-guest")
        log("goto infinite:", INF_URL)
        page.goto(INF_URL, timeout=120000, wait_until="domcontentloaded")
        for i in range(8):
            page.wait_for_timeout(3000)
            log(f"inf poll{i} ls={ls_keys(page)} pen={counts['penpencil']} subjReq={counts['subjects']} text={body_text(page)[:240]!r}")
            if counts["subjects"] >= 1 and i >= 2:
                break
        dump_buttons(page, "infinite")
        log("page text:", body_text(page)[:1800].replace("\n", " | "))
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

log("penpencil requests:", counts)
log("DONE")
