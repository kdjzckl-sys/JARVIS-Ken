"""Wire-up: HUD on the main thread, everything else behind it."""
from __future__ import annotations

import argparse
import sys

from .config import load
from .connectors import available
from .control import friday_running, make_server
from .hotkeys import HotkeyManager
from .overlay import Hud
from .session import Session

ALREADY_RUNNING = 3


def _already_running_msg(cfg) -> str:
    return (f"[friday] already running on http://{cfg.control.host}:{cfg.control.port} — "
            f"not starting a second copy (it would be a hidden HUD with no hotkeys, "
            f"still listening for the arm phrase).")


def run(config_path: str | None = None) -> int:
    # Console output is a diagnostic surface (device names, connector names) and
    # Windows consoles default to cp1252, which throws on anything non-ASCII.
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
        except Exception:
            pass

    cfg = load(config_path)

    # One FRIDAY per box. A second copy can't get the hotkeys or the port, and
    # its HUD starts hidden with no taskbar entry, so it would be invisible and
    # unreachable while still arming itself on the phrase or the calendar.
    if cfg.control.enabled and friday_running(cfg.control):
        print(_already_running_msg(cfg))
        return ALREADY_RUNNING

    hud = Hud(cfg.hud)
    session = Session(cfg, hud)
    hud._on_close = lambda: (session.shutdown(), hud.quit())

    keys = HotkeyManager()
    specs = cfg.raw.get("hotkeys") or {}
    keys.bind("ask", specs.get("ask", "ctrl+alt+space"), lambda: session.ask("ask"))
    keys.bind("deep", specs.get("deep", "ctrl+alt+d"), lambda: session.ask("ask", deep=True))
    keys.bind("arm", specs.get("arm", "ctrl+alt+m"), session.toggle_arm)
    keys.bind("auto", specs.get("auto", "ctrl+alt+a"), session.toggle_auto)
    keys.bind("hide", specs.get("hide", "ctrl+alt+h"), hud.toggle)
    keys.bind("end", specs.get("end", "ctrl+alt+x"), session.end)
    keys.start()

    srv = make_server(cfg.control, session, hud)
    if srv is None and cfg.control.enabled and friday_running(cfg.control):
        # Lost a start-up race to another copy: it owns the port, so step aside.
        print(_already_running_msg(cfg))
        _shutdown(session=None, keys=keys, srv=None)
        try:
            hud.root.destroy()
        except Exception:
            pass
        return ALREADY_RUNNING
    session.start()

    mcp = cfg.brain.mcp_config_path()
    conns = available(mcp) if mcp else {}
    print(f"[friday] HUD up · capture-excluded={hud.capture_excluded}")
    print(f"[friday] connectors declared: {', '.join(sorted(conns)) or 'none'}")
    print(f"[friday] control: {'http://%s:%d' % (cfg.control.host, cfg.control.port) if srv else 'off'}")
    for name, why in keys.failures.items():
        print(f"[friday] hotkey '{name}' NOT registered — {why}")

    if keys.failures:
        hud.set_banner("some hotkeys were taken by another app — see the console")

    try:
        hud.run()
    except KeyboardInterrupt:
        pass
    finally:
        _shutdown(session, keys, srv)
    return 0


def _shutdown(session, keys, srv) -> None:
    """Every step runs even if an earlier one throws: a failed audio teardown
    must not leave the global hotkeys registered or the control port bound."""
    steps = []
    if session is not None:
        steps.append(("session", session.shutdown))
    if keys is not None:
        steps.append(("hotkeys", keys.stop))
    if srv is not None:
        steps += [("control", srv.shutdown), ("control-socket", srv.server_close)]
    for name, fn in steps:
        try:
            fn()
        except Exception as e:
            print(f"[friday] shutdown: {name} failed — {type(e).__name__}: {e}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="friday", description="FRIDAY — live meeting copilot")
    ap.add_argument("--config", default=None, help="path to config.yaml")
    ap.add_argument("--devices", action="store_true", help="list audio devices and exit")
    args = ap.parse_args(argv)

    if args.devices:
        import sounddevice as sd
        from .audio import find_mic_device, find_system_device
        cfg = load(args.config)
        print(sd.query_devices())
        mic_i, mic_n = find_mic_device(cfg.audio)
        sys_i, sys_n = find_system_device(cfg.audio)
        print(f"\nmic    -> [{mic_i}] {mic_n}")
        print(f"system -> [{sys_i}] {sys_n}")
        return 0

    return run(args.config)


if __name__ == "__main__":
    sys.exit(main())
