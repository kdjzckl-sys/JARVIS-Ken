import time
from pathlib import Path
from jarvis_voice.config import load_config
from jarvis_voice.subagent_client import AgentConfig, SubagentClient

repo = Path('..').resolve()
cfg = load_config('config.yaml')
acfg = {c: AgentConfig(codename=c, provider=e.provider, model=e.model,
                       api_key_env=e.api_key_env, base_url=e.base_url, multimodal=e.multimodal)
        for c, e in cfg.agents.items()}
client = SubagentClient(repo, acfg)
print('[claude] dispatch_claude ultron, small real-tool task...', flush=True)
t0 = time.time()
task = ("[audit mode] Quick plumbing check: use your Read tool to open "
        "jarvis-voice/jarvis_voice/status_bus.py and tell me in ONE sentence "
        "what _flush() does, citing the file:line of the os.replace call. "
        "Do not audit anything else.")
try:
    r = client.dispatch_claude('ultron', task)
    print(f'[claude] OK in {time.time()-t0:.1f}s -> {r.brief_path.relative_to(repo)}', flush=True)
    print('--- response (first 600 chars) ---', flush=True)
    print(r.response_text[:600], flush=True)
    print('[claude] PASS' if 'os.replace' in r.response_text or 'status_bus' in r.response_text else '[claude] (ran, check content)', flush=True)
except Exception as e:
    print(f'[claude] FAIL: {type(e).__name__}: {e}', flush=True)
