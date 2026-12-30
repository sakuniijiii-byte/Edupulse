import json, re, secrets, urllib.request, urllib.error

MUA = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"


def req(method, url, body=None, headers=None, timeout=30):
    h = {"User-Agent": MUA}
    if headers:
        h.update(headers)
    data = None
    if body is not None:
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
    r = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(r, timeout=timeout) as resp:
            return resp.status, dict(resp.headers), resp.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers or {}), e.read().decode("utf-8", "ignore")
    except Exception as e:
        return -1, {}, repr(e)


print("=== SERVICE WORKER ===")
for path in ["/service-worker.js", "/sw.js"]:
    st, hd, body = req("GET", "https://pw.eduvibe.cc.cd" + path)
    print(path, st, "bytes", len(body), "ct", hd.get("Content-Type"))
    if st == 200 and len(body) > 20:
        print("HEAD:", body[:1200].replace("\n", " "))
        for kw in ["signature", "hmac", "sign", "penpencil", "device", "fp", "fetch", "headers", "crypto", "subtle", "secret", "key"]:
            idxs = [m.start() for m in re.finditer(kw, body, re.I)]
            if idxs:
                print(f"-- kw {kw!r} x{len(idxs)}")
                for i in idxs[:4]:
                    print("   ", body[max(0, i - 160): i + 240].replace("\n", " ")[:420])

print("\n=== PENPENCIL HEADER MATRIX ===")
base = {"Origin": "https://pw.eduvibe.cc.cd", "Referer": "https://pw.eduvibe.cc.cd/"}
fp64 = secrets.token_hex(32)
tests = [
    ("A count minimal", "GET", "https://api.penpencil.cc.cd/count", None, dict(base)),
    ("B count +CT", "GET", "https://api.penpencil.cc.cd/count", None, {**base, "Content-Type": "application/json"}),
    ("C bypass minimal", "POST", "https://api.penpencil.cc.cd/bypass", {}, {**base, "Content-Type": "application/json"}),
    ("D bypass +fp64", "POST", "https://api.penpencil.cc.cd/bypass", {}, {**base, "Content-Type": "application/json", "x-device-fp": fp64}),
    ("E bypass +fp+accept", "POST", "https://api.penpencil.cc.cd/bypass", {}, {**base, "Content-Type": "application/json", "x-device-fp": fp64, "Accept": "*/*", "Accept-Language": "en-IN,en;q=0.9"}),
    ("F bypass refbatch", "POST", "https://api.penpencil.cc.cd/bypass", {}, {"Origin": "https://pw.eduvibe.cc.cd", "Referer": "https://pw.eduvibe.cc.cd/infinite-practice?batchId=678b4cf5a3a368218a2b16e7", "Content-Type": "application/json", "x-device-fp": fp64}),
    ("G bypass lowercase-hdrs", "POST", "https://api.penpencil.cc.cd/bypass", {}, {"origin": "https://pw.eduvibe.cc.cd", "referer": "https://pw.eduvibe.cc.cd/", "content-type": "application/json", "x-device-fp": fp64}),
]
for label, method, url, body, hdrs in tests:
    st, rh, b = req(method, url, body, hdrs)
    print(f"{label}: {st} ct={rh.get('Content-Type')} len={len(b)} server={rh.get('Server')} cfray={rh.get('Cf-Ray')}")
    print("   ", b[:200].replace("\n", " "))
print("DONE")
