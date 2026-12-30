import json, os, re, sys, urllib.parse, urllib.request, urllib.error
from playwright.sync_api import sync_playwright

URL = "https://pw.eduvibe.cc.cd/infinite-practice?batchId=678b4cf5a3a368218a2b16e7"
CAPDIR = "eduvibe-capture"
os.makedirs(CAPDIR, exist_ok=True)

captures = []
seq = [0]
captured_fp = {}


def slug(s, n=60):
    return re.sub(r"[^A-Za-z0-9._-]+", "-", s)[:n].strip("-") or "x"


def summarize(j):
    if isinstance(j, dict):
        keys = list(j.keys())[:20]
        data = j.get("data")
        extra = ""
        if isinstance(data, dict):
            extra = f" dataKeys={list(data.keys())[:20]}"
            for k in ("subjects", "chapters", "questions", "questionsResponses"):
                if isinstance(data.get(k), list):
                    extra += f" {k}={len(data[k])}"
        elif isinstance(data, list):
            extra += f" dataList={len(data)}"
        return f"keys={keys}{extra}"
    if isinstance(j, list):
        return f"list={len(j)}"
    return type(j).__name__


def on_response(resp):
    try:
        url = resp.url
        path = urllib.parse.urlparse(url).path
        if "penpencil" not in url and "infinite-practice" not in path and "/auth" not in path and "login" not in path and "bypass" not in path:
            return
        method = resp.request.method
        entry = {"method": method, "path": path, "status": resp.status, "json": None}
        ctype = (resp.headers.get("content-type") or "")
        if "json" in ctype:
            try:
                body = resp.text()
                j = json.loads(body)
                if "/infinite-practice/" in path:
                    seq[0] += 1
                    fn = os.path.join(CAPDIR, f"{seq[0]:03d}_{slug(method)}_{slug(path.strip('/'))}.json")
                    with open(fn, "w") as f:
                        f.write(body)
                    entry["json"] = j
                    entry["file"] = fn
                else:
                    entry["json_keys_only"] = list(j.keys())[:20] if isinstance(j, dict) else type(j).__name__
                    if isinstance(j, dict) and isinstance(j.get("data"), dict):
                        entry["json_keys_only"] += ["data:" + k for k in list(j["data"].keys())[:20]]
            except Exception as e:
                entry["err"] = repr(e)[:120]
        captures.append(entry)
        print(f"RESP {method} {resp.status} {path} :: {summarize(entry.get('json')) if entry.get('json') is not None else entry.get('json_keys_only','')}")
        sys.stdout.flush()
    except Exception as e:
        print("RESP-HANDLER-ERR", repr(e)[:160]); sys.stdout.flush()


def on_request(req):
    try:
        url = req.url
        if "penpencil" in url:
            path = urllib.parse.urlparse(url).path
            print(f"REQ {req.method} {path} headers={sorted([h.lower() for h in req.headers.keys()])}")
            fp = req.headers.get("x-device-fp") or req.headers.get("X-Device-Fp")
            if fp:
                captured_fp["value"] = fp
                captured_fp["path"] = path
                segs = fp.split(".")
                meta = []
                for sg in segs:
                    kind = "hex" if re.fullmatch(r"[0-9a-fA-F]+", sg or "x") else "b64/other"
                    meta.append(f"len={len(sg)},{kind}")
                print(f"FP-META totalLen={len(fp)} segments={meta}")
            sys.stdout.flush()
    except Exception:
        pass


def body_text(page):
    try:
        return page.evaluate("() => document.body ? document.body.innerText : ''") or ""
    except Exception:
        return ""


def dump(page, label):
    print(f"\n===== DUMP {label} url={page.url}")
    txt = body_text(page)
    print("TEXT:", txt[:3500].replace("\n\n", "\n"))
    try:
        btns = page.evaluate("""() => Array.from(document.querySelectorAll('button,a,[role=button]')).slice(0,80).map(e => ({t:(e.innerText||e.textContent||'').trim().slice(0,90), c:(e.className||'').toString().slice(0,70)}))""")
        for b in btns:
            if b.get("t"):
                print("BTN:", b)
    except Exception as e:
        print("BTN-ERR", repr(e)[:200])
    try:
        keys = page.evaluate("() => Object.keys(localStorage)")
        print("LOCALSTORAGE KEYS:", keys)
    except Exception as e:
        print("LS-ERR", repr(e)[:200])
    try:
        skeys = page.evaluate("() => Object.keys(sessionStorage)")
        print("SESSIONSTORAGE KEYS:", skeys)
    except Exception as e:
        print("SS-ERR", repr(e)[:200])
    try:
        cks = page.context.cookies()
        print("COOKIES:", [(c.get("name"), c.get("domain"), len(c.get("value") or "")) for c in cks][:30])
    except Exception as e:
        print("COOKIE-ERR", repr(e)[:200])
    sys.stdout.flush()


def try_click(page, pattern, label, timeout=6000):
    print(f"--- try_click {label} pattern={pattern!r}")
    try:
        loc = page.get_by_text(re.compile(pattern, re.I)).first
        loc.click(timeout=timeout)
        print(f"clicked {label}")
        return True
    except Exception as e:
        print(f"click {label} failed:", repr(e)[:200])
        return False


hit_count = [0]


def proxy_route(route):
    try:
        req = route.request
        url = req.url
        path = urllib.parse.urlparse(url).path
        if "penpencil" not in url:
            hit_count[0] += 1
            if hit_count[0] <= 250:
                print(f"ROUTE-HIT {req.method} {urllib.parse.urlparse(url).netloc}{path}")
                sys.stdout.flush()
            route.continue_()
            return
        print(f"ROUTE-HIT-PENPENCIL {req.method} {path}")
        sys.stdout.flush()
        keep = ("origin", "content-type", "authorization", "x-device-fp")
        headers = {k: v for k, v in req.headers.items() if k.lower() in keep}
        headers["User-Agent"] = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"
        headers["Referer"] = "https://pw.eduvibe.cc.cd/"
        data = req.post_data_buffer if req.method not in ("GET", "HEAD") else None
        r = urllib.request.Request(url, data=data, headers=headers, method=req.method)
        try:
            with urllib.request.urlopen(r, timeout=40) as resp:
                body = resp.read()
                status = resp.status
                rh = {k: v for k, v in resp.headers.items() if k.lower() not in ("content-length", "transfer-encoding", "connection")}
        except urllib.error.HTTPError as e:
            body = e.read()
            status = e.code
            rh = {k: v for k, v in (e.headers.items() if e.headers else []) if k.lower() not in ("content-length", "transfer-encoding", "connection")}
        except Exception as e:
            print(f"PROXY-ERR {req.method} {path}: {e!r}")
            sys.stdout.flush()
            route.abort()
            return
        print(f"PROXY {req.method} {status} {path} bytes={len(body)}")
        if status >= 400:
            print("PROXY-ERRBODY:", body[:300].decode("utf-8", "ignore").replace("\n", " "))
        sys.stdout.flush()
        route.fulfill(status=status, headers=rh, body=body)
    except Exception as e:
        print("ROUTE-HANDLER-EXC", repr(e)[:400])
        sys.stdout.flush()
        try:
            route.continue_()
        except Exception:
            pass


with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=False,
        args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-blink-features=AutomationControlled"],
    )
    ctx = browser.new_context(
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
        viewport={"width": 1366, "height": 768},
        locale="en-IN",
        timezone_id="Asia/Kolkata",
    )
    ctx.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined});")
    page = ctx.new_page()
    try:
        from playwright_stealth import Stealth
        Stealth().apply_stealth_sync(page)
        print("stealth applied")
    except Exception as e:
        print("stealth unavailable:", repr(e)[:200])
    def blocker(route):
        u = route.request.url
        p = urllib.parse.urlparse(u)
        if any(h in p.netloc for h in ("google-analytics", "clarity", "googletagmanager", "gstatic", "cloudflareinsights", "fonts.googleapis")) or p.path.endswith((".woff2", ".png", ".jpg", ".jpeg", ".svg", ".gif")):
            route.abort()
            return
        route.continue_()

    ctx.route("**/*", blocker)
    page.on("response", on_response)
    page.on("request", on_request)
    page.on("requestfailed", lambda r: print(f"REQFAILED {r.method} {urllib.parse.urlparse(r.url).path} err={r.failure}") or sys.stdout.flush())
    page.on("console", lambda m: print(f"CONSOLE {m.type}: {m.text[:250]}") or sys.stdout.flush())
    page.on("pageerror", lambda e: print("PAGEERROR:", str(e)[:300]))
    print("pre-visit penpencil /count")
    try:
        page.goto("https://api.penpencil.cc.cd/count", timeout=30000, wait_until="domcontentloaded")
        print("penpencil pre-visit ok, title:", page.title())
    except Exception as e:
        print("penpencil pre-visit failed:", repr(e)[:250])
    print("goto", URL)
    page.goto(URL, timeout=90000, wait_until="domcontentloaded")
    # wait out Cloudflare challenge if present
    for i in range(18):
        page.wait_for_timeout(5000)
        t = body_text(page)
        print(f"poll{i} challenge={'security verification' in t.lower()} textlen={len(t)} title={page.title()}")
        sys.stdout.flush()
        if t and "security verification" not in t.lower():
            break
    dump(page, "initial (post-challenge)")

    clicked = False
    try:
        page.get_by_role("button", name=re.compile(r"guest access", re.I)).first.click(timeout=8000)
        print("clicked Guest Access button by role")
        clicked = True
    except Exception as e:
        print("role guest click failed:", repr(e)[:250])
    if not clicked:
        try_click(page, r"^Guest Access \(Bypass\)$", "guest exact")
    for i in range(10):
        page.wait_for_timeout(4000)
        try:
            keys = page.evaluate("() => Object.keys(localStorage)")
        except Exception:
            keys = []
        t = body_text(page)
        print(f"post-guest poll{i} lsKeys={keys} textStart={t[:160]!r}")
        sys.stdout.flush()
        if keys:
            break
    dump(page, "after guest click")

    subjects = []
    for c in captures:
        j = c.get("json") or {}
        if isinstance(j, dict) and isinstance(j.get("data"), dict) and isinstance(j["data"].get("subjects"), list):
            subjects = j["data"]["subjects"]
            print("SUBJECTS:", json.dumps(subjects)[:2500])
    if subjects:
        first = subjects[0]
        name = first.get("englishName") or first.get("name") or ""
        print("CLICK SUBJECT:", name, first.get("subjectId"))
        if name:
            try_click(page, "^" + re.escape(name) + "$", "subject exact")
            page.wait_for_timeout(8000)
            dump(page, "after subject click")
            for c in captures:
                j = c.get("json") or {}
                if isinstance(j, dict) and isinstance(j.get("data"), list) and "chapters" in c.get("path", ""):
                    print("CHAPTERS count:", len(j["data"]))
                    print("CHAPTERS sample:", json.dumps(j["data"][:3])[:2500])
    page.wait_for_timeout(2000)
    browser.close()

print("\n===== DIRECT PYTHON MATRIX (post-browser) =====")


def find_tokens(obj, path=""):
    out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, str) and "token" in k.lower() and len(v) > 20:
                out.append((path + "/" + k, v))
            out += find_tokens(v, path + "/" + str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj[:5]):
            out += find_tokens(v, path + f"[{i}]")
    return out


def direct(method, url, body=None, extra=None):
    h = {"User-Agent": "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36",
         "Origin": "https://pw.eduvibe.cc.cd", "Referer": "https://pw.eduvibe.cc.cd/"}
    data = None
    if body is not None:
        data = json.dumps(body).encode(); h["Content-Type"] = "application/json"
    if extra: h.update(extra)
    r = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(r, timeout=30) as resp:
            return resp.status, resp.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "ignore")
    except Exception as e:
        return -1, repr(e)


fp_replay = captured_fp.get("value")
print("captured fp present:", bool(fp_replay), "from path:", captured_fp.get("path"))
if fp_replay:
    st, b = direct("POST", "https://api.penpencil.cc.cd/bypass", {}, {"x-device-fp": fp_replay})
    print("FP-REPLAY bypass ->", st, b[:300].replace("\n", " "))
    if st == 200:
        try:
            toks = find_tokens(json.loads(b))
            for p, v in toks:
                print(f"  token field {p} len={len(v)}")
            if toks:
                toks.sort(key=lambda x: (0 if "access" in x[0].lower() else 1, x[0]))
                tok = toks[0][1]
                st2, b2 = direct("GET", "https://api.penpencil.cc.cd/infinite-practice/subjects?batchId=678b4cf5a3a368218a2b16e7", None, {"Authorization": "Bearer " + tok, "x-device-fp": fp_replay})
                print("FP-REPLAY subjects ->", st2, b2[:400].replace("\n", " "))
                if st2 == 200:
                    with open(os.path.join(CAPDIR, "direct-subjects.json"), "w") as f:
                        f.write(b2)
                    jj = json.loads(b2)
                    subs = (jj.get("data") or {}).get("subjects") or []
                    for sb in subs:
                        print("  SUBJECT:", sb.get("subjectId"), sb.get("englishName"))
                    if subs:
                        sid = subs[0].get("subjectId")
                        st3, b3 = direct("GET", f"https://api.penpencil.cc.cd/infinite-practice/chapters?batchId=678b4cf5a3a368218a2b16e7&subjectId={sid}", None, {"Authorization": "Bearer " + tok, "x-device-fp": fp_replay})
                        print("FP-REPLAY chapters ->", st3, b3[:300].replace("\n", " "))
                        if st3 == 200:
                            with open(os.path.join(CAPDIR, "direct-chapters.json"), "w") as f:
                                f.write(b3)
        except Exception as e:
            print("FP-REPLAY parse err:", repr(e)[:300])
import subprocess as _sp
for label, args in [
    ("curl4-count", ["curl", "-4", "-sS", "-m", "20", "-w", "\nHTTP%{http_code}", "-H", "Origin: https://pw.eduvibe.cc.cd", "-A", "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 Chrome/126.0.0.0 Mobile Safari/537.36", "https://api.penpencil.cc.cd/count"]),
    ("curl6-count", ["curl", "-6", "-sS", "-m", "20", "-w", "\nHTTP%{http_code}", "-H", "Origin: https://pw.eduvibe.cc.cd", "-A", "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 Chrome/126.0.0.0 Mobile Safari/537.36", "https://api.penpencil.cc.cd/count"]),
]:
    try:
        r = _sp.run(args, capture_output=True, text=True, timeout=40)
        print(label, "exit", r.returncode, (r.stdout or "")[:250].replace("\n", " "), "err:", (r.stderr or "")[:200].replace("\n", " "))
    except Exception as e:
        print(label, "EXC", repr(e)[:200])
def direct(method, url, body=None, extra=None):
    h = {"User-Agent": "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36",
         "Origin": "https://pw.eduvibe.cc.cd", "Referer": "https://pw.eduvibe.cc.cd/"}
    data = None
    if body is not None:
        data = json.dumps(body).encode(); h["Content-Type"] = "application/json"
    if extra: h.update(extra)
    r = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(r, timeout=30) as resp:
            return resp.status, resp.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "ignore")
    except Exception as e:
        return -1, repr(e)

for label, method, url, body in [
    ("bypass-nofp", "POST", "https://api.penpencil.cc.cd/bypass", {}),
    ("count", "GET", "https://api.penpencil.cc.cd/count", None),
]:
    st, b = direct(method, url, body)
    print(label, st, b[:220].replace("\n", " "))

print("\n===== CAPTURE SUMMARY =====")
for c in captures:
    print(c.get("method"), c.get("status"), c.get("path"), "file=" + str(c.get("file", "")))
print("DONE")
