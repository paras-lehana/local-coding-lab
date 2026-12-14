from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from io import BytesIO
from pathlib import Path
import unittest


SOURCE = Path(__file__).resolve().parents[1] / "experiments/strata/hotrod_literal.py"
spec = spec_from_file_location("hotrod_literal", SOURCE)
hotrod = module_from_spec(spec)
spec.loader.exec_module(hotrod)

WIRE = f"GEN 16 {','.join(['3'] * 28)}\n".encode()
DIGEST = sha256(WIRE).hexdigest()
INFO = (b"INFO logit_bias=1 context=2048 kv=int8 kv_resident=0 expert_slots=0 "
        b"expert_cache_mib=0 spec=2 lookup=0 vram_free_mib=3528 prefill_cap=128 engine=0.1.45\r\n")
READY = b"READY 2048 stop\r\n"
PREFILL = b"RESUME 0\r\nPP 27 27 4 300\r\nREUSED 0\r\n"
TOKENS = b"T 17345\r\nT 248046\r\n"
DONE = b"DONE 2 28 4.1 12.4 stop 0 0 0 0 0 128 10 2.6 28 0 chunk=27 experts_streamed=0\r\n"


class HotRodLiteralTest(unittest.TestCase):
    def run_frames(self, frames, digest=DIGEST):
        inbound = BytesIO(frames)
        outbound = BytesIO()
        transcript = BytesIO()

        def decode(ids):
            return "READY" if ids == [17345] else "other"

        reply = hotrod.collect_literal(inbound, outbound, transcript, WIRE, digest, decode)
        self.assertEqual(outbound.getvalue(), WIRE + b"QUIT\n")
        self.assertEqual(transcript.getvalue(), frames)
        return reply

    def test_native_info_resumption_and_eos(self):
        result = self.run_frames(INFO + READY + PREFILL + TOKENS + DONE)
        self.assertTrue(result["literal_pass"])
        self.assertEqual(result["token_ids"], [17345, 248046])
        self.assertEqual(result["visible_token_ids"], [17345])
        self.assertEqual(result["stop_token"], 248046)
        self.assertEqual(result["file_reads"], 10)

    def test_output_limit_has_a_receipt_without_a_literal_pass(self):
        full = b"T 17345\r\n" * 16
        done = DONE.replace(b"DONE 2 ", b"DONE 16 ").replace(b" stop ", b" length ")
        result = self.run_frames(INFO + READY + PREFILL + full + done)
        self.assertFalse(result["literal_pass"])
        self.assertEqual(result["finish"], "length")
        self.assertEqual(len(result["visible_token_ids"]), 16)

    def test_wrong_effective_settings_send_nothing(self):
        outbound = BytesIO()
        wire = INFO.replace(b"kv=int8", b"kv=f16") + READY
        with self.assertRaisesRegex(hotrod.ProtocolError, "effective"):
            hotrod.collect_literal(BytesIO(wire), outbound, BytesIO(), WIRE, DIGEST, lambda ids: "READY")
        self.assertEqual(outbound.getvalue(), b"")

    def test_changed_wire_sends_nothing(self):
        outbound = BytesIO()
        with self.assertRaisesRegex(hotrod.ProtocolError, "bytes changed"):
            hotrod.collect_literal(BytesIO(INFO + READY), outbound, BytesIO(), WIRE, "0" * 64,
                                   lambda ids: "READY")
        self.assertEqual(outbound.getvalue(), b"")

    def test_failed_readiness_check_sends_nothing(self):
        outbound = BytesIO()
        transcript = BytesIO()

        def refuse_after_ready(settings):
            self.assertEqual(outbound.getvalue(), b"")
            self.assertEqual(transcript.getvalue(), INFO + READY)
            self.assertEqual(settings["vram_free_mib"], "3528")
            raise hotrod.ProtocolError("memory changed after startup")

        with self.assertRaisesRegex(hotrod.ProtocolError, "memory changed"):
            hotrod.collect_literal(BytesIO(INFO + READY), outbound, transcript, WIRE, DIGEST,
                                   lambda ids: "READY", before_request=refuse_after_ready)
        self.assertEqual(outbound.getvalue(), b"")

    def test_incomplete_wrong_and_stale_frames_are_rejected(self):
        controls = {
            "lost-ready": (INFO, "incomplete"),
            "stale": (INFO + READY + PREFILL.replace(b"RESUME 0", b"RESUME 3"), "unexpected native request"),
            "native-error": (INFO + READY + b"ERR bad request\n", "reported a request error"),
            "wrong-count": (INFO + READY + PREFILL + TOKENS + DONE.replace(b"2.6 28 ", b"2.6 27 "), "DONE counts"),
            "after-eos": (INFO + READY + PREFILL + TOKENS + b"T 35\n" + DONE, "after EOS"),
            "missing-eos": (INFO + READY + PREFILL + b"T 17345\nT 1\n" + DONE, "terminal token"),
            "no-final": (INFO + READY + PREFILL + TOKENS, "incomplete"),
        }
        for name, (frames, message) in controls.items():
            with self.subTest(name=name), self.assertRaisesRegex(hotrod.ProtocolError, message):
                self.run_frames(frames)


if __name__ == "__main__":
    unittest.main()
