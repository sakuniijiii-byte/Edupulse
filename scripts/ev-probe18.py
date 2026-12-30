import json, random, secrets, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

CAP = "eduvibe-capture"
BID = "678b4cf5a3a368218a2b16e7"
MUA = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"
AUTH = "https://auth.penpencil.cc.cd"
API = "https://api.penpencil.cc.cd"
FP = secrets.token_hex(32)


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
        return -1, repr(e)[:160]


def http_call(proxy, method, url, headers=None, body=None, timeout=20):
    req = urllib.request.Request(url, data=body, headers=headers or full_h(), method=method)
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


def test_one(p):
    t0 = time.time()
    st, b = http_call(p, "GET", AUTH + "/count", full_h(fp=FP), None, 12)
    return p, st, classify(b), round(time.time() - t0, 1), b[:120]


def scan(cands, label, workers=80):
    ws = []
    counts = {}
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(test_one, p): p for p in cands}
        for f in as_completed(futs):
            p, st, c, el, b = f.result()
            counts[c] = counts.get(c, 0) + 1
            if c in ("REACHED", "JSON-OTHER"):
                log(f"WINNER {p} -> {st} {c} {el}s {b[:100]!r}")
                ws.append((el, p, st, b))
    ws.sort(key=lambda t: t[0])
    log(f"{label} counts={counts} winners={[t[1] for t in ws[:12]]}")
    return ws


log("=== R1 full 7000+ http pool (fp header) ===")
pool = []
for u in [
    "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt",
    "https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/protocols/http/data.txt",
    "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt",
    "https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/protocols/https/data.txt",
]:
    st, b = raw_get(u, 30)
    for x in b.splitlines():
        x = x.strip()
        if x and ":" in x:
            pp = x if "://" in x else "http://" + x.split()[0]
            if pp not in pool:
                pool.append(pp)
log("pool:", len(pool))
random.Random(61).shuffle(pool)
winners = scan(pool, "R1")
ranked = [p for _, p, _, _ in winners]

# add known previously-good proxies first
for p in ["http://157.20.229.225:8080", "http://103.60.136.41:8080", "http://103.255.146.238:8080",
          "http://103.135.189.2:83", "http://45.127.223.181:8080"]:
    if p not in ranked:
        ranked.append(p)

if not ranked:
    log("NO WINNERS AT ALL")
    log("DONE")
    sys.exit(0)

log("=== mint bypass + verify subjects egress across winners ===")
good = []
for p in ranked[:12]:
    tries = 0
    tok = None
    while tries < 2 and not tok:
        tries += 1
        st, b = http_call(p, "POST", AUTH + "/bypass", full_h(fp=FP), b"{}", 35)
        if st == 200:
            try:
                tok = json.loads(b).get("Auth Token")
            except Exception:
                pass
        log(f"bypass {p} try{tries} -> {st} {classify(b)} tok={bool(tok)}")
    if not tok:
        continue
    st2, b2 = http_call(p, "GET", f"{API}/infinite-practice/subjects?batchId={BID}", full_h(fp=FP, token=tok), None, 35)
    log(f"subjects(unsigned) {p} -> {st2} {classify(b2)} {b2[:200]!r}")
    if st2 > 0 and not (b2.startswith("<") or "timed out" in b2 or "EOF" in b2):
        good.append(p)
        log(f"GOOD TRANSPORT: {p}")

log("GOOD:", good)
open(CAP + "/_winning_proxies.json", "w").write(json.dumps(good))
log("DONE")
