import re, urllib.request, subprocess, json, sys, os

UA = {"User-Agent": "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def snippet(text, needle, before=400, after=1600):
    i = text.find(needle)
    if i < 0:
        return "(not found)"
    return text[max(0, i - before): i + after].replace("\n", " ")


files = {
    "auth-remoteEntry.js": "https://auth.pw.eduvibe.cc.cd/remoteEntry.js",
    "auth-main.js": "https://auth.pw.eduvibe.cc.cd/main-3.36c381b5.js",
    "host-index.js": "https://pw.eduvibe.cc.cd/assets/index-DJNTPB7B.js",
}
texts = {}
for name, url in files.items():
    try:
        data = get(url)
        txt = data.decode("utf-8", "ignore")
        texts[name] = txt
        with open(f"/tmp/{name}", "w") as f:
            f.write(txt)
        print("fetched", name, len(data))
    except Exception as e:
        print("FAILED", name, repr(e))

for name, txt in texts.items():
    print(f"\n===== {name} =====")
    print("moduleMap snippet:", snippet(txt, "moduleMap", 200, 1200)[:1500])
    i = txt.find("loginWithBypass")
    print("loginWithBypass idx:", i)
    if i >= 0:
        print("around loginWithBypass:", txt[max(0, i - 1200): i + 900].replace("\n", " ")[:2200])
    # decoder definition candidates: function X( / function D(
    for fn in ["function X(", "function D("]:
        j = txt.find(fn)
        if j >= 0:
            print(f"decoder {fn} at {j}:", txt[j: j + 1800].replace("\n", " ")[:1900])

# ---- dynamic attempt: load auth remoteEntry in Node with stubs, call loginWithBypass with fake fetch
node_script = r'''
const fs = require("fs");
const vm = require("vm");
const store = new Map();
globalThis.self = globalThis;
globalThis.window = globalThis;
globalThis.navigator = { userAgent: "Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 Chrome/126 Mobile Safari/537.36", platform: "Linux" };
globalThis.location = { href: "https://pw.eduvibe.cc.cd/", origin: "https://pw.eduvibe.cc.cd", pathname: "/", search: "", protocol: "https:" };
globalThis.document = {
  documentElement: { style: {} }, body: null, head: { appendChild(){} },
  createElement: () => ({ style:{}, setAttribute(){}, appendChild(){} }),
  querySelector: () => null, querySelectorAll: () => [], addEventListener(){}, removeEventListener(){},
};
globalThis.localStorage = {
  getItem: k => (store.has(k) ? store.get(k) : null),
  setItem: (k,v) => store.set(k, String(v)),
  removeItem: k => store.delete(k),
};
globalThis.sessionStorage = globalThis.localStorage;
globalThis.CustomEvent = class { constructor(type, init){ this.type=type; Object.assign(this, init||{});} };
globalThis.addEventListener = () => {};
globalThis.removeEventListener = () => {};
globalThis.fetch = async (url, opts={}) => {
  const rec = { url: String(url), method: opts.method || "GET", headers: opts.headers || null, body: opts.body || null };
  console.log("FETCH-CAPTURED:", JSON.stringify(rec).slice(0, 3000));
  return {
    ok: true, status: 200,
    headers: { get: () => "application/json" },
    json: async () => ({ success: true, data: { accessToken: "FAKE_TOKEN", refreshToken: "FAKE_REFRESH", token: "FAKE_TOKEN", user: { id: 999 } } }),
    text: async () => JSON.stringify({ success: true, data: { accessToken: "FAKE_TOKEN" } }),
  };
};
const before = new Set(Object.keys(globalThis));
try {
  const code = fs.readFileSync("/tmp/auth-remoteEntry.js", "utf8");
  vm.runInThisContext(code, { filename: "auth-remoteEntry.js" });
  console.log("remoteEntry loaded OK");
} catch (e) {
  console.log("remoteEntry load ERROR:", String(e && e.stack || e).slice(0, 2000));
}
const added = Object.keys(globalThis).filter(k => !before.has(k));
console.log("new globals:", added.slice(0, 50));
(async () => {
  for (const key of added) {
    const obj = globalThis[key];
    if (obj && typeof obj === "object") {
      console.log("global", key, "type", typeof obj, "keys:", Object.keys(obj).slice(0,30));
      if (typeof obj.get === "function") {
        const exposes = ["./AuthClient", "./authClient", "./Auth", "./index", "./AuthPage", "./LoginPage"];
        for (const ex of exposes) {
          try {
            const factory = await obj.get(ex);
            const mod = typeof factory === "function" ? factory() : factory;
            console.log("EXPOSE", ex, "keys:", mod ? Object.keys(mod).slice(0,40) : mod);
            const cands = [mod && mod.authClient, mod && mod.default, mod];
            for (const c of cands) {
              if (c && typeof c.loginWithBypass === "function") {
                console.log("FOUND loginWithBypass on expose", ex);
                try { const r = await c.loginWithBypass(); console.log("loginWithBypass result:", JSON.stringify(r).slice(0,1000)); }
                catch (e) { console.log("loginWithBypass ERROR:", String(e && e.stack || e).slice(0,1500)); }
              }
            }
          } catch (e) {
            console.log("expose", ex, "err:", String(e).slice(0,300));
          }
        }
      }
    }
  }
  console.log("NODE ATTEMPT DONE");
})();
'''
with open("/tmp/try.cjs", "w") as f:
    f.write(node_script)
print("\n===== NODE DYNAMIC ATTEMPT =====")
try:
    r = subprocess.run(["node", "/tmp/try.cjs"], capture_output=True, text=True, timeout=60)
    print("STDOUT:\n", r.stdout[:12000])
    print("STDERR:\n", r.stderr[:4000])
    print("node exit:", r.returncode)
except Exception as e:
    print("node attempt failed:", repr(e))
print("DONE")
