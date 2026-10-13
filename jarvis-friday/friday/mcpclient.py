"""A minimal stdio MCP client — FRIDAY talking to JARVIS's connectors directly.

Two ways to reach a connector exist here, and they are for different jobs:

  * Through the brain (`claude -p --mcp-config`) — when the *model* should
    decide whether a lookup is needed mid-answer.
  * Through this client — when FRIDAY itself needs a fact on a timer, with no
    model in the loop. Auto-arming from the calendar polls every two minutes;
    routing that through an LLM would burn tokens all day to answer a question
    that is pure JSON.

It reads the same `.mcp.json` the rest of the fleet uses, so a connector added
there is reachable here with no code change. stdio servers only — an HTTP MCP
entry is reported as unsupported rather than half-attempted.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import threading
from pathlib import Path
from typing import Any

_ENV_REF = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)\}")

PROTOCOL_VERSION = "2024-11-05"


def _expand(value: str) -> str:
    return _ENV_REF.sub(lambda m: os.environ.get(m.group(1), ""), value)


def load_servers(mcp_config: Path) -> dict[str, dict]:
    try:
        raw = json.loads(mcp_config.read_text(encoding="utf-8"))
    except Exception:
        return {}
    return raw.get("mcpServers", {}) or {}


class McpError(RuntimeError):
    pass


class StdioMcpClient:
    """One short-lived connection to one stdio MCP server.

    Deliberately not long-lived: a desktop app that holds N server subprocesses
    open for hours is N more things to leak, and these calls happen once every
    couple of minutes. Spawn, ask, exit.
    """

    def __init__(self, name: str, spec: dict, cwd: Path | None = None, timeout: float = 25.0):
        self.name = name
        self.spec = spec
        self.cwd = cwd
        self.timeout = timeout
        self._proc: subprocess.Popen | None = None
        self._id = 0
        self._stderr: list[str] = []

    # ── lifecycle ────────────────────────────────────────────────────────────

    def __enter__(self) -> "StdioMcpClient":
        if self.spec.get("type") == "http" or self.spec.get("url"):
            raise McpError(f"{self.name}: HTTP MCP servers are not supported by this client")
        command = self.spec.get("command")
        if not command:
            raise McpError(f"{self.name}: no command in .mcp.json entry")

        argv = [_expand(str(command))] + [_expand(str(a)) for a in self.spec.get("args", [])]
        env = dict(os.environ)
        for k, v in (self.spec.get("env") or {}).items():
            expanded = _expand(str(v))
            if expanded:                      # never inject an empty "${VAR}" as a real value
                env[k] = expanded

        try:
            self._proc = subprocess.Popen(
                argv, cwd=str(self.cwd) if self.cwd else None, env=env,
                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                text=True, encoding="utf-8", errors="replace", bufsize=1,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            )
        except OSError as e:
            raise McpError(f"{self.name}: could not start {argv[0]!r}: {e}") from e
        self._stderr_pump = threading.Thread(target=self._pump_stderr, daemon=True)
        self._stderr_pump.start()

        # If the handshake fails, __exit__ never runs (the `with` never got its
        # object), so the server must be torn down here. Before this, a server
        # that hung on initialize leaked one process per calendar poll.
        try:
            self._request("initialize", {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {},
                "clientInfo": {"name": "friday", "version": "1.0.0"},
            })
            self._notify("notifications/initialized")
        except BaseException:
            self.close()
            raise
        return self

    def __exit__(self, *_exc) -> None:
        self.close()

    def close(self) -> None:
        p, self._proc = self._proc, None
        if not p:
            return
        try:
            if p.stdin:
                p.stdin.close()
            p.wait(timeout=2)
        except Exception:
            pass
        finally:
            try:
                p.kill()
            except Exception:
                pass

    def _pump_stderr(self) -> None:
        p = self._proc
        if not p or not p.stderr:
            return
        for line in p.stderr:
            self._stderr.append(line.rstrip())
            del self._stderr[:-40]

    # ── json-rpc ─────────────────────────────────────────────────────────────

    def _exit_error(self, during: str) -> McpError:
        """The server process is gone: report its exit code and last stderr."""
        p = self._proc
        code = None
        try:
            code = p.wait(timeout=2) if p else None
        except Exception:
            pass
        pump = getattr(self, "_stderr_pump", None)
        if pump:
            pump.join(timeout=1.0)              # let the last stderr lines land
        tail = "; ".join(self._stderr[-3:])
        return McpError(f"{self.name}: server exited (code {code}) during {during}"
                        f"{(' — ' + tail) if tail else ''}")

    def _send(self, payload: dict) -> None:
        p = self._proc
        if not p or not p.stdin:
            raise McpError(f"{self.name}: server not running")
        try:
            p.stdin.write(json.dumps(payload) + "\n")
            p.stdin.flush()
        except OSError as e:                    # broken pipe: it already died
            raise self._exit_error(str(payload.get("method") or "send")) from e

    def _notify(self, method: str, params: dict | None = None) -> None:
        self._send({"jsonrpc": "2.0", "method": method, "params": params or {}})

    def _request(self, method: str, params: dict | None = None) -> Any:
        self._id += 1
        rid = self._id
        self._send({"jsonrpc": "2.0", "id": rid, "method": method, "params": params or {}})

        result: dict = {}
        done = threading.Event()
        eof = threading.Event()

        def read():
            p = self._proc
            if not p or not p.stdout:
                eof.set()
                done.set()
                return
            for line in p.stdout:
                line = line.strip()
                if not line.startswith("{"):
                    continue
                try:
                    msg = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if msg.get("id") == rid:
                    result.update(msg)
                    done.set()
                    return
            # stdout closed: the server exited. Say so now instead of waiting
            # out the full timeout for an answer that can no longer come.
            eof.set()
            done.set()

        t = threading.Thread(target=read, daemon=True)
        t.start()
        if not done.wait(self.timeout):
            tail = "; ".join(self._stderr[-3:])
            raise McpError(f"{self.name}: timed out on {method}{(' — ' + tail) if tail else ''}")
        if eof.is_set() and not result:
            raise self._exit_error(method)

        if "error" in result:
            err = result["error"]
            raise McpError(f"{self.name}: {err.get('message', err)}")
        return result.get("result")

    # ── verbs ────────────────────────────────────────────────────────────────

    def list_tools(self) -> list[str]:
        res = self._request("tools/list") or {}
        return [t.get("name", "") for t in res.get("tools", [])]

    def call(self, tool: str, arguments: dict | None = None) -> Any:
        """Returns parsed JSON when the tool returns JSON text, else the text."""
        res = self._request("tools/call", {"name": tool, "arguments": arguments or {}}) or {}
        if res.get("isError"):
            raise McpError(f"{self.name}.{tool}: {_first_text(res)}")
        text = _first_text(res)
        try:
            return json.loads(text)
        except (json.JSONDecodeError, TypeError):
            return text


def _first_text(res: dict) -> str:
    for block in res.get("content", []) or []:
        if block.get("type") == "text":
            return block.get("text", "")
    return ""


def call_tool(mcp_config: Path, server: str, tool: str, arguments: dict | None = None,
              cwd: Path | None = None, timeout: float = 25.0) -> Any:
    """One-shot convenience: spawn, call, tear down."""
    servers = load_servers(mcp_config)
    spec = servers.get(server)
    if not spec:
        raise McpError(f"no MCP server named {server!r} in {mcp_config}")
    with StdioMcpClient(server, spec, cwd=cwd or mcp_config.parent, timeout=timeout) as c:
        return c.call(tool, arguments)
