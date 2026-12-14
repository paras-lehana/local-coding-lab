from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from experiments.strata.hotrod_ple_mode import KEEP_ALIVE, verify_lookup_startup


class LookupStartupTests(unittest.TestCase):
    def test_pinned_lookup_mode_and_shard(self):
        with TemporaryDirectory() as directory:
            shard = Path(directory) / "installed shard.gguf"
            shard.write_bytes(b"fixture")
            other = shard.with_name("different.gguf")
            other.write_bytes(b"fixture")
            ready = f"strata generate: PLE on, table 160003584 rows of {shard}\n"
            direct = f"{KEEP_ALIVE} fixture\n"
            self.assertTrue(verify_lookup_startup(direct + ready, "direct", shard)["direct_keepalive_marker"])
            self.assertFalse(verify_lookup_startup(ready, "mmap", shard)["direct_keepalive_marker"])

            for marker, mode, expected_shard in (
                (ready, "direct", shard),
                (direct + ready, "mmap", shard),
                (ready + ready, "mmap", shard),
                (ready, "mmap", other),
                (ready.replace("160003584", "160003585"), "mmap", shard),
                (ready + "using --ple-io mmap instead", "mmap", shard),
                (ready + "strata generate: PLE table locked in RAM (--ple-io ram) in 1.0 s", "mmap", shard),
            ):
                with self.subTest(marker=marker, mode=mode, expected_shard=expected_shard):
                    with self.assertRaises(ValueError):
                        verify_lookup_startup(marker, mode, expected_shard)


if __name__ == "__main__":
    unittest.main()
