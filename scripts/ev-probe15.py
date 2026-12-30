import base64, json, os, re, sys, time, uuid, urllib.request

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


log("=== browser v4: penpencil-only routing, no SW, css diagnostics ===")

# urllib check of the css chunk
try:
    req = urllib.request.Request("https://infinite-practice.pw.eduvibe.cc.cd/429.7f09884c.chunk.css", headers={"User-Agent": MUA})
    with urllib.request.build_opener().open(req, timeout=30) as r:
        data = r.read()
        log(f"urllib 429css -> {r.status} ct={r.headers.get('content-type')} len={len(data)} head={data[:80]!r}")
except Exception as e:
    log("urllib 429css err:", repr(e)[:250])

from playwright.sync_api import sync_playwright

samples_path = os.path.join(CAP, "_sig-samples.jsonl")
if os.path.exists(samples_path):
    os.remove(samples_path)
sf = open(samples_path, "a")
counts = {"penpencil": 0, "subjects": 0}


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


def css_resp(r):
    if ".css" in r.url or "429" in r.url:
        try:
            ct = r.headers.get("content-type")
        except Exception:
            ct = "?"
        log(f"CSSRESP {r.status} ct={ct} {r.url[:140]}")


with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=False, args=[
        "--no-sandbox", "--disable-dev-shm-usage",
        "--use-angle=swiftshader", "--enable-unsafe-swiftshader",
    ])
    ctx = browser.new_context(user_agent=MUA, viewport={"width": 1280, "height": 900}, service_workers="block")
    ctx.route("**penpencil.cc.cd**", handle_pen)
    page = ctx.new_page()
    page.on("response", css_resp)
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
        for i in range(6):
            page.wait_for_timeout(3000)
            keys = ls_keys(page)
            log(f"post-guest poll{i} ls={keys} pen={counts['penpencil']}")
            if keys:
                break
        dump_buttons(page, "post-guest")
        log("home text:", body_text(page)[:2500].replace("\n", " | "))
        # try in-app click to Infinite Practice if present
        clicked_inf = False
        try:
            loc = page.get_by_text(re.compile("infinite practice", re.I))
            if loc.count() > 0:
                log(f"found Infinite Practice text elements: {loc.count()}")
                loc.first.scroll_into_view_if_needed(timeout=5000)
                loc.first.click(timeout=8000)
                log("clicked Infinite Practice in-app")
                clicked_inf = True
        except Exception as e:
            log("in-app infinite click err:", repr(e)[:250])
        if not clicked_inf:
            log("goto infinite directly:", INF_URL)
            page.goto(INF_URL, timeout=120000, wait_until="load")
        for i in range(18):
            page.wait_for_timeout(5000)
            t = body_text(page)
            log(f"inf poll{i} pen={counts['penpencil']} subjReq={counts['subjects']} text={t[:200]!r}")
            if counts["subjects"] >= 1:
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
