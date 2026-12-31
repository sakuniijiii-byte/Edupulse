#!/usr/bin/env python3
"""Read-only probe of public neetprep.com endpoints.

Re-runs the safe GET probes from docs/neetprep-endpoints.md and prints a
status table. Stdlib only; no traffic if DNS/egress to neetprep.com is blocked
(some sandboxes reset connections to this domain -- every probe then reports
NETERR instead of an HTTP status).

Usage:  python3 tools/neetprep_probe.py [--post-probes]
--post-probes additionally POSTs an empty JSON body to the two known POST
endpoints (/startup_api, /api/v1/user/fcmTokenUpdate) purely to capture the
401/400 rejection -- no state is changed.
"""
import json
import sys
import urllib.error
import urllib.request

BASE = "https://www.neetprep.com"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) neetprep-endpoint-probe/1.0"}

GET_PROBES = [
    ("homepage",            f"{BASE}/"),
    ("tos",                 f"{BASE}/tos"),
    ("app login wall",      f"{BASE}/newui/study"),
    ("graphql __typename",  f"{BASE}/graphql?query=%7B__typename%7D"),
    ("graphql me (anon)",   f"{BASE}/graphql?query=%7Bme%7Bid%7D%7D"),
    ("graphql introspection", f"{BASE}/graphql?query=%7B__schema%7BqueryType%7Bname%7D%7D%7D"),
    ("payment callback",    f"{BASE}/reflex_payment_response.json"),
    ("mib courses.json",    "https://mib.neetprep.com/files/courses.json"),
    ("essential root",      "https://essential.neetprep.com/"),
    # Target Batch (see docs/neetprep-target-batch.md)
    ("product 5931 Vital",  f"{BASE}/newui/product/5931"),
    ("product 8405 Ascend", f"{BASE}/newui/product/8405-target-batch-ascend-in-cbt-mode-neet27"),
    ("tb5931 course+price", f"{BASE}/graphql?query=%7Bcourse(id%3A%22Q291cnNlOjU5MzE%3D%22)%7Bid%20name%20fee%20discountedFee%20discountPercentage%20public%20expiryAt%7D%7D"),
    ("tb8405 course+price", f"{BASE}/graphql?query=%7Bcourse(id%3A%22Q291cnNlOjg0MDU%3D%22)%7Bid%20name%20fee%20discountedFee%20discountPercentage%20public%20expiryAt%7D%7D"),
    ("tb5931 offers",       f"{BASE}/graphql?query=%7Bcourse(id%3A%22Q291cnNlOjU5MzE%3D%22)%7BallOffers(first%3A3)%7Bedges%7Bnode%7Bid%20title%20fee%20discountedFee%20discountPercentage%7D%7D%7D%7D%7D"),
    ("tb5931 subjects",     f"{BASE}/graphql?query=%7Bcourse(id%3A%22Q291cnNlOjU5MzE%3D%22)%7Bsubjects%7Bedges%7Bnode%7Bid%20name%20topics%7Btotal%7D%7D%7D%7D%7D%7D"),
    ("tb5931 tests",        f"{BASE}/graphql?query=%7Bcourse(id%3A%22Q291cnNlOjU5MzE%3D%22)%7Btests(first%3A2)%7Bedges%7Bnode%7Bid%20name%20numQuestions%20durationInMin%20free%7D%7D%7D%7D%7D"),
    # Questions access (returns stem + correctOptionIndex anonymously; first:1 only)
    ("tb qs first q +tags/expl", f"{BASE}/graphql?query=%7Btest(id%3A%22VGVzdDoxMTU1Mzk4%22)%7Bid%20name%20questions(first%3A1)%7Bedges%7Bnode%7Bid%20question%20options%20correctOptionIndex%20explanation%20explanationWithoutAudio%20ncert%20tags%7Bedges%7Bnode%7Btag%20seqId%20public%7D%7D%7D%20topics(first%3A1)%7Bedges%7Bnode%7Bid%20name%7D%7D%7D%7D%7D%7D%7D%7D"),
    ("question Question:1",  f"{BASE}/graphql?query=%7Bquestion(id%3A%22UXVlc3Rpb246MQ%3D%3D%22)%7Bid%20question%20options%20correctOptionIndex%20level%7D%7D"),
]

POST_PROBES = [
    ("startup_api (empty)",        f"{BASE}/startup_api", {}),
    ("fcmTokenUpdate (empty)",     f"{BASE}/api/v1/user/fcmTokenUpdate", {}),
]


def fetch(url, data=None):
    req = urllib.request.Request(url, data=data, headers=UA, method="POST" if data is not None else "GET")
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            body = r.read().decode("utf-8", "replace")
            return r.status, body[:300].replace("\n", " ")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")[:300].replace("\n", " ")
    except Exception as e:  # DNS / TLS reset / timeout -> sandbox egress block
        return "NETERR", f"{type(e).__name__}: {e}"


def main():
    print(f"{'probe':<26} {'status':<7} response (first 300 chars)")
    print("-" * 100)
    for name, url in GET_PROBES:
        status, body = fetch(url)
        print(f"{name:<26} {status!s:<7} {body}")
    if "--post-probes" in sys.argv:
        for name, url, payload in POST_PROBES:
            status, body = fetch(url, json.dumps(payload).encode())
            print(f"{name:<26} {status!s:<7} {body}")


if __name__ == "__main__":
    main()
