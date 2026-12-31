# Tools & skills for Arivihan endpoint research — scouted, downloaded, tested

_Scouted and downloaded 2026-12-31 on the session branch. Scope: the no-login
Arivihan NEET endpoint research in `ARIVIHAN-ENDPOINT-RESEARCH.md` /
`ARIVIHAN-NEET-ENDPOINTS.md`. Companion skill:
`tools/skills/arivihan-endpoint-probing/SKILL.md` (project-authored workflow +
guardrails). Downloaded payloads live under `tools/vendor/` (gitignored —
re-download with the commands below; hashes recorded here)._

## Sandbox constraints found (why some downloads failed here)

- Bash egress is allowlisted to `github.com`, `codeload.github.com`,
  `api.github.com`, `registry.npmjs.org`, `pypi.org`,
  `files.pythonhosted.org`. General HTTPS from bash dies with TLS EOF.
  Consequences: PyPI wheels ✓, codeload tarballs ✓, GitHub API ✓, but
  **GitHub release-asset downloads ✗** (asset redirect host not allowlisted),
  and live queries to crt.sh/Wayback/Common Crawl/urlscan from bash ✗
  (those still work via the `fetch_page` tool). System DNS resolution works.
- No Go toolchain. Python 3.11, Node 22, x86_64.

## Downloaded & tested in this sandbox

| Tool | Version / source | SHA-256 (downloaded file) | Test result here |
|---|---|---|---|
| dnspython 2.9.2 (ISC) | PyPI wheel | `af15f7d385a6ae2fb35a796fde2138004c8c42c7389090e2addc83e3b3340fd8` | ✅ Live: `resolve("neet-gpt.arivihan.com","CNAME")` → `k8s-neetgptprod-…elb.amazonaws.com.` |
| waybackpy 3.0.6 (MIT) | PyPI wheel | `c568b0db9056fbe42a1a7e56b4f1d1919bd3f76bd62da58d9ee2e577297be284` | ✅ imports; class is `waybackpy.cdx_api.WaybackMachineCDXServerAPI`; CLI `--help` runs. ⚠️ Live CDX call fails here (sandbox egress TLS EOF) — use via `fetch_page` tools here, or locally. |
| cdx-toolkit 0.9.39 (Apache-2.0) | PyPI wheel (`commoncrawl/cdx_toolkit`) | `577ae9a9578f33ce4bae6c887074f0f70331bf4d6a66a26d1e20836b3004e431` | ✅ imports; `cdxt --help` shows `--ia` (Wayback) / `--cc --crawl` (Common Crawl) modes — the local-capable replacement for the inconclusive Common Crawl fetches in §2.8. |
| httpx (Python) 0.29.0 (BSD-3) | PyPI wheel | `6734dcf742ced6e8018e45d3f9f7728975b6b3e1085a24f3e2c056069d858bd1` | ✅ `GET https://pypi.org/pypi/dnspython/json` → 200. Local probing on unrestricted networks; the repo probe script itself stays stdlib-only. |
| sub-passive (MIT per its README; no LICENSE file in tarball) | `bncodug/sub-passive` codeload tarball (`tools/vendor/src/sub-passive/`, script at `sub_passive.py`) | tarball `acf6f0347f57f78cdd4dc8cd82382b8a687f2fb1732048094eedc8bfa5faa1f4` | ✅ `python3 sub_passive.py --list-sources` exit 0. Stdlib-only, passive-only. **This build lists 8 sources**: ready keyless = crtsh, rapiddns, urlscan, wayback; skipped = securitytrails/virustotal/chaos (need keys), subfinder (binary not installed). Live source queries need unrestricted egress (local machine). |
| webapp-testing skill (Apache-2.0, LICENSE.txt vendored) | `anthropics/skills` → `skills/webapp-testing/` copied to `tools/skills/webapp-testing/` | tarball `c2aa27d32076ab42c7ab186eb26f16f67b5145a4b92a6be53c87af10094a7835` | ✅ Files extracted (SKILL.md, `scripts/with_server.py`, 3 examples, LICENSE.txt). Needs Playwright (Python) + browsers locally — not installed here; use only for *public-page* browser checks locally, subject to the no-login guardrails in our skill (upstream skill assumes local apps you own). |

All wheels (16 files, 1.7 MB incl. transitives: requests, warcio, httpcore,
anyio, click, idna, certifi, urllib3, charset-normalizer, h11,
typing_extensions, six) are in `tools/vendor/wheels/`, installed to
`tools/vendor/pylib/` for sandbox use:
`PYTHONPATH=tools/vendor/pylib python3 …`.
Local-machine install instead: `python3 -m venv tools/.venv && tools/.venv/bin/pip install -r tools/requirements-tools.txt`.

## Scouted, NOT downloaded here (with exact local-download recipes)

GitHub release assets cannot be fetched from this sandbox (redirect host
blocked), so these two ProjectDiscovery binaries are documented with their
API-published digests for verification on a local machine:

| Tool | Version | URL | Expected SHA-256 / size |
|---|---|---|---|
| subfinder (MIT, passive subdomain enumeration) | v2.17.0 | `https://github.com/projectdiscovery/subfinder/releases/download/v2.17.0/subfinder_2.17.0_linux_amd64.zip` | `a39c3e5c7a26ef3c430915c4d6cbf7716a00f26769a75e9405aba796142eba37` · 10,308,162 B |
| httpx (ProjectDiscovery, Go; MIT) | v1.13.1 | `https://github.com/projectdiscovery/httpx/releases/download/v1.13.1/httpx_1.13.1_linux_amd64.zip` | `04c90929d8b20afec1ba859036beb86277cefa91e48adeff770137c9b37a9866` · 18,224,257 B |

```bash
curl -L -o subfinder.zip <url above>
echo "a39c3e5c7a26ef3c430915c4d6cbf7716a00f26769a75e9405aba796142eba37  subfinder.zip" | sha256sum -c   # must say OK before executing
unzip subfinder.zip && ./subfinder -version
./subfinder -d arivihan.com -silent    # passive sources only (this task); many need API keys (see its config docs)
```

Rejected / deferred after scouting:

- **sublist3r** (PyPI 1.0, GPL-2.0): unmaintained for years; superseded by
  subfinder/sub-passive. Not downloaded.
- **internetarchive** (PyPI 5.13.0, AGPL-3.0): general archive.org client;
  waybackpy (MIT) covers our CDX need. Not downloaded.
- **crtsh** (PyPI 0.3.1): no wheel, no license metadata — skipped in favour
  of crt.sh direct + subfinder/sub-passive CT sources. `az7rb/crt.sh`
  (MIT, Go) is a fine alternative locally but needs Go/releases.
- **Amass / puredns / massdns / dnsx brute modes**: active/bulk scanning —
  out of scope for this no-login, passive-first research (our guessing stays
  small and evidence-derived). Not downloaded.
- **subenum** (web-scouted): bundles active brute + AXFR + external-tool
  exec; broader than this task allows. Not downloaded.
- **Skill catalogs** (`sickn33/agentic-awesome-skills`,
  `github/awesome-copilot`): scouted via GitHub API for pointers; not vendored
  (very large catalogs; nothing task-specific beyond the webapp-testing skill
  already copied). Revisit only if a concrete browser-automation need appears.
- **Playwright browsers / npm packages**: not downloaded (hundreds of MB;
  only needed to run the vendored webapp-testing skill locally).

## How the downloaded set maps to the remaining open questions

- Common Crawl `events.`/`neet-gpt.` captures (§2.8 inconclusive):
  `cdxt --cc --crawl CC-MAIN-2026-47 iter …` locally (check `cdxt iter --help`).
- Wayback re-checks without fetcher limits: `waybackpy` CLI / library
  (`WaybackMachineCDXServerAPI(url="events.arivihan.com", start_timestamp="20260101", end_timestamp="20261231", limit="100")`, iterate `.snapshots()`).
- CT/passive host inventory refresh: `sub_passive.py arivihan.com`
  (keyless sources ready) or `subfinder -d arivihan.com -silent`; then
  DNS-verify new names only, operational ones DNS-only per the skill guardrails.
- `neet-gpt.` origin status from unrestricted networks:
  `curl -sI https://neet-gpt.arivihan.com/` (503 seen via reader proxy here).

## Retry run (2026-12-31, seventh pass)

Full results in NEET report §2.9. Summary: dnspython systematic A/CNAME
queries reproduced all prior DNS findings (incl. type-level `tutor.`
dangling confirmation). `sub_passive.py arivihan.com` ran 38.4 s — all 4
keyless sources TLS-failed on sandbox egress (0 hosts; **not** a negative),
4 skipped for keys/missing subfinder binary. `waybackpy` CDX call SSLError
(sandbox egress); `cdxt --ia iter` no output (inconclusive, pipe-masked).
Playwright imports fail (not installed; browsers cannot download here) —
vendored skill applied as workflow only. Via fetcher instead: RapidDNS
guest view = 135 total, obtained rows 1–100 apex/www only (`?page=2`
returned page 1 again); CertSpotter = wildcard certs (latest issued
2026-12-26) + `vastu-colab.`/`netbird.nonprod.`, no `events.`/`neet-gpt.`
SANs. No new student-facing host; §2.8 verdict unchanged.

## Re-download everything (sandbox-safe subset)

```bash
mkdir -p tools/vendor/wheels tools/vendor/src
pip3 download --dest tools/vendor/wheels dnspython==2.9.2 waybackpy==3.0.6 cdx-toolkit==0.9.39 httpx==0.29.0
curl -sL -o tools/vendor/src/anthropics-skills.tar.gz https://codeload.github.com/anthropics/skills/tar.gz/refs/heads/main
curl -sL -o tools/vendor/src/sub-passive.tar.gz https://codeload.github.com/bncodug/sub-passive/tar.gz/refs/heads/main
sha256sum tools/vendor/wheels/*.whl   # compare top-level four against the table above
```
