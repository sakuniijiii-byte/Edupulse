import http.client, json, os, secrets, urllib.parse

CAP = "eduvibe-capture"
os.makedirs(CAP, exist_ok=True)
BID = "678b4cf5a3a368218a2b16e7"
MUA = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"
FP = secrets.token_hex(32)


def call(method, url, headers, body=None):
    p = urllib.parse.urlparse(url)
    path = p.path + (("?" + p.query) if p.query else "")
    conn = http.client.HTTPSConnection(p.netloc, 443, timeout=30)
    conn.putrequest(method, path, skip_accept_encoding=True)
    hdrs = list(headers)
    if body is not None:
        hdrs.append(("Content-Length", str(len(body))))
    for k, v in hdrs:
        conn.putheader(k, v)
    conn.endheaders(body)
    r = conn.getresponse()
    data = r.read().decode("utf-8", "ignore")
    rh = {k.lower(): v for k, v in r.getheaders()}
    conn.close()
    return r.status, rh, data


def h_variants(token=None, fp=None, order="A"):
    h = [("User-Agent", MUA), ("Origin", "https://pw.eduvibe.cc.cd"), ("Referer", "https://pw.eduvibe.cc.cd/")]
    if order == "B":
        h = [("Content-Type", "application/json")] + h
    else:
        h = h + [("Content-Type", "application/json")]
    if fp:
        h.append(("x-device-fp", fp))
    if token:
        h.append(("Authorization", "bearer " + token))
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
        return f"nonjson len={len(body)} head={body[:160]!r}"
    if isinstance(j, dict):
        s = f"keys={list(j.keys())[:15]}"
        d = j.get("data")
        if isinstance(d, dict):
            s += f" dataKeys={list(d.keys())[:18]}"
        elif isinstance(d, list):
            s += f" dataList={len(d)}"
        return s
    return type(j).__name__


token = None
for label, order, body in [
    ("A-order fp body{}", "A", b"{}"),
    ("A-order fp noboby", "A", b""),
    ("B-order fp body{}", "B", b"{}"),
    ("A-order nofp body{}", "A", b"{}"),
]:
    fp = FP if "nofp" not in label else None
    st, rh, b = call("POST", "https://auth.penpencil.cc.cd/bypass", h_variants(fp=fp, order=order), body)
    print(f"bypass [{label}] -> {st} ct={rh.get('content-type')} :: {summ(b)}")
    if st >= 400:
        print("   body:", b[:240].replace("\n", " "))
    if st == 200:
        toks = find_tokens(json.loads(b))
        for pth, v in toks:
            print(f"  token field {pth} len={len(v)}")
        if toks:
            toks.sort(key=lambda x: (0 if "access" in x[0].lower() else 1, x[0]))
            token = toks[0][1]
            print("  using token from", toks[0][0])
            break

if not token:
    print("NO TOKEN")
    raise SystemExit(0)

API = "https://api.penpencil.cc.cd"
st, rh, b = call("GET", f"{API}/infinite-practice/subjects?batchId={BID}", h_variants(token=token, fp=FP))
print(f"GET subjects -> {st} :: {summ(b)}")
if st != 200:
    print("  body:", b[:400].replace("\n", " "))
    raise SystemExit(0)
open(os.path.join(CAP, "subjects.json"), "w").write(b)
j = json.loads(b)
data = j.get("data") or {}
subs = data.get("subjects") or []
print("  examCategory:", data.get("examCategory"), "exams:", data.get("exams"))
for s in subs:
    print("  SUBJECT:", s.get("subjectId"), s.get("englishName"), s.get("hindiName"))

for s in subs:
    sid = s.get("subjectId")
    st, rh, b = call("GET", f"{API}/infinite-practice/chapters?batchId={BID}&subjectId={sid}", h_variants(token=token, fp=FP))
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
    st, rh, b = call("POST", f"{API}/infinite-practice/start-test", h_variants(token=token, fp=FP), json.dumps(payload).encode())
    print(f"POST start-test ({ch.get('englishName')}) -> {st} :: {summ(b)}")
    if st != 200:
        print("  body:", b[:500].replace("\n", " "))
        continue
    open(os.path.join(CAP, f"start-test-{ch.get('chapterId')}.json"), "w").write(b)
    sj = json.loads(b)
    sdata = sj.get("data") or {}
    qs = sdata.get("questions") or []
    tid = sdata.get("_id") or sdata.get("id") or ""
    print("  testId present:", bool(tid), "questions:", len(qs))
    if qs:
        print("  first question keys:", list(qs[0].keys())[:30])
        print("  first question (truncated):", json.dumps(qs[0])[:1200])
    if tid and qs:
        q0 = qs[0]
        qid = str(q0.get("_id") or q0.get("id") or "")
        opt = (q0.get("options") or [{}])[0] or {}
        oid = str(opt.get("_id") or opt.get("id") or "")
        sub_body = json.dumps({"qId": qid, "questionId": qid, "selectedOptionId": oid, "optionId": oid}).encode()
        st, rh, b = call("POST", f"{API}/infinite-practice/submit-question?testId={tid}", h_variants(token=token, fp=FP), sub_body)
        print(f"POST submit-question -> {st} :: {summ(b)}")
        print("  body:", b[:1500].replace("\n", " "))
        if st == 200:
            open(os.path.join(CAP, "submit-question.json"), "w").write(b)
        st, rh, b = call("POST", f"{API}/infinite-practice/submit-test", h_variants(token=token, fp=FP), json.dumps({"testId": tid}).encode())
        print(f"POST submit-test -> {st} :: {summ(b)}")
        print("  body:", b[:800].replace("\n", " "))
        if st == 200:
            open(os.path.join(CAP, "submit-test.json"), "w").write(b)
    break
print("DONE")
