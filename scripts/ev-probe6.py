import http.cookiejar, json, re, secrets, urllib.request, urllib.error

MUA = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"


def get(url):
    r = urllib.request.Request(url, headers={"User-Agent": MUA})
    with urllib.request.urlopen(r, timeout=30) as resp:
        return resp.read().decode("utf-8", "ignore")


files = {
    "auth-main": "https://auth.pw.eduvibe.cc.cd/main-3.36c381b5.js",
    "auth-remote": "https://auth.pw.eduvibe.cc.cd/remoteEntry.js",
    "host-index": "https://pw.eduvibe.cc.cd/assets/index-DJNTPB7B.js",
}
for name, url in files.items():
    try:
        txt = get(url)
    except Exception as e:
        print(name, "FAILED", repr(e)); continue
    print(f"\n=== {name} bytes={len(txt)}")
    for kw in ["getRandomValues", "subtle", "digest", "sign(", "HMAC", "pbkdf2", "x-device-fp", "device-fp"]:
        print(f"  {kw}: {len(re.findall(re.escape(kw), txt))}")
    zi = txt.find("function z(")
    if zi >= 0:
        print("  z() imports context (2500 before):")
        print("   ", txt[max(0, zi - 2500):zi].replace("\n", " ")[-1600:])
    for kw in ["subtle", "getRandomValues"]:
        for m in list(re.finditer(kw, txt))[:2]:
            print(f"  ctx {kw}:", txt[max(0, m.start() - 700): m.start() + 700].replace("\n", " ")[:1500])

print("\n=== COOKIE JAR TEST ===")
jar = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))


def jreq(method, url, body=None, headers=None):
    h = {"User-Agent": MUA, "Origin": "https://pw.eduvibe.cc.cd", "Referer": "https://pw.eduvibe.cc.cd/"}
    if headers: h.update(headers)
    data = json.dumps(body).encode() if body is not None else None
    if data: h["Content-Type"] = "application/json"
    r = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with opener.open(r, timeout=30) as resp:
            return resp.status, dict(resp.headers), resp.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers or {}), e.read().decode("utf-8", "ignore")
    except Exception as e:
        return -1, {}, repr(e)


st, rh, b = jreq("GET", "https://api.penpencil.cc.cd/count")
print("GET /count", st, "set-cookie:", rh.get("Set-Cookie"), "| server:", rh.get("Server"), "| cf-ray:", rh.get("CF-Ray") or rh.get("cf-ray"))
print("  cookies in jar:", [(c.name, len(c.value)) for c in jar])
fp = secrets.token_hex(32)
st, rh, b = jreq("POST", "https://api.penpencil.cc.cd/bypass", {}, {"x-device-fp": fp})
print("POST /bypass w/jar+fp", st, b[:300].replace("\n", " "))
print("  set-cookie:", rh.get("Set-Cookie"))
st, rh, b = jreq("GET", "https://api.penpencil.cc.cd/")
print("GET / root", st, "server:", rh.get("Server"), "set-cookie:", rh.get("Set-Cookie"))
print("  body:", b[:300].replace("\n", " "))
print("DONE")
