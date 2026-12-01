"""
easyswitch - move all your Logitech Easy-Switch devices to another channel at once.

Uses the HID++ 2.0 "Change Host" feature (0x1814), over a Unifying/Bolt receiver
or directly over Bluetooth.

Usage:
  python easyswitch.py list     list devices that support channel switching
  python easyswitch.py 2        move every device to channel 2 (1, 2 or 3)
"""
import sys
import threading
import time

import hid

LOGI_VID = 0x046D
SWID = 0x0A  # software id; the daemon uses 0x0B so replies never cross
FEAT_NAME = 0x0005
FEAT_CHANGE_HOST = 0x1814
TYPE_KEYBOARD = 0

_req_lock = threading.Lock()
_cache = []  # (path, idx, feature_index, name, is_keyboard)


def _macos_shared_open():
    """On macOS, hidapi opens devices in exclusive ("seize") mode by default, which
    would stop the keyboard from typing while we hold it open. Switch to shared mode.
    hid_init() resets the mode, so make sure it has run first (enumerate calls it)."""
    if sys.platform != "darwin":
        return True
    try:
        import ctypes
        hid.enumerate(LOGI_VID, 0)
        ctypes.CDLL(hid.__file__).hid_darwin_set_open_exclusive(0)
        return True
    except (OSError, AttributeError):
        return False


MACOS_SHARED = _macos_shared_open()


def open_hidpp_long():
    """Open every HID++ long-report (0x11) interface: receivers and Bluetooth devices."""
    handles = []
    for d in hid.enumerate(LOGI_VID, 0):
        if d["usage_page"] in (0xFF00, 0xFF43) and d["usage"] in (0x0002, 0x0202):
            try:
                h = hid.device()
                h.open_path(d["path"])
                h.set_nonblocking(False)
                is_receiver = d["usage_page"] == 0xFF00 and d["product_id"] >= 0xC500
                handles.append((h, d, is_receiver))
            except OSError:
                pass
    return handles


def slots(is_receiver):
    return range(1, 7) if is_receiver else [0xFF]


def request(h, dev_idx, feat_idx, func, params=b"", timeout_ms=600):
    with _req_lock:  # keep threads of this process from reading each other's replies
        return _request(h, dev_idx, feat_idx, func, params, timeout_ms)


def _request(h, dev_idx, feat_idx, func, params, timeout_ms):
    msg = bytes([0x11, dev_idx, feat_idx, (func << 4) | SWID]) + params
    h.write(msg.ljust(20, b"\x00"))
    deadline = time.time() + timeout_ms / 1000
    while time.time() < deadline:
        r = h.read(20, 100)
        if not r or r[1] != dev_idx:
            continue
        if r[2] == 0xFF and r[3] == feat_idx:  # HID++ 2.0 error
            return None
        if r[0] == 0x10 and r[2] == 0x8F:  # HID++ 1.0 error (no device / asleep)
            return None
        if r[2] == feat_idx and r[3] == ((func << 4) | SWID):
            return bytes(r[4:])
    return None


def feature_index(h, dev_idx, feature):
    """Look up a feature index. Logi Options+ may talk to the device at the same time,
    so only accept an answer seen twice in a row. Retries also wake sleeping devices."""
    prev = None
    for _ in range(5):
        r = request(h, dev_idx, 0x00, 0, bytes([feature >> 8, feature & 0xFF]))
        if r is None:
            continue
        if r[0] == prev:
            return r[0] or None
        prev = r[0]
    return None


def device_info(h, dev_idx):
    """Return (name, is_keyboard)."""
    for _ in range(3):
        fi = feature_index(h, dev_idx, FEAT_NAME)
        if fi is None:
            break
        r = request(h, dev_idx, fi, 0)
        if r is None:
            continue
        length, raw = r[0], b""
        while len(raw) < length:
            part = request(h, dev_idx, fi, 1, bytes([len(raw)]))
            if part is None:
                break
            raw += part[: length - len(raw)]
        name = raw.decode(errors="replace")
        if not (name.strip() and name.isprintable()):
            continue
        t = request(h, dev_idx, fi, 2)
        is_kb = t[0] == TYPE_KEYBOARD if t else "key" in name.lower()
        return name, is_kb
    return f"device {dev_idx}", False


def host_info(h, idx, fi):
    """(number of channels, current channel 0-based) or (None, None)."""
    r = request(h, idx, fi, 0)
    if not r or not (1 <= r[0] <= 3) or r[1] >= r[0]:
        return None, None
    return r[0], r[1]


def scan():
    """Find every device supporting Change Host. Slow (~seconds): run it in the background."""
    found = []
    for h, d, is_receiver in open_hidpp_long():
        for idx in slots(is_receiver):
            fi = feature_index(h, idx, FEAT_CHANGE_HOST)
            if fi is None or host_info(h, idx, fi)[0] is None:
                continue
            name, is_kb = device_info(h, idx)
            found.append((d["path"], idx, fi, name, is_kb))
        h.close()
    return found


def remember(entries):
    """Add or update devices in the cache. Devices are never forgotten: one that is
    on another computer right now is still sent the switch command (a send to an
    absent device is simply ignored), so a switch never has to wait for a scan."""
    known = {(e[0], e[1]): e for e in _cache}
    for e in entries:
        known[(e[0], e[1])] = e
    _cache[:] = list(known.values())


def refresh_cache():
    found = scan()
    remember(found)
    return found


def switch_all(channel, log=print):
    """Move every known device to `channel` (1-3). Mice first, keyboard last."""
    if not _cache:
        refresh_cache()  # only on the very first switch, before any background scan
    devices = sorted(list(_cache), key=lambda x: x[4])
    handles = {}
    for path, idx, fi, name, _ in devices:
        msg = bytes([0x11, idx, fi, (1 << 4) | SWID, channel - 1]).ljust(20, b"\x00")
        try:
            if path not in handles:
                h = hid.device()
                h.open_path(path)
                handles[path] = h
            handles[path].write(msg)  # no reply: the device leaves immediately
            log(f"{name} -> channel {channel}")
        except OSError:  # a Bluetooth device that is on another computer right now
            log(f"{name}: not on this computer, skipped")
    for h in handles.values():
        h.close()
    return devices


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("list", "1", "2", "3"):
        print(__doc__)
        return 1
    if sys.argv[1] == "list":
        found = False
        for h, d, is_receiver in open_hidpp_long():
            for idx in slots(is_receiver):
                fi = feature_index(h, idx, FEAT_CHANGE_HOST)
                if fi is None:
                    continue
                nb, cur = host_info(h, idx, fi)
                if nb is None:
                    continue
                name, is_kb = device_info(h, idx)
                kind = "keyboard" if is_kb else "mouse/other"
                via = "receiver" if is_receiver else "Bluetooth"
                print(f"{name} ({kind}, {via}): {nb} channels, current channel {cur + 1}")
                found = True
            h.close()
        if not found:
            print("No Logitech device with Easy-Switch (Change Host) support found.")
            return 2
        return 0
    switch_all(int(sys.argv[1]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
