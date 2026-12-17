"""Positive and tamper checks for the two Windows client studies."""
import unittest

from scripts import verify_continue_discovery as checks


class DiscoveryEvidenceTests(unittest.TestCase):
    def test_sources(self):
        self.assertEqual(checks.verify_sections(checks.load(checks.SECTIONS))["exact"], 5)
        counts = checks.verify_roots(checks.load(checks.ROOTS))["target_hits"]
        self.assertEqual((counts["absolute"], counts["relative"]), (20, 6))

    def test_section_mutations(self):
        mutations = [
            lambda s: s[0]["lookup"].update(start=1),
            lambda s: s[0]["requests"][4].update(bytes=0),
            lambda s: s[2]["requests"][5].update(received_sha256="0" * 64),
            lambda s: s[3].update(read_implementation=True),
            lambda s: s[5].update(after=s[5]["before"]),
            lambda s: s[-1]["requests"][-1].update(token_vector_sha256="1" * 64),
        ]
        for i, mutate in enumerate(mutations):
            with self.subTest(i=i):
                data = checks.load(checks.SECTIONS)
                mutate(data["sessions"])
                with self.assertRaises(ValueError):
                    checks.verify_sections(data)

    def test_project_mutations(self):
        mutations = [
            lambda s: s[0]["requests"][1].update(project="south"),
            lambda s: s[1]["requests"][5].update(lookup_error=False),
            lambda s: s[2].update(active=None),
            lambda s: s[3]["automatic"].remove("south/AGENTS.md"),
            lambda s: s[4]["requests"][3].update(received_sha256="0" * 64),
            lambda s: s[4]["requests"].pop(),
        ]
        for i, mutate in enumerate(mutations):
            with self.subTest(i=i):
                data = checks.load(checks.ROOTS)
                mutate(data["sessions"])
                with self.assertRaises(ValueError):
                    checks.verify_roots(data)

    def test_scope_and_closure(self):
        data = checks.load(checks.ROOTS)
        data["summary"]["native_attempts"] = 1
        with self.assertRaisesRegex(ValueError, "scope"):
            checks.verify_roots(data)
        data = checks.load(checks.SECTIONS)
        data["sessions"][0]["clean_close"] = False
        with self.assertRaisesRegex(ValueError, "closure"):
            checks.verify_sections(data)
