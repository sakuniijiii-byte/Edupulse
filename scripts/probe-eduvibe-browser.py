import json, os, re, sys, urllib.parse
from playwright.sync_api import sync_playwright

URL = "https://pw.eduvibe.cc.cd/infinite-practice?batchId=678b4cf5a3a368218a2b16e7"
CAPDIR = "eduvibe-capture"
os.makedirs(CAPDIR, exist_ok=True)

captures = []  # {method,url,path,status,json}
seq = [0]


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
        if "penpencil" not in url and "infinite-practice" not in path and "/auth" not in path and "login" not in path:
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
                    # auth/token endpoints: keys only, NEVER values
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


def dump(page, label):
    print(f"\n===== DUMP {label} url={page.url}")
    try:
        txt = page.evaluate("() => document.body ? document.body.innerText : ''")
        print("TEXT:", (txt or "")[:3500].replace("\n\n", "\n"))
    except Exception as e:
        print("TEXT-ERR", repr(e)[:200])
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
    sys.stdout.flush()


def try_click(page, pattern, label, timeout=4000):
    print(f"--- try_click {label} pattern={pattern!r}")
    try:
        loc = page.get_by_text(re.compile(pattern, re.I)).first
        loc.click(timeout=timeout)
        print(f"clicked {label}")
        return True
    except Exception as e:
        print(f"click {label} failed:", repr(e)[:200])
        return False


with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 420, "height": 900})
    page.on("response", on_response)
    page.on("pageerror", lambda e: print("PAGEERROR:", str(e)[:300]))
    print("goto", URL)
    page.goto(URL, timeout=60000, wait_until="domcontentloaded")
    page.wait_for_timeout(7000)
    dump(page, "initial")

    clicked = try_click(page, r"instant\s*access|guest|continue as guest|bypass", "guest/instant")
    if not clicked:
        try_click(page, r"sign in|login|continue", "signin fallback")
    page.wait_for_timeout(9000)
    dump(page, "after guest click")

    # subjects from captured response (in-memory only)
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
            page.wait_for_timeout(7000)
            dump(page, "after subject click")
            for c in captures:
                j = c.get("json") or {}
                if isinstance(j, dict) and isinstance(j.get("data"), list) and "chapters" in c.get("path", ""):
                    print("CHAPTERS count:", len(j["data"]))
                    print("CHAPTERS sample:", json.dumps(j["data"][:3])[:2500])
    page.wait_for_timeout(2000)
    browser.close()

print("\n===== CAPTURE SUMMARY =====")
for c in captures:
    print(c.get("method"), c.get("status"), c.get("path"), "file=" + str(c.get("file", "")))
print("DONE")
