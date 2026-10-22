"""The closed schema against the LIVE registry and against itself.

Fails when a new agent or scheduled task appears in a manifest, so widening the
wire vocabulary is a deliberate, reviewed schema change, never a silent one.
Also enforces the schema's own shape: every string an enum or a timestamp/date
pattern, every number bounded, every object closed.
"""
from __future__ import annotations

import json
import unittest

from _util import PKG
from exporter import sources as S
from exporter import validate

TS = "^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$"
DATE = "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"


def walk(node, path="$"):
    if isinstance(node, dict):
        yield path, node
        for k, v in node.items():
            yield from walk(v, f"{path}.{k}")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from walk(v, f"{path}[{i}]")


class SchemaShape(unittest.TestCase):
    def check(self, name):
        schema = validate.load_schema(name)
        for path, n in walk(schema):
            if n.get("type") == "string":
                self.assertIn(n.get("pattern"), (TS, DATE), f"{name} {path}: free string")
            if n.get("type") in ("number", "integer"):
                self.assertIn("minimum", n, f"{name} {path}: unbounded")
                self.assertIn("maximum", n, f"{name} {path}: unbounded")
            if n.get("type") == "object":
                self.assertIs(n.get("additionalProperties"), False, f"{name} {path}: open object")
            if n.get("type") == "array":
                self.assertIn("maxItems", n, f"{name} {path}: unbounded array")
            for v in n.get("enum", []):
                self.assertNotRegex(str(v).lower(), r"auctus|altego|alt ego|jarvis|kenneth|lionel",
                                    f"{name} {path}: identity term in the wire vocabulary")

    def test_snapshot_schema_is_closed(self):
        self.check("snapshot.schema.json")

    def test_heartbeat_schema_is_closed(self):
        self.check("heartbeat.schema.json")

    def test_web_copies_are_identical(self):
        for name in ("snapshot.schema.json", "heartbeat.schema.json"):
            self.assertEqual((PKG / "schema" / name).read_bytes(), (PKG / "web" / "lib" / "schema" / name).read_bytes(),
                             f"web/lib/schema/{name} drifted from schema/{name}; copy it")


class RegistryDrift(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ms = {oid: json.loads((S.CODE_REPO / "os" / oid / "os.json").read_text(encoding="utf-8"))
                  for oid in S.OS_IDS}
        cls.ms["kernel"] = json.loads((S.CODE_REPO / "os" / "kernel.json").read_text(encoding="utf-8"))

    def test_every_declared_scheduled_task_is_mapped(self):
        for oid in S.OS_IDS:
            for t in S._ids(self.ms[oid].get("scheduled_tasks"), "name"):
                self.assertIn(t, S.TASK_TO_LOOP, f"{oid} declares {t}; add it to TASK_TO_LOOP and the loop_id enum")

    def test_loop_map_and_enum_agree(self):
        self.assertEqual(set(S.TASK_TO_LOOP.values()), set(S.LOOP_ENUM))
        for k in S.KERNEL_LOOPS:
            self.assertIn(k, S.TASK_TO_LOOP)

    def test_every_roster_agent_is_in_the_enum(self):
        for oid, m in self.ms.items():
            for a in S._ids(m.get("agents")):
                self.assertIn(a, S.AGENT_ENUM, f"{oid} roster has {a}; add it to the agent enum")

    def test_codenames_match_manifests(self):
        for oid in S.OS_IDS:
            self.assertEqual(self.ms[oid]["identity"]["codename"].lower(), S.CODENAME[oid])


if __name__ == "__main__":
    unittest.main()
