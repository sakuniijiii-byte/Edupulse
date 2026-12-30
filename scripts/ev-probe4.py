import re, urllib.request, urllib.error, subprocess, json, secrets

UA = {"User-Agent": "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36",
      "Origin": "https://pw.eduvibe.cc.cd", "Referer": "https://pw.eduvibe.cc.cd/"}


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA["User-Agent"]})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def extract_balanced(text, start):
    depth = 0; i = start; in_s = None; esc = False
    while i < len(text):
        ch = text[i]
        if in_s:
            if esc: esc = False
            elif ch == "\\": esc = True
            elif ch == in_s: in_s = None
        else:
            if ch in ("'", '"', "`"): in_s = ch
            elif ch == "{": depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0: return text[start: i + 1]
        i += 1
    raise ValueError("unbalanced")


def extract_fn(text, sig):
    i = text.find(sig)
    if i < 0: return None
    b = text.find("{", i)
    return text[i:b] + extract_balanced(text, b)


txt = get("https://auth.pw.eduvibe.cc.cd/main-3.36c381b5.js").decode("utf-8", "ignore")
q_code = extract_fn(txt, "function q(")
b_code = extract_fn(txt, "function B(")
print("decoder extracted:", bool(q_code), bool(b_code))

for m in list(re.finditer(r"getRandomValues", txt))[:3]:
    s = max(0, m.start() - 900)
    print("\n--- getRandomValues context ---")
    print(txt[s: m.start() + 900].replace("\n", " ")[:1900])

keys = set()
for m in re.finditer(r'\w+\("([^"]{3,8})",\s*-?\d+\)', txt):
    keys.add(m.group(1))
for m in re.finditer(r'\w+\(-?\d+,\s*"([^"]{3,8})"\)', txt):
    keys.add(m.group(1))
print("candidate keys:", len(keys))

node_script = """
const fs = require("fs");
%s
%s
const __arr = q().slice();
const __rot = __arr.slice(151).concat(__arr.slice(0, 151));
q = function () { return __rot; };
function D(l, d) { return B(d - 210, l); }
const keys = JSON.parse(fs.readFileSync("/tmp/keys.json", "utf8"));
const found = new Set();
let tries = 0;
for (const k of keys) {
  for (let n = 200; n <= 1800; n++) {
    B.igIaYK = {};
    tries++;
    let v;
    try { v = D(k, n); } catch (e) { continue; }
    if (v.length >= 3 && /^[ -~]+$/.test(v) && /[A-Za-z]{2,}/.test(v)) found.add(v);
  }
}
console.log("tries", tries, "unique printable", found.size);
fs.writeFileSync("/tmp/allstrings.json", JSON.stringify([...found].sort()));
""" % (q_code, b_code)
open("/tmp/keys.json", "w").write(json.dumps(sorted(keys)))
open("/tmp/brute.cjs", "w").write(node_script)
r = subprocess.run(["node", "/tmp/brute.cjs"], capture_output=True, text=True, timeout=900)
print(r.stdout, r.stderr[:1500])

try:
    allstr = json.load(open("/tmp/allstrings.json"))
except Exception as e:
    print("no allstrings:", repr(e)); raise SystemExit(0)
print("total strings:", len(allstr))
kw = ["signature", "sign", "hmac", "secret", "fp", "finger", "device", "x-", "auth", "bypass", "token", "header"]
print("\n=== KEYWORD STRINGS ===")
for s in allstr:
    if any(k in s.lower() for k in kw):
        print(repr(s))
print("\n=== STRINGS WITH / (paths) ===")
n = 0
for s in allstr:
    if "/" in s and len(s) < 160:
        print(repr(s)); n += 1
        if n >= 120: break


def req(method, url, body=None, extra=None):
    h = dict(UA); data = None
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


print("\n=== BYPASS WITH x-device-fp guesses ===")
for label, fp in [("hex32", secrets.token_hex(16)), ("hex64", secrets.token_hex(32)), ("hex16", secrets.token_hex(8))]:
    st, body = req("POST", "https://api.penpencil.cc.cd/bypass", body={}, extra={"x-device-fp": fp})
    print(label, "->", st, body[:500].replace("\n", " "))
print("DONE")
