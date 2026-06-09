"""Light import smoke test. Touches every refactored module without
booting the heavy audio + ML stack — that's covered by --once.
"""
import sys
try:
    from jarvis_voice import config
    from jarvis_voice import briefs
    from jarvis_voice import speaker  # imports tts_piper/elevenlabs lazily
    # Parse the real config file so any field-name mismatch fires here.
    cfg = config.load_config("config.yaml")
    print("OK — config loaded, agents:", sorted(cfg.agents.keys()))
    print("    tts backend:", cfg.tts.backend)
    print("    slack enabled:", cfg.slack.enabled)
    print("    sms enabled:", cfg.sms.enabled)
    print("    email enabled:", cfg.email.enabled)
    sys.exit(0)
except Exception:
    import traceback
    traceback.print_exc()
    sys.exit(1)
