"""Unit tests for apify_run.py + install.py. No network: HTTP is a fake.

    py -3 -I -B os/forge/apify/test_apify_run.py
"""
from __future__ import annotations

import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import apify_run as ar  # noqa: E402
import install  # noqa: E402

FAKE_TOKEN = "apify" + "_api_" + "T" * 36  # built at runtime: the repo auto-pushes


class Fake:
    """Scripted api.apify.com. routes: list of (method, path-prefix, status, body-obj)."""

    def __init__(self, routes):
        self.routes = list(routes)
        self.calls = []

    def __call__(self, method, path, token, body=None, limit=0, timeout=0):
        self.calls.append((method, path, token, body))
        for i, (m, pre, st, obj) in enumerate(self.routes):
            if m == method and path.startswith(pre):
                if isinstance(obj, list) and obj and isinstance(obj[0], tuple):
                    st2, obj2 = obj.pop(0)
                    if not obj:
                        self.routes.pop(i)
                    return st2, json.dumps(obj2).encode()
                return st, json.dumps(obj).encode()
        return 404, b'{"error":{"type":"not-found"}}'


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.old_lad = os.environ.get("LOCALAPPDATA")
        os.environ["LOCALAPPDATA"] = self.tmp.name
        self.cfg = ar.load_allowlist()
        self.old_http, self.old_load = ar.HTTP, ar.load_token
        ar.load_token = lambda: FAKE_TOKEN

    def tearDown(self):
        ar.HTTP, ar.load_token = self.old_http, self.old_load
        if self.old_lad is None:
            os.environ.pop("LOCALAPPDATA", None)
        else:
            os.environ["LOCALAPPDATA"] = self.old_lad
        self.tmp.cleanup()

    def out(self, name="o"):
        return Path(self.tmp.name) / name


class TestAllowlist(Base):
    def test_every_actor_pinned_and_limited(self):
        for alias, a in self.cfg["actors"].items():
            self.assertEqual(a["permission"], "LIMITED_PERMISSIONS", alias)
            self.assertRegex(a["build"], r"^\d+\.\d+\.\d+$")
            self.assertEqual(len(a["id"]), 17)
            self.assertNotIn("linkedin", a["name"].lower())

    def test_no_full_permission_or_tag_allowlist(self):
        p = Path(self.tmp.name) / "bad.json"
        bad = json.loads(ar.ALLOWLIST.read_text(encoding="utf-8"))
        bad["actors"]["site-crawl"]["build"] = "latest"
        p.write_text(json.dumps(bad), encoding="utf-8")
        with self.assertRaises(ar.Refused):
            ar.load_allowlist(p)
        bad["actors"]["site-crawl"]["build"] = "0.3.106"
        bad["actors"]["site-crawl"]["permission"] = "FULL_PERMISSIONS"
        p.write_text(json.dumps(bad), encoding="utf-8")
        with self.assertRaises(ar.Refused):
            ar.load_allowlist(p)
        bad["actors"]["site-crawl"]["permission"] = "LIMITED_PERMISSIONS"
        bad["api_base"] = "https://evil.example"
        p.write_text(json.dumps(bad), encoding="utf-8")
        with self.assertRaises(ar.Refused):
            ar.load_allowlist(p)


class TestInputPolicy(Base):
    def ok(self, alias, inp):
        return ar.effective_input(self.cfg, alias, inp)

    def no(self, alias, inp):
        with self.assertRaises(ar.Refused):
            ar.effective_input(self.cfg, alias, inp)

    def test_unknown_actor(self):
        self.no("linkedin-profile-scraper", {})
        self.no("cheerio", {"startUrls": ["https://a.com"]})

    def test_linkedin_anywhere_refused(self):
        self.no("site-crawl", {"startUrls": [{"url": "https://www.LinkedIn.com/company/x"}]})
        self.no("contacts", {"startUrls": ["https://lnkd.in/abc"]})
        self.no("site-crawl", {"startUrls": ["https://a.com"], "includeUrlGlobs": [{"glob": "https://*.linkedin.com/**"}]})
        self.no("maps", {"searchStringsArray": ["linkedin office"]})
        self.no("site-crawl", {"startUrls": ["https://media.licdn.com/x.png"]})
        self.no("site-crawl", {"startUrls": ["https://www.%6Cinkedin.com/in/x"]})
        self.no("site-crawl", {"startUrls": ["https://www.%256Cinkedin.com/in/x"]})
        self.no("site-crawl", {"startUrls": ["https://www.LınkedIn.com/in/x"]})
        self.no("site-crawl", {"startUrls": ["https://www.link​edin.com/in/x"]})
        self.no("site-crawl", {"startUrls": ["https://www.ｌinkedin.com/in/x"]})

    def test_cookie_session_header_keys_refused(self):
        self.no("site-crawl", {"startUrls": ["https://a.com"], "initialCookies": [{"name": "li_at", "value": "x"}]})
        self.no("site-crawl", {"startUrls": ["https://a.com"], "customHttpHeaders": {"X": "1"}})
        self.no("site-crawl", {"startUrls": ["https://a.com"], "pageFunction": "async () => 1"})
        self.no("contacts", {"startUrls": [{"url": "https://a.com", "sessionId": "1"}]})
        self.no("site-crawl", {"startUrls": ["https://a.com"], "signHttpRequests": True})

    def test_unknown_key_refused(self):
        self.no("site-crawl", {"startUrls": ["https://a.com"], "summarizePrompt": "x"})
        self.no("maps", {"searchStringsArray": ["cpa"], "startUrls": ["https://maps.google.com/x"]})

    def test_forced_cannot_be_overridden(self):
        self.no("maps", {"searchStringsArray": ["cpa"], "maxReviews": 5})
        self.no("maps", {"searchStringsArray": ["cpa"], "maximumLeadsEnrichmentRecords": 3})
        self.no("contacts", {"startUrls": ["https://a.com"], "sameDomain": False})
        self.no("contacts", {"startUrls": ["https://a.com"],
                             "scrapeSocialMediaProfiles": {"facebooks": True}})
        same = self.ok("maps", {"searchStringsArray": ["cpa"], "maxReviews": 0})
        self.assertEqual(same["maxReviews"], 0)

    def test_enrichment_forced_off(self):
        m = self.ok("maps", {"searchStringsArray": ["cpa firm"], "locationQuery": "Newark, NJ"})
        self.assertIs(m["scrapeReviewsPersonalData"], False)
        self.assertEqual(m["maximumLeadsEnrichmentRecords"], 0)
        self.assertEqual(m["maxReviews"], 0)
        self.assertFalse(any(m["scrapeSocialMediaProfiles"].values()))
        self.assertIs(m["scrapeContacts"], False)
        c = self.ok("contacts", {"startUrls": ["https://a.com"]})
        self.assertEqual(c["maximumLeadsEnrichmentRecords"], 0)
        self.assertIs(c["sameDomain"], True)
        self.assertFalse(any(c["scrapeSocialMediaProfiles"].values()))

    def test_caps_and_types(self):
        self.no("site-crawl", {"startUrls": ["https://a.com"], "maxCrawlPages": 101})
        self.no("site-crawl", {"startUrls": ["https://a.com"], "maxCrawlDepth": True})
        self.no("site-crawl", {"startUrls": ["https://a.com"], "maxCrawlPages": -1})
        self.no("site-crawl", {"startUrls": ["https://a.com"], "crawlerType": "playwright:firefox"})
        self.no("site-crawl", {"startUrls": ["https://a.com/%d" % i for i in range(26)]})
        self.no("maps", {"searchStringsArray": ["a", "b", "c", "d"]})
        self.no("maps", {"searchStringsArray": ["cpa"], "maxCrawledPlacesPerSearch": 41})
        self.no("maps", {"searchStringsArray": ["cpa"], "language": "de"})
        self.no("maps", {"searchStringsArray": ["cpa"], "locationQuery": "x" * 201})
        self.no("maps", {"searchStringsArray": [""]})
        self.no("contacts", {"startUrls": ["https://a.com"], "useBrowser": "yes"})

    def test_urls_and_required(self):
        self.no("site-crawl", {})
        self.no("site-crawl", {"startUrls": []})
        self.no("site-crawl", {"startUrls": ["file:///c:/secrets"]})
        self.no("site-crawl", {"startUrls": [{"url": "https://a.com", "userData": {}}]})
        self.no("site-crawl", {"startUrls": ["https://a.com"], "includeUrlGlobs": ["https://a.com/**"]})

    def test_defaults_append_and_normalise(self):
        s = self.ok("site-crawl", {"startUrls": ["https://firm.example/portfolio"]})
        self.assertEqual(s["startUrls"], [{"url": "https://firm.example/portfolio"}])
        self.assertEqual(s["maxCrawlPages"], 25)
        self.assertEqual(s["crawlerType"], "cheerio")
        self.assertIs(s["respectRobotsTxtFile"], True)
        globs = [g["glob"] for g in s["excludeUrlGlobs"]]
        self.assertTrue(any("linkedin" in g for g in globs))
        self.assertTrue(any("lnkd.in" in g for g in globs))
        s2 = self.ok("site-crawl", {"startUrls": ["https://a.com"], "excludeUrlGlobs": [{"glob": "**/careers/**"}]})
        self.assertEqual(s2["excludeUrlGlobs"][0]["glob"], "**/careers/**")
        self.assertEqual(len(s2["excludeUrlGlobs"]), 4)

    def test_run_query(self):
        a = self.cfg["actors"]["maps"]
        q = ar.run_query(a)
        self.assertIn("build=0.14.792", q)
        self.assertIn("forcePermissionLevel=LIMITED_PERMISSIONS", q)
        self.assertIn("restartOnError=false", q)
        self.assertIn("maxTotalChargeUsd=1.00", q)
        self.assertNotIn("token", q.lower())
        self.assertNotIn("webhooks", q)


def run_routes(build="0.14.792", final_status="SUCCEEDED", usage=0.12, items=3, limits=None):
    lim = limits if limits is not None else (403, {"error": {"type": "permission-denied"}})
    return [
        ("GET", "/v2/users/me/limits", lim[0], lim[1]),
        ("POST", "/v2/actors/nwua9Gu5YrADL7ZDj/runs", 201,
         {"data": {"id": "RUN1", "status": "RUNNING", "buildNumber": build,
                   "defaultDatasetId": "DS1", "defaultKeyValueStoreId": "KV1", "defaultRequestQueueId": "RQ1"}}),
        ("GET", "/v2/actor-runs/RUN1", 200,
         {"data": {"id": "RUN1", "status": final_status, "buildNumber": build, "usageTotalUsd": usage,
                   "chargedEventCounts": {"place-scraped": items},
                   "defaultDatasetId": "DS1", "defaultKeyValueStoreId": "KV1", "defaultRequestQueueId": "RQ1"}}),
        ("GET", "/v2/datasets/DS1/items", 200, [{"title": f"Firm {i}", "phone": "+1 201 555 01%02d" % i}
                                                 for i in range(items)]),
        ("DELETE", "/v2/", 204, {}),
        ("POST", "/v2/actor-runs/RUN1/abort", 200, {"data": {"status": "ABORTING"}}),
    ]


class TestRun(Base):
    INPUT = {"searchStringsArray": ["accounting firm"], "locationQuery": "Hoboken, NJ"}

    def test_success_writes_files_and_settles(self):
        fake = Fake(run_routes())
        ar.HTTP = fake
        code, man = ar.do_run(self.cfg, "maps", dict(self.INPUT), self.out(), sleep=lambda s: None)
        self.assertEqual(code, 0)
        lines = (self.out() / "items.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(lines), 3)
        m = json.loads((self.out() / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual((m["run_id"], m["status"], m["items"], m["exit"]), ("RUN1", "SUCCEEDED", 3, 0))
        self.assertEqual(m["remote_cleanup"], {"datasets": "deleted", "key-value-stores": "deleted",
                                               "request-queues": "deleted"})
        self.assertEqual(ar.month_spend(), (0.12, 0))
        post = [c for c in fake.calls if c[0] == "POST"][0]
        body = json.loads(post[3])
        self.assertIs(body["scrapeReviewsPersonalData"], False)
        self.assertIn("build=0.14.792", post[1])
        for method, path, token, _ in fake.calls:
            self.assertNotIn(FAKE_TOKEN, path)
        blob = (self.out() / "manifest.json").read_text(encoding="utf-8") + "".join(lines)
        self.assertNotIn(FAKE_TOKEN, blob)

    def test_keep_remote_skips_cleanup(self):
        fake = Fake(run_routes())
        ar.HTTP = fake
        code, man = ar.do_run(self.cfg, "maps", dict(self.INPUT), self.out(), keep_remote=True,
                              sleep=lambda s: None)
        self.assertEqual(code, 0)
        self.assertFalse([c for c in fake.calls if c[0] == "DELETE"])

    def test_build_mismatch_aborts(self):
        routes = run_routes()
        routes[1] = ("POST", "/v2/actors/nwua9Gu5YrADL7ZDj/runs", 201,
                     {"data": {"id": "RUN1", "status": "RUNNING", "buildNumber": "0.14.999"}})
        fake = Fake(routes)
        ar.HTTP = fake
        with self.assertRaises(ar.Refused):
            ar.do_run(self.cfg, "maps", dict(self.INPUT), self.out(), sleep=lambda s: None)
        self.assertTrue(any(c[1].endswith("/abort") for c in fake.calls))
        m = json.loads((self.out() / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(m["exit"], 2)
        self.assertEqual(ar.month_spend(), (1.0, 0))  # unknown usage: the cap stays charged

    def test_per_run_cap_is_exit_3_with_partial_results(self):
        ar.HTTP = Fake(run_routes(final_status="ABORTED", usage=1.0, items=2))
        code, man = ar.do_run(self.cfg, "maps", dict(self.INPUT), self.out(), sleep=lambda s: None)
        self.assertEqual(code, 3)
        self.assertIn("per-run cap", man["partial"])
        self.assertEqual(len((self.out() / "items.jsonl").read_text(encoding="utf-8").splitlines()), 2)

    def test_failed_run_is_exit_5(self):
        ar.HTTP = Fake(run_routes(final_status="FAILED", usage=0.05, items=0))
        code, man = ar.do_run(self.cfg, "maps", dict(self.INPUT), self.out(), sleep=lambda s: None)
        self.assertEqual(code, 5)

    def test_monthly_cap_refuses_before_start(self):
        fake = Fake(run_routes())
        ar.HTTP = fake
        ar._append({"kind": "reserve", "rid": "r0", "month": ar._month(), "usd": 4.5, "ts": 0})
        ar._append({"kind": "settle", "rid": "r0", "month": ar._month(), "usd": 4.5, "ts": 0})
        with self.assertRaises(ar.CapHit):
            ar.do_run(self.cfg, "maps", dict(self.INPUT), self.out(), sleep=lambda s: None)
        self.assertFalse([c for c in fake.calls if c[0] == "POST"])

    def test_open_reservations_count_toward_cap(self):
        ar.HTTP = Fake(run_routes())
        for i in range(5):
            ar._append({"kind": "reserve", "rid": f"open{i}", "month": ar._month(), "usd": 0.9, "ts": 0})
        self.assertEqual(ar.month_spend(), (4.5, 5))
        with self.assertRaises(ar.CapHit):
            ar.do_run(self.cfg, "maps", dict(self.INPUT), self.out(), sleep=lambda s: None)

    def test_remote_usage_counts_toward_cap(self):
        fake = Fake(run_routes(limits=(200, {"data": {"current": {"monthlyUsageUsd": 4.6},
                                                      "limits": {"maxMonthlyUsageUsd": 5}}})))
        ar.HTTP = fake
        with self.assertRaises(ar.CapHit):
            ar.do_run(self.cfg, "maps", dict(self.INPUT), self.out(), sleep=lambda s: None)
        self.assertFalse([c for c in fake.calls if c[0] == "POST"])

    def test_refused_start_settles_zero(self):
        routes = run_routes()
        routes[1] = ("POST", "/v2/actors/nwua9Gu5YrADL7ZDj/runs", 402, {"error": {"type": "not-enough-usage"}})
        ar.HTTP = Fake(routes)
        with self.assertRaises(ar.ApiError):
            ar.do_run(self.cfg, "maps", dict(self.INPUT), self.out(), sleep=lambda s: None)
        self.assertEqual(ar.month_spend(), (0.0, 0))

    def test_wall_clock_aborts(self):
        routes = run_routes()
        routes[2] = ("GET", "/v2/actor-runs/RUN1", 200,
                     {"data": {"id": "RUN1", "status": "RUNNING", "buildNumber": "0.14.792"}})
        fake = Fake(routes)
        ar.HTTP = fake
        t = [0.0]

        def clock():
            t[0] += 400.0
            return t[0]
        with self.assertRaises(ar.ApiError):
            ar.do_run(self.cfg, "maps", dict(self.INPUT), self.out(), sleep=lambda s: None, clock=clock)
        self.assertTrue(any(c[1].endswith("/abort") for c in fake.calls))
        self.assertEqual(ar.month_spend(), (1.0, 0))

    def test_poll_error_aborts_remote_run(self):
        routes = run_routes()
        routes[2] = ("GET", "/v2/actor-runs/RUN1", 502, {"error": "bad gateway"})
        fake = Fake(routes)
        ar.HTTP = fake
        with self.assertRaises(ar.ApiError):
            ar.do_run(self.cfg, "maps", dict(self.INPUT), self.out(), sleep=lambda s: None)
        self.assertTrue(any(c[1].endswith("/abort") for c in fake.calls))
        self.assertEqual(ar.month_spend(), (1.0, 0))

    def test_out_must_be_empty_and_policy_runs_first(self):
        o = self.out()
        o.mkdir()
        (o / "x").write_text("x")
        fake = Fake(run_routes())
        ar.HTTP = fake
        with self.assertRaises(ar.Refused):
            ar.do_run(self.cfg, "maps", dict(self.INPUT), o, sleep=lambda s: None)
        with self.assertRaises(ar.Refused):
            ar.do_run(self.cfg, "maps", {"searchStringsArray": ["linkedin"]}, self.out("p"), sleep=lambda s: None)
        self.assertEqual(fake.calls, [])
        self.assertFalse(self.out("p").exists())

    def test_no_token_is_not_configured(self):
        def boom():
            raise ar.NotConfigured("no token")
        ar.load_token = boom
        ar.HTTP = Fake(run_routes())
        with self.assertRaises(ar.NotConfigured):
            ar.do_run(self.cfg, "maps", dict(self.INPUT), self.out(), sleep=lambda s: None)
        self.assertEqual(ar.month_spend(), (0.0, 0))


class TestCheck(Base):
    def meta(self, perm="LIMITED_PERMISSIONS", status="SUCCEEDED", price=None):
        routes = []
        for alias, a in self.cfg["actors"].items():
            ev = {k: {"eventTieredPricingUsd": {"FREE": {"tieredEventPriceUsd": v}}}
                  for k, v in (a.get("known_events_usd") or {}).items()}
            if price and alias == "maps":
                ev["place-scraped"] = {"eventTieredPricingUsd": {"FREE": {"tieredEventPriceUsd": price}}}
            u, n = a["name"].split("/")
            routes.append(("GET", f"/v2/actors/{a['id']}", 200,
                           {"data": {"username": u, "name": n, "actorPermissionLevel": perm,
                                     "isDeprecated": False, "taggedBuilds": {"latest": {"buildNumber": "9.9.9"}},
                                     "pricingInfos": [{"pricingPerEvent": {"actorChargeEvents": ev}}]}}))
            routes.append(("GET", f"/v2/actor-builds/{a['build_id']}", 200,
                           {"data": {"buildNumber": a["build"], "status": status}}))
        routes.append(("GET", "/v2/users/me/limits", 403, {}))
        routes.append(("GET", "/v2/users/me", 403, {}))
        return routes

    def test_clean_pins(self):
        ar.HTTP = Fake(self.meta())
        code, lines = ar.do_check(self.cfg)
        self.assertEqual(code, 0, lines)

    def test_no_token_is_4(self):
        def boom():
            raise ar.NotConfigured("no token")
        ar.load_token = boom
        ar.HTTP = Fake(self.meta())
        self.assertEqual(ar.do_check(self.cfg)[0], 4)

    def test_permission_drift_is_6(self):
        ar.HTTP = Fake(self.meta(perm="FULL_PERMISSIONS"))
        self.assertEqual(ar.do_check(self.cfg)[0], 6)

    def test_dead_build_is_6(self):
        ar.HTTP = Fake(self.meta(status="DELETED"))
        self.assertEqual(ar.do_check(self.cfg)[0], 6)

    def test_price_rise_warns(self):
        ar.HTTP = Fake(self.meta(price=0.04))
        code, lines = ar.do_check(self.cfg)
        self.assertEqual(code, 0)
        self.assertTrue(any("price-up:place-scraped" in ln for ln in lines))


class TestMainAndTransport(Base):
    def test_run_refused_from_repo(self):
        inp = Path(self.tmp.name) / "in.json"
        inp.write_text(json.dumps({"searchStringsArray": ["cpa"]}), encoding="utf-8")
        err = io.StringIO()
        with redirect_stderr(err):
            code = ar.main(["run", "--actor", "maps", "--input", str(inp), "--out", str(self.out())])
        self.assertEqual(code, 2)
        self.assertIn("installed", err.getvalue())

    def test_set_token_needs_tty(self):
        err = io.StringIO()
        with redirect_stderr(err):
            self.assertEqual(ar.main(["set-token"]), 2)

    def test_plan_prints_effective_input(self):
        inp = Path(self.tmp.name) / "in.json"
        inp.write_text(json.dumps({"startUrls": ["https://a.com"]}), encoding="utf-8")
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(ar.main(["plan", "--actor", "contacts", "--input", str(inp)]), 0)
        self.assertEqual(json.loads(out.getvalue())["maximumLeadsEnrichmentRecords"], 0)

    def test_redirect_refused(self):
        import urllib.request
        req = urllib.request.Request("https://api.apify.com/v2/x")
        with self.assertRaises(ar.ApiError):
            ar._NoRedirect().redirect_request(req, None, 302, "Found", {}, "https://evil.example/")

    def test_http_rejects_non_v2_path(self):
        with self.assertRaises(ar.ApiError):
            ar.http("GET", "//evil.example/x", None)

    @unittest.skipUnless(sys.platform == "win32", "DPAPI")
    def test_dpapi_roundtrip(self):
        ar.load_token = self.old_load
        ar.store_token(FAKE_TOKEN)
        raw = ar.token_path().read_bytes()
        self.assertNotIn(FAKE_TOKEN.encode(), raw)
        self.assertEqual(ar.load_token(), FAKE_TOKEN)


class TestInstall(Base):
    def audit(self, verdict="SHIP", pins=None):
        d = Path(self.tmp.name) / "audits"
        d.mkdir(exist_ok=True)
        pins = pins or {f: install.sha(install.HERE / f) for f in install.FILES}
        body = "".join(f"apify-pin: {f} {h}\n" for f, h in pins.items()) + f"apify-verdict: {verdict}\n"
        (d / "2026-11-15-apify-runner.md").write_text(body, encoding="utf-8")
        return d

    def test_no_audit(self):
        d = Path(self.tmp.name) / "audits"
        d.mkdir()
        self.assertFalse(install.audit_ok(d)[0])

    def test_ship_on_these_bytes(self):
        self.assertTrue(install.audit_ok(self.audit())[0])

    def test_ship_with_fixes_is_not_ship(self):
        self.assertFalse(install.audit_ok(self.audit("SHIP-WITH-FIXES"))[0])

    def test_wrong_bytes(self):
        self.assertFalse(install.audit_ok(self.audit(pins={"apify_run.py": "0" * 64,
                                                           "allowlist.json": "0" * 64}))[0])


if __name__ == "__main__":
    unittest.main(verbosity=1)
