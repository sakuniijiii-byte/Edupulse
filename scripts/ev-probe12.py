import base64, json, os, secrets, sys, time, urllib.request, urllib.error, random
from concurrent.futures import ThreadPoolExecutor, as_completed

CAP = "eduvibe-capture"
os.makedirs(CAP, exist_ok=True)
BID = "678b4cf5a3a368218a2b16e7"
MUA = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"
FP = secrets.token_hex(32)
AUTH = "https://auth.penpencil.cc.cd"
API = "https://api.penpencil.cc.cd"
API_CO = "https://api.penpencil.co"
KNOWN_GOOD = ["http://157.20.229.225:8080", "http://103.60.136.41:8080", "http://103.153.250.1:83"]


def base_h(token=None, fp=None, origin="https://pw.eduvibe.cc.cd", cookie=None):
    h = {"User-Agent": MUA, "Origin": origin, "Referer": origin + "/", "Content-Type": "application/json", "Accept": "application/json"}
    if fp:
        h["x-device-fp"] = fp
    if token:
        h["Authorization"] = "bearer " + token
    if cookie:
        h["Cookie"] = cookie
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


def raw_call(method, url, headers, body=None, proxy=None, timeout=30):
    hs = dict(headers)
    hs.setdefault("User-Agent", MUA)
    req = urllib.request.Request(url, data=body, headers=hs, method=method)
    if proxy:
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({"http": proxy, "https": proxy}))
    else:
        opener = urllib.request.build_opener()
    try:
        with opener.open(req, timeout=timeout) as resp:
            return resp.status, dict(resp.headers), resp.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        try:
            hd = dict(e.headers or {})
        except Exception:
            hd = {}
        return e.code, hd, e.read().decode("utf-8", "ignore")
    except Exception as e:
        return -1, {}, repr(e)[:200]


def call_proxy(proxy, method, url, headers, body=None, timeout=50, attempts=2):
    last = (-1, {}, "")
    for i in range(attempts):
        st, hd, b = raw_call(method, url, headers, body, proxy, timeout)
        if st != -1:
            return st, hd, b
        last = (st, hd, b)
        time.sleep(1)
    return last


def jwt_info(tok):
    try:
        parts = tok.split(".")
        print(f"  jwt segments={len(parts)} segLens={[len(p) for p in parts]}")
        for idx in (0, 1):
            if idx < len(parts):
                s = parts[idx] + "=" * (-len(parts[idx]) % 4)
                obj = json.loads(base64.urlsafe_b64decode(s))
                if idx == 0:
                    print("  jwt header:", obj)
                else:
                    keep = {k: obj.get(k) for k in ("iss", "aud", "sub", "iat", "exp", "userId", "id", "role", "type") if k in obj}
                    print("  jwt payload:", keep, "allKeys:", list(obj.keys())[:20])
    except Exception as e:
        print("  jwt decode err:", repr(e)[:150])


def get_bypass(proxy):
    st, hd, b = call_proxy(proxy, "POST", AUTH + "/bypass", base_h(fp=FP), b"{}", timeout=50, attempts=2)
    print(f"  bypass via {proxy} -> {st} :: {classify(b)} {summ(b)}")
    cookies = []
    for k, v in (hd or {}).items():
        if k.lower() == "set-cookie":
            cookies.append(v.split(";")[0])
    if cookies:
        print(f"  set-cookie names: {[c.split('=')[0] for c in cookies]}")
    if st != 200:
        print("   body:", b[:220].replace("\n", " "))
        return None, "; ".join(cookies)
    try:
        j = json.loads(b)
    except Exception:
        return None, "; ".join(cookies)
    tok = j.get("Auth Token") or j.get("authToken") or j.get("token")
    if not tok and isinstance(j.get("data"), dict):
        tok = j["data"].get("token") or j["data"].get("accessToken")
    if tok:
        print(f"  token len={len(tok)}")
        jwt_info(tok)
    return tok, "; ".join(cookies)


def save(name, body):
    open(os.path.join(CAP, name), "w").write(body)


def chain_cccd(make_call, token, cookie, label):
    subj = f"{API}/infinite-practice/subjects?batchId={BID}"
    st, b = make_call("GET", subj, base_h(token=token, fp=FP, cookie=cookie))
    print(f"[{label}] subjects -> {st} :: {summ(b)}")
    if st != 200:
        print("  body:", b[:400].replace("\n", " "))
        return False
    save("subjects.json", b)
    data = json.loads(b).get("data") or {}
    subs = data.get("subjects") or []
    print("  examCategory:", data.get("examCategory"), "exams:", data.get("exams"))
    for s in subs:
        print("  SUBJECT:", s.get("subjectId"), s.get("englishName"))
    for s in subs:
        sid = s.get("subjectId")
        st, b = make_call("GET", f"{API}/infinite-practice/chapters?batchId={BID}&subjectId={sid}", base_h(token=token, fp=FP, cookie=cookie))
        print(f"  chapters {sid} -> {st} :: {summ(b)}")
        if st != 200:
            print("   body:", b[:300].replace("\n", " "))
            continue
        save(f"chapters-{sid}.json", b)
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
        st, b = make_call("POST", f"{API}/infinite-practice/start-test", base_h(token=token, fp=FP, cookie=cookie), json.dumps(payload).encode())
        print(f"  start-test ({ch.get('englishName')}) -> {st} :: {summ(b)}")
        if st != 200:
            print("   body:", b[:600].replace("\n", " "))
            continue
        save(f"start-test-{ch.get('chapterId')}.json", b)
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
            st, b = make_call("POST", f"{API}/infinite-practice/submit-question?testId={tid}", base_h(token=token, fp=FP, cookie=cookie), sub)
            print(f"  submit-question -> {st} :: {summ(b)}")
            print("   body:", b[:1500].replace("\n", " "))
            if st == 200:
                save("submit-question.json", b)
            st, b = make_call("POST", f"{API}/infinite-practice/submit-test", base_h(token=token, fp=FP, cookie=cookie), json.dumps({"testId": tid}).encode())
            print(f"  submit-test -> {st} :: {summ(b)}")
            print("   body:", b[:800].replace("\n", " "))
            if st == 200:
                save("submit-test.json", b)
        return True
    return True


def chain_co(token, label):
    H = lambda **kw: base_h(token=token, **kw)
    t = ("direct-co", None)
    print(f"CHAIN CO via {label}")
    candidates = [
        f"{API_CO}/v3/batches/{BID}/infinitePractice/subjects",
    ]
    st, b = -1, ""
    for u in candidates:
        st, hd, b = raw_call("GET", u, H(origin="https://pw.live"))
        print(f"  subjects {u} -> {st} :: {summ(b)}")
        if st == 200:
            break
    if st != 200:
        print("  body:", b[:500].replace("\n", " "))
        return False
    save("subjects.json", b)
    data = json.loads(b).get("data") or {}
    subs = data.get("subjects") or []
    print("  examCategory:", data.get("examCategory"), "exams:", data.get("exams"))
    for s in subs:
        print("  SUBJECT:", s.get("subjectId"), s.get("englishName"))
    for s in subs:
        sid = s.get("subjectId")
        ch_urls = [
            f"{API_CO}/v3/batches/{BID}/infinitePractice/chapters?subjectId={sid}",
            f"{API_CO}/v3/batches/{BID}/subject/{sid}/infinitePractice/chapters",
        ]
        st, b = -1, ""
        for u in ch_urls:
            st, hd, b = raw_call("GET", u, H(origin="https://pw.live"))
            print(f"  chapters try {u} -> {st} :: {summ(b)}")
            if st == 200:
                break
        if st != 200:
            print("   body:", b[:300].replace("\n", " "))
            continue
        save(f"chapters-{sid}.json", b)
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
        start_urls = [
            f"{API_CO}/v3/test-service/{BID}/infinitePractice/v2/start-test",
            f"{API_CO}/v3/batches/{BID}/infinitePractice/start-test",
        ]
        st, b = -1, ""
        for u in start_urls:
            st, hd, b = raw_call("POST", u, H(origin="https://pw.live"), json.dumps(payload).encode())
            print(f"  start-test try {u} -> {st} :: {summ(b)}")
            if st == 200:
                break
        if st != 200:
            print("   body:", b[:600].replace("\n", " "))
            continue
        save(f"start-test-{ch.get('chapterId')}.json", b)
        sj = json.loads(b)
        sdata = sj.get("data") or {}
        qs = sdata.get("questions") or []
        tid = sdata.get("_id") or sdata.get("id") or ""
        print("  testId present:", bool(tid), "questions:", len(qs))
        if qs:
            print("  first question keys:", list(qs[0].keys())[:30])
            print("  first question:", json.dumps(qs[0])[:1500])
        if tid and qs:
            q0 = qs[0]
            qid = str(q0.get("_id") or q0.get("id") or "")
            opt = (q0.get("options") or [{}])[0] or {}
            oid = str(opt.get("_id") or opt.get("id") or "")
            sub = json.dumps({"qId": qid, "questionId": qid, "selectedOptionId": oid, "optionId": oid}).encode()
            cand = [
                (f"{API_CO}/v3/test-service/{BID}/infinitePractice/v2/submit-question?testId={tid}", sub),
                (f"{API_CO}/v3/test-service/{BID}/infinitePractice/submit-question?testId={tid}", sub),
            ]
            for u, bd in cand:
                st2, hd2, b2 = raw_call("POST", u, H(origin="https://pw.live"), bd)
                print(f"  submit-question try {u} -> {st2} :: {summ(b2)}")
                print("   body:", b2[:1200].replace("\n", " "))
                if st2 == 200:
                    save("submit-question.json", b2)
                    break
            cand2 = [
                f"{API_CO}/v3/test-service/{BID}/infinitePractice/v2/submit-test",
                f"{API_CO}/v3/test-service/{BID}/infinitePractice/v2/test-solution?testId={tid}",
            ]
            for u in cand2:
                st2, hd2, b2 = raw_call("POST", u, H(origin="https://pw.live"), json.dumps({"testId": tid}).encode())
                print(f"  submit/solution try {u} -> {st2} :: {summ(b2)}")
                print("   body:", b2[:1000].replace("\n", " "))
                if st2 == 200:
                    save("submit-test.json", b2)
                    break
        return True
    return True


def try_token(proxy, token, cookie):
    print(f"--- token tests (bypass via {proxy}) ---")
    subj_cc = f"{API}/infinite-practice/subjects?batchId={BID}"
    subj_co = f"{API_CO}/v3/batches/{BID}/infinitePractice/subjects"
    tests = []
    # T1 .co direct, pw.live origin, fp
    tests.append(("T1 co-direct pwlive fp", lambda: raw_call("GET", subj_co, base_h(token=token, fp=FP, origin="https://pw.live"))))
    # T2 .co direct, pw.live origin, no fp
    tests.append(("T2 co-direct pwlive nofp", lambda: raw_call("GET", subj_co, base_h(token=token, origin="https://pw.live"))))
    # T4 .cc.cd direct with token
    tests.append(("T4 cccd-direct fp", lambda: raw_call("GET", subj_cc, base_h(token=token, fp=FP))))
    # T3 .cc.cd via same proxy with cookies
    tests.append(("T3 cccd-proxy cookie", lambda: call_proxy(proxy, "GET", subj_cc, base_h(token=token, fp=FP, cookie=cookie), None, 50, 2)))
    # T5 .cc.cd via same proxy no cookies (control)
    tests.append(("T5 cccd-proxy nocookie", lambda: call_proxy(proxy, "GET", subj_cc, base_h(token=token, fp=FP), None, 50, 2)))
    results = {}
    for name, fn in tests:
        st, hd, b = fn()
        results[name] = (st, b)
        print(f"{name} -> {st} :: {summ(b)}")
        if st >= 400:
            print("  body:", b[:300].replace("\n", " "))
        sys.stdout.flush()
    # act on successes
    if results["T1 co-direct pwlive fp"][0] == 200 or results["T2 co-direct pwlive nofp"][0] == 200:
        print("CO DIRECT WORKS")
        return chain_co(token, f"bypass-via-{proxy}")
    if results["T3 cccd-proxy cookie"][0] == 200:
        print("CCCD PROXY+COOKIE WORKS")

        def mk(m, u, h, bd=None):
            st, hd, b = call_proxy(proxy, m, u, h, bd, 50, 2)
            return st, b
        return chain_cccd(mk, token, cookie, f"proxy {proxy}")
    if results["T5 cccd-proxy nocookie"][0] == 200:
        print("CCCD PROXY NOCOOKIE WORKS")

        def mk2(m, u, h, bd=None):
            st, hd, b = call_proxy(proxy, m, u, h, bd, 50, 2)
            return st, b
        return chain_cccd(mk2, token, None, f"proxy {proxy}")
    if results["T4 cccd-direct fp"][0] == 200:
        print("CCCD DIRECT WORKS")

        def mk3(m, u, h, bd=None):
            st, hd, b = raw_call(m, u, h, bd)
            return st, b
        return chain_cccd(mk3, token, cookie, "direct")
    return False


print("=== A: known-good proxies first ===")
for p in KNOWN_GOOD:
    tok, cookie = get_bypass(p)
    if tok and try_token(p, tok, cookie):
        print("FULL CHAIN OK via", p)
        print("DONE")
        sys.exit(0)
    sys.stdout.flush()

print("=== B: fresh proxy scan (auth/count), then bypass ===")
proxy_urls = [
    "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt",
    "https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/protocols/http/data.txt",
    "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt",
]
proxies = []
for pu in proxy_urls:
    st, hd, b = raw_call("GET", pu, {"User-Agent": MUA}, None, None, 30)
    for x in b.splitlines():
        x = x.strip()
        if x and ":" in x:
            p = x if "://" in x else "http://" + x.split()[0]
            if p not in proxies and p not in KNOWN_GOOD:
                proxies.append(p)
print("unique proxies:", len(proxies))
random.Random(7).shuffle(proxies)
proxies = proxies[:700]


def test_proxy(p):
    t0 = time.time()
    st, hd, b = raw_call("GET", AUTH + "/count", base_h(), None, p, 8)
    return p, st, classify(b), round(time.time() - t0, 1)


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
print("counts:", counts, "winners:", [p for _, p in winners[:15]])
for el, p in winners[:8]:
    tok, cookie = get_bypass(p)
    if tok and try_token(p, tok, cookie):
        print("FULL CHAIN OK via", p)
        print("DONE")
        sys.exit(0)
    sys.stdout.flush()
print("DONE")
