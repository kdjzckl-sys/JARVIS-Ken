"""List what the Level 3 run actually did, from its own transcript (tool calls in order, plus denials).

    py -3 -I episodes/t01/tools/list_tool_calls.py [transcript]

Default transcript: ai-output/l3.transcript.stream.jsonl. Prints one line per tool call and writes
ai-output/tool-calls.json. Read-only on the transcript.
"""
import json
import sys
from pathlib import Path

EP = Path(__file__).resolve().parents[1]
path = Path(sys.argv[1]) if len(sys.argv) > 1 else EP / "ai-output" / "l3.transcript.stream.jsonl"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

calls, results = [], {}
for line in path.read_text(encoding="utf-8").splitlines():
    try:
        m = json.loads(line)
    except Exception:
        continue
    msg = m.get("message")
    msg = msg if isinstance(msg, dict) else {}
    content_list = msg.get("content") if isinstance(msg.get("content"), list) else []
    for c in content_list:
        if not isinstance(c, dict):
            continue
        if c.get("type") == "tool_use":
            inp = c.get("input") or {}
            brief = inp.get("command") or inp.get("file_path") or inp.get("pattern") or ""
            calls.append({"id": c.get("id"), "tool": c.get("name"), "input": brief, "description": inp.get("description", ""),
                          "content_chars": len(inp.get("content", "") or "")})
        if c.get("type") == "tool_result":
            content = c.get("content")
            text = content if isinstance(content, str) else " ".join(x.get("text", "") for x in content or [] if isinstance(x, dict))
            results[c.get("tool_use_id")] = {"is_error": bool(c.get("is_error")), "head": text[:300]}
    if m.get("type") == "result":
        denials = m.get("permission_denials") or []
for i, c in enumerate(calls, 1):
    r = results.get(c["id"], {})
    c["is_error"] = r.get("is_error")
    c["result_head"] = r.get("head", "")
    print(f"{i:2d}. {c['tool']:6s} {'ERROR ' if c['is_error'] else ''}{c['input'][:150]!s}" + (f"  ({c['description']})" if c["description"] else ""))
out = {"transcript": str(path.name), "tool_calls": calls, "permission_denials": locals().get("denials", [])}
(EP / "ai-output" / "tool-calls.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
print(f"{len(calls)} tool calls; {len(out['permission_denials'])} permission denials")
