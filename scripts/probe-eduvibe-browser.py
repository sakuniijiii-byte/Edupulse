import json, os, re, secrets, sys, urllib.parse
from playwright.sync_api import sync_playwright
from curl_cffi import requests as creq

HOME = "https://pw.eduvibe.cc.cd/"
INFINITE = "https://pw.eduvibe.cc.cd/infinite-practice?batchId=678b4cf5a3a368218a2b16e7"
BID = "678b4cf5a3a368218a2b16e7"
CAPDIR = "eduvibe-capture"
os.makedirs(CAPDIR, exist_ok=True)

captures = []
seq = [0]
captured_fp = {}
cookie_holder = {}
session = creq.Session(impersonate="chrome124")


def slug(s, n=60):
    return re.sub(r"[^A-Za-z0-9._-]+", "-", s)[:n].strip("-") or "x"


def summarize(j):
    if isinstance(j, dict):
        s = f"keys={list(j.keys())[:18]}"
        d = j.get("data")
        if isinstance(d, dict):
            s += f" dataKeys={list(d.keys())[:18]}"
            for k in ("subjects", "chapters", "questions", "questionsResponses"):
                if isinstance(d.get(k), list):
                    s += f" {k}={len(d[k])}"
        elif isinstance(d, list):
            s += f" dataList={len(d)}"
        return s
    if isinstance(j, list):
        return f"list={len(j)}"
    return type(j).__name__


def on_response(resp):
    try:
        url = resp.url
        path = urllib.parse.urlparse(url).path
        if "penpencil" not in url and "infinite-practice" not in path and "bypass" not in path:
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
                    entry["json_keys_only"] = list(j.keys())[:18] if isinstance(j, dict) else type(j).__name__
                    if isinstance(j, dict) and isinstance(j.get("data"), dict):
                        entry["json_keys_only"] += ["data:" + k for k in list(j["data"].keys())[:18]]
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
            fp = req.headers.get("x-device-fp")
            if fp:
                captured_fp["value"] = fp
                print(f"FP captured len={len(fp)}")
            sys.stdout.flush()
    except Exception:
        pass


def route_handler(route):
    try:
        req = route.request
        url = req.url
        p = urllib.parse.urlparse(url)
        if "penpencil.cc.cd" in p.netloc:
            headers = {}
            for k in ("authorization", "content-type", "x-device-fp", "origin", "referer"):
                if k in req.headers:
                    headers[k] = req.headers[k]
            if cookie_holder.get("s"):
                headers["cookie"] = cookie_holder["s"]
            data = req.post_data_buffer if req.method not in ("GET", "HEAD") else None
            try:
                r = session.request(req.method, url, data=data, headers=headers, timeout=40)
                body = r.content
                rh = {k: v for k, v in r.headers.items() if k.lower() not in ("content-length", "transfer-encoding", "connection", "content-encoding")}
                print(f"PROXY {req.method} {r.status_code} {p.path} bytes={len(body)} ct={r.headers.get('content-type')}")
                if r.status_code >= 400:
                    print("PROXY-ERRBODY:", body[:260].decode("utf-8", "ignore").replace("\n", " "))
                sys.stdout.flush()
                route.fulfill(status=r.status_code, headers=rh, body=body)
            except Exception as e:
                print(f"PROXY-ERR {req.method} {p.path}: {e!r}")
                sys.stdout.flush()
                route.abort()
            return
        if any(h in p.netloc for h in ("google-analytics", "clarity", "googletagmanager", "gstatic", "cloudflareinsights", "fonts.googleapis")) or p.path.endswith((".woff2", ".png", ".jpg", ".jpeg", ".svg", ".gif")):
            route.abort()
            return
        route.continue_()
    except Exception as e:
        print("ROUTE-EXC", repr(e)[:300]); sys.stdout.flush()
        try:
            route.continue_()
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
    print("TEXT:", txt[:2200].replace("\n\n", "\n"))
    try:
        btns = page.evaluate("""() => Array.from(document.querySelectorAll('button,a,[role=button]')).slice(0,60).map(e => (e.innerText||e.textContent||'').trim().slice(0,80))""")
        print("BUTTONS:", [b for b in btns if b])
    except Exception as e:
        print("BTN-ERR", repr(e)[:160])
    try:
        print("LS KEYS:", page.evaluate("() => Object.keys(localStorage)"))
    except Exception:
        pass
    try:
        cks = page.context.cookies()
        print("COOKIES:", [(c.get("name"), c.get("domain"), len(c.get("value") or "")) for c in cks][:20])
    except Exception:
        pass
    sys.stdout.flush()


def wait_cf(page, label):
    for i in range(16):
        page.wait_for_timeout(5000)
        t = body_text(page)
        chal = "security verification" in t.lower()
        print(f"[{label}] poll{i} challenge={chal} len={len(t)} title={page.title()}")
        sys.stdout.flush()
        if t and not chal:
            return True
    return False


def ls_keys(page):
    try:
        return page.evaluate("() => Object.keys(localStorage)")
    except Exception:
        return []


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-blink-features=AutomationControlled"])
    ctx = browser.new_context(
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
        viewport={"width": 1366, "height": 768},
        locale="en-IN",
        timezone_id="Asia/Kolkata",
    )
    ctx.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined});")
    ctx.route("**/*", route_handler)
    page = ctx.new_page()
    try:
        from playwright_stealth import Stealth
        Stealth().apply_stealth_sync(page)
        print("stealth applied")
    except Exception as e:
        print("stealth unavailable:", repr(e)[:160])
    page.on("response", on_response)
    page.on("request", on_request)
    page.on("requestfailed", lambda r: print(f"REQFAILED {r.method} {urllib.parse.urlparse(r.url).netloc}{urllib.parse.urlparse(r.url).path} err={r.failure}") or sys.stdout.flush())
    page.on("pageerror", lambda e: print("PAGEERROR:", str(e)[:250]))

    def refresh_pen_cookies(label):
        try:
            cks = page.context.cookies()
            pen = [c for c in cks if "penpencil.cc.cd" in (c.get("domain") or "")]
            cookie_holder["s"] = "; ".join(f"{c['name']}={c['value']}" for c in pen)
            print(f"[{label}] penpencil cookies: {[(c['name'], len(c.get('value') or '')) for c in pen]}")
        except Exception as e:
            print("cookie refresh err:", repr(e)[:200])
        sys.stdout.flush()

    # STEP 0: visit auth host directly so Cloudflare can issue clearance cookies
    print("STEP0 pre-visit auth.penpencil.cc.cd/count")
    try:
        page.goto("https://auth.penpencil.cc.cd/count", timeout=60000, wait_until="domcontentloaded")
        for i in range(6):
            page.wait_for_timeout(5000)
            t = body_text(page)
            print(f"auth pre-visit poll{i} title={page.title()!r} text={t[:120]!r}")
            sys.stdout.flush()
            if "just a moment" not in t.lower() and "security verification" not in t.lower():
                break
    except Exception as e:
        print("auth pre-visit failed:", repr(e)[:250])
    refresh_pen_cookies("after auth pre-visit")

    # STEP 1: homepage
    print("STEP1 goto homepage", HOME)
    page.goto(HOME, timeout=90000, wait_until="domcontentloaded")
    wait_cf(page, "home")
    refresh_pen_cookies("after homepage")
    dump(page, "homepage")

    # STEP 2: guest mode
    print("STEP2 click Guest Access")
    clicked = False
    try:
        page.get_by_role("button", name=re.compile(r"guest access", re.I)).first.click(timeout=10000)
        clicked = True
        print("clicked guest by role")
    except Exception as e:
        print("guest role click failed:", repr(e)[:250])
    if not clicked:
        try:
            page.get_by_text(re.compile(r"^Guest Access \(Bypass\)$", re.I)).first.click(timeout=8000)
            print("clicked guest by text")
        except Exception as e:
            print("guest text click failed:", repr(e)[:250])
    for i in range(10):
        page.wait_for_timeout(4000)
        ks = ls_keys(page)
        print(f"post-guest-on-home poll{i} lsKeys={ks}")
        sys.stdout.flush()
        if ks:
            break
    dump(page, "after guest (homepage)")

    # STEP 3: infinite practice page for the batch
    print("STEP3 goto infinite practice", INFINITE)
    page.goto(INFINITE, timeout=90000, wait_until="domcontentloaded")
    page.wait_for_timeout(12000)
    dump(page, "infinite practice page")

    subjects = []
    subjects_data = {}
    for c in captures:
        j = c.get("json") or {}
        if isinstance(j, dict) and isinstance(j.get("data"), dict) and isinstance(j["data"].get("subjects"), list):
            subjects = j["data"]["subjects"]
            subjects_data = j["data"]
            print("SUBJECTS:", json.dumps(subjects)[:2000])

    if not subjects and ls_keys(page):
        # fetch subjects in-page (goes through proxy route)
        print("STEP3b in-page fetch subjects")
        try:
            r = page.evaluate("""async (bid) => {
              const tok = localStorage.getItem('TOKEN') || '';
              const res = await fetch('https://api.penpencil.cc.cd/infinite-practice/subjects?batchId=' + encodeURIComponent(bid), {headers: {'Authorization': 'bearer ' + tok, 'Content-Type': 'application/json'}});
              return {status: res.status, text: (await res.text()).slice(0, 4000)};
            }""", BID)
            print("in-page subjects:", r["status"], r["text"][:500])
            page.wait_for_timeout(3000)
            for c in captures:
                j = c.get("json") or {}
                if isinstance(j, dict) and isinstance(j.get("data"), dict) and isinstance(j["data"].get("subjects"), list):
                    subjects = j["data"]["subjects"]
                    subjects_data = j["data"]
                    print("SUBJECTS (in-page):", json.dumps(subjects)[:2000])
        except Exception as e:
            print("in-page subjects err:", repr(e)[:300])

    chapters = []
    first_subject = None
    if subjects:
        first_subject = subjects[0]
        name = first_subject.get("englishName") or ""
        print("STEP4 click subject:", name, first_subject.get("subjectId"))
        if name:
            try:
                page.get_by_text(re.compile("^" + re.escape(name) + "$", re.I)).first.click(timeout=8000)
                print("clicked subject")
            except Exception as e:
                print("subject click failed:", repr(e)[:250])
            page.wait_for_timeout(9000)
            dump(page, "after subject click")
            for c in captures:
                j = c.get("json") or {}
                if isinstance(j, dict) and isinstance(j.get("data"), list) and "chapters" in c.get("path", ""):
                    chapters = j["data"]
                    print("CHAPTERS count:", len(chapters))
                    print("CHAPTERS sample:", json.dumps(chapters[:3])[:2000])

    if subjects and chapters:
        # STEP 5: extract — start a practice test for the first chapter, in-page
        ch = chapters[0]
        sid = first_subject.get("subjectId")
        fp = captured_fp.get("value") or secrets.token_hex(32)
        print("STEP5 start-test first chapter:", ch.get("chapterId"), ch.get("englishName"), "classId:", ch.get("classId"))
        try:
            r = page.evaluate("""async (a) => {
              const tok = localStorage.getItem('TOKEN') || '';
              const res = await fetch('https://api.penpencil.cc.cd/infinite-practice/start-test', {
                method: 'POST',
                headers: {'Content-Type': 'application/json', 'Authorization': 'bearer ' + tok, 'x-device-fp': a.fp},
                body: JSON.stringify({batchId: a.bid, exams: a.exams, examCategory: a.examCategory, testMode: 'EXAM', questionsCount: 90, chapters: [{chapterId: a.chapterId, classId: a.classId}], subject: a.subjectId, difficultyLevel: [1,2,3], isReattempt: false, language: 'English'})
              });
              return {status: res.status, text: (await res.text()).slice(0, 3000)};
            }""", {
                "bid": BID, "subjectId": sid, "chapterId": ch.get("chapterId"), "classId": ch.get("classId") or "",
                "examCategory": subjects_data.get("examCategory") or "", "exams": subjects_data.get("exams") or [], "fp": fp,
            })
            print("start-test ->", r["status"], r["text"][:1200])
            page.wait_for_timeout(3000)
            # submit probes using first captured start-test response
            start_json = None
            for c in captures:
                j = c.get("json") or {}
                if "start-test" in c.get("path", "") and isinstance(j, dict):
                    start_json = j
            if start_json:
                data = start_json.get("data") or {}
                tid = data.get("_id") or data.get("id") or ""
                qs = data.get("questions") or []
                print("start-test data keys:", list(data.keys())[:20], "testId present:", bool(tid), "questions:", len(qs))
                if qs:
                    print("first question keys:", list(qs[0].keys())[:30])
                if tid and qs:
                    q0 = qs[0]
                    qid0 = str(q0.get("_id") or q0.get("id") or "")
                    opt0 = ((q0.get("options") or [{}])[0] or {})
                    oid0 = str(opt0.get("_id") or opt0.get("id") or "")
                    r2 = page.evaluate("""async (a) => {
                      const tok = localStorage.getItem('TOKEN') || '';
                      const res = await fetch('https://api.penpencil.cc.cd/infinite-practice/submit-question?testId=' + encodeURIComponent(a.tid), {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json', 'Authorization': 'bearer ' + tok, 'x-device-fp': a.fp},
                        body: JSON.stringify({qId: a.qid, questionId: a.qid, selectedOptionId: a.oid, optionId: a.oid})
                      });
                      return {status: res.status, text: (await res.text()).slice(0, 3000)};
                    }""", {"tid": tid, "qid": qid0, "oid": oid0, "fp": fp})
                    print("submit-question ->", r2["status"], r2["text"][:1200])
                    r3 = page.evaluate("""async (a) => {
                      const tok = localStorage.getItem('TOKEN') || '';
                      const res = await fetch('https://api.penpencil.cc.cd/infinite-practice/submit-test', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json', 'Authorization': 'bearer ' + tok, 'x-device-fp': a.fp},
                        body: JSON.stringify({testId: a.tid})
                      });
                      return {status: res.status, text: (await res.text()).slice(0, 3000)};
                    }""", {"tid": tid, "fp": fp})
                    print("submit-test ->", r3["status"], r3["text"][:1200])
        except Exception as e:
            print("STEP5 err:", repr(e)[:500])

    page.wait_for_timeout(2000)
    browser.close()

print("\n===== CAPTURE SUMMARY =====")
for c in captures:
    print(c.get("method"), c.get("status"), c.get("path"), "file=" + str(c.get("file", "")))
print("DONE")
