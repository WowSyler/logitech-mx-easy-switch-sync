<h1 align="center">🖱️⌨️ Easy-Switch Sync<br>para teclados y ratones Logitech MX</h1>

<p align="center"><b>Compatible con Logitech MX Keys · MX Master · MX Anywhere y otros dispositivos Logitech con Easy-Switch</b></p>

<p align="center">
<img alt="Logitech MX" src="https://img.shields.io/badge/Logitech-MX%20series-00B8FC?style=for-the-badge&amp;logo=logitech&amp;logoColor=white">
<img alt="Windows" src="https://img.shields.io/badge/Windows-supported-0078D4?style=for-the-badge&amp;logo=windows&amp;logoColor=white">
<img alt="macOS" src="https://img.shields.io/badge/macOS-supported-000000?style=for-the-badge&amp;logo=apple&amp;logoColor=white">
<img alt="License MIT" src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge">
</p>

[English](../README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · **Español** · [Français](README.fr.md)

Pulsa **Easy-Switch 1 / 2 / 3** en tu teclado Logitech y tu **ratón Logitech cambia con él**.

Los teclados y ratones Logitech se pueden emparejar con hasta tres ordenadores, pero cada dispositivo cambia por separado: pulsas la tecla de canal en el teclado y luego el botón de debajo del ratón. easy-switch-sync es un pequeño programa en segundo plano que hace que el ratón siga al teclado, con las teclas que ya conoces.

- Sin atajos nuevos: usa las propias teclas Easy-Switch del teclado
- Funciona con receptor Unifying / Bolt y con Bluetooth
- Windows y macOS, también combinados (p. ej. 2× Windows + 1× Mac)
- Sin cuenta, sin red, sin nube; habla directamente con los dispositivos
- Unas 300 líneas de Python, fáciles de leer

## En qué se diferencia de Logi Flow

Logi Flow (en Logi Options+) cambia cuando llevas el cursor al borde de la pantalla y necesita que todos los ordenadores estén en la misma red. easy-switch-sync funciona **con teclas**: pulsas la tecla de canal y los dos dispositivos cambian. No se usa la red. Puedes usar ambos a la vez.

## Requisitos

- Un teclado Logitech cuyas teclas Easy-Switch se puedan desviar al software. Probado: MX Keys for Mac. Probablemente funcionen otros modelos MX Keys.
- Un ratón Logitech con Easy-Switch. Probado: MX Master 3. Probablemente funcionen otros ratones MX.
- Los dos dispositivos deben estar emparejados con el **mismo número de canal** en cada ordenador. Por ejemplo, ordenador A = canal 1 en el teclado y en el ratón, ordenador B = canal 2 en ambos.
- Python 3.8+ (el instalador de Windows lo instala si falta)

## Instalación

easy-switch-sync debe instalarse en **todos** los ordenadores entre los que cambias. El comando de cambio lo envía siempre el ordenador que dejas: en cuanto el ratón se conecta al ordenador C, ningún otro ordenador puede alcanzarlo.

Ejecuta el comando en cada ordenador mientras el teclado y el ratón están conectados a él.

**Windows** (PowerShell):

```powershell
irm https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/install_windows.ps1 | iex
```

**macOS** (Terminal):

```bash
curl -fsSL https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/install_mac.sh | bash
```

El instalador descarga dos archivos de Python, instala la biblioteca `hidapi`, inicia el programa y lo configura para que arranque al iniciar sesión. Al final muestra los dispositivos encontrados. Deberías ver tu teclado y tu ratón.

> **macOS:** si no aparece ningún dispositivo, abre *Ajustes del Sistema → Privacidad y seguridad → Monitorización de entrada*, añade `~/.easy-switch-sync/venv/bin/python3` (Cmd+Shift+G para escribir la ruta) y después ejecuta el comando `launchctl kickstart` que muestra el instalador.

## Uso

| Acción | Resultado |
|---|---|
| Easy-Switch **1 / 2 / 3** en el teclado | el ratón y el teclado pasan a ese canal |
| **Ctrl + Alt + Mayús + 1 / 2 / 3** (solo Windows) | lo mismo, como atajo alternativo |
| `python easyswitch.py list` | muestra los dispositivos y su canal actual |
| `python easyswitch.py 2` | pasa todo al canal 2 desde la línea de comandos |

Los archivos del programa están en `%LOCALAPPDATA%\EasySwitchSync` (Windows) y `~/.easy-switch-sync` (macOS).

## Funciona solo, siempre

Lo instalas una vez y no tienes que volver a iniciarlo a mano.

- **Se inicia al iniciar sesión.** Windows: una tarea del Programador de tareas llamada `EasySwitchSync`. macOS: un LaunchAgent.
- **Se reinicia solo.** Si falla o se cierra, vuelve a arrancar en 1 minuto en Windows y en 10 segundos en macOS.
- **Resiste la suspensión, la hibernación y los reinicios.** Si el teclado se desconecta y se vuelve a conectar, recupera las teclas automáticamente.
- **Solo se ejecuta una copia.**
- **No necesita permisos de administrador.**

## Consumo de recursos

Medido en Windows 11 con Python 3.14:

| | |
|---|---|
| CPU | ~0 %: unos 5 segundos de CPU en 3 horas (≈0,05 % de un núcleo) |
| Memoria | ~20 MB |
| Red | ninguna |
| Disco | solo un pequeño archivo de registro, de 500 KB como máximo |

## Desinstalación

**Windows:**

```powershell
irm https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/uninstall_windows.ps1 | iex
```

**macOS:**

```bash
curl -fsSL https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/uninstall_mac.sh | bash
```

## Solución de problemas

- **Archivo de registro:** `~/easy_switch_sync.log` (Windows: `C:\Users\<usuario>\easy_switch_sync.log`). Se registran todas las pulsaciones y todos los cambios.
- **Solo cambió el teclado.** El programa no se está ejecutando en el ordenador que dejaste, o pulsaste la tecla justo después de que volviera el teclado (las teclas se vuelven a capturar en aproximadamente un segundo). Revisa el registro de ese ordenador.
- **Los dispositivos volvieron enseguida.** El ordenador de destino está apagado o fuera de alcance. Los dispositivos vuelven solos al último canal que funcionaba. Es el comportamiento normal de Logitech.
- **Logi Options+** puede seguir instalado. El programa comprueba cada respuesta dos veces, así que no interfieren entre sí.
- **Falta un dispositivo en `list`.** Mueve el ratón o pulsa una tecla para despertarlo y vuelve a ejecutar `list`.

## Preguntas frecuentes

**¿Cómo cambio el ratón y el teclado Logitech a la vez con una sola tecla?**
Instala easy-switch-sync en cada ordenador y pulsa Easy-Switch 1, 2 o 3 en el teclado. El ratón pasa automáticamente al mismo canal.

**Mi MX Master no cambia cuando pulso Easy-Switch en el MX Keys. ¿Es un error?**
No. Los dispositivos Logitech cambian de equipo de forma independiente; Logi Options+ solo los enlaza mediante Flow (requiere red y llevar el cursor al borde de la pantalla). easy-switch-sync añade ese enlace que falta.

**¿Es una alternativa a Logi Flow?**
Sí, para quien prefiere cambiar con teclas. Funciona sin red y con ordenadores en redes distintas.

**¿Qué dispositivos son compatibles?**
Probado: MX Keys for Mac + MX Master 3. Deberían funcionar otros teclados Logitech multidispositivo (MX Keys, MX Keys S, MX Keys Mini, MX Mechanical) y ratones con Easy-Switch (MX Master 2S / 3 / 3S, MX Anywhere 2S / 3 / 3S). Se agradecen los informes.

## Cómo funciona

Los dispositivos Logitech usan un protocolo llamado HID++ 2.0. easy-switch-sync utiliza dos de sus funciones:

1. **Special Keys & Mouse Buttons (0x1B04).** El servicio *desvía* las teclas Easy-Switch del teclado, de modo que el teclado comunica la pulsación al software en lugar de cambiar por sí mismo.
2. **Change Host (0x1814).** Al pulsar una tecla, el servicio envía «ve al canal N» primero al ratón y luego al teclado.

El desvío es temporal. Si el programa se detiene o el teclado se vuelve a conectar, las teclas vuelven a funcionar como siempre, así que el teclado nunca puede quedarse bloqueado.

## Probado con

| Dispositivo | Conexión | Sistema | Estado |
|---|---|---|---|
| MX Keys for Mac + MX Master 3 | Receptor Unifying | Windows 11 | ✅ funciona |
| Los mismos dispositivos | Bluetooth | Windows 11 | ✅ funciona |
| Los mismos dispositivos | Bluetooth | macOS | 🧪 aún sin probar: se agradecen los informes |

¿Lo has probado con otros dispositivos? Abre un issue con la salida de `easyswitch.py list`.

## Aviso legal

Este es un proyecto comunitario independiente. No está afiliado a Logitech ni cuenta con su respaldo. «Logitech», «MX», «Easy-Switch», «Logi Options+» y «Flow» son marcas comerciales de Logitech. Úsalo bajo tu propia responsabilidad.

## Licencia

[MIT](../LICENSE)
