# neetprep.com endpoint probe — findings

**Date probed:** 2026-12-31 · **Method:** live GET probes via page-fetch tool (sandbox
direct egress to neetprep.com is blocked: TCP/TLS reset), plus static analysis of
public client code (`neetprepIOS` FlutterFlow app, `Report-Generator/neetprep.py`,
`nda-prep`). Read-only recon only — no credentials used, no mutations sent.

Confidence tags: **[LIVE]** probed successfully · **[CODE]** seen in public client
code, not (or not yet) probed live · **[LOW]** seen only in a synthetic-looking repo.

---

## 1. Hosts & infrastructure

| Host | Role | Evidence |
|---|---|---|
| `www.neetprep.com` | Main web app + API origin (CloudFront) | [LIVE] `/`, `/tos`, `/newui/study`, `/graphql` all respond |
| `mib.neetprep.com` | Static files / course-switching config | [LIVE] `GET /files/courses.json` → JSON |
| `essential.neetprep.com` | Paytm payment redirect domain | [CODE] `neetprepIOS/.../paytm_integration.dart`; [LIVE] `GET /` → **HTTP 500** (host exists, app errors) |
| `shop.neetprep.com` | Books storefront (`/collections/books`) | [LIVE] linked from homepage |
| `neet.ink` | Short-link domain (`/MUST_DO_COMBO`) | [LIVE] homepage banner |
| `*.cloudfront.net` | Asset CDNs: `d1rhszi3q7ul2h`, `d18ni4vf61m6w3`, `dsbihjlymzdyy`, `dwns1r2geopuk` | [LIVE] image URLs on homepage |
| `neetprepr.b-cdn.net` | BunnyCDN origin subdomain | [CODE] corroborated by DuckDuckGo tracker-radar-wiki |
| `api.neetprep.com`, `staging*.neetprep.com`, `grafana/monitoring/metrics/traefik.neetprep.com` | — | [LOW] only in synthetic repo `NEETCLAUDE`; `GET api.neetprep.com/health` failed [LIVE] → treat as non-existent |

Operator: **GoodEd Technologies Private Limited**, New Delhi (`/tos`).

## 2. Live-probed endpoints

| Endpoint | Result (2026-12-31) |
|---|---|
| `GET https://www.neetprep.com/` | 200 — marketing homepage; course links `/newui/product/<id>`, login deep-link `/login?next=%2Fnewui%2FsubjectSelection` |
| `GET /tos` | 200 — Terms of Use & Privacy Policy |
| `GET /newui/study` | 200 — login wall (mobile-number OTP); app entry point |
| `GET /graphql?query={__typename}` | `{"data":{"__typename":"Root"}}` — GraphQL live, GET queries accepted |
| `GET /graphql?query={me{id}}` | `{"data":{"me":null}}` — `me` field exists; null when unauthenticated |
| `GET /graphql?query={question(id:"1"){id question}}` | `data.question = null` + error `invalid input syntax for type integer: ""` ⚠️ see §4 |
| `GET /graphql` introspection (`__schema`, `__type`) | Failed — introspection appears disabled |
| `GET /reflex_payment_response.json` | `{"redirect_url":"https://www.neetprep.com/orderPage?success=0","error":"Payment not found"}` — live callback/status endpoint |
| `GET https://mib.neetprep.com/files/courses.json` | 200 — `[{courseId, courseName, courseIdInts}, …]` (4 biology courses at probe time) |

## 3. REST endpoints (from public client code — POST-only, GET probes inconclusive)

Base URL in the official-pattern FlutterFlow app is `https://www.neetprep.com`
(`FFAppState().baseUrl`); a second base `https://www.neetprep.com/v2api` is defined
but unused in the grepped code.

| Endpoint | Method / caller | Auth | Payload / notes |
|---|---|---|---|
| `/graphql` | POST (also GET) | `Authorization: Bearer <token>` (app); **none for some fields** (see §4) | Single GraphQL endpoint for essentially all app data |
| `/startup_api` | POST | `Authorization: <subjectToken>` + `x-app-id: 2e78f3bc-23df-4f1d-8189-8e6426612c7f` | `{"appName":"reflexpg"}` — app-launch/bootstrap call |
| `/api/v1/user/fcmTokenUpdate` | POST | `Bearer <token>` + same `x-app-id` | `{userId, fcmToken, deviceId, deviceAdsId, androidDetails, platform, app}` |
| `/api/v1/user/deleteQuestionSetAttempt` | POST | Bearer | Delete a practice attempt |
| `/api/v1/generate_txn_token` | POST | Bearer | Paytm txn-token generation (`PaymentGroup`) |
| `/authenticate/googleAuth` | POST | — | Exchanges Google auth code |
| `/create_custom_test` | POST | Bearer | Create custom test from selected params |
| `/v2api` | ? | ? | Defined as `baseUrl2`, no call sites found [CODE] |

GET probes to the POST endpoints above returned fetch failures (consistent with
405/400 JSON errors — the probe tool can't distinguish status codes), which is
itself evidence the paths exist behind method checks rather than serving the SPA.

## 4. GraphQL surface

- Root type name: **`Root`** (not `Query`). Introspection (`__schema`/`__type`) blocked.
- **Unauthenticated access:** `me` returns `null`, but a third-party script
  (`Report-Generator/neetprep.py`) runs `testAttempts`, `incorrectQuestions`, and
  `question` queries with **no Authorization header** and a hardcoded global user
  ID. IDs are Relay-style base64 global IDs — e.g. `VXNlcjozNTY5Mzcw=` decodes to
  `User:3569370`. Passing a raw `"1"` instead makes the server try to parse an
  integer and leaks a Postgres error (`invalid input syntax for type integer: ""`)
  — minor info leak, and confirms a Postgres backend behind the GraphQL layer.
- Operations seen in public client code:

  **Queries:** `me` / `GetMe` (profile + `userCourses` expiry/trial/freeChapters),
  `GetTest`, `GetTestDetail`, `GetChunkParticularTest` (paginated questions w/ NCERT
  sentences, tags, analytics), `GetQuestionsStatus`, `GetPracticeModeTestList`,
  `GetCustomTests`, `GetDeckList`, `GetDeckDetail`, `GetDeckCards`,
  `GetCourseDetail`, `GetCoursePdfList`, `GetCourseSubjectAndTopicList`,
  `GetCustomerIssue`, `GetTestAttemptDetailsQuery`, `testAttempts`,
  `incorrectQuestions`, `question` (id, question, options, correctOptionIndex,
  level, topics→subjects).

  **Mutations:** `createAnswer`, `createTestAttempt`, `updateTestAttempt`,
  `CreateBookmarkQuestionMutation`, `CreateOrDeleteStarmarkQuestion`,
  `CreateUserCardMutation`, `setProfile`, `postCustomerIssue`, `updatePayment`.

## 5. Auth model

- WebView app sets cookie `id_token=<subjectToken>; domain=.neetprep.com; SameSite=None; Secure`.
- Native calls send `Authorization: Bearer <token>` (GraphQL) or raw token
  (`/startup_api`), plus a static `x-app-id` header.
- Login is mobile-number OTP on web; Firebase Auth in the app wrapper.

## 6. Reproduce

`tools/neetprep_probe.py` (stdlib-only) re-runs the safe GET probes from any
network that can reach neetprep.com — useful because some sandboxes block the domain.

## 7. Caveats

- Live probe path was the fetch tool (GET only); POST-endpoint status codes could
  not be captured — re-probing with the script gives exact codes.
- `essential.neetprep.com` returning HTTP 500 may be geo/IP-based; inconclusive.
- Hostnames from `chakravartyharish/NEETCLAUDE` (api/staging/grafana/…) are
  almost certainly synthetic and were not corroborated — do not rely on them.

## 8. Target Batch follow-up

Probed separately — see **`docs/neetprep-target-batch.md`**. Highlights: product
`/newui/product/5931` (Vital) and `/8405-…` (Ascend) map 1:1 to GraphQL
`course(id:"Q291cnNlOjU5MzE=")` / `"Q291cnNlOjg0MDU="`; pricing, offers,
subjects, topic counts and test lists are all readable anonymously via GET.
Ascend returns `public: false` despite a live product page.

## 9. Questions-endpoint access (follow-up)

Actual question content **is** readable anonymously: both
`test(id)→questions(first:1)` (via a Target Batch question set) and direct
`question(id:"UXVlc3Rpb246MQ==")` (i.e. `Question:1`) returned the full stem
**and `correctOptionIndex`** with no auth. `options` holds only `["(1)"…"(4)"]`
labels (option text is inside the stem); `explanation` is path-dependent —
empty via direct `question(id:)`, populated via `test→questions`
(audio markup + `PAGE 143, XI NCERT` on the sample; `tags` = `NCERT`, seqId 0,
public); some questions carry full written explanations via the test path
(offset-1/5 samples in the Biomolecules set). Question IDs are sequential
inside the base64 global ID, so enumeration is trivial — not performed beyond
2-sample verification. Details in `docs/neetprep-target-batch.md` §Questions access.
