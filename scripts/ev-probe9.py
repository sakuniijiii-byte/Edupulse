import json, os, secrets, urllib.request, urllib.error

CAP = "eduvibe-capture"
os.makedirs(CAP, exist_ok=True)
BID = "678b4cf5a3a368218a2b16e7"
MUA = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"
FP = secrets.token_hex(32)


def ucall(method, url, headers, body=None):
    h = {"User-Agent": MUA}
    h.update(headers)
    r = urllib.request.Request(url, data=body, headers=h, method=method)
    try:
        with urllib.request.urlopen(r, timeout=30) as resp:
            return resp.status, dict(resp.headers), resp.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers or {}), e.read().decode("utf-8", "ignore")
    except Exception as e:
        return -1, {}, repr(e)


def base_h(token=None, fp=None):
    h = {"Origin": "https://pw.eduvibe.cc.cd", "Referer": "https://pw.eduvibe.cc.cd/", "Content-Type": "application/json"}
    if fp:
        h["x-device-fp"] = fp
    if token:
        h["Authorization"] = "bearer " + token
    return h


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


def summ(body):
    try:
        j = json.loads(body)
    except Exception:
        return f"nonjson len={len(body)} head={body[:140]!r}"
    if isinstance(j, dict):
        s = f"keys={list(j.keys())[:15]}"
        d = j.get("data")
        if isinstance(d, dict):
            s += f" dataKeys={list(d.keys())[:18]}"
        elif isinstance(d, list):
            s += f" dataList={len(d)}"
        return s
    return type(j).__name__


AUTH = "https://auth.penpencil.cc.cd/bypass"
token = None
attempts = [
    ("urllib fp body{}", lambda: ucall("POST", AUTH, base_h(fp=FP), b"{}")),
    ("urllib fp nobody", lambda: ucall("POST", AUTH, base_h(fp=FP), None)),
    ("urllib nofp body{}", lambda: ucall("POST", AUTH, base_h(), b"{}")),
]
for label, fn in attempts:
    st, rh, b = fn()
    print(f"bypass [{label}] -> {st} ct={rh.get('Content-Type')} :: {summ(b)}")
    if st >= 400:
        print("   body:", b[:240].replace("\n", " "))
    if st == 200:
        try:
            toks = find_tokens(json.loads(b))
        except Exception:
            toks = []
        for pth, v in toks:
            print(f"  token field {pth} len={len(v)}")
        if toks:
            toks.sort(key=lambda x: (0 if "access" in x[0].lower() else 1, x[0]))
            token = toks[0][1]
            print("  using token from", toks[0][0])
            break

if not token:
    print("--- curl_cffi attempt ---")
    try:
        from curl_cffi import requests as creq
        s = creq.Session(impersonate="chrome124")
        r = s.post(AUTH, data=b"{}", headers={"Origin": "https://pw.eduvibe.cc.cd", "Referer": "https://pw.eduvibe.cc.cd/", "Content-Type": "application/json", "x-device-fp": FP}, timeout=30)
        print("curl_cffi bypass ->", r.status_code, summ(r.text))
        if r.status_code >= 400:
            print("   body:", r.text[:240].replace("\n", " "))
        if r.status_code == 200:
            toks = find_tokens(r.json())
            for pth, v in toks:
                print(f"  token field {pth} len={len(v)}")
            if toks:
                toks.sort(key=lambda x: (0 if "access" in x[0].lower() else 1, x[0]))
                token = toks[0][1]
                print("  using token from", toks[0][0])
    except Exception as e:
        print("curl_cffi err:", repr(e)[:300])

if not token:
    print("NO TOKEN")
    raise SystemExit(0)

API = "https://api.penpencil.cc.cd"
st, rh, b = ucall("GET", f"{API}/infinite-practice/subjects?batchId={BID}", base_h(token=token, fp=FP))
print(f"GET subjects -> {st} :: {summ(b)}")
if st != 200:
    print("  body:", b[:500].replace("\n", " "))
    raise SystemExit(0)
open(os.path.join(CAP, "subjects.json"), "w").write(b)
data = json.loads(b).get("data") or {}
subs = data.get("subjects") or []
print("  examCategory:", data.get("examCategory"), "exams:", data.get("exams"))
for s in subs:
    print("  SUBJECT:", s.get("subjectId"), s.get("englishName"), s.get("hindiName"))

for s in subs:
    sid = s.get("subjectId")
    st, rh, b = ucall("GET", f"{API}/infinite-practice/chapters?batchId={BID}&subjectId={sid}", base_h(token=token, fp=FP))
    print(f"GET chapters {sid} -> {st} :: {summ(b)}")
    if st != 200:
        print("  body:", b[:300].replace("\n", " "))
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
    st, rh, b = ucall("POST", f"{API}/infinite-practice/start-test", base_h(token=token, fp=FP), json.dumps(payload).encode())
    print(f"POST start-test ({ch.get('englishName')}) -> {st} :: {summ(b)}")
    if st != 200:
        print("  body:", b[:600].replace("\n", " "))
        continue
    open(os.path.join(CAP, f"start-test-{ch.get('chapterId')}.json"), "w").write(b)
    sj = json.loads(b)
    sdata = sj.get("data") or {}
    qs = sdata.get("questions") or []
    tid = sdata.get("_id") or sdata.get("id") or ""
    print("  testId present:", bool(tid), "questions:", len(qs))
    if qs:
        print("  first question keys:", list(qs[0].keys())[:30])
        print("  first question (truncated):", json.dumps(qs[0])[:1500])
    if tid and qs:
        q0 = qs[0]
        qid = str(q0.get("_id") or q0.get("id") or "")
        opt = (q0.get("options") or [{}])[0] or {}
        oid = str(opt.get("_id") or opt.get("id") or "")
        sub_body = json.dumps({"qId": qid, "questionId": qid, "selectedOptionId": oid, "optionId": oid}).encode()
        st, rh, b = ucall("POST", f"{API}/infinite-practice/submit-question?testId={tid}", base_h(token=token, fp=FP), sub_body)
        print(f"POST submit-question -> {st} :: {summ(b)}")
        print("  body:", b[:1800].replace("\n", " "))
        if st == 200:
            open(os.path.join(CAP, "submit-question.json"), "w").write(b)
        st, rh, b = ucall("POST", f"{API}/infinite-practice/submit-test", base_h(token=token, fp=FP), json.dumps({"testId": tid}).encode())
        print(f"POST submit-test -> {st} :: {summ(b)}")
        print("  body:", b[:1000].replace("\n", " "))
        if st == 200:
            open(os.path.join(CAP, "submit-test.json"), "w").write(b)
    break
print("DONE")
