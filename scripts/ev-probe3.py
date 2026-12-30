import re, urllib.request, urllib.error, subprocess, json

UA = {"User-Agent": "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36",
      "Origin": "https://pw.eduvibe.cc.cd", "Referer": "https://pw.eduvibe.cc.cd/infinite-practice?batchId=678b4cf5a3a368218a2b16e7"}
BID = "678b4cf5a3a368218a2b16e7"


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
z_code = extract_fn(txt, "function z(")
print("z_code len:", len(z_code or ""))

pairs = {}
for m in re.finditer(r'D\("((?:[^"\\]|\\.)*)",\s*(-?\d+)\)', z_code):
    pairs[(m.group(1), int(m.group(2)))] = True
for m in re.finditer(r'B\(\s*(-?\d+)\s*,\s*"((?:[^"\\]|\\.)*)"\)', z_code):
    pairs[(m.group(2), int(m.group(1)) + 210)] = True
for m in re.finditer(r'f\("((?:[^"\\]|\\.)*)",\s*(-?\d+)\)', z_code):
    pairs[(m.group(1), int(m.group(2)) + 817)] = True
pair_list = [{"k": k, "n": n} for (k, n) in sorted(pairs)]
print("z pairs:", len(pair_list))

node_script = """
const fs = require("fs");
%s
%s
const __arr = q().slice();
const __rot = __arr.slice(151).concat(__arr.slice(0, 151));
q = function () { return __rot; };
function D(l, d) { return B(d - 210, l); }
const pairs = JSON.parse(fs.readFileSync("/tmp/pairs.json", "utf8"));
const out = {};
for (const p of pairs) { try { out[p.k + "|" + p.n] = D(p.k, p.n); } catch (e) { out[p.k + "|" + p.n] = "ERR"; } }
fs.writeFileSync("/tmp/decoded.json", JSON.stringify(out));
console.log("decoded", Object.keys(out).length);
""" % (q_code, b_code)
open("/tmp/pairs.json", "w").write(json.dumps(pair_list))
open("/tmp/decode.cjs", "w").write(node_script)
r = subprocess.run(["node", "/tmp/decode.cjs"], capture_output=True, text=True, timeout=120)
print(r.stdout, r.stderr[:1000])
decoded = json.load(open("/tmp/decoded.json"))


def ann_f(m):
    v = decoded.get(f"{m.group(1)}|{int(m.group(2)) + 817}", "?")
    return f'f("{m.group(1)}",{m.group(2)})=<%s>' % v


def ann_d(m):
    v = decoded.get(f"{m.group(1)}|{m.group(2)}", "?")
    return f'D("{m.group(1)}",{m.group(2)})=<%s>' % v


def ann_b(m):
    v = decoded.get(f"{m.group(2)}|{int(m.group(1)) + 210}", "?")
    return f'B({m.group(1)},"{m.group(2)}")=<%s>' % v


ann = re.sub(r'f\("((?:[^"\\]|\\.)*)",\s*(-?\d+)\)', ann_f, z_code)
ann = re.sub(r'D\("((?:[^"\\]|\\.)*)",\s*(-?\d+)\)', ann_d, ann)
ann = re.sub(r'B\(\s*(-?\d+)\s*,\s*"((?:[^"\\]|\\.)*)"\)', ann_b, ann)
print("\n=== z() ANNOTATED ===")
print(ann[:14000])

host = get("https://pw.eduvibe.cc.cd/assets/index-DJNTPB7B.js").decode("utf-8", "ignore")
i = host.find("authApiUrl")
print("\n=== HOST authApiUrl context ===")
print(host[max(0, i - 2500): i + 700].replace("\n", " ")[:3400] if i >= 0 else "not found")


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


print("\n=== BYPASS REPLAY (full bodies for errors) ===")
for base in ["https://api.penpencil.cc.cd", "https://api.pw.live"]:
    st, body = req("POST", base + "/bypass", body={})
    print(f"POST {base}/bypass -> {st}")
    print("BODY:", body[:1000].replace("\n", " "))
print("DONE")
