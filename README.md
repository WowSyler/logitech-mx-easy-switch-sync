<h1 align="center">🖱️⌨️ Easy-Switch Sync<br>for Logitech MX keyboards &amp; mice</h1>

<p align="center"><b>Compatible with Logitech MX Keys · MX Master · MX Anywhere · and other Logitech devices with Easy-Switch</b></p>

<p align="center">
<img alt="Logitech MX" src="https://img.shields.io/badge/Logitech-MX%20series-00B8FC?style=for-the-badge&amp;logo=logitech&amp;logoColor=white">
<img alt="Windows" src="https://img.shields.io/badge/Windows-supported-0078D4?style=for-the-badge&amp;logo=windows&amp;logoColor=white">
<img alt="macOS" src="https://img.shields.io/badge/macOS-supported-000000?style=for-the-badge&amp;logo=apple&amp;logoColor=white">
<img alt="License MIT" src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge">
</p>

**English** · [Türkçe](docs/README.tr.md) · [Deutsch](docs/README.de.md) · [Español](docs/README.es.md) · [Français](docs/README.fr.md)

Press **Easy-Switch 1 / 2 / 3** on your Logitech keyboard and your **Logitech mouse switches with it**.

Logitech keyboards and mice can be paired with up to three computers, but each device switches on its own: you press the channel key on the keyboard, then flip the button under the mouse. easy-switch-sync is a tiny background program that makes the mouse follow the keyboard, using the keys you already know.

- No new shortcuts to learn: it uses the keyboard's own Easy-Switch keys
- Works with a Unifying / Bolt receiver and with Bluetooth
- Windows and macOS, mixed setups too (e.g. 2× Windows + 1× Mac)
- No account, no network, no cloud; it talks to the devices directly
- About 300 lines of Python, easy to read

## How it differs from Logi Flow

Logi Flow (in Logi Options+) switches when you move the cursor to the edge of the screen, and needs every computer on the same network. easy-switch-sync is **key-based**: you press the channel key, both devices move. No network is involved. You can use both at the same time.

## Requirements

- A Logitech keyboard with Easy-Switch keys that support software diversion. Tested: MX Keys for Mac. Other MX Keys models are likely to work.
- A Logitech mouse with Easy-Switch. Tested: MX Master 3. Other MX mice are likely to work.
- Both devices paired to the **same channel number** on each computer. For example, computer A = channel 1 on both the keyboard and the mouse, computer B = channel 2 on both.
- Python 3.8+ (the Windows installer installs it for you if it is missing)

## Installation

easy-switch-sync must be installed on **every** computer you switch between. The computer you are leaving is the one that sends the switch command: once the mouse is connected to computer C, no other computer can reach it.

Run the command on each computer while the keyboard and mouse are connected to it.

**Windows** (PowerShell):

```powershell
irm https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/install_windows.ps1 | iex
```

**macOS** (Terminal):

```bash
curl -fsSL https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/install_mac.sh | bash
```

The installer downloads two Python files, installs the `hidapi` library, starts the program and sets it to start automatically at login. At the end it lists the devices it found. You should see your keyboard and your mouse.

> **macOS:** if no devices are listed, open *System Settings → Privacy & Security → Input Monitoring*, add `~/.easy-switch-sync/venv/bin/python3` (press Cmd+Shift+G to type the path), then run the `launchctl kickstart` command the installer prints.

## Usage

| Action | Result |
|---|---|
| Easy-Switch **1 / 2 / 3** on the keyboard | mouse and keyboard move to that channel |
| **Ctrl + Alt + Shift + 1 / 2 / 3** (Windows only) | the same, as a fallback shortcut |
| `python easyswitch.py list` | show the devices and their current channel |
| `python easyswitch.py 2` | move everything to channel 2 from the command line |

The program files live in `%LOCALAPPDATA%\EasySwitchSync` (Windows) and `~/.easy-switch-sync` (macOS).

## Runs by itself, always

You install it once and never start it by hand again.

- **Starts at login.** Windows: a Task Scheduler task named `EasySwitchSync`. macOS: a LaunchAgent.
- **Restarts itself.** If it crashes, is closed or is killed, it is started again within 1 minute on Windows and 10 seconds on macOS. Internal errors are recovered within 2 seconds without restarting.
- **Survives sleep, hibernate and reboots.** It also survives the keyboard disconnecting and reconnecting, and the keys are captured again automatically.
- **Only one copy runs.** Starting it twice is harmless.
- **No admin rights needed.**

To check that it is running on Windows, run `Get-ScheduledTask EasySwitchSync`; the state should be `Running`.

## Resource usage

Measured on Windows 11 with Python 3.14:

| | |
|---|---|
| CPU | ~0%: about 5 seconds of CPU time over 3 hours (≈0.05% of one core) |
| Memory | ~20 MB |
| Network | none |
| Disk | only a small log file, capped at 500 KB |

It spends almost all of its time waiting for a key press. Every 3 seconds it sends a tiny check to the keyboard.

## Uninstall

**Windows:**

```powershell
irm https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/uninstall_windows.ps1 | iex
```

**macOS:**

```bash
curl -fsSL https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/uninstall_mac.sh | bash
```

## Troubleshooting

- **Log file:** `~/easy_switch_sync.log` (Windows: `C:\Users\<you>\easy_switch_sync.log`). Every key press and switch is logged.
- **Only the keyboard switched.** The program is not running on the computer you left, or you pressed the key right after the keyboard came back (it is captured again within about a second). Check the log on that computer.
- **The devices came straight back.** The target computer is off or out of range. The devices return to the last working channel on their own. This is normal Logitech behaviour.
- **Logi Options+** can stay installed. The program checks every reply twice, so the two do not interfere.
- **A device is missing from `list`.** Move the mouse or press a key to wake it up, then run `list` again.

## FAQ

**How do I switch my Logitech mouse and keyboard together with one button?**
Install easy-switch-sync on every computer, then press Easy-Switch 1, 2 or 3 on the keyboard. The mouse switches to the same channel automatically.

**My MX Master does not switch when I press Easy-Switch on my MX Keys. Is that a bug?**
No. By design, Logitech devices switch hosts independently, and Logi Options+ only links them through Flow (which needs a network and moving the cursor to the screen edge). easy-switch-sync adds the missing link.

**Is this a Logi Flow alternative?**
Yes, for people who want key-based switching. It works without a network, across different networks, and with computers that cannot see each other.

**Does it work with a Logi Bolt receiver, a Unifying receiver or Bluetooth?**
Unifying is tested. Bolt and Bluetooth use the same HID++ 2.0 protocol and are supported in the code; reports are welcome.

**Which devices are supported?**
Tested: MX Keys for Mac + MX Master 3. It should work with other Logitech multi-device keyboards whose Easy-Switch keys can be diverted (MX Keys, MX Keys S, MX Keys Mini, MX Mechanical) and Logitech mice with Easy-Switch (MX Master 2S / 3 / 3S, MX Anywhere 2S / 3 / 3S). Please report what works.

**Is this a software KVM switch?**
In effect, yes: a tiny software KVM for Logitech multi-device keyboards and mice, without extra hardware. Screens are not switched.

## How it works

Logitech devices speak a protocol called HID++ 2.0. easy-switch-sync uses two of its features:

1. **Special Keys & Mouse Buttons (0x1B04).** The daemon *diverts* the keyboard's Easy-Switch keys, so the keyboard reports the key press to software instead of switching by itself.
2. **Change Host (0x1814).** When a key is pressed, the daemon sends "go to channel N" to the mouse first, then to the keyboard.

Diversion is temporary. When the program stops or the keyboard reconnects, the keys go back to normal, so the keyboard can never get stuck.

## Tested with

| Device | Connection | OS | Status |
|---|---|---|---|
| MX Keys for Mac + MX Master 3 | Unifying receiver | Windows 11 | ✅ working |
| Same devices | Bluetooth | Windows 11 | ✅ working |
| Same devices | Bluetooth | macOS | 🧪 not tested yet: reports welcome |

Tried it with other devices? Please open an issue with the output of `easyswitch.py list`.

## Disclaimer

This is an independent community project. It is not affiliated with or endorsed by Logitech. "Logitech", "MX", "Easy-Switch", "Logi Options+" and "Flow" are trademarks of Logitech. Use at your own risk.

## License

[MIT](LICENSE)
