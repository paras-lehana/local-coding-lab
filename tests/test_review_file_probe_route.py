"""Exercise the distinct route-order, source-delivery, and final evidence gates."""

import json
from pathlib import Path
import tempfile
import unittest

from scripts import review_file_probe_route as route


class FileProbeRouteTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.run_path = Path(directory.name)
        self.sources = {name: (route.probe.FIXTURE / name).read_text(encoding="utf-8")
                        for name in route.probe.ALLOWED}
        self.write("sources.json", self.sources)
        self.messages = [{"role": "user", "content": "Start with AGENTS.md."}]
        self.index = 0

    def write(self, name, payload):
        (self.run_path / name).write_text(json.dumps(payload), encoding="utf-8")

    def turn(self, calls=(), *, partial=False, bad_source=None, wrong_id_for=None):
        index = self.index
        self.index += 1
        self.write(f"request-{index:02}.json", {"messages": self.messages})
        delta = {"tool_calls": [{"index": i, "id": f"call-{index}-{i}",
                                 "function": {"name": "read_file", "arguments": json.dumps({"path": path})}}
                                for i, path in enumerate(calls)]} if calls else {"content": "{}"}
        event = {"event": {"choices": [{"delta": delta, "finish_reason":
                                       None if partial else "tool_calls" if calls else "stop"}]}}
        (self.run_path / f"stream-{index:02}.jsonl").write_text(json.dumps(event) + "\n", encoding="utf-8")
        if calls:
            history = [{"id": value["id"], "type": "function", "function": value["function"]}
                       for value in delta["tool_calls"]]
            self.messages.append({"role": "assistant", "tool_calls": history})
            for path, call in zip(calls, history, strict=True):
                body = route.probe.benchmark.read_fixture(path, self.sources)
                if path == bad_source:
                    body = json.dumps({"path": path, "content": "changed"})
                identifier = "a-different-id" if path == wrong_id_for else call["id"]
                self.messages.append({"role": "tool", "tool_call_id": identifier, "content": body})

    def test_root_only_ordered_complete(self):
        self.turn((route.ROOT,))
        self.turn(tuple(route.ROUTERS))
        self.turn(route.POLICIES)
        self.turn()
        result = route.review(self.run_path)
        self.assertTrue(result["root_only_ordered_route"])
        self.assertTrue(result["terminal_visible_final"])
        self.assertEqual(result["source_paths_carried_into_terminal_turn"], sorted(route.ALLOWED))

    def test_tool_discovery_before_root_preserves_read_order(self):
        for name in ("search_tools", "get_tool"):
            index = self.index
            self.index += 1
            self.write(f"request-{index:02}.json", {"messages": self.messages})
            call = {"id": f"discover-{index}", "function": {"name": name, "arguments": "{}"}}
            event = {"event": {"choices": [{
                "delta": {"tool_calls": [call | {"index": 0}]},
                "finish_reason": "tool_calls",
            }]}}
            self.write(f"stream-{index:02}.jsonl", event)
            self.messages.extend([
                {"role": "assistant", "tool_calls": [call]},
                {"role": "tool", "tool_call_id": call["id"], "content": "{}"},
            ])
        self.turn((route.ROOT,))
        self.turn(tuple(route.ROUTERS))
        self.turn(route.POLICIES)
        self.turn()
        result = route.review(self.run_path)
        self.assertEqual(result["first_terminal_tool_batch"], [None])
        self.assertEqual(result["first_terminal_read_batch"], [route.ROOT])
        self.assertTrue(result["root_only_ordered_route"])

    def test_bad_read_cannot_be_treated_as_tool_discovery(self):
        self.turn(("missing.md",))
        self.turn((route.ROOT,))
        self.turn(tuple(route.ROUTERS))
        self.turn(route.POLICIES)
        self.turn()
        result = route.review(self.run_path)
        self.assertEqual(result["first_terminal_read_batch"], [None])
        self.assertFalse(result["ordered_root_then_routers_then_policy"])
        self.assertEqual(result["source_paths_acknowledged_by_server"], sorted(route.ALLOWED))

    def test_known_paths_preserve_order_but_cannot_prove_root_only(self):
        self.messages[0]["content"] += "\nAvailable paths:\n" + "\n".join(route.probe.ALLOWED)
        self.turn((route.ROOT,))
        self.turn(tuple(route.ROUTERS))
        self.turn(route.POLICIES)
        self.turn()
        result = route.review(self.run_path)
        self.assertTrue(result["ordered_root_then_routers_then_policy"])
        self.assertFalse(result["root_only_ordered_route"])

    def test_single_batch_can_deliver_every_source_and_fail_order(self):
        self.turn(route.probe.ALLOWED)
        self.turn()
        result = route.review(self.run_path)
        self.assertFalse(result["ordered_root_then_routers_then_policy"])
        self.assertEqual(result["source_paths_acknowledged_by_server"], sorted(route.ALLOWED))
        self.assertEqual(result["missing_prerequisites_at_first_read"][route.RUNTIME],
                         sorted([route.ROOT, *route.ROUTERS]))

    def test_tool_description_and_path_enum_are_part_of_opening_exposure(self):
        self.turn((route.ROOT,))
        opening = route.probe.lab.read_json(self.run_path / "request-00.json")
        opening["tools"] = [{"type": "function", "function": {"name": "read_file",
                             "description": f"Can open {route.ROUTERS[0]}",
                             "parameters": {"properties": {"path": {"enum": list(route.probe.ALLOWED)}}}}}]
        self.write("request-00.json", opening)
        self.turn(tuple(route.ROUTERS))
        self.turn(route.POLICIES)
        self.turn()
        result = route.review(self.run_path)
        self.assertTrue(result["ordered_root_then_routers_then_policy"])
        self.assertFalse(result["root_only_ordered_route"])
        self.assertEqual(result["opening_named_paths"], list(route.probe.ALLOWED))

    def test_first_policy_call_requires_exact_router_text_and_call_identity(self):
        self.turn((route.ROOT,))
        self.turn(tuple(route.ROUTERS), bad_source=route.ROUTERS[0], wrong_id_for=route.ROUTERS[1])
        self.turn(route.POLICIES)
        self.turn()
        result = route.review(self.run_path)
        self.assertFalse(result["ordered_root_then_routers_then_policy"])
        self.assertEqual(result["missing_prerequisites_at_first_read"][route.HOST], sorted(route.ROUTERS))

    def test_partial_answer_can_acknowledge_sources_without_finishing(self):
        self.turn((route.ROOT,))
        self.turn(tuple(route.ROUTERS))
        self.turn(route.POLICIES)
        self.turn(partial=True)
        result = route.review(self.run_path)
        self.assertTrue(result["root_only_ordered_route"])
        self.assertFalse(result["terminal_visible_final"])
        self.assertEqual(result["source_paths_acknowledged_by_server"], sorted(route.ALLOWED))
        self.assertEqual(result["source_paths_carried_into_terminal_turn"], sorted([route.ROOT, *route.ROUTERS]))

    def test_history_cannot_supply_an_unemitted_call(self):
        self.turn((route.ROOT,), partial=True)
        self.turn(tuple(route.ROUTERS))
        self.turn(route.POLICIES)
        self.turn()
        result = route.review(self.run_path)
        self.assertFalse(result["all_six_paths_requested"])
        self.assertNotIn(route.ROOT, result["source_paths_acknowledged_by_server"])

    def test_response_cannot_cross_a_user_turn(self):
        self.turn((route.ROOT,))
        self.messages.insert(-1, {"role": "user", "content": "New question."})
        self.turn()
        self.assertEqual(
            route.review(self.run_path)["source_paths_acknowledged_by_server"], []
        )

    def test_duplicate_keys_do_not_supply_source_evidence(self):
        self.assertIsNone(route.read_call({"id": "root", "function": {
            "name": "read_file", "arguments": '{"path":"x","path":"AGENTS.md"}',
        }}))
        self.turn((route.ROOT,))
        valid_body = self.messages[-1]["content"]
        self.messages[-1]["content"] = '{"path":"another-file",' + valid_body[1:]
        self.turn()
        self.assertEqual(
            route.review(self.run_path)["source_paths_acknowledged_by_server"], []
        )
