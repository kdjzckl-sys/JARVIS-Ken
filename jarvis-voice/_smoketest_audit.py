import time
from pathlib import Path
from jarvis_voice.config import load_config
from jarvis_voice.subagent_client import AgentConfig, SubagentClient
repo = Path('..').resolve()
cfg = load_config('config.yaml')
acfg = {c: AgentConfig(codename=c, provider=e.provider, model=e.model, api_key_env=e.api_key_env, base_url=e.base_url, multimodal=e.multimodal) for c,e in cfg.agents.items()}
client = SubagentClient(repo, acfg)
task = ("[audit mode] Focused mini-audit (~8 min budget, STAY SCOPED): does jarvis have a "
        "read-modify-write/TOCTOU race on shared flat-file state? Do ONE grep pass for whole-file "
        "JSON read+write patterns, pick the 3-5 highest-signal files under jarvis-voice/jarvis_voice/ "
        "and jarvis-ui/apps/web/app/api/, and audit ONLY those in depth (read them fully). Cite file:line "
        "for every finding AND every clean verdict. A read-all/mutate/write-all-back on a file two "
        "processes or threads touch is a lost-update race even with atomic os.replace — name the file and "
        "the two writers. Defer anything you don't reach to 'Could not check'. Output: [audit mode] then "
        "P0/P1/P2/P3 findings (Where/What/Why/Fix/Effort), then Checked-and-clean, then Could-not-check.")
print('[audit] bounded audit via claude path...', flush=True)
t0=time.time()
try:
    r = client.dispatch_claude('ultron', task)
    print(f'[audit] OK in {time.time()-t0:.1f}s -> {r.brief_path.relative_to(repo)}', flush=True)
    print(f'[audit] response length: {len(r.response_text)} chars', flush=True)
    print('[audit] PASS')
except Exception as e:
    print(f'[audit] FAIL: {type(e).__name__}: {e}', flush=True)
