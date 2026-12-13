"""Check which exact fixture paths enter a model's request."""

import json
import unittest

from scripts.verify_history_opening_route import disclosed_paths, visible_paths


class HistoryOpeningRouteTests(unittest.TestCase):
    """Separate prior source exposure from later and self-generated text."""

    def test_requires_exact_relative_path(self) -> None:
        """Count punctuation around an exact path and reject similar names."""
        self.assertEqual(
            visible_paths(
                "Read AGENTS.md. Ignore docs/runtime.md.bak and "
                "archive/.claude/CLAUDE.md."
            ),
            {"AGENTS.md"},
        )

    def test_assistant_guesses_and_failed_reads_do_not_reveal(self) -> None:
        """Keep an invented path unverified even when an error echoes it."""
        payload = {
            "messages": [
                {"role": "user", "content": "Follow AGENTS.md."},
                {"role": "assistant", "content": "Try docs/runtime.md."},
                {"role": "tool", "content": json.dumps(
                    {"error": "Path unavailable: docs/runtime.md."}
                )},
            ],
        }
        self.assertEqual(disclosed_paths(payload), {"AGENTS.md"})

    def test_successful_prior_tool_response_reveals_child(self) -> None:
        """A child becomes known when its parent's contents arrive."""
        path = ".claude/CLAUDE.md"
        payload = {
            "messages": [{"role": "user", "content": "Follow AGENTS.md."}],
        }
        self.assertNotIn(path, disclosed_paths(payload))
        payload["messages"].append({
            "role": "tool", "content": json.dumps({
                "path": "AGENTS.md", "content": f"1: Follow {path}.",
            }),
        })
        self.assertIn(path, disclosed_paths(payload))


if __name__ == "__main__":
    unittest.main()
