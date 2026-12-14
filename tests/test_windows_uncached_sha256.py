from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest


SOURCE = Path(__file__).resolve().parents[1] / "experiments/strata/windows_uncached_sha256.py"
spec = spec_from_file_location("windows_uncached_sha256", SOURCE)
reader = module_from_spec(spec)
spec.loader.exec_module(reader)


@unittest.skipUnless(sys.platform == "win32", "uses the Windows file buffering API")
class WindowsUncachedHashTest(unittest.TestCase):
    def test_whole_file_matches_python_with_aligned_chunks_and_tail(self):
        payload = bytes(range(251)) * 20000 + b"unaligned tail"
        with TemporaryDirectory() as work:
            path = Path(work) / "full-blocks-and-tail.bin"
            path.write_bytes(payload)
            details = reader.hash_installed_file(path)
        self.assertEqual(details["sha256"], sha256(payload).hexdigest())
        self.assertEqual(details["bytes"], len(payload))
        self.assertGreater(details["unbuffered_bytes"], reader.CHUNK_BYTES)
        self.assertGreater(details["buffered_tail_bytes"], 0)
        self.assertLess(details["buffered_tail_bytes"], details["logical_sector_bytes"])
        self.assertEqual(details["unbuffered_bytes"] + details["buffered_tail_bytes"], len(payload))

    def test_tail_only_and_empty_file_match_python(self):
        with TemporaryDirectory() as work:
            for name, payload in (("short", b"there is no whole sector"), ("empty", b"")):
                with self.subTest(name=name):
                    path = Path(work) / name
                    path.write_bytes(payload)
                    details = reader.hash_installed_file(path)
                    self.assertEqual(details["sha256"], sha256(payload).hexdigest())
                    self.assertEqual(details["unbuffered_bytes"], 0)
                    self.assertEqual(details["buffered_tail_bytes"], len(payload))

    def test_consumer_receives_offsets_and_partial_sector_in_order(self):
        payload = bytes(range(256)) * 16384 + b"fragmented payload" * 300
        payload_start = reader.CHUNK_BYTES - 41
        consumed = 0
        digest = sha256()

        def consume(offset: int, data: memoryview) -> None:
            nonlocal consumed
            self.assertEqual(offset, consumed)
            self.assertTrue(data.readonly)
            digest.update(data[max(0, payload_start - offset):])
            consumed += len(data)

        with TemporaryDirectory() as work:
            path = Path(work) / "offset-aware-read.bin"
            path.write_bytes(payload)
            details = reader.hash_installed_file(path, consume=consume)

        self.assertGreater(details["buffered_tail_bytes"], 0)
        self.assertEqual(consumed, len(payload))
        self.assertEqual(details["sha256"], sha256(payload).hexdigest())
        self.assertEqual(digest.hexdigest(), sha256(payload[payload_start:]).hexdigest())


if __name__ == "__main__":
    unittest.main()
