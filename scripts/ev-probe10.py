import json, os, secrets, sys, urllib.request, urllib.error, urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed

CAP = "eduvibe-capture"
os.makedirs(CAP, exist_ok=True)
BID = "678b4cf5a3a368218a2b16e7"
MUA = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"
FP = secrets.token_hex(32)

AUTH = "https://auth.penpencil.cc.cd"
API = "https://api.penpencil.cc.cd"
COUNT = API + "/count"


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
        return "REACHED(origin JSON)"
    if "<!DOCTYPE html" in body or "content='text/html'" in body or "Cloudflare" in body or "Just a moment" in body:
        return "CFBLOCK"
    if body.strip().startswith("{"):
        return "JSON-OTHER"
    return "OTHER"


def raw_call(method, url, headers, body=None, proxy=None, timeout=25):
    hs = dict(headers)
    hs.setdefault("User-Agent", MUA)
    req = urllib.request.Request(url, data=body, headers=hs, method=method)
    opener = None
    if proxy:
        ph = urllib.request.ProxyHandler({"http": proxy, "https": proxy})
        opener = urllib.request.build_opener(ph)
    else:
        opener = urllib.request.build_opener()
    try:
        with opener.open(req, timeout=timeout) as resp:
            return resp.status, resp.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "ignore")
    except Exception as e:
        return -1, repr(e)[:200]


def cors_url(kind, url):
    q = urllib.parse.quote(url, safe="")
    if kind == "codetabs":
        return "https://api.codetabs.com/v1/proxy/?quest=" + q
    if kind == "corsproxy.io":
        return "https://corsproxy.io/?url=" + q
    if kind == "allorigins":
        return "https://api.allorigins.win/raw?url=" + q
    if kind == "cors.lol":
        return "https://api.cors.lol/?url=" + q
    if kind == "corsproxy.org":
        return "https://proxy.cors.sh/" + url
    return url


def do_call(transport, method, url, headers, body=None, timeout=30):
    kind, arg = transport
    if kind == "direct":
        return raw_call(method, url, headers, body, None, timeout)
    if kind == "proxy":
        return raw_call(method, url, headers, body, arg, timeout)
    # CORS wrappers: simple forwarding of method+body; custom headers may be dropped by wrapper
    return raw_call(method, cors_url(kind, url), headers, body, None, timeout)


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


def get_token(transport):
    st, b = do_call(transport, "POST", AUTH + "/bypass", base_h(fp=FP), b"{}")
    print(f"  bypass via {transport[0]} -> {st} :: {classify(b)} {summ(b)}")
    if st != 200:
        print("    body:", b[:220].replace("\n", " "))
        return None
    try:
        toks = find_tokens(json.loads(b))
    except Exception:
        return None
    for pth, v in toks:
        print(f"    token field {pth} len={len(v)}")
    if toks:
        toks.sort(key=lambda x: (0 if "access" in x[0].lower() else 1, x[0]))
        return toks[0][1]
    return None


def run_chain(transport, token):
    name = transport[0] + ("(" + str(transport[1]) + ")" if transport[0] == "proxy" else "")
    print(f"CHAIN via {name}")
    st, b = do_call(transport, "GET", f"{API}/infinite-practice/subjects?batchId={BID}", base_h(token=token, fp=FP))
    print(f"  subjects -> {st} :: {summ(b)}")
    if st != 200:
        print("   body:", b[:400].replace("\n", " "))
        return False
    open(os.path.join(CAP, "subjects.json"), "w").write(b)
    data = json.loads(b).get("data") or {}
    subs = data.get("subjects") or []
    print("  examCategory:", data.get("examCategory"), "exams:", data.get("exams"))
    for s in subs:
        print("  SUBJECT:", s.get("subjectId"), s.get("englishName"))
    for s in subs:
        sid = s.get("subjectId")
        st, b = do_call(transport, "GET", f"{API}/infinite-practice/chapters?batchId={BID}&subjectId={sid}", base_h(token=token, fp=FP))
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
        st, b = do_call(transport, "POST", f"{API}/infinite-practice/start-test", base_h(token=token, fp=FP), json.dumps(payload).encode())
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
            st, b = do_call(transport, "POST", f"{API}/infinite-practice/submit-question?testId={tid}", base_h(token=token, fp=FP), sub)
            print(f"  submit-question -> {st} :: {summ(b)}")
            print("   body:", b[:1500].replace("\n", " "))
            if st == 200:
                open(os.path.join(CAP, "submit-question.json"), "w").write(b)
            st, b = do_call(transport, "POST", f"{API}/infinite-practice/submit-test", base_h(token=token, fp=FP), json.dumps({"testId": tid}).encode())
            print(f"  submit-test -> {st} :: {summ(b)}")
            print("   body:", b[:800].replace("\n", " "))
            if st == 200:
                open(os.path.join(CAP, "submit-test.json"), "w").write(b)
        return True
    return True


print("=== A: api.penpencil.co variants (direct) ===")
for url in [
    f"https://api.penpencil.co/v3/batches/{BID}/details",
    f"https://api.penpencil.co/infinite-practice/subjects?batchId={BID}",
    f"https://api.penpencil.co/v3/batches/{BID}/infinitePractice/subjects",
    "https://api.penpencil.co/count",
]:
    for origin in ["https://pw.live", "https://pw.eduvibe.cc.cd"]:
        st, b = raw_call("GET", url, base_h(origin=origin))
        print(f"{url} origin={origin} -> {st} :: {classify(b)} {summ(b)}")
        if st >= 400:
            print("   body:", b[:200].replace("\n", " "))

print("=== B: baseline + CORS proxies GET /count ===")
reached = []
st, b = raw_call("GET", COUNT, base_h())
print(f"direct api.penpencil.cc.cd/count -> {st} :: {classify(b)}")
st, b = raw_call("GET", AUTH + "/count", base_h())
print(f"direct auth.penpencil.cc.cd/count -> {st} :: {classify(b)} {summ(b)}")
for kind in ["codetabs", "corsproxy.io", "allorigins", "cors.lol"]:
    t = (kind, None)
    st, b = do_call(t, "GET", COUNT, base_h())
    c = classify(b)
    print(f"GET /count via {kind} -> {st} :: {c} {summ(b)}")
    if c.startswith("REACHED") or c == "JSON-OTHER":
        reached.append(t)

print("=== B2: CORS proxies POST bypass ===")
for kind in ["codetabs", "corsproxy.io", "cors.lol"]:
    t = (kind, None)
    tok = get_token(t)
    if tok:
        print(f"TOKEN via {kind}!")
        if run_chain(t, tok):
            print("FULL CHAIN OK via", kind)
            print("DONE")
            sys.exit(0)

print("=== C: public HTTP proxy rotation ===")
proxy_urls = [
    "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt",
    "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt",
    "https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/protocols/http/data.txt",
]
proxies = []
for pu in proxy_urls:
    try:
        st, b = raw_call("GET", pu, {"User-Agent": MUA}, None, None, 30)
        lines = [x.strip() for x in b.splitlines() if x.strip() and ":" in x]
        print(f"list {pu.split('/')[3]} -> {st} lines={len(lines)}")
        for x in lines:
            p = x if "://" in x else "http://" + x.split()[0]
            if p not in proxies:
                proxies.append(p)
    except Exception as e:
        print("list err", pu, repr(e)[:150])
print("unique proxies:", len(proxies))
proxies = proxies[:240]


def test_proxy(p):
    try:
        st, b = raw_call("GET", COUNT, base_h(), None, p, 7)
        return p, st, classify(b), b[:120]
    except Exception as e:
        return p, -1, "ERR", repr(e)[:120]


winners = []
counts = {}
with ThreadPoolExecutor(max_workers=40) as ex:
    futs = {ex.submit(test_proxy, p): p for p in proxies}
    for f in as_completed(futs):
        p, st, c, head = f.result()
        counts[c] = counts.get(c, 0) + 1
        if c.startswith("REACHED") or c == "JSON-OTHER":
            print(f"WINNER proxy {p} -> {st} :: {c} head={head!r}")
            winners.append(p)
print("proxy test counts:", counts, "winners:", winners[:10])

for p in winners[:4]:
    t = ("proxy", p)
    print(f"Trying chain via proxy {p}")
    tok = get_token(t)
    if tok:
        print(f"TOKEN via proxy {p}!")
        if run_chain(t, tok):
            print("FULL CHAIN OK via proxy", p)
            print("DONE")
            sys.exit(0)

print("=== D: crt.sh penpencil.cc.cd subdomains ===")
try:
    st, b = raw_call("GET", "https://crt.sh/?q=%25.penpencil.cc.cd&output=json", {"User-Agent": MUA}, None, None, 40)
    print("crt.sh ->", st, "len", len(b))
    names = set()
    try:
        for row in json.loads(b):
            for key in ("name_value", "common_name"):
                for n in str(row.get(key, "")).split("\n"):
                    n = n.strip().lstrip("*.").lower()
                    if n.endswith("penpencil.cc.cd"):
                        names.add(n)
    except Exception:
        pass
    for n in sorted(names)[:60]:
        print("  host:", n)
except Exception as e:
    print("crt.sh err:", repr(e)[:200])

print("=== E: CORS proxies POST bypass (retry, allorigins GET bypass not possible) counts ===")
print("reached transports so far:", reached)
print("DONE")
