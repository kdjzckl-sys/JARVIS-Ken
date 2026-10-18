#!/usr/bin/env python3
"""render.py - stage 3 of the Reel Studio: ONE guarded render of one accepted reel.

  py -I -B os/forge/reel-studio/render.py <reel-id> [--wait N]

What it does, in order (every step is a hard stop on failure):
  1. guards    free disk >= guards.min_free_disk_gb, free RAM >= guards.min_free_ram_mb,
               free commit >= guards.min_free_commit_gb. Disk never waits (nothing frees
               disk on its own); RAM/commit re-check every 2 min, up to --wait times.
  2. mutex     Global\\JARVIS-Reels-Rerender, the SAME named mutex bin/reels/rerender-nightly.ps1
               takes, so this and the nightly re-render (and any other build that renders
               through it) can never run two Remotion trees at once. Busy = exit 3, no wait.
  3. render    node jarvis-reels/render.mjs queue/<id>/spec.json queue/<id>/reel.mp4
               (the one renderer; it bakes imagePrompt stills on Cloudflare FLUX.1-schnell
               BEFORE the frame pass). Hard timeout guards.render_timeout_s, tree-killed.
  4. truth     ffprobe duration within guards.duration_tolerance_s of the duration the spec
               derives (bin/reels/audit.py analyze, the same table the renderer uses). The
               exit code of render.mjs is not trusted on its own.
  5. cover     bin/reels/cover.py extract + bake (read-only import): cover.jpg at 1.4s, baked
               as frame 0 so the idle thumbnail is the hook card. Duration re-probed after.
  6. reap      every process whose command line names jarvis-reels, remotion or render.mjs is
               listed, killed, and listed again. Survivors > 0 = exit 1. Done while the mutex
               is still held, so a match can only be this render's tree or an orphan.

Exit: 0 rendered + verified | 1 render failed / wrong length / survivors | 2 usage
      3 another render holds the mutex | 4 a guard refused (disk / RAM / commit)

Security: the spec was sanitized by concept.py accept (no `image`, `video` only from
jarvis-reels/public/clips/, every string capped). This stage still refuses a spec whose
meta.json status is not `spec` / `render_failed`, so nothing outside the accept path renders.
"""
import argparse
import ctypes
import datetime
import json
import os
import shutil
import subprocess
import sys
import time
from ctypes import wintypes

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import studio_lib as L  # noqa: E402

REELS_DIR = L.P("jarvis-reels")
STILLS_DIR = os.path.join(os.environ.get("LOCALAPPDATA") or os.path.expanduser("~/AppData/Local"), "jarvis", "reels-stills")
REAP_MARKERS = ("jarvis-reels", "remotion", "render.mjs")
REAP_NAMES = ("node.exe", "chrome-headless-shell.exe", "cmd.exe", "ffmpeg.exe", "esbuild.exe")


# ------------------------------------------------------------------ machine state
class MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [("dwLength", wintypes.DWORD), ("dwMemoryLoad", wintypes.DWORD),
                ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]


def memory():
    """(free RAM MB, free commit GB). ullAvailPageFile is commit limit minus commit charge,
    the same number as Win32_OperatingSystem.FreeVirtualMemory that rerender-nightly reads."""
    m = MEMORYSTATUSEX()
    m.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)):
        return None, None
    return round(m.ullAvailPhys / (1024 ** 2)), round(m.ullAvailPageFile / (1024 ** 3), 2)


def guards(cfg, waits):
    g = cfg["guards"]
    disk = L.disk_free_gb()
    if disk < float(g["min_free_disk_gb"]):
        return False, "free disk %.2f GB < floor %.2f GB (a render writes every frame to temp; it does not wait)" % (disk, g["min_free_disk_gb"])
    for i in range(waits + 1):
        ram, commit = memory()
        if ram is None:
            return False, "could not read memory state (fail closed)"
        if ram >= int(g["min_free_ram_mb"]) and commit >= float(g["min_free_commit_gb"]):
            return True, "disk %.2f GB, RAM %d MB, commit %.2f GB" % (disk, ram, commit)
        if i < waits:
            print("render: RAM %d MB / commit %.2f GB under floor (%d MB / %.2f GB); re-check in 120s (%d/%d)"
                  % (ram, commit, g["min_free_ram_mb"], g["min_free_commit_gb"], i + 1, waits))
            time.sleep(120)
    return False, "free RAM %d MB / commit %.2f GB stayed under the floor (%d MB / %.2f GB)" % (
        ram, commit, g["min_free_ram_mb"], g["min_free_commit_gb"])


# ------------------------------------------------------------------ the shared mutex
class RenderMutex:
    WAIT_OBJECT_0, WAIT_ABANDONED = 0x0, 0x80

    def __init__(self, name):
        self.name = name
        self.h = None

    def acquire(self):
        k = ctypes.WinDLL("kernel32", use_last_error=True)
        k.CreateMutexW.restype = wintypes.HANDLE
        k.CreateMutexW.argtypes = [ctypes.c_void_p, wintypes.BOOL, wintypes.LPCWSTR]
        k.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
        k.WaitForSingleObject.restype = wintypes.DWORD
        self.k = k
        self.h = k.CreateMutexW(None, False, self.name)
        if not self.h:
            return False
        r = k.WaitForSingleObject(self.h, 0)
        if r in (self.WAIT_OBJECT_0, self.WAIT_ABANDONED):
            return True
        k.CloseHandle(self.h)
        self.h = None
        return False

    def release(self):
        if self.h:
            self.k.ReleaseMutex(self.h)
            self.k.CloseHandle(self.h)
            self.h = None


# ------------------------------------------------------------------ process tree
def render_procs(since=None):
    """Processes whose command line names this renderer, with their creation time (epoch s).
    Read through CIM because Python has no stdlib way to see another process's command line
    on Windows. cmd.exe counts only for `remotion render` (npx's shell), never for a shell
    that merely mentions the folder. `since` keeps only processes created at/after it.
    An EXITED process is not a survivor: on 2026-10-14 three chrome-headless-shell objects
    stayed listed in CIM with HasExited=True, 0 handles, 1 thread (an exited process kept as
    a kernel object by someone's open handle; taskkill says 'no running instance'). They
    failed a render whose mp4 was correct to 0.05s. Anything Get-Process cannot confirm as
    exited (no access, gone between calls) still counts, so this stays fail closed."""
    names = ",".join("'%s'" % n for n in REAP_NAMES)
    marks = " -or ".join("$_.CommandLine -like '*%s*'" % m for m in REAP_MARKERS)
    ps = ("$n=@(%s); Get-CimInstance Win32_Process | Where-Object { $n -contains $_.Name -and $_.CommandLine -and (%s) -and "
          "($_.Name -ne 'cmd.exe' -or $_.CommandLine -like '*remotion render*') -and "
          "-not ((Get-Process -Id $_.ProcessId -ErrorAction SilentlyContinue).HasExited) } | "
          "Select-Object ProcessId,Name,@{n='Created';e={[int64](($_.CreationDate.ToUniversalTime()) - [datetime]'1970-01-01').TotalSeconds}},CommandLine "
          "| ConvertTo-Json -Compress" % (names, marks))
    r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        return None
    out = (r.stdout or "").strip()
    if not out:
        return []
    rows = json.loads(out)
    rows = rows if isinstance(rows, list) else [rows]
    me = os.getpid()
    rows = [x for x in rows if int(x.get("ProcessId") or 0) != me and "render.py" not in (x.get("CommandLine") or "")]
    if since is not None:
        rows = [x for x in rows if int(x.get("Created") or 0) >= int(since) - 1]
    return rows


def kill_tree(pid):
    subprocess.run(["taskkill", "/T", "/F", "/PID", str(pid)], capture_output=True, text=True, timeout=60)


def reap(since):
    """Kill only what THIS render started (created at/after `since`), then list again."""
    before = render_procs(since)
    if before is None:
        return None, None
    for x in before:
        kill_tree(x["ProcessId"])
    if before:
        time.sleep(2)
    after = render_procs(since)
    return before, after


# ------------------------------------------------------------------ ffprobe
def duration(mp4):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", mp4],
                           capture_output=True, text=True, timeout=60)
        return float((r.stdout or "").strip().splitlines()[0]) if r.returncode == 0 else None
    except Exception:
        return None


# ------------------------------------------------------------------ main
def run(rid, waits):
    cfg = L.config()
    try:
        d = L.reel_dir(rid)
    except ValueError as ex:
        print("render: %s" % ex)
        return 2
    spec_p, meta_p = os.path.join(d, "spec.json"), os.path.join(d, "meta.json")
    spec, meta = L.read_json(spec_p), L.read_json(meta_p)
    if not spec or not meta:
        print("render: %s has no spec.json/meta.json in the studio queue (accept it first)" % rid)
        return 2
    if meta.get("status") not in ("spec", "render_failed"):
        print("render: %s is status %r; only an accepted spec (or a failed render) renders" % (rid, meta.get("status")))
        return 2
    lane_cfg = (cfg["brands"].get(meta.get("brand"), {}).get("lanes") or {}).get(meta.get("lane")) or {}
    if not lane_cfg.get("studio_renders"):
        # Kenneth 2026-10-14 rejected the studio's Alt. Ego reels: "they look like auctus".
        # Alt. Ego renders in os/altego/reels (PRISM); the studio drafts and gates copy only.
        print("render: REFUSED - %s/%s is draft-only in studio.json (%s). The accepted spec is the hand-off."
              % (meta.get("brand"), meta.get("lane"), lane_cfg.get("why_no_render") or "studio_renders is false"))
        L.append_event("render", id=rid, ok=False, why="lane is draft-only")
        return 2

    ok, why = guards(cfg, waits)
    if not ok:
        print("render: REFUSED - " + why)
        L.append_event("render", id=rid, ok=False, why=why)
        return 4
    print("render: guards ok (%s)" % why)

    mtx = RenderMutex(cfg["guards"]["render_mutex"])
    if not mtx.acquire():
        print("render: another render holds %s; not waiting (the nightly re-render or another build)" % cfg["guards"]["render_mutex"])
        L.append_event("render", id=rid, ok=False, why="mutex busy")
        return 3
    alive = render_procs()
    if alive is None or alive:
        # Something is rendering OUTSIDE the mutex (enqueue.mjs takes none), or the process
        # list could not be read. Either way a second Remotion tree is not started, and a
        # process this stage did not start is never killed.
        mtx.release()
        why = ("could not list processes (fail closed)" if alive is None else
               "%d renderer process(es) already running outside the mutex: %s" % (
                   len(alive), ", ".join("%s %s" % (x["Name"], x["ProcessId"]) for x in alive[:4])))
        print("render: REFUSED - " + why)
        L.append_event("render", id=rid, ok=False, why=why)
        return 3
    t0 = time.time()
    good = False
    result = {"id": rid, "started": datetime.datetime.now().isoformat(timespec="seconds")}
    try:
        A = L.audit_module("audit")
        expected = A.analyze(rid, spec, {}, d)["total_seconds"]
        mp4 = os.path.join(d, "reel.mp4")
        for f in (mp4, os.path.join(d, "cover.jpg")):
            if os.path.exists(f):
                os.remove(f)
        stills_before = set(os.listdir(STILLS_DIR)) if os.path.isdir(STILLS_DIR) else set()
        logf = open(os.path.join(d, "render.log"), "w", encoding="utf-8", errors="replace")
        flags = 0x00000200  # CREATE_NEW_PROCESS_GROUP: taskkill /T reaches the whole tree
        proc = subprocess.Popen(["node", "render.mjs", spec_p, mp4], cwd=REELS_DIR, stdout=logf, stderr=subprocess.STDOUT,
                                creationflags=flags)
        timeout = int(cfg["guards"]["render_timeout_s"])
        try:
            rc = proc.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            kill_tree(proc.pid)
            rc = "timeout"
        logf.close()
        result["render_exit"] = rc
        result["render_seconds"] = round(time.time() - t0)
        actual = duration(mp4) if os.path.exists(mp4) else None
        tol = float(cfg["guards"]["duration_tolerance_s"])
        result.update({"expected_seconds": expected, "actual_seconds": actual})
        good = rc == 0 and actual is not None and abs(actual - expected) <= tol
        if good:
            C = L.audit_module("cover")
            jpg = os.path.join(d, "cover.jpg")
            rc1, err1 = C.extract(mp4, jpg, C.DEFAULT_AT)
            rc2, err2 = C.bake(mp4, jpg) if rc1 == 0 else (1, err1)
            after_bake = duration(mp4)
            result.update({"cover": rc1 == 0, "cover_baked": rc2 == 0, "seconds_after_bake": after_bake})
            if rc1 or rc2 or after_bake is None or abs(after_bake - expected) > tol:
                good = False
                result["why"] = "cover extract/bake failed or changed the length: %s" % ((err1 or err2 or "").strip()[-200:])
        else:
            result["why"] = "render exit %s, length %s vs expected %.2fs (tolerance %.1fs); see %s" % (
                rc, actual, expected, L.rel(os.path.join(d, "render.log")))
    finally:
        before, after = reap(t0)
        mtx.release()
        # Scratch goes the moment it is consumed (JARVIS resource rule 2026-10-13): the stills
        # this render fetched are baked into the mp4 as data URIs, so only the NEW cache files
        # are deleted; stills another render cached stay.
        try:
            if os.path.isdir(STILLS_DIR) and "stills_before" in locals():
                fresh = set(os.listdir(STILLS_DIR)) - stills_before
                for f in fresh:
                    os.remove(os.path.join(STILLS_DIR, f))
                result["stills_deleted"] = len(fresh)
        except OSError as ex:
            result["stills_cleanup_error"] = str(ex)[:200]
    result["reaped"] = None if before is None else len(before)
    result["survivors"] = None if after is None else [("%s %s" % (x["Name"], x["ProcessId"])) for x in after]
    if after is None:
        good = False
        result["why"] = (result.get("why") or "") + " | could not list processes to verify the reap (fail closed)"
    elif after:
        good = False
        result["why"] = (result.get("why") or "") + " | %d renderer process(es) survived the reap" % len(after)
    result["ok"] = bool(good)
    result["finished"] = datetime.datetime.now().isoformat(timespec="seconds")
    meta["status"] = "rendered" if good else "render_failed"
    meta["render"] = result
    L.write_json(meta_p, meta)
    L.append_event("render", id=rid, ok=bool(good), seconds=result.get("render_seconds"), survivors=len(after or []))
    if good:
        print("render: OK %s  %.2fs (expected %.2fs), cover baked, %ds wall, reaped %s, survivors 0"
              % (rid, result["seconds_after_bake"], expected, result["render_seconds"], result["reaped"]))
        return 0
    print("render: FAILED %s - %s" % (rid, result.get("why")))
    return 1


def rebake(rid, waits):
    """Redo ONLY the cover extract + bake for a reel whose render already passed the truth
    test (exit 0, length within tolerance, 0 survivors) and failed at the bake. Added
    2026-10-14: libx264 died in the bake at 394 MB free RAM after a correct 21.55s render;
    a second full render would re-fetch four stills and spend ~4 min of Chrome for nothing.
    Same guards and mutex as a render; the length is re-probed after the bake."""
    cfg = L.config()
    try:
        d = L.reel_dir(rid)
    except ValueError as ex:
        print("render: %s" % ex)
        return 2
    meta_p, mp4 = os.path.join(d, "meta.json"), os.path.join(d, "reel.mp4")
    meta = L.read_json(meta_p) or {}
    r = meta.get("render") or {}
    tol = float(cfg["guards"]["duration_tolerance_s"])
    exp = r.get("expected_seconds")
    eligible = (meta.get("status") == "render_failed" and r.get("render_exit") == 0 and r.get("survivors") == []
                and r.get("cover_baked") is False and exp is not None and os.path.exists(mp4)
                and duration(mp4) is not None and abs(duration(mp4) - exp) <= tol)
    if not eligible:
        print("render: --rebake refused for %s: only a reel whose render passed (exit 0, length ok, 0 survivors) and whose bake failed" % rid)
        return 2
    ok, why = guards(cfg, waits)
    if not ok:
        print("render: REFUSED - " + why)
        return 4
    mtx = RenderMutex(cfg["guards"]["render_mutex"])
    if not mtx.acquire():
        print("render: another render holds the mutex; not waiting")
        return 3
    try:
        C = L.audit_module("cover")
        jpg = os.path.join(d, "cover.jpg")
        rc1, err1 = C.extract(mp4, jpg, C.DEFAULT_AT)
        rc2, err2 = C.bake(mp4, jpg) if rc1 == 0 else (1, err1)
        after = duration(mp4)
    finally:
        mtx.release()
    good = rc1 == 0 and rc2 == 0 and after is not None and abs(after - exp) <= tol
    meta.setdefault("render_history", []).append(dict(r))
    r.update({"cover": rc1 == 0, "cover_baked": rc2 == 0, "seconds_after_bake": after, "ok": bool(good),
              "rebaked": datetime.datetime.now().isoformat(timespec="seconds")})
    r["why"] = None if good else "rebake failed: %s" % ((err1 or err2 or "").strip()[-200:])
    meta["render"] = r
    meta["status"] = "rendered" if good else "render_failed"
    L.write_json(meta_p, meta)
    L.append_event("rebake", id=rid, ok=bool(good))
    print("render: %s %s (%.2fs after bake)" % ("REBAKED" if good else "REBAKE FAILED", rid, after or -1))
    return 0 if good else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("id")
    ap.add_argument("--wait", type=int, default=3, help="RAM/commit re-checks, 2 min apart (default 3)")
    ap.add_argument("--rebake", action="store_true", help="redo only the cover bake of a render that passed")
    a = ap.parse_args()
    if not L.safe_id(a.id):
        print(__doc__)
        return 2
    return rebake(a.id, a.wait) if a.rebake else run(a.id, a.wait)


if __name__ == "__main__":
    sys.exit(main())
