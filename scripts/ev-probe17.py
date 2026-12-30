import json, random, secrets, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

BID = "678b4cf5a3a368218a2b16e7"
MUA = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"
FP = secrets.token_hex(32)
AUTH = "https://auth.penpencil.cc.cd"
API = "https://api.penpencil.cc.cd"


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


def classify(body):
    if "Request signature" in body:
        return "REACHED"
    if body.strip().startswith("{"):
        return "JSON-OTHER"
    if "<!DOCTYPE html" in body or "Cloudflare" in body or "Just a moment" in body:
        return "CFBLOCK"
    return "OTHER"


def raw_get(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": MUA})
    try:
        with urllib.request.build_opener().open(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        try:
            return e.code, e.read().decode("utf-8", "ignore")
        except Exception:
            return e.code, ""
    except Exception as e:
        return -1, repr(e)[:200]


def http_call(proxy, method, url, headers, body=None, timeout=20):
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({"http": proxy, "https": proxy}))
    try:
        with opener.open(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        try:
            return e.code, e.read().decode("utf-8", "ignore")
        except Exception:
            return e.code, ""
    except Exception as e:
        return -1, repr(e)[:160]


def test_http(p):
    t0 = time.time()
    st, b = http_call(p, "GET", AUTH + "/count", full_h(), None, 10)
    return p, st, classify(b), round(time.time() - t0, 1)


def test_socks(p):
    try:
        import requests
        t0 = time.time()
        px = {"http": "socks5h://" + p, "https": "socks5h://" + p}
        r = requests.get(AUTH + "/count", headers=full_h(), proxies=px, timeout=10)
        return p, r.status_code, classify(r.text), round(time.time() - t0, 1)
    except Exception:
        return p, -1, "ERR", 0


def load_list(url):
    st, b = raw_get(url, timeout=30)
    out = []
    for x in b.splitlines():
        x = x.strip()
        if x and ":" in x:
            p = x if "://" in x else x.split()[0]
            out.append(p)
    log(f"list {url.split('/')[-3] if len(url.split('/')) > 3 else url} -> {st} lines={len(out)}")
    return out


http_pool = []
for u in [
    "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt",
    "https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/protocols/http/data.txt",
    "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt",
    "https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/protocols/https/data.txt",
]:
    for p in load_list(u):
        pp = p if "://" in p else "http://" + p
        if pp not in http_pool:
            http_pool.append(pp)
log("http pool:", len(http_pool))

socks_pool = []
for u in [
    "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/socks5.txt",
    "https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/protocols/socks5/data.txt",
]:
    socks_pool += load_list(u)
socks_pool = list(dict.fromkeys(socks_pool))
log("socks5 pool:", len(socks_pool))


def scan_http(cands, label):
    ws = []
    counts = {}
    with ThreadPoolExecutor(max_workers=60) as ex:
        futs = {ex.submit(test_http, p): p for p in cands}
        for f in as_completed(futs):
            p, st, c, el = f.result()
            counts[c] = counts.get(c, 0) + 1
            if c in ("REACHED", "JSON-OTHER"):
                log(f"WINNER(http) {p} -> {st} {c} {el}s")
                ws.append((el, p))
    ws.sort()
    log(f"{label} counts={counts} winners={[p for _, p in ws[:10]]}")
    return [p for _, p in ws]


def scan_socks(cands, label):
    ws = []
    counts = {}
    with ThreadPoolExecutor(max_workers=60) as ex:
        futs = {ex.submit(test_socks, p): p for p in cands}
        for f in as_completed(futs):
            p, st, c, el = f.result()
            counts[c] = counts.get(c, 0) + 1
            if c in ("REACHED", "JSON-OTHER"):
                log(f"WINNER(socks5) {p} -> {st} {c} {el}s")
                ws.append((el, p))
    ws.sort()
    log(f"{label} counts={counts} winners={[p for _, p in ws[:10]]}")
    return [p for _, p in ws]


def bypass_and_reach(kind, p):
    log(f"--- transport {kind} {p} ---")
    if kind == "http":
        st, b = http_call(p, "POST", AUTH + "/bypass", full_h(fp=FP), b"{}", 40)
    else:
        try:
            import requests
            px = {"http": "socks5h://" + p, "https": "socks5h://" + p}
            r = requests.post(AUTH + "/bypass", data=b"{}", headers=full_h(fp=FP), proxies=px, timeout=40)
            st, b = r.status_code, r.text
        except Exception as e:
            st, b = -1, repr(e)[:160]
    log(f"  bypass -> {st} :: {classify(b)} {b[:180]!r}")
    tok = None
    if st == 200:
        try:
            tok = json.loads(b).get("Auth Token")
        except Exception:
            pass
        if tok:
            log(f"  TOKEN len={len(tok)}")
    # api reachability (unsigned)
    if kind == "http":
        st2, b2 = http_call(p, "GET", f"{API}/infinite-practice/subjects?batchId={BID}", full_h(token=tok, fp=FP) if tok else full_h(fp=FP), None, 30)
    else:
        try:
            import requests
            px = {"http": "socks5h://" + p, "https": "socks5h://" + p}
            r = requests.get(f"{API}/infinite-practice/subjects?batchId={BID}",
                             headers=full_h(token=tok, fp=FP) if tok else full_h(fp=FP), proxies=px, timeout=30)
            st2, b2 = r.status_code, r.text
        except Exception as e:
            st2, b2 = -1, repr(e)[:160]
    log(f"  subjects(unsigned) -> {st2} :: {classify(b2)} {b2[:180]!r}")
    return tok


log("=== R1 http 700 full-headers ===")
cand = list(http_pool)
random.Random(51).shuffle(cand)
w1 = scan_http(cand[:700], "R1")
for p in w1[:3]:
    bypass_and_reach("http", p)

log("=== R2 socks5 500 ===")
cand = list(socks_pool)
random.Random(52).shuffle(cand)
w2 = scan_socks(cand[:500], "R2")
for p in w2[:3]:
    bypass_and_reach("socks", p)

if not w1 and not w2:
    log("=== R3 http next 700 ===")
    w3 = scan_http(cand[:0] + list(http_pool)[700:1400] if False else random.Random(53).sample(http_pool, min(700, len(http_pool))), "R3")
    for p in w3[:3]:
        bypass_and_reach("http", p)

log("DONE")
