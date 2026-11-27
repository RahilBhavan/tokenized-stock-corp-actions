from copy import deepcopy
from decimal import Decimal
from pathlib import Path
import re
import sys
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import audit
import dividend_scenarios as dividends
import render_summary as render

NS = {"svg": "http://www.w3.org/2000/svg"}


def contrast(a, b):
    def luminance(color):
        channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in channels]
        return sum(weight * value for weight, value in zip((0.2126, 0.7152, 0.0722), linear))
    low, high = sorted((luminance(a), luminance(b)))
    return (high + 0.05) / (low + 0.05)


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.splits = [row for row in dividends.report_rows(dividends.HISTORICAL) if row["kind"] == "split"]
        self.dividends = dividends.observed_dividends()
        self.yields = dividends.reference_yields(self.dividends)

    def test_report_table_matches_public_calculations(self):
        report = (audit.ROOT / "docs/RESULTS.md").read_text()
        self.assertIn(dividends.scenario_table(self.dividends), report)
        self.assertIn(dividends.xstocks_table(self.dividends), report)
        rows = {row["target"]: row for row in self.dividends}
        cost = dividends.scenario(rows["COST-2026-11-24-ondo-bnb"], self.yields)
        self.assertLess(cost["net"][0], Decimal("195.21043537"))
        self.assertGreater(cost["net"][1], Decimal("195.21043537"))
        self.assertIsNone(dividends.scenario(rows["SPY-2026-09-18-ondo-eth"], self.yields))
        with self.assertRaisesRegex(ValueError, "outside the scenario domain"):
            dividends.reference_yields([dict(rows["COST-2026-11-24-ondo-bnb"], gross_yield_bps="10000")])

    def test_all_six_xstocks_equity_scenarios(self):
        rows = dividends.xstocks_equity_dividends(self.dividends)
        expected = {
            "AAPL-2026-02-09": ("-0.301911015", "-0.308034328"),
            "AAPL-2026-05-11": ("-0.000000002", "-0.005936662"),
            "AAPL-2026-08-10": ("-0.000000005", "-0.005202312"),
            "AAPL-2026-11-12": ("0.001016387", "-0.003021542"),
            "MSFT-2026-11-19": ("0.000000007", "-0.026071444"),
            "COST-2026-11-24": ("0.000000001", "-5.373276081"),
        }
        self.assertEqual({row["event"] for row in rows}, set(expected))
        matches = 0
        for row in rows:
            with self.subTest(event=row["event"]):
                prior, adjusted = dividends.scenario(row, self.yields)["residual"]
                self.assertEqual((f"{prior:.9f}", f"{adjusted:.9f}"), expected[row["event"]])
                self.assertGreater(abs(adjusted), abs(prior))
                matches += abs(prior) <= dividends.XSTOCKS_MATCH_TOLERANCE_BPS
        self.assertEqual(matches, 4)

    def test_reader_supplied_close_must_reproduce_yield(self):
        event = {"gross_usd": "0.25"}
        yields = {"test": Decimal("25")}
        self.assertEqual(dividends.check_close("test", event, "100.00", yields), "25.00000000")
        for usd, error in (("101", "does not reproduce"), ("NaN", "finite and positive"),
                           ("0", "finite and positive"), ("$100", "decimal USD close")):
            with self.subTest(usd=usd), self.assertRaisesRegex(ValueError, error):
                dividends.check_close("test", event, usd, yields)

    def test_close_refetch_requires_exact_date_and_yield(self):
        mock_yields = {"COST-2026-11-24": Decimal("300")}
        with patch.object(audit, "capture_close") as fetch:
            fetch.return_value = {"date_et": "2026-11-20", "usd": "1000"}
            with self.assertRaisesRegex(ValueError, "expected exact Nasdaq close date"):
                dividends.refetch_close("COST-2026-11-24", mock_yields)
            fetch.return_value.update(date_et="2026-11-23", usd="1100")
            with self.assertRaisesRegex(ValueError, "does not reproduce"):
                dividends.refetch_close("COST-2026-11-24", mock_yields)
            fetch.return_value.update(usd="1000", source="Nasdaq test response")
            self.assertEqual(dividends.refetch_close("COST-2026-11-24", mock_yields), "Nasdaq test response")

    def test_report_marks_encode_pinned_values(self):
        chart = ElementTree.fromstring(render.figure(self.splits, self.dividends))
        text = [node.text for node in chart.findall("svg:text", NS)]
        self.assertIn("All 7 sampled splits applied on ex-date", text)
        self.assertIn("*SOXX Ondo BNB: 125 wei below 3:1.", text)
        self.assertIn("Sampled pause boundaries · SOXX 17h 8m 9s · SNDK 15h 44m 25s", text)
        points = chart.findall("svg:circle", NS)
        self.assertEqual(len(points), 10)
        positions = [float(point.attrib["cx"]) for point in points]
        self.assertTrue(all(510 <= x <= 935 for x in positions))
        # SNDK Base at −9.5h, RHJ at the regular open, then the three Costco benchmarks.
        self.assertAlmostEqual(positions[3], 510 + 425 * 0.5 / 14)
        self.assertAlmostEqual(positions[1], 510 + 425 * 10 / 14)
        for position, bps in zip(positions[-3:], (191.27251, 195.21044, 196.64578)):
            self.assertAlmostEqual(position, 510 + 425 * (bps - 190) / 8, places=3)
        self.check_contrast(chart)

    def test_report_guards_axes_and_captions_follow_observations(self):
        splits = deepcopy(self.splits)
        flagged = next(row for row in splits if row["split_cross_product_residual"] == -125)
        flagged["split_cross_product_residual"] = -126
        flagged["selected_observation"]["after_paused"] = True
        chart = render.figure(splits, self.dividends)
        self.assertIn("126 wei below", chart)
        self.assertNotIn("SOXX 17h", chart)
        flagged["timing"]["seconds_from_ex_regular_open"] = 14401
        with self.assertRaisesRegex(ValueError, "Split timing value"):
            render.figure(splits, self.dividends)
        cash = deepcopy(self.dividends)
        cost = next(row for row in cash if row["target"] == "COST-2026-11-24-ondo-bnb")
        cost["observed_bps"] = "198.01"
        with self.assertRaisesRegex(ValueError, "Costco scenario value"):
            render.figure(self.splits, cash)

    def test_standalone_card_copy_contrast_and_alt(self):
        cards = render.cards(self.splits, self.dividends)
        drafts = (audit.ROOT / "posts/DRAFTS.md").read_text()
        self.assertEqual(set(cards), {"split-day", "coinbase-apple", "spyx-september", "xstocks-dividends"})
        for name, source in cards.items():
            with self.subTest(card=name):
                chart = ElementTree.fromstring(source)
                visible_text = " ".join(node.text for node in chart.findall("svg:text", NS))
                words = re.findall(r"\b[\w]+(?:[’'][\w]+)*", visible_text)
                self.assertLessEqual(len(words), 20)
                self.assertEqual(chart.get("role"), "img")
                self.assertTrue(chart.find("svg:desc", NS).text)
                self.assertIn(f'![{chart.find("svg:desc", NS).text}](cards/{name}.png)', drafts)
                self.check_contrast(chart)

    def test_spyx_days_update_both_card_and_alt(self):
        rows = deepcopy(self.dividends)
        spyx = next(row for row in rows if row["target"] == "SPY-2026-09-18-xstocks-eth")
        spyx["timing"].update(ex_calendar_day_delta_et=44, pay_calendar_day_delta_et=2,
                              effective_et="2026-11-01T09:45:11-05:00")
        chart = ElementTree.fromstring(render.cards(self.splits, rows)["spyx-september"])
        self.assertIn("44 days after SPY’s ex-date", chart.find("svg:title", NS).text)
        self.assertIn("2 days after SPY paid · likely update", [node.text for node in chart.findall("svg:text", NS)])
        self.assertIn("November 1, 44 days after SPY’s ex-date and 2 days after SPY paid", chart.find("svg:desc", NS).text)

    def test_cards_use_their_own_product_observations(self):
        rows = deepcopy(self.dividends)
        by_key = {row["target"]: row for row in rows}
        coinbase = by_key["AAPL-2026-11-12-coinbase-base"]["timing"]
        coinbase.update(ex_calendar_day_delta_et=5, effective_et="2026-11-17T10:58:03-05:00")
        by_key["COST-2026-11-24-ondo-bnb"]["expected_bps"] = None
        cards = render.cards(self.splits, rows)
        self.assertIn("4 of 6 matched", cards["xstocks-dividends"])
        self.assertIn("November 17 pay date, 5 days after the ex-date", cards["coinbase-apple"])
        by_key["COST-2026-11-24-xstocks-eth"]["selected_observation"]["after_wad"] += 10**14
        self.assertIn("3 of 6 matched", render.cards(self.splits, rows)["xstocks-dividends"])
        coinbase["pay_calendar_day_delta_et"] = 1
        with self.assertRaisesRegex(ValueError, "pay-date update"):
            render.cards(self.splits, rows)

    def check_contrast(self, chart):
        paper = chart.find("svg:rect", NS).get("fill")
        for node in chart.findall("svg:text", NS):
            self.assertGreaterEqual(contrast(node.get("fill"), paper), 4.5)
        for mark in chart.findall("svg:circle", NS):
            self.assertGreaterEqual(contrast(mark.get("stroke"), paper), 3)
            self.assertGreaterEqual(contrast(mark.get("fill"), mark.get("stroke")), 3)
