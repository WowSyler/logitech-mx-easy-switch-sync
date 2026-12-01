<h1 align="center">🖱️⌨️ Easy-Switch Sync<br>pour claviers et souris Logitech MX</h1>

<p align="center"><b>Compatible avec Logitech MX Keys · MX Master · MX Anywhere et les autres appareils Logitech dotés d'Easy-Switch</b></p>

<p align="center">
<img alt="Logitech MX" src="https://img.shields.io/badge/Logitech-MX%20series-00B8FC?style=for-the-badge&amp;logo=logitech&amp;logoColor=white">
<img alt="Windows" src="https://img.shields.io/badge/Windows-supported-0078D4?style=for-the-badge&amp;logo=windows&amp;logoColor=white">
<img alt="macOS" src="https://img.shields.io/badge/macOS-supported-000000?style=for-the-badge&amp;logo=apple&amp;logoColor=white">
<img alt="License MIT" src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge">
</p>

[English](../README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · **Français**

Appuyez sur **Easy-Switch 1 / 2 / 3** sur votre clavier Logitech, et votre **souris Logitech bascule avec lui**.

Les claviers et souris Logitech peuvent être appairés avec jusqu'à trois ordinateurs, mais chaque appareil bascule séparément : vous appuyez sur la touche de canal du clavier, puis sur le bouton sous la souris. easy-switch-sync est un petit programme en arrière-plan qui fait suivre le clavier par la souris, avec les touches que vous connaissez déjà.

- Aucun nouveau raccourci : il utilise les touches Easy-Switch du clavier
- Fonctionne avec un récepteur Unifying / Bolt et en Bluetooth
- Windows et macOS, y compris en configuration mixte (par ex. 2× Windows + 1× Mac)
- Pas de compte, pas de réseau, pas de cloud ; il communique directement avec les appareils
- Environ 300 lignes de Python, faciles à lire

## Différence avec Logi Flow

Logi Flow (dans Logi Options+) bascule lorsque vous amenez le curseur au bord de l'écran, et exige que tous les ordinateurs soient sur le même réseau. easy-switch-sync fonctionne **par touche** : vous appuyez sur la touche de canal, les deux appareils basculent. Aucun réseau n'est utilisé. Vous pouvez utiliser les deux en même temps.

## Prérequis

- Un clavier Logitech dont les touches Easy-Switch peuvent être redirigées vers un logiciel. Testé : MX Keys for Mac. Les autres modèles MX Keys devraient fonctionner aussi.
- Une souris Logitech avec Easy-Switch. Testé : MX Master 3. Les autres souris MX devraient fonctionner aussi.
- Les deux appareils doivent être appairés sur le **même numéro de canal** pour chaque ordinateur. Par exemple, ordinateur A = canal 1 sur le clavier et la souris, ordinateur B = canal 2 sur les deux.
- Python 3.8+ (l'installateur Windows l'installe si nécessaire)

## Installation

easy-switch-sync doit être installé sur **chaque** ordinateur entre lesquels vous basculez. C'est toujours l'ordinateur que vous quittez qui envoie la commande : une fois la souris connectée à l'ordinateur C, aucun autre ordinateur ne peut plus la joindre.

Lancez la commande sur chaque ordinateur pendant que le clavier et la souris y sont connectés.

**Windows** (PowerShell) :

```powershell
irm https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/install_windows.ps1 | iex
```

**macOS** (Terminal) :

```bash
curl -fsSL https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/install_mac.sh | bash
```

L'installateur télécharge deux fichiers Python, installe la bibliothèque `hidapi`, démarre le programme et le configure pour qu'il se lance à l'ouverture de session. À la fin, il affiche les appareils trouvés. Vous devriez voir votre clavier et votre souris.

> **macOS :** si aucun appareil n'est listé, ouvrez *Réglages Système → Confidentialité et sécurité → Surveillance de l'entrée*, ajoutez `~/.easy-switch-sync/venv/bin/python3` (Cmd+Maj+G pour saisir le chemin), puis lancez la commande `launchctl kickstart` affichée par l'installateur.

## Utilisation

| Action | Résultat |
|---|---|
| Easy-Switch **1 / 2 / 3** sur le clavier | la souris et le clavier passent sur ce canal |
| **Ctrl + Alt + Maj + 1 / 2 / 3** (Windows uniquement) | la même chose, en raccourci de secours |
| `python easyswitch.py list` | affiche les appareils et leur canal actuel |
| `python easyswitch.py 2` | passe tout sur le canal 2 en ligne de commande |

Les fichiers du programme se trouvent dans `%LOCALAPPDATA%\EasySwitchSync` (Windows) et `~/.easy-switch-sync` (macOS).

## Fonctionne tout seul, en permanence

Installez-le une fois ; vous n'aurez plus jamais à le lancer à la main.

- **Démarre à l'ouverture de session.** Windows : une tâche du Planificateur de tâches nommée `EasySwitchSync`. macOS : un LaunchAgent.
- **Redémarre tout seul.** S'il plante ou est fermé, il repart en 1 minute sous Windows et en 10 secondes sous macOS.
- **Résiste à la veille, à la mise en veille prolongée et aux redémarrages.** Si le clavier se déconnecte puis se reconnecte, les touches sont recapturées automatiquement.
- **Une seule copie tourne à la fois.**
- **Aucun droit administrateur requis.**

## Consommation de ressources

Mesurée sous Windows 11 avec Python 3.14 :

| | |
|---|---|
| CPU | ~0 % : environ 5 secondes de CPU en 3 heures (≈0,05 % d'un cœur) |
| Mémoire | ~20 Mo |
| Réseau | aucun |
| Disque | seulement un petit fichier journal, 500 Ko au maximum |

## Désinstallation

**Windows :**

```powershell
irm https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/uninstall_windows.ps1 | iex
```

**macOS :**

```bash
curl -fsSL https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/uninstall_mac.sh | bash
```

## Dépannage

- **Fichier journal :** `~/easy_switch_sync.log` (Windows : `C:\Users\<nom>\easy_switch_sync.log`). Chaque appui sur une touche et chaque bascule y sont enregistrés.
- **Seul le clavier a basculé.** Le programme ne tourne pas sur l'ordinateur que vous avez quitté, ou vous avez appuyé sur la touche juste après le retour du clavier (les touches sont recapturées en une seconde environ). Consultez le journal sur cet ordinateur.
- **Les appareils sont revenus aussitôt.** L'ordinateur cible est éteint ou hors de portée. Les appareils reviennent d'eux-mêmes au dernier canal fonctionnel. C'est le comportement normal de Logitech.
- **Logi Options+** peut rester installé. Le programme vérifie chaque réponse deux fois, donc les deux ne se gênent pas.
- **Un appareil manque dans `list`.** Bougez la souris ou appuyez sur une touche pour le réveiller, puis relancez `list`.

## Questions fréquentes

**Comment basculer la souris et le clavier Logitech en même temps avec une seule touche ?**
Installez easy-switch-sync sur chaque ordinateur, puis appuyez sur Easy-Switch 1, 2 ou 3 sur le clavier. La souris passe automatiquement sur le même canal.

**Ma MX Master ne bascule pas quand j'appuie sur Easy-Switch sur le MX Keys. Est-ce un bug ?**
Non. Les appareils Logitech changent d'hôte indépendamment ; Logi Options+ ne les relie que via Flow (réseau requis, curseur au bord de l'écran). easy-switch-sync ajoute ce lien manquant.

**Est-ce une alternative à Logi Flow ?**
Oui, pour ceux qui préfèrent basculer par touche. Il fonctionne sans réseau et avec des ordinateurs sur des réseaux différents.

**Quels appareils sont compatibles ?**
Testé : MX Keys for Mac + MX Master 3. Les autres claviers Logitech multi-appareils (MX Keys, MX Keys S, MX Keys Mini, MX Mechanical) et les souris avec Easy-Switch (MX Master 2S / 3 / 3S, MX Anywhere 2S / 3 / 3S) devraient fonctionner. Les retours sont les bienvenus.

## Fonctionnement

Les appareils Logitech utilisent un protocole appelé HID++ 2.0. easy-switch-sync se sert de deux de ses fonctions :

1. **Special Keys & Mouse Buttons (0x1B04).** Le service *redirige* les touches Easy-Switch du clavier : le clavier signale l'appui au logiciel au lieu de basculer lui-même.
2. **Change Host (0x1814).** Lors d'un appui, le service envoie « passe au canal N » d'abord à la souris, puis au clavier.

La redirection est temporaire. Si le programme s'arrête ou si le clavier se reconnecte, les touches redeviennent normales : le clavier ne peut donc jamais rester bloqué.

## Testé avec

| Appareil | Connexion | Système | État |
|---|---|---|---|
| MX Keys for Mac + MX Master 3 | Récepteur Unifying | Windows 11 | ✅ fonctionne |
| Mêmes appareils | Bluetooth | Windows 11 | ✅ fonctionne |
| Mêmes appareils | Bluetooth | macOS | 🧪 pas encore testé : retours bienvenus |

Vous l'avez essayé avec d'autres appareils ? Ouvrez une issue avec la sortie de `easyswitch.py list`.

## Avertissement

Ceci est un projet communautaire indépendant. Il n'est ni affilié à Logitech ni approuvé par Logitech. « Logitech », « MX », « Easy-Switch », « Logi Options+ » et « Flow » sont des marques de Logitech. Utilisation à vos propres risques.

## Licence

[MIT](../LICENSE)
