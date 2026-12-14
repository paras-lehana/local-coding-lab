"""Check byte identity and the refusal to grade an answer on the host."""

import base64
from hashlib import sha256
import subprocess
import sys
import unittest

from scripts import prepare_event_reconciliation_wasi as prepare


class EventWasiPacketTests(unittest.TestCase):
    """Verify packet creation without running candidate code in the test process."""

    def test_packet_contains_exact_reviewed_bytes(self):
        source = b'# valid UTF-8: \xc3\xa9\r\ndef reconcile_events(events):\r\n    return []\r\n'
        data = prepare.packet(source, sha256(source).hexdigest())
        self.assertIn(base64.b64encode(source), data)
        self.assertIn(base64.b64encode(prepare.CHECKER.read_bytes()), data)

    def test_wrong_review_hash_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "reviewed SHA-256"):
            prepare.packet(b'reviewed source changed', "0" * 64)

    def test_normal_python_refuses_to_load_candidate(self):
        source = b'raise RuntimeError("candidate execution marker")'
        data = prepare.packet(source, sha256(source).hexdigest())
        result = subprocess.run(
            [sys.executable, '-I', '-B', '-'], input=data,
            capture_output=True, timeout=10, check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(b'A WASI Python guest', result.stderr)
        self.assertNotIn(b'candidate execution marker', result.stderr)
