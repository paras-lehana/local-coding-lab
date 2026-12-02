"""A declared native mode must not be silently reversed by the launch command."""
from pathlib import Path
import unittest

import lab


class ReasoningSettingsTests(unittest.TestCase):
    def test_conflicting_mode_refuses_command(self):
        for args in (["--reasoning", "on"], ["-rea", "on"], ["--reasoning=on"]):
            with self.subTest(args=args), self.assertRaisesRegex(ValueError, "conflicts"):
                lab.build_command(Path("server.exe"), Path("model.gguf"),
                    {"alias": "test", "args": args,
                     "template_kwargs": {"enable_thinking": False}}, 8081)

    def test_matching_modes_are_preserved(self):
        for mode in (True, False):
            args = ["--reasoning", "on" if mode else "off"]
            command = lab.build_command(Path("server.exe"), Path("model.gguf"),
                {"alias": "test", "args": args,
                 "template_kwargs": {"enable_thinking": mode}}, 8081)
            self.assertEqual(command[-2:], args)

    def test_auto_and_request_only_profiles_remain_available(self):
        for args in ([], ["--reasoning", "auto"]):
            lab.check_reasoning_settings({"args": args,
                                         "template_kwargs": {"enable_thinking": False}})
        lab.check_reasoning_settings({"args": ["--reasoning", "on"]})


if __name__ == "__main__":
    unittest.main()
