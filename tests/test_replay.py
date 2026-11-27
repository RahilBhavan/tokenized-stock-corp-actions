import copy
import json
import unittest
from decimal import Decimal

from scripts import replay


class ReplayTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not (replay.EVIDENCE / "rpc.json").is_file():
            raise unittest.SkipTest("original capture is unavailable; see docs/SOURCES.md")
        replay.verify_files()
        bundle = cls.load("rpc.json")
        cls.entries = bundle["entries"]
        cls.samples = {sample["id"]: sample for sample in bundle["samples"]}

    @staticmethod
    def load(name):
        return json.loads((replay.EVIDENCE / name).read_text(), parse_float=Decimal)

    def test_history_replays(self):
        expected = {
            "xstocks": (26395582, "5.31552866", "2026-11-12T01:30:00Z"),
            "ondo-bsc": (133069297, "5.30436979", None),
            "coinbase": (58271537, "5.00389302", "2026-11-16T15:58:03Z"),
            "robinhood": (112179387, "5.24240142", "2026-11-12T02:13:20Z"),
            "ondo": (26000685, "17.38737994", None),
        }
        self.assertEqual(set(expected), set(self.samples))
        for label, sample in self.samples.items():
            with self.subTest(label=label):
                result = replay.measure(self.entries, sample)
                self.assertEqual(
                    (result["effective_block"], result["change_bps"], result["event_effective_time"]),
                    expected[label],
                )

    def test_issuer_markers_match_chain_evidence(self):
        xstocks = replay.measure(self.entries, self.samples["xstocks"])
        updates = self.load("xstocks-aapl-history.json")["nodes"]
        matching = [row for row in updates
                    if row["activationDateTime"] == xstocks["event_effective_time"].replace("Z", ".000Z")]
        self.assertEqual(len(matching), 1)
        self.assertEqual(matching[0]["reason"], "Dividend")
        self.assertEqual(matching[0]["multiplier"] * 10**18, xstocks["after_wad"])

        coinbase = replay.measure(self.entries, self.samples["coinbase"])
        action = self.load("coinbase-aapl-action.json")
        receipt = self.entries["coinbase.update"]["response"]["result"]
        announcement_topic = "0xccebf8218a62875909564adef86a6f4df81503cb617221e793357d62f8e813f7"
        (announcement,) = [log for log in receipt["logs"] if log["topics"][0] == announcement_topic]
        self.assertIn(action["uri"].encode(), bytes.fromhex(announcement["data"][2:]))
        self.assertEqual(action["applied_at"], coinbase["effective_block_time"])
        self.assertEqual(action["announcements"][-1]["tx_hash"], coinbase["log_tx"])

        robinhood = replay.measure(self.entries, self.samples["robinhood"])
        asset = self.load("robinhood-aapl-asset.json")
        corporate_action = self.load("robinhood-aapl-action.json")
        self.assertEqual(asset["deployments"], corporate_action["deployments"])
        self.assertEqual(Decimal(asset["currentMultiplier"]) * 10**18, robinhood["after_wad"])
        self.assertEqual(corporate_action["details"]["cashDividend"]["rate"], "0.27")

    def test_reject_log_for_wrong_ondo_asset(self):
        entries = copy.deepcopy(self.entries)
        sample = self.samples["ondo-bsc"]
        log = entries[sample["event"]]["response"]["result"]["logs"][sample["receipt_log"]]
        log["topics"][1] = "0x" + "00" * 32
        with self.assertRaisesRegex(ValueError, "Invalid update log"):
            replay.measure(entries, sample)

    def test_reject_unbracketed_scheduled_update(self):
        entries = copy.deepcopy(self.entries)
        header = entries["robinhood.previous-block"]["response"]["result"]
        header["timestamp"] = entries["robinhood.effective-block"]["response"]["result"]["timestamp"]
        with self.assertRaisesRegex(ValueError, "do not bracket"):
            replay.measure(entries, self.samples["robinhood"])

    def test_reject_malformed_and_paused_values(self):
        with self.assertRaisesRegex(ValueError, "ABI words"):
            replay.words("0x", 1)
        paused = {"response": {"result": f"0x{10**18:064x}{1:064x}"}}
        with self.assertRaisesRegex(ValueError, "oracle is paused"):
            replay.multiplier(paused, "ondo")

    def test_asset_revert_is_distinct_from_provider_failure(self):
        asset = self.entries["ondo.ethereum-apple-pre"]
        failure = self.entries["ondo-bsc.publicnode-archive"]
        self.assertEqual(replay.project(asset, asset["response"]),
                         {"error": {"code": 3, "data": "0x470cbf47"}})
        self.assertFalse(failure["replay"])
        self.assertEqual(replay.project(failure, failure["response"]), {"error": {"code": -32602}})


if __name__ == "__main__":
    unittest.main()
