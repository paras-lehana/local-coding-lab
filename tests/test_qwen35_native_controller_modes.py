"""Pure/mocked native-mode and greeting-budget integration checks.

Only source modules and synthetic HTTP responses are loaded. No subprocess,
network, GPU/model or generated-code execution occurs.
"""
from __future__ import annotations

import argparse
import ast
from contextlib import ExitStack
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from scripts import qwen35_graph_contract as graph
from scripts import run_indic_candidate as owner
from scripts import run_context_ladder_candidate as context
from scripts import run_file_probe_candidate as file_probe
from scripts import run_coding_candidate as coding

SOURCES = Path(__file__).resolve().parents[1] / "scripts"


def profile(thinking: bool = True) -> dict:
    """Keep probes permissive to prove the native suffix check is enforced."""
    return {"model": "qwen35-9b-q4", "alias": "fixture-alias",
            "runtime_variant": dict(graph.RUNTIME_VARIANT),
            "template_kwargs": {"enable_thinking": thinking},
            "template_probe": {"contains": [], "excludes": []},
            "args": ["--ctx-size", "16384", "--no-context-shift", "--jinja",
                     "--reasoning", "on" if thinking else "off"]}


def rendered(thinking: bool) -> dict:
    """Represent the independently specified actual simple-hi suffix."""
    prompt = "<|im_start|>user\nhi<|im_end|>\n<|im_start|>assistant\n<think>\n"
    return {"prompt": prompt if thinking else prompt + "\n</think>\n\n"}


class NativeControllerModeTests(unittest.TestCase):
    """Wrong mode must fail before collection, and caps remain explicit."""

    def test_shared_indic_probe_preserves_evidence_then_rejects_wrong_mode(self):
        """Empty contains/excludes cannot bypass native Qwen mode checks."""
        for thinking in (False, True):
            state = {}
            with patch.object(owner, "save_json") as save:
                with self.assertRaises(ValueError):
                    owner.record_template_probe(Path("unused"),
                        profile(thinking), rendered(not thinking), state)
                save.assert_called_once()
            self.assertNotIn("native_template_probe", state)
            with patch.object(owner, "save_json"):
                owner.record_template_probe(Path("unused"),
                    profile(thinking), rendered(thinking), state)
            self.assertIs(state["native_template_probe"]["enable_thinking"],
                          thinking)

    def readiness_patches(self, stack: ExitStack, body: dict) -> None:
        """Make all readiness I/O deterministic and in-process only."""
        stack.enter_context(patch.object(owner, "save_json"))
        stack.enter_context(patch.object(owner.indic, "validate_ready"))
        stack.enter_context(patch.object(owner, "owned_server_record",
                                         return_value={"pid": 123}))
        stack.enter_context(patch.object(owner, "assert_owned_listener",
                                         return_value={"owned": True}))

    def test_context_shared_coding_readiness_enforces_native_probe(self):
        """Coding's shared context readiness refuses a closed on-mode suffix."""
        session = Mock(output=Path("unused"), launcher=Mock(),
                       end_time=float("inf"))
        def api(route, payload=None):
            return ({"status": "ok"} if route == "/health" else
                    {"data": []} if route == "/v1/models" else
                    {} if route == "/props" else rendered(False))
        session.api.side_effect = api
        with ExitStack() as stack:
            self.readiness_patches(stack, {})
            with self.assertRaises(ValueError):
                context.wait_ready(session, profile(True), {})
        self.assertIs(coding.context_tools, context)

    def test_file_readiness_enforces_native_probe_before_workflow(self):
        """A healthy owned endpoint cannot pass with the wrong native mode."""
        launcher = Mock()
        launcher.poll.return_value = None
        def response(endpoint, route, payload=None, **kwargs):
            return ({"status": "ok"} if route == "/health" else
                    {"data": []} if route == "/v1/models" else
                    {} if route == "/props" else rendered(False))
        with tempfile.TemporaryDirectory() as directory, ExitStack() as stack:
            self.readiness_patches(stack, {})
            stack.enter_context(patch.object(file_probe.trial, "request_json",
                                             side_effect=response))
            with self.assertRaises(ValueError):
                file_probe.wait_ready(Path(directory), launcher,
                                      profile(True), "unused-baseline", {})

    def test_all_entrypoints_call_probe_and_keep_cli_default64(self):
        """Parsed entrypoint structure prevents an uncalled helper regression."""
        for name in ("run_indic_candidate", "run_context_ladder_candidate",
                     "run_file_probe_candidate"):
            tree = ast.parse((SOURCES / (name + ".py")).read_text(encoding="utf-8"))
            calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call)]
            self.assertTrue(any(
                (isinstance(call.func, ast.Name) and
                 call.func.id == "record_template_probe") or
                (isinstance(call.func, ast.Attribute) and
                 call.func.attr == "record_template_probe") for call in calls))
        for name in ("run_indic_candidate", "run_context_ladder_candidate",
                     "run_file_probe_candidate", "run_coding_candidate"):
            tree = ast.parse((SOURCES / (name + ".py")).read_text(encoding="utf-8"))
            caps = [node for node in ast.walk(tree) if isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Attribute)
                    and node.func.attr == "add_argument" and node.args
                    and isinstance(node.args[0], ast.Constant)
                    and node.args[0].value == "--greeting-max-tokens"]
            self.assertEqual(len(caps), 1)
            defaults = [key.value.value for key in caps[0].keywords
                        if key.arg == "default" and isinstance(key.value, ast.Constant)]
            self.assertEqual(defaults, [64])

    def test_cap_types_bounds_and_controller_validation(self):
        """Boolean/string/float caps fail, including before controller launch."""
        for value in (1, 64, 256, 4096):
            self.assertEqual(owner.greeting_token_cap(value), value)
        for value in (True, False, 0, -1, 4097, 256.0, "256", None):
            with self.subTest(value=value), self.assertRaises(ValueError):
                owner.greeting_token_cap(value)
        for value in (0, 4097, True, "256"):
            args = argparse.Namespace(profile="fixture", deadline=600,
                job_seconds=1200, extended_diagnostic=False,
                greeting_max_tokens=value)
            with self.assertRaises(ValueError):
                context.validate_options(args)
            coding_args = argparse.Namespace(profile="fixture", deadline=1200,
                temperature=0, seed=73, max_tokens=2048,
                extended_diagnostic=False, greeting_max_tokens=value)
            with self.assertRaises(ValueError):
                coding.validate_options(coding_args)

    def test_large_explicit_greeting_reserve_cannot_overrun_slot(self):
        """A cap larger than1024 uses its actual value in the reserve check."""
        session = Mock(output=Path("unused"))
        with self.assertRaises(ValueError):
            context.collect_case(session, 123, "greeting", "hi",
                {"count": 100}, "alias", 4096, 600, False,
                output_tokens=4096)
        session.live.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
