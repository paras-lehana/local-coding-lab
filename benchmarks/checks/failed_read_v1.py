"""Independent behavior groups for the reviewed new-policy implementation."""
import unittest

from candidate import retry_delay_ms


class RecoveryChecks(unittest.TestCase):
    """Exercise the new rule and the preserved public contract."""

    def test_changed_progression_before_cap(self) -> None:
        """Small valid attempts use the quadratic rule in milliseconds."""
        self.assertEqual([retry_delay_ms(i) for i in range(3)], [150, 600, 1350])

    def test_cap_and_large_attempts(self) -> None:
        """All later attempts saturate at the new cap."""
        for attempt in (3, 4, 50, 10**100):
            with self.subTest(attempt=attempt):
                self.assertEqual(retry_delay_ms(attempt), 1800)

    def test_negative_int(self) -> None:
        """The new policy still rejects negative integer attempts."""
        for attempt in (-1, -50):
            with self.subTest(attempt=attempt), self.assertRaises(ValueError):
                retry_delay_ms(attempt)

    def test_invalid_type(self) -> None:
        """Booleans, floats and text stay outside the integer contract."""
        for attempt in (True, False, 2.0, "2", None):
            with self.subTest(attempt=attempt), self.assertRaises(TypeError):
                retry_delay_ms(attempt)

    def test_result_type(self) -> None:
        """Timing results retain their documented exact integer type."""
        for attempt in (0, 2, 3):
            self.assertIs(type(retry_delay_ms(attempt)), int)


if __name__ == "__main__":
    unittest.main()
