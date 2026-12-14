"""Nightly data checks: rate change, term dates, dated wording."""

import os
import sys
import tempfile
import json
import unittest
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import data_checks

TODAY = date(2026, 12, 14)


def _zone(**fields):
    base = {
        "name": "Test Zone",
        "aggregationStatus": "confirmed_active_aggregation",
        "currentRate": None,
        "previousRate": None,
        "rateChange": None,
        "termStart": None,
        "termEnd": None,
        "status": "stable",
        "takeaway": "",
        "hook": "",
        "lastVerified": "2026-12-01",
    }
    base.update(fields)
    return base


class ParseTermTests(unittest.TestCase):
    def test_full_date(self):
        self.assertEqual(data_checks.parse_term("2026-06-01"), date(2026, 6, 1))

    def test_month_only_start_and_end(self):
        self.assertEqual(data_checks.parse_term("2026-12"), date(2026, 12, 1))
        self.assertEqual(data_checks.parse_term("2026-12", end=True), date(2026, 12, 31))
        self.assertEqual(data_checks.parse_term("2028-02", end=True), date(2028, 2, 29))

    def test_unparseable(self):
        for value in (None, "", "TBD", "2026-13", "June 2026"):
            self.assertIsNone(data_checks.parse_term(value))


class RateChangeTests(unittest.TestCase):
    def test_stored_percent_with_missing_rate_is_flagged(self):
        # Sharonville shape: the prior that produced 42.9 was removed.
        zone = _zone(currentRate=None, previousRate=9.39, rateChange=42.9)
        issues = data_checks.rate_change_issues(zone)
        self.assertEqual(len(issues), 1)
        self.assertIn("currentRate missing", issues[0])

    def test_stored_percent_that_disagrees_is_flagged(self):
        zone = _zone(currentRate=10.0, previousRate=9.0, rateChange=20.0)
        self.assertIn("disagrees", data_checks.rate_change_issues(zone)[0])

    def test_matching_or_absent_percent_is_clean(self):
        self.assertEqual(data_checks.rate_change_issues(_zone(currentRate=10.0, previousRate=9.0, rateChange=11.1)), [])
        self.assertEqual(data_checks.rate_change_issues(_zone(currentRate=10.0, previousRate=9.0)), [])
        self.assertEqual(data_checks.rate_change_issues(_zone(currentRate=10.0)), [])


class TermDateTests(unittest.TestCase):
    def test_ended_term_with_live_status(self):
        issues = data_checks.term_date_issues(_zone(termEnd="2026-11-01", status="stable"), TODAY)
        self.assertIn("has passed", issues[0])

    def test_month_only_end_counts_through_month_end(self):
        zone = _zone(termEnd="2026-12", status="pain_coming")
        self.assertEqual(data_checks.term_date_issues(zone, TODAY), [])
        self.assertEqual(len(data_checks.term_date_issues(zone, date(2027, 1, 1))), 1)

    def test_pain_coming_after_start(self):
        zone = _zone(termStart="2026-06-01", termEnd="2027-06-01", status="pain_coming")
        issues = data_checks.term_date_issues(zone, TODAY)
        self.assertEqual(len(issues), 1)
        self.assertIn("already in effect", issues[0])

    def test_rollover_and_exempt_are_not_flagged(self):
        self.assertEqual(data_checks.term_date_issues(_zone(termEnd="2026-05-31", status="rollover"), TODAY), [])
        muni = _zone(termEnd="2026-05-31", status="stable", aggregationStatus="municipal_utility")
        self.assertEqual(data_checks.term_date_issues(muni, TODAY), [])

    def test_end_before_start(self):
        zone = _zone(termStart="2027-01-01", termEnd="2026-12-31", status="verify")
        self.assertIn("before termStart", data_checks.term_date_issues(zone, TODAY)[0])


class WordingTests(unittest.TestCase):
    def test_future_month_without_year_uses_written_date(self):
        zone = _zone(hook="That green rate is going over 11¢ in June.", lastVerified="2026-05-01")
        issues = data_checks.wording_issues(zone, TODAY)
        self.assertEqual(len(issues), 1)
        self.assertIn("June 2026 is over", issues[0])

    def test_future_month_still_ahead_is_clean(self):
        zone = _zone(hook="That rate is going up in June.", lastVerified="2026-12-01")
        self.assertEqual(data_checks.wording_issues(zone, TODAY), [])

    def test_decimal_rate_does_not_end_the_clause(self):
        zone = _zone(takeaway="SOPEC green rate jumps to 11.162¢ in June 2026.", lastVerified="2026-12-01")
        self.assertEqual(len(data_checks.wording_issues(zone, TODAY)), 1)

    def test_dated_term_start_is_not_stale(self):
        zone = _zone(takeaway="The term begins with the June 2026 meter read.", lastVerified="2026-10-22")
        self.assertEqual(data_checks.wording_issues(zone, TODAY), [])

    def test_past_tense_and_name_fragments_are_clean(self):
        zone = _zone(
            takeaway="Willoughby's April 8, 2026 notice. The Constellation term ended in August.",
            hook="The hike went into effect in June.",
            lastVerified="2026-10-22",
        )
        self.assertEqual(data_checks.wording_issues(zone, TODAY), [])

    def test_relative_wording_goes_stale(self):
        zone = _zone(takeaway="Accounts are in renewal limbo right now.", lastVerified="2026-06-01")
        issues = data_checks.wording_issues(zone, TODAY)
        self.assertEqual(len(issues), 1)
        self.assertIn('"in renewal limbo", "right now"', issues[0])
        fresh = _zone(takeaway="Accounts are shopping right now.", lastVerified="2026-12-01")
        self.assertEqual(data_checks.wording_issues(fresh, TODAY), [])


class RunTests(unittest.TestCase):
    def test_main_writes_report_and_exits_nonzero_on_issues(self):
        with tempfile.TemporaryDirectory() as tmp:
            regions = os.path.join(tmp, "regions")
            os.makedirs(regions)
            with open(os.path.join(regions, "r.json"), "w") as handle:
                json.dump([
                    _zone(name="Clean"),
                    _zone(name="Old", termEnd="2026-01-31", status="stable"),
                ], handle)
            out = os.path.join(tmp, "report.md")
            code = data_checks.main(["--today", "2026-12-14", "--regions", regions, "--out", out])
            self.assertEqual(code, 1)
            with open(out) as handle:
                text = handle.read()
            self.assertIn("1 issue(s) found.", text.splitlines()[2])
            self.assertIn("**Old** (r)", text)
            self.assertNotIn("**Clean**", text)

    def test_main_exits_zero_when_clean(self):
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "r.json"), "w") as handle:
                json.dump([_zone()], handle)
            out = os.path.join(tmp, "report.md")
            self.assertEqual(data_checks.main(["--today", "2026-12-14", "--regions", tmp, "--out", out]), 0)

    def test_real_data_loads(self):
        zones = data_checks.load_zones()
        self.assertGreater(len(zones), 0)
        data_checks.run_checks(zones, TODAY)


if __name__ == "__main__":
    unittest.main()
