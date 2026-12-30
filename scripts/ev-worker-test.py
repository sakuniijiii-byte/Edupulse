import json, urllib.request, urllib.error

BASE = "https://pwsecure.gourav23032009.workers.dev/api/pw/v3"


def req(method, url, bid, body=None):
    headers = {
        "accept": "*/*",
        "content-type": "application/json",
        "origin": "https://pwx.pages.dev",
        "referer": f"https://pwx.pages.dev/batch/{bid}/infinite-practice",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36",
    }
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(r, timeout=30) as resp:
            return resp.status, resp.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "ignore")
    except Exception as e:
        return -1, repr(e)


for bid, label in [("676e4dee1ec923bc192f38c9", "known-11thJEE"), ("678b4cf5a3a368218a2b16e7", "user-batch")]:
    url = f"{BASE}/batches/{bid}/infinitePractice/subjects"
    st, body = req("GET", url, bid)
    print(f"{label} GET subjects -> {st}")
    print("  ", body[:900].replace("\n", " "))
    if st == 200:
        try:
            j = json.loads(body)
            data = j.get("data") or {}
            subs = data.get("subjects") or []
            print("  examCategory:", data.get("examCategory"), "subjects:", [(s.get("subjectId"), s.get("englishName")) for s in subs])
            if subs:
                sid = subs[0].get("subjectId")
                st2, b2 = req("GET", f"{BASE}/batches/{bid}/infinitePractice/chapters?subjectId={sid}", bid)
                print(f"  GET chapters ({sid}) -> {st2}: {b2[:600]!r}")
        except Exception as e:
            print("  parse err", repr(e))
print("DONE")
