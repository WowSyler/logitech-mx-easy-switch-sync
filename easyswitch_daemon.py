"""
easyswitch daemon - press Easy-Switch 1/2/3 on the keyboard, and the mouse follows.

Runs in the background (Windows + macOS). It diverts the keyboard's Easy-Switch keys
to software; when one is pressed it moves the mouse first, then the keyboard, to that
channel. On Windows, Ctrl+Alt+Shift+1/2/3 also works.

If the daemon is not running, the Easy-Switch keys behave normally (keyboard only).
"""
import os
import sys
import threading
import time
import traceback


def single_instance():
    """Return a lock object if this is the only running daemon, else None.
    Checked before anything heavy is imported, so a duplicate start costs almost nothing."""
    if sys.platform == "win32":
        import ctypes
        k32 = ctypes.windll.kernel32
        handle = k32.CreateMutexW(None, False, "Local\\EasySwitchSyncDaemon")
        if k32.GetLastError() == 183:  # ERROR_ALREADY_EXISTS
            return None
        return handle
    import fcntl
    f = open(os.path.join(os.path.expanduser("~"), ".easy_switch_sync.lock"), "w")
    try:
        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return None
    return f


if __name__ == "__main__":
    _instance_lock = single_instance()
    if _instance_lock is None:
        sys.exit(0)  # already running

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hid  # noqa: E402
import easyswitch as es  # noqa: E402

es.SWID = 0x0B

FEAT_REPROG = 0x1B04  # Special Keys & Mouse Buttons
EASY_SWITCH_CIDS = {0x00D1: 1, 0x00D2: 2, 0x00D3: 3}
LOG = os.path.join(os.path.expanduser("~"), "easy_switch_sync.log")
_switch_lock = threading.Lock()


def log(msg):
    line = time.strftime("%Y-%m-%d %H:%M:%S ") + msg
    try:
        if os.path.exists(LOG) and os.path.getsize(LOG) > 500_000:
            os.remove(LOG)
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass
    if sys.stdout:
        print(line, flush=True)


_last_switch = [0.0, 0]  # time, channel


def do_switch(channel):
    if not _switch_lock.acquire(blocking=False):
        return
    try:
        t = time.time()
        es.switch_all(channel, log)
        _last_switch[:] = [time.time(), channel]
        if time.time() - t > 1:
            log(f"switch took {time.time() - t:.1f} s")
    finally:
        _switch_lock.release()


def note_return():
    """Log when the keyboard comes back right after we sent it away: that means the
    computer on the target channel did not accept it (off, asleep, or Bluetooth trouble)."""
    since, channel = time.time() - _last_switch[0], _last_switch[1]
    if channel and since < 20:
        log(f"keyboard came back {since:.0f} s after switching to channel {channel}: "
            f"the computer on channel {channel} did not accept it")
    _last_switch[1] = 0


def find_keyboard():
    """Find a keyboard whose Easy-Switch keys can be diverted.
    Returns (handle, idx, reprog_feature_index, name, path) or None."""
    for h, d, is_receiver in es.open_hidpp_long():
        for idx in es.slots(is_receiver):
            fi = es.feature_index(h, idx, FEAT_REPROG)
            if fi is None or es.feature_index(h, idx, es.FEAT_CHANGE_HOST) is None:
                continue
            n = es.request(h, idx, fi, 0)
            if not n:
                continue
            cids = set()
            for i in range(n[0]):
                r = es.request(h, idx, fi, 1, bytes([i]))
                if r and r[4] & 0x20:  # divertable
                    cids.add((r[0] << 8) | r[1])
            if EASY_SWITCH_CIDS.keys() <= cids:
                return h, idx, fi, es.device_info(h, idx)[0], d["path"]
        h.close()
    return None


def divert(h, idx, fi):
    for cid in EASY_SWITCH_CIDS:  # flags: bit1 = "divert value is valid", bit0 = divert
        es.request(h, idx, fi, 3, bytes([cid >> 8, cid & 0xFF, 0x03]))


def ping(h, idx, timeout_ms):
    return es.request(h, idx, 0x00, 1, b"\x00\x00\x5A", timeout_ms) is not None


def wait_for_keyboard(known, seconds=60):
    """Poll the known keyboard every ~0.5 s until it is back on this computer."""
    path, idx = known[0], known[1]
    # leave the keyboard alone while it connects to the other computer:
    # talking to it during the hand-over can pull it back here
    quiet = _last_switch[0] + 3 - time.time()
    if quiet > 0:
        time.sleep(quiet)
    deadline = time.time() + seconds
    while time.time() < deadline:
        try:
            h = hid.device()
            h.open_path(path)
        except OSError:  # Bluetooth: the interface disappears while away
            time.sleep(0.5)
            continue
        try:
            while time.time() < deadline:
                if ping(h, idx, 300):
                    return h
                time.sleep(0.7)
        except OSError:
            pass
        try:
            h.close()
        except Exception:
            pass
        time.sleep(0.5)
    return None


def watcher():
    known = None  # (path, idx, fi, name)
    while True:
        kb = None
        try:
            h = wait_for_keyboard(known) if known else None
            if h:
                kb = (h,) + known[1:]
            else:  # first start, or not back within 60 s: full scan
                found = find_keyboard()
                if not found:
                    time.sleep(1)
                    continue
                kb, known = found[:4], (found[4],) + found[1:4]
            h, idx, fi, name = kb
            divert(h, idx, fi)
            log(f"{name}: Easy-Switch keys captured")
            note_return()
            last_check, last_scan = time.time(), 0.0
            pending = None  # (channel, time pressed): switch when the key is released
            while True:
                r = h.read(20, 100 if pending else 1000)
                now = time.time()
                # keep the device list fresh so a switch never has to scan
                if now - last_scan > 60 or (len(es._cache) < 2 and now - last_scan > 10):
                    last_scan = now
                    threading.Thread(target=es.refresh_cache, daemon=True).start()
                if r and r[0] == 0x11 and r[1] == idx and r[2] == fi and r[3] == 0x00:
                    held = {EASY_SWITCH_CIDS.get((r[i] << 8) | r[i + 1]) for i in range(4, 12, 2)}
                    held.discard(None)
                    if pending and pending[0] not in held:  # key released: switch now
                        log(f"Easy-Switch {pending[0]} released")
                        do_switch(pending[0])
                        pending = None
                    elif not pending and held:
                        pending = (min(held), now)
                        log(f"Easy-Switch {pending[0]} pressed")
                # Switching while the key is still held down can make the keyboard
                # reconnect to this computer to report the release, so we wait for the
                # release; if it never arrives, switch after 1 s anyway.
                if pending and now - pending[1] > 1.0:
                    log(f"Easy-Switch {pending[0]} held, switching")
                    do_switch(pending[0])
                    pending = None
                # diversion is reset when the keyboard reconnects: re-apply every 3 s
                if now - last_check > 3 and now - _last_switch[0] > 3:
                    if not ping(h, idx, 400):
                        raise ConnectionError("keyboard left this computer")
                    divert(h, idx, fi)
                    last_check = now
        except ConnectionError as e:
            log(str(e))
        except Exception as e:
            log(f"watcher error: {e}")
            time.sleep(1)
        if kb:
            try:
                kb[0].close()
            except Exception:
                pass


def windows_hotkeys():
    import ctypes
    import ctypes.wintypes as wt

    user32 = ctypes.windll.user32
    mods = 0x1 | 0x2 | 0x4 | 0x4000  # Alt | Ctrl | Shift | NoRepeat
    for ch in (1, 2, 3):
        if not user32.RegisterHotKey(None, ch, mods, ord(str(ch))):
            log(f"could not register Ctrl+Alt+Shift+{ch}")
    msg = wt.MSG()
    while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) != 0:
        if msg.message == 0x0312:  # WM_HOTKEY
            log(f"Ctrl+Alt+Shift+{msg.wParam} pressed")
            try:
                do_switch(msg.wParam)
            except Exception:
                log(traceback.format_exc())


def supervised(fn):
    """Run fn forever: if it ever returns or crashes, log it and start it again."""
    def run():
        while True:
            try:
                fn()
                log(f"{fn.__name__} stopped, restarting")
            except BaseException:
                log(f"{fn.__name__} crashed, restarting:\n" + traceback.format_exc())
            time.sleep(2)
    return run


def main():
    log(f"started ({sys.platform}, pid {os.getpid()})")
    if not es.MACOS_SHARED:
        # holding the keyboard open in exclusive mode would block typing: do nothing
        log("ERROR: this hidapi build cannot open devices in shared mode on macOS; "
            "not capturing the keyboard. Please open an issue with this log line.")
        while True:
            time.sleep(3600)
    threading.Thread(target=supervised(watcher), daemon=True).start()
    if sys.platform == "win32":
        windows_hotkeys()
        log("hotkey loop ended")
    else:
        while True:
            time.sleep(3600)


if __name__ == "__main__":
    try:
        main()
    except BaseException:
        log("fatal:\n" + traceback.format_exc())
    sys.exit(1)  # never a normal exit: the scheduler / launchd starts it again
