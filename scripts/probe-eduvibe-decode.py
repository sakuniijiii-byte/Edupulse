import re, urllib.request, subprocess, json

UA = {"User-Agent": "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def extract_balanced(text, start):
    """start = index of '{'; return substring start..matching '}' inclusive."""
    depth = 0
    i = start
    in_str = None
    esc = False
    while i < len(text):
        ch = text[i]
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == in_str:
                in_str = None
        else:
            if ch in ("'", '"', "`"):
                in_str = ch
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    return text[start: i + 1]
        i += 1
    raise ValueError("unbalanced")


def extract_fn(text, sig):
    i = text.find(sig)
    if i < 0:
        return None
    b = text.find("{", i)
    body = extract_balanced(text, b)
    return text[i:b] + body


txt = get("https://auth.pw.eduvibe.cc.cd/main-3.36c381b5.js").decode("utf-8", "ignore")
print("auth-main bytes:", len(txt))

q_code = extract_fn(txt, "function q(")
b_code = extract_fn(txt, "function B(")
print("q_code head:", (q_code or "")[:300].replace("\n", " "))
print("b_code head:", (b_code or "")[:200].replace("\n", " "))
if not q_code or not b_code:
    print("FAILED to extract decoder")
    raise SystemExit(0)

# rotation IIFE: (function(l,d){var f=q(); while(!0){try{...parseInt...}}})(q,NUM);
qi = txt.find("function q(")
q_end = qi + len(q_code)
print("context before q:", txt[max(0, qi - 400):qi].replace("\n", " ")[-400:])
rot_code = ""
idx = txt.find("})(q,", max(0, qi - 2000))
if idx >= 0:
    start = txt.rfind("(function", max(0, idx - 5000), idx)
    semi = txt.find(";", idx)
    rot_code = txt[start:semi + 1]
    print("rotation found at", start, "len", len(rot_code))
    print("rotation head:", rot_code[:500].replace("\n", " "))
    print("rotation tail:", rot_code[-300:].replace("\n", " "))
else:
    print("no })(q, rotation call found")
    for m in re.finditer(r"while\(!0\)", txt):
        s = max(0, m.start() - 200)
        print("while ctx:", txt[s: m.start() + 400].replace("\n", " ")[:650])
        break

pairs = {}
for m in re.finditer(r'D\("((?:[^"\\]|\\.)*)",\s*(-?\d+)\)', txt):
    pairs[(m.group(1), int(m.group(2)))] = True
# B(num, "key") direct calls -> equivalent D(key, num+210)
for m in re.finditer(r'B\(\s*(-?\d+)\s*,\s*"((?:[^"\\]|\\.)*)"\)', txt):
    pairs[(m.group(2), int(m.group(1)) + 210)] = True
pair_list = [{"k": k, "n": n} for (k, n) in sorted(pairs)]
print("direct D pairs:", len(pair_list))

# loginWithBypass decoded calls (wrapper d(a,b)=D(a,b+169) in auth-main)
login_calls = [("jl7W", 847 + 169), ("tKL*", 903 + 169), ("Q3TH", 870 + 169), ("9NXM", 916 + 169), ("eGyq", 389 + 169)]
# config getter Z calls: D("Mf3M",782), D("uLhz",663), D("%zW@",1079)
login_calls += [("Mf3M", 782), ("uLhz", 663), ("%zW@", 1079)]

node_script = """
const fs = require("fs");
%s
%s
%s
function D(l, d) { return B(d - 210, l); }
const pairs = JSON.parse(fs.readFileSync("/tmp/pairs.json", "utf8"));
const baseArr = q().slice();
console.log("array len:", baseArr.length);
function decodeAll(shift) {
  const rot = baseArr.slice(shift).concat(baseArr.slice(0, shift));
  q = function () { return rot; };
  B.igIaYK = {}; B.dJgpOw = undefined; delete B.GGNhIQ;
  let score = 0; const out = {};
  for (const p of pairs) {
    try { const v = D(p.k, p.n); out[p.k + "|" + p.n] = v; if (/^[\x20-\x7e]+$/.test(v)) score++; } catch (e) {}
  }
  return { score, out };
}
let best = { score: -1, shift: 0, out: null };
for (let s = 0; s < baseArr.length; s++) {
  const r = decodeAll(s);
  if (r.score > best.score) best = { score: r.score, shift: s, out: r.out };
}
console.log("BEST SHIFT:", best.shift, "score:", best.score, "/", pairs.length);
decodeAll(best.shift);
const login = %s;
console.log("=== LOGIN CALLS DECODED (best shift) ===");
for (const [k, n] of login) { try { console.log(k, n, "=>", JSON.stringify(D(k, n))); } catch (e) { console.log(k, n, "ERR", e.message); } }
fs.writeFileSync("/tmp/decoded.json", JSON.stringify(best.out, null, 1));
console.log("decoded total:", Object.keys(best.out).length);
""" % (q_code, "", b_code, json.dumps(login_calls))

with open("/tmp/pairs.json", "w") as f:
    json.dump(pair_list, f)
with open("/tmp/decode.cjs", "w") as f:
    f.write(node_script)

r = subprocess.run(["node", "/tmp/decode.cjs"], capture_output=True, text=True, timeout=120)
print(r.stdout[:6000])
print("STDERR:", r.stderr[:2000])

try:
    decoded = json.load(open("/tmp/decoded.json"))
except Exception as e:
    print("no decoded.json:", repr(e)); raise SystemExit(0)

vals = {}
for key, v in decoded.items():
    if isinstance(v, str) and not v.startswith("ERR"):
        vals.setdefault(v, []).append(key)

keywords = ["auth", "token", "login", "user", "guest", "bypass", "device", "finger", "profile",
            "refresh", "email", "password", "otp", "google", "session", "bearer", "client"]
print("\n=== INTERESTING DECODED STRINGS ===")
shown = 0
for v in sorted(vals.keys()):
    lv = v.lower()
    if ("/" in v or "://" in v or any(k in lv for k in keywords) or v in ("POST", "GET", "PUT", "DELETE", "trim", "replace", "concat")) and len(v) < 220:
        print(repr(v), " <- ", vals[v][0])
        shown += 1
        if shown >= 500:
            print("... truncated at 500")
            break
print("unique decoded strings:", len(vals))
print("\n=== ALL PRINTABLE DECODED STRINGS ===")
n_all = 0
for v in sorted(vals.keys()):
    if len(v) >= 3 and all(32 <= ord(c) < 127 for c in v):
        print(repr(v))
        n_all += 1
        if n_all >= 700:
            print("... truncated")
            break
print("DONE")
