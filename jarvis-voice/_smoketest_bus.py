import sys, time, json
from pathlib import Path
from jarvis_voice.config import load_config
from jarvis_voice.subagent_client import AgentConfig, SubagentClient
from jarvis_voice.agent_bus import AgentBusWatcher

repo = Path('..').resolve()
bus = repo / 'runtime' / 'agent-bus.jsonl'
cfg = load_config('config.yaml')
agent_cfgs = {
    code: AgentConfig(codename=code, provider=e.provider, model=e.model,
                      api_key_env=e.api_key_env, base_url=e.base_url, multimodal=e.multimodal)
    for code, e in cfg.agents.items()
}
client = SubagentClient(repo, agent_cfgs)
w = AgentBusWatcher(repo, None, client)

print('[smoke] draining bus + dispatching (this fires real Hermes)...', flush=True)
w._tick()  # skips agent.noop probe, fires nissan dispatch_async

deadline = time.time() + 280
result = None
while time.time() < deadline:
    for L in bus.read_text(encoding='utf-8').splitlines():
        try:
            m = json.loads(L)
        except Exception:
            continue
        if m.get('type') == 'agent.dispatch_result':
            result = m
    if result:
        break
    time.sleep(3)

if result:
    print('[smoke] DISPATCH RESULT:', json.dumps(result), flush=True)
    print('[smoke] PASS' if result.get('status') == 'dispatched' else '[smoke] FAIL (errored)', flush=True)
else:
    print('[smoke] NO dispatch_result within 280s', flush=True)
