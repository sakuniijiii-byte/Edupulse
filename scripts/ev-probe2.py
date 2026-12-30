import json, os, re, urllib.request, urllib.error

UA = {"User-Agent": "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36",
      "Origin": "https://pw.eduvibe.cc.cd", "Referer": "https://pw.eduvibe.cc.cd/"}
BID = "678b4cf5a3a368218a2b16e7"
CAP = "eduvibe-capture"
os.makedirs(CAP, exist_ok=True)


def req(method, url, body=None, extra=None):
    h = dict(UA)
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        h["Content-Type"] = "application/json"
    if extra:
        h.update(extra)
    r = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(r, timeout=30) as resp:
            return resp.status, resp.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "ignore")
    except Exception as e:
        return -1, repr(e)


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


def summarize(body, limit=1200):
    try:
        j = json.loads(body)
    except Exception:
        return body[:limit]
    if isinstance(j, dict):
        s = f"keys={list(j.keys())[:15]}"
        d = j.get("data")
        if isinstance(d, dict):
            s += f" dataKeys={list(d.keys())[:20]}"
        elif isinstance(d, list):
            s += f" dataListLen={len(d)}"
        return s
    return type(j).__name__


candidates = [
    "https://api.penpencil.cc.cd",
    "https://api.pw.live",
    "https://auth.pw.eduvibe.cc.cd",
    "https://pw.eduvibe.cc.cd",
]
token = None
base_ok = None
for base in candidates:
    st, body = req("POST", base + "/bypass", body={})
    print(f"POST {base}/bypass -> {st}")
    print("  ", summarize(body))
    if st == 200:
        try:
            j = json.loads(body)
        except Exception:
            continue
        toks = find_tokens(j)
        for p, v in toks:
            print(f"  token field {p} len={len(v)}")
        if toks:
            toks.sort(key=lambda x: (0 if "access" in x[0].lower() else 1, x[0]))
            token = toks[0][1]
            base_ok = base
            print("  using token from", toks[0][0])
            break

if not token:
    print("NO TOKEN from any candidate base")
    raise SystemExit(0)

base = base_ok
print("\nBASE OK:", base)
variants = [
    {"Authorization": "Bearer " + token},
    {"Authorization": token},
    {"x-auth-token": token},
    {"token": token},
]
subjects = None
for i, hv in enumerate(variants):
    st, body = req("GET", f"{base}/infinite-practice/subjects?batchId={BID}", extra=hv)
    print(f"GET subjects variant{i} ({list(hv.keys())}) -> {st}: {summarize(body)}")
    if st == 200:
        subjects = body
        with open(os.path.join(CAP, "subjects.json"), "w") as f:
            f.write(body)
        j = json.loads(body)
        data = j.get("data") or {}
        print("  examCategory:", data.get("examCategory"), "exams:", data.get("exams"))
        for s in data.get("subjects") or []:
            print("  SUBJECT:", s.get("subjectId"), s.get("englishName"), s.get("hindiName"))
        used = hv
        break
else:
    used = variants[0]

if subjects:
    j = json.loads(subjects)
    subs = (j.get("data") or {}).get("subjects") or []
    if subs:
        sid = subs[0].get("subjectId")
        st, body = req("GET", f"{base}/infinite-practice/chapters?batchId={BID}&subjectId={sid}", extra=used)
        print(f"GET chapters subject={sid} -> {st}: {summarize(body)}")
        if st == 200:
            with open(os.path.join(CAP, "chapters-first-subject.json"), "w") as f:
                f.write(body)
            cj = json.loads(body)
            chs = cj.get("data") or []
            print("  chapters count:", len(chs))
            for c in chs[:5]:
                print("  CHAPTER:", c.get("chapterId"), c.get("englishName"), "classId:", c.get("classId"))
print("DONE")
