<h1 align="center">🖱️⌨️ Easy-Switch Sync<br>für Logitech-MX-Tastaturen &amp; -Mäuse</h1>

<p align="center"><b>Kompatibel mit Logitech MX Keys · MX Master · MX Anywhere und anderen Logitech-Geräten mit Easy-Switch</b></p>

<p align="center">
<img alt="Logitech MX" src="https://img.shields.io/badge/Logitech-MX%20series-00B8FC?style=for-the-badge&amp;logo=logitech&amp;logoColor=white">
<img alt="Windows" src="https://img.shields.io/badge/Windows-supported-0078D4?style=for-the-badge&amp;logo=windows&amp;logoColor=white">
<img alt="macOS" src="https://img.shields.io/badge/macOS-supported-000000?style=for-the-badge&amp;logo=apple&amp;logoColor=white">
<img alt="License MIT" src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge">
</p>

[English](../README.md) · [Türkçe](README.tr.md) · **Deutsch** · [Español](README.es.md) · [Français](README.fr.md)

Drücke **Easy-Switch 1 / 2 / 3** auf deiner Logitech-Tastatur, und deine **Logitech-Maus wechselt mit**.

Logitech-Tastaturen und -Mäuse lassen sich mit bis zu drei Computern koppeln, aber jedes Gerät wechselt einzeln: Du drückst die Kanaltaste auf der Tastatur und danach den Knopf unter der Maus. easy-switch-sync ist ein kleines Hintergrundprogramm, mit dem die Maus der Tastatur folgt, über die Tasten, die du schon kennst.

- Keine neuen Tastenkürzel: Es nutzt die eigenen Easy-Switch-Tasten der Tastatur
- Funktioniert mit Unifying- / Bolt-Empfänger und mit Bluetooth
- Windows und macOS, auch gemischt (z. B. 2× Windows + 1× Mac)
- Kein Konto, kein Netzwerk, keine Cloud; es spricht direkt mit den Geräten
- Etwa 300 Zeilen Python, leicht zu lesen

## Unterschied zu Logi Flow

Logi Flow (in Logi Options+) wechselt, wenn du den Mauszeiger an den Bildschirmrand bewegst, und setzt voraus, dass alle Computer im selben Netzwerk sind. easy-switch-sync ist **tastenbasiert**: Du drückst die Kanaltaste, beide Geräte wechseln. Es wird kein Netzwerk verwendet. Du kannst beides gleichzeitig nutzen.

## Voraussetzungen

- Eine Logitech-Tastatur, deren Easy-Switch-Tasten an Software umgeleitet werden können. Getestet: MX Keys for Mac. Andere MX-Keys-Modelle funktionieren wahrscheinlich auch.
- Eine Logitech-Maus mit Easy-Switch. Getestet: MX Master 3. Andere MX-Mäuse funktionieren wahrscheinlich auch.
- Beide Geräte müssen auf jedem Computer mit **derselben Kanalnummer** gekoppelt sein. Zum Beispiel Computer A = Kanal 1 auf Tastatur und Maus, Computer B = Kanal 2 auf beiden.
- Python 3.8+ (der Windows-Installer installiert es bei Bedarf)

## Installation

easy-switch-sync muss auf **jedem** Computer installiert sein, zwischen denen du wechselst. Den Wechselbefehl sendet immer der Computer, den du verlässt: Sobald die Maus mit Computer C verbunden ist, kann kein anderer Computer sie mehr erreichen.

Führe den Befehl auf jedem Computer aus, während Tastatur und Maus mit ihm verbunden sind.

**Windows** (PowerShell):

```powershell
irm https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/install_windows.ps1 | iex
```

**macOS** (Terminal):

```bash
curl -fsSL https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/install_mac.sh | bash
```

Der Installer lädt zwei Python-Dateien herunter, installiert die Bibliothek `hidapi`, startet das Programm und richtet den automatischen Start bei der Anmeldung ein. Am Ende listet er die gefundenen Geräte auf. Du solltest deine Tastatur und deine Maus sehen.

> **macOS:** Wenn keine Geräte aufgelistet werden, öffne *Systemeinstellungen → Datenschutz & Sicherheit → Eingabeüberwachung*, füge `~/.easy-switch-sync/venv/bin/python3` hinzu (Cmd+Shift+G, um den Pfad einzugeben) und führe danach den `launchctl kickstart`-Befehl aus, den der Installer anzeigt.

## Verwendung

| Aktion | Ergebnis |
|---|---|
| Easy-Switch **1 / 2 / 3** auf der Tastatur | Maus und Tastatur wechseln auf diesen Kanal |
| **Strg + Alt + Umschalt + 1 / 2 / 3** (nur Windows) | dasselbe, als Ausweich-Tastenkürzel |
| `python easyswitch.py list` | Geräte und ihren aktuellen Kanal anzeigen |
| `python easyswitch.py 2` | alles per Kommandozeile auf Kanal 2 schalten |

Die Programmdateien liegen in `%LOCALAPPDATA%\EasySwitchSync` (Windows) und `~/.easy-switch-sync` (macOS).

## Läuft von selbst, immer

Einmal installieren, nie wieder von Hand starten.

- **Startet bei der Anmeldung.** Windows: eine Aufgabenplanung-Aufgabe namens `EasySwitchSync`. macOS: ein LaunchAgent.
- **Startet sich selbst neu.** Nach einem Absturz läuft es unter Windows innerhalb von 1 Minute wieder, unter macOS innerhalb von 10 Sekunden. Wird es unter Windows beendet, ist es innerhalb von 5 Minuten zurück.
- **Übersteht Standby, Ruhezustand und Neustarts.** Auch wenn die Tastatur die Verbindung trennt und wieder verbindet, werden die Tasten automatisch erneut übernommen.
- **Es läuft immer nur eine Kopie.**
- **Keine Administratorrechte nötig.**

## Ressourcenverbrauch

Gemessen unter Windows 11 mit Python 3.14:

| | |
|---|---|
| CPU | ~0 %: etwa 5 Sekunden CPU-Zeit in 3 Stunden (≈0,05 % eines Kerns) |
| Arbeitsspeicher | ~20 MB |
| Netzwerk | keins |
| Festplatte | nur eine kleine Logdatei, höchstens 500 KB |

## Deinstallation

**Windows:**

```powershell
irm https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/uninstall_windows.ps1 | iex
```

**macOS:**

```bash
curl -fsSL https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/uninstall_mac.sh | bash
```

## Fehlerbehebung

- **Logdatei:** `~/easy_switch_sync.log` (Windows: `C:\Users\<Name>\easy_switch_sync.log`). Jeder Tastendruck und jeder Wechsel wird protokolliert.
- **Nur die Tastatur hat gewechselt.** Das Programm läuft nicht auf dem Computer, den du verlassen hast, oder du hast die Taste direkt nach der Rückkehr der Tastatur gedrückt (die Tasten werden innerhalb von etwa einer Sekunde wieder erfasst). Prüfe die Logdatei auf diesem Computer.
- **Die Geräte kamen sofort zurück.** Der Zielcomputer ist aus oder außer Reichweite. Die Geräte kehren von selbst zum letzten funktionierenden Kanal zurück. Das ist normales Logitech-Verhalten.
- **Logi Options+** kann installiert bleiben. Das Programm prüft jede Antwort doppelt, daher stören sich die beiden nicht.
- **Ein Gerät fehlt in `list`.** Bewege die Maus oder drücke eine Taste, um das Gerät aufzuwecken, und führe `list` erneut aus.

## Häufige Fragen

**Wie wechsle ich Logitech-Maus und -Tastatur gleichzeitig mit einer Taste?**
Installiere easy-switch-sync auf jedem Computer und drücke Easy-Switch 1, 2 oder 3 auf der Tastatur. Die Maus wechselt automatisch auf denselben Kanal.

**Meine MX Master wechselt nicht mit, wenn ich Easy-Switch auf der MX Keys drücke. Ist das ein Fehler?**
Nein. Logitech-Geräte wechseln den Host unabhängig voneinander; Logi Options+ verbindet sie nur über Flow (Netzwerk nötig, Cursor an den Bildschirmrand). easy-switch-sync ergänzt die fehlende Verbindung.

**Ist das eine Alternative zu Logi Flow?**
Ja, für alle, die per Taste wechseln wollen. Es funktioniert ohne Netzwerk und mit Computern in verschiedenen Netzen.

**Welche Geräte werden unterstützt?**
Getestet: MX Keys for Mac + MX Master 3. Andere Logitech-Multi-Device-Tastaturen (MX Keys, MX Keys S, MX Keys Mini, MX Mechanical) und Mäuse mit Easy-Switch (MX Master 2S / 3 / 3S, MX Anywhere 2S / 3 / 3S) sollten ebenfalls funktionieren. Rückmeldungen sind willkommen.

## Funktionsweise

Logitech-Geräte sprechen ein Protokoll namens HID++ 2.0. easy-switch-sync nutzt zwei seiner Funktionen:

1. **Special Keys & Mouse Buttons (0x1B04).** Der Hintergrunddienst *leitet* die Easy-Switch-Tasten der Tastatur *um*, sodass die Tastatur den Tastendruck an die Software meldet, statt selbst zu wechseln.
2. **Change Host (0x1814).** Bei einem Tastendruck sendet der Dienst „wechsle zu Kanal N“ zuerst an die Maus, dann an die Tastatur.

Die Umleitung ist nur vorübergehend. Wenn das Programm beendet wird oder die Tastatur sich neu verbindet, funktionieren die Tasten wieder normal, die Tastatur kann also nie hängen bleiben.

## Getestet mit

| Gerät | Verbindung | Betriebssystem | Status |
|---|---|---|---|
| MX Keys for Mac + MX Master 3 | Unifying-Empfänger | Windows 11 | ✅ funktioniert |
| Dieselben Geräte | Bluetooth | Windows / macOS | 🧪 noch nicht getestet: Rückmeldungen willkommen |

Mit anderen Geräten ausprobiert? Bitte öffne ein Issue mit der Ausgabe von `easyswitch.py list`.

## Haftungsausschluss

Dies ist ein unabhängiges Community-Projekt. Es steht in keiner Verbindung zu Logitech und wird nicht von Logitech unterstützt. „Logitech“, „MX“, „Easy-Switch“, „Logi Options+“ und „Flow“ sind Marken von Logitech. Nutzung auf eigene Gefahr.

## Lizenz

[MIT](../LICENSE)
