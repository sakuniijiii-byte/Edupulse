import json, os, secrets
from curl_cffi import requests as creq

BID = "678b4cf5a3a368218a2b16e7"
CAP = "eduvibe-capture"
os.makedirs(CAP, exist_ok=True)
BASE = "https://api.penpencil.cc.cd"
H0 = {"Origin": "https://pw.eduvibe.cc.cd", "Referer": "https://pw.eduvibe.cc.cd/"}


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


def summ(r):
    try:
        j = r.json()
    except Exception:
        return f"nonjson len={len(r.text)} head={r.text[:160]!r}"
    if isinstance(j, dict):
        s = f"keys={list(j.keys())[:15]}"
        d = j.get("data")
        if isinstance(d, dict):
            s += f" dataKeys={list(d.keys())[:20]}"
        elif isinstance(d, list):
            s += f" dataList={len(d)}"
        return s
    return type(j).__name__


for imp in ["chrome124", "chrome120", "safari17_0"]:
    print(f"\n=== impersonate={imp} ===")
    try:
        s = creq.Session(impersonate=imp)
        r = s.get(BASE + "/count", headers=H0, timeout=30)
        print("GET /count ->", r.status_code, summ(r))
        fp = secrets.token_hex(32)
        r = s.post(BASE + "/bypass", json={}, headers={**H0, "Content-Type": "application/json", "x-device-fp": fp}, timeout=30)
        print("POST /bypass ->", r.status_code, summ(r))
        if r.status_code != 200:
            print("  body:", r.text[:300].replace("\n", " "))
            continue
        toks = find_tokens(r.json())
        for p, v in toks:
            print(f"  token field {p} len={len(v)}")
        if not toks:
            continue
        toks.sort(key=lambda x: (0 if "access" in x[0].lower() else 1, x[0]))
        token = toks[0][1]
        print("  token from", toks[0][0])
        hs = {**H0, "Authorization": "Bearer " + token}
        r = s.get(f"{BASE}/infinite-practice/subjects?batchId={BID}", headers=hs, timeout=30)
        print("GET subjects ->", r.status_code, summ(r))
        if r.status_code == 200:
            with open(os.path.join(CAP, "subjects.json"), "w") as f:
                f.write(r.text)
            j = r.json()
            data = j.get("data") or {}
            print("  examCategory:", data.get("examCategory"), "exams:", data.get("exams"))
            subs = data.get("subjects") or []
            for sb in subs:
                print("  SUBJECT:", sb.get("subjectId"), sb.get("englishName"), sb.get("hindiName"))
            if subs:
                sid = subs[0].get("subjectId")
                r = s.get(f"{BASE}/infinite-practice/chapters?batchId={BID}&subjectId={sid}", headers=hs, timeout=30)
                print("GET chapters ->", r.status_code, summ(r))
                if r.status_code == 200:
                    with open(os.path.join(CAP, "chapters-first-subject.json"), "w") as f:
                        f.write(r.text)
                    chs = r.json().get("data") or []
                    print("  chapters count:", len(chs))
                    for c in chs[:5]:
                        print("  CHAPTER:", c.get("chapterId"), c.get("englishName"), "classId:", c.get("classId"))
        break
    except Exception as e:
        print("ERR", repr(e)[:400])
print("DONE")
