"""Adversarial checks on the release comparison and editor timeline."""
import json
import unittest
from unittest.mock import patch

from scripts import verify_qwen4_release as release
from scripts import linked_revision as linked


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(release.DOCUMENT.read_bytes())

    def test_report(self):
        self.assertEqual(len(release.verify(self.data)), 7)

    def test_non_inference(self):
        for key, value in [("promotion", True), ("inference", {"score": 1})]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                release.verify(dict(self.data, **{key: value}))

    def test_altered_sample(self):
        self.data["samples"][2]["source_sha256"] = "00" * 32
        with self.assertRaises(ValueError):
            release.verify(self.data)

    def test_wrong_source_delivery(self):
        self.data["render"][9]["old"] = 0
        with self.assertRaises(ValueError):
            release.verify(self.data)

    def test_mismatched_token_count(self):
        self.data["render"][-1]["port"]["tokens"] += 1
        with self.assertRaises(ValueError):
            release.verify(self.data)

    def test_missing_client(self):
        self.data["render"][-1] = self.data["render"][-2]
        with self.assertRaises(ValueError):
            release.verify(self.data)

    def test_capacity(self):
        self.data["disk"]["shortfall"] -= 1
        with self.assertRaises(ValueError):
            release.verify(self.data)

    def test_repack(self):
        source = bytes.fromhex("1032547698badcfe") * 4
        expected = bytes(range(4)) + bytes.fromhex("8091a2b3c4d5e6f7") * 4
        self.assertEqual(release.repack(source, expected[:4]), expected)
        for bad in (b"", source[:-1], source * 2):
            with self.assertRaises(ValueError):
                release.repack(bad, expected[:4])

    def test_public_byte_offsets(self):
        with patch.object(release, "fetch", side_effect=lambda k, p, n: bytes(n)) as fetch:
            digests = {name: release.sha256(bytes(length)).hexdigest()
                       for name, _, _, _, length in release.RANGES}
            digests["layer0_expert0_down"] = release.sha256(bytes(589824)).hexdigest()
            release.resample(digests)
            fetch.assert_called_with("g", 18130667008 - 18119639040, 589824)

    def test_no_full_download(self):
        with patch.object(release, "urlopen") as request:
            response = request.return_value.__enter__.return_value
            response.status = 200
            with self.assertRaises(ValueError):
                release.fetch("g", 0, 4096)
            response.read.assert_not_called()

    def test_four_schedules(self):
        for active, path in linked.PAIRS:
            t = linked.Trial(active, path)
            self.assertEqual([p for p in t.files(0) if t.files(0)[p] != t.files(2)[p]], [path])
            self.assertEqual(t.files(1), t.files(0))
            self.assertEqual(t.files(2), t.files(5))
            self.assertEqual(t.reads(2), t.reads(4))
            self.assertEqual(linked.PRIMARY in t.reads(2), active)
            self.assertEqual(t.reads(3), (linked.INDEX,))
            self.assertEqual(len(t.schedule()), 21 if active else 18)

    def test_reject_bad_turn_or_change(self):
        with self.assertRaises(ValueError):
            linked.Trial(False, linked.INDEX)
        for n in (-1, 6, True):
            with self.assertRaises(ValueError):
                linked.Trial(*linked.PAIRS[0]).files(n)
