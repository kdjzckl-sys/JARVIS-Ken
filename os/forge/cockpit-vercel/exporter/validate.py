"""Closed-schema validator. Stdlib only.

Implements exactly the keyword subset the cockpit schemas use, and nothing else:
type, enum, const, properties, required, additionalProperties (false only),
items, minItems, maxItems, minimum, maximum, pattern, oneOf, $ref (#/$defs/...).

An unknown keyword in the schema is an error, not a silent pass: a validator that
ignores what it does not understand is a validator that can be walked around. The
web side (web/lib/validate.ts) interprets the same subset the same way, and
tests/test_validators_agree.py runs both over one corpus.
"""
from __future__ import annotations

import json
import math
import re
from pathlib import Path
from typing import Any

KNOWN = {
    "$schema", "$id", "title", "description", "$defs",
    "type", "enum", "const", "properties", "required", "additionalProperties",
    "items", "minItems", "maxItems", "minimum", "maximum", "pattern", "oneOf", "$ref",
}

SCHEMA_DIR = Path(__file__).resolve().parents[1] / "schema"


class SchemaError(Exception):
    """The schema itself uses something this validator does not implement."""


def load_schema(name: str) -> dict:
    return json.loads((SCHEMA_DIR / name).read_text(encoding="utf-8"))


def _type_ok(t: str, v: Any) -> bool:
    if t == "object":
        return isinstance(v, dict)
    if t == "array":
        return isinstance(v, list)
    if t == "string":
        return isinstance(v, str)
    if t == "boolean":
        return isinstance(v, bool)
    if t == "null":
        return v is None
    if t == "integer":
        # JSON Schema (and JS) treat 1.0 as an integer; match the web validator.
        if isinstance(v, bool):
            return False
        return isinstance(v, int) or (isinstance(v, float) and math.isfinite(v) and v.is_integer())
    if t == "number":
        if isinstance(v, bool):
            return False
        if isinstance(v, int):
            return True
        return isinstance(v, float) and math.isfinite(v)
    raise SchemaError(f"unknown type {t!r}")


def _same(a: Any, b: Any) -> bool:
    if isinstance(a, bool) or isinstance(b, bool):
        return type(a) is type(b) and a == b
    return a == b and type(a) in (int, float, str, type(None)) and type(b) in (int, float, str, type(None))


class Validator:
    def __init__(self, schema: dict):
        self.root = schema
        self._rx: dict[str, re.Pattern] = {}

    def _resolve(self, ref: str) -> dict:
        if not ref.startswith("#/$defs/"):
            raise SchemaError(f"unsupported $ref {ref!r}")
        name = ref[len("#/$defs/"):]
        try:
            return self.root["$defs"][name]
        except KeyError:
            raise SchemaError(f"unresolved $ref {ref!r}") from None

    def errors(self, value: Any) -> list[str]:
        out: list[str] = []
        self._check(self.root, value, "$", out)
        return out

    def _check(self, s: dict, v: Any, path: str, out: list[str]) -> None:
        unknown = set(s) - KNOWN
        if unknown:
            raise SchemaError(f"{path}: unsupported keyword(s) {sorted(unknown)}")
        if "$ref" in s:
            self._check(self._resolve(s["$ref"]), v, path, out)
            return
        if "oneOf" in s:
            passing = 0
            for branch in s["oneOf"]:
                sub: list[str] = []
                self._check(branch, v, path, sub)
                if not sub:
                    passing += 1
            if passing != 1:
                out.append(f"{path}: matches {passing} oneOf branches, need exactly 1")
            return
        if "const" in s and not _same(s["const"], v):
            out.append(f"{path}: not the constant")
            return
        if "enum" in s:
            if not any(_same(e, v) for e in s["enum"]):
                out.append(f"{path}: not in enum")
            return
        t = s.get("type")
        if t is not None:
            if not _type_ok(t, v):
                out.append(f"{path}: expected {t}")
                return
        if isinstance(v, str) and "pattern" in s:
            rx = self._rx.get(s["pattern"])
            if rx is None:
                src = s["pattern"]
                # JS `$` (no m flag) matches only at the very end; Python's also
                # matches before a trailing newline. Use \Z so both agree.
                if src.endswith("$") and not src.endswith("\\$"):
                    src = src[:-1] + "\\Z"
                rx = self._rx[s["pattern"]] = re.compile(src)
            if not rx.search(v):
                out.append(f"{path}: does not match pattern")
        if _type_ok("number", v) and not isinstance(v, bool):
            if "minimum" in s and v < s["minimum"]:
                out.append(f"{path}: below minimum")
            if "maximum" in s and v > s["maximum"]:
                out.append(f"{path}: above maximum")
        if isinstance(v, dict):
            props = s.get("properties", {})
            if s.get("additionalProperties", True) is not False:
                raise SchemaError(f"{path}: every object must set additionalProperties: false")
            for k in s.get("required", []):
                if k not in v:
                    out.append(f"{path}: missing {k}")
            for k, sub in v.items():
                if k not in props:
                    out.append(f"{path}: unexpected key")
                    continue
                self._check(props[k], sub, f"{path}.{k}", out)
        if isinstance(v, list):
            if "minItems" in s and len(v) < s["minItems"]:
                out.append(f"{path}: too few items")
            if "maxItems" in s and len(v) > s["maxItems"]:
                out.append(f"{path}: too many items")
            if "items" in s:
                for i, item in enumerate(v):
                    self._check(s["items"], item, f"{path}[{i}]", out)


_cache: dict[str, Validator] = {}


def validator(name: str) -> Validator:
    if name not in _cache:
        _cache[name] = Validator(load_schema(name))
    return _cache[name]


def snapshot_errors(obj: Any) -> list[str]:
    return validator("snapshot.schema.json").errors(obj)


def heartbeat_errors(obj: Any) -> list[str]:
    return validator("heartbeat.schema.json").errors(obj)
