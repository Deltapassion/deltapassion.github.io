# Les logiciels DUO — deltapassion.github.io

Page d'accueil commune des logiciels libres de **Jacques Branas** (en collaboration avec Claude.ai), publiée par GitHub Pages à l'adresse **https://deltapassion.github.io/**.

| Logiciel | Domaine | Site |
|---|---|---|
| IA DUO | IA installée et réglée toute seule sur l'ordinateur | https://deltapassion.github.io/IA-DUO/ |
| CÂBLE DUO | Dimensionnement des câbles, chute de tension | https://deltapassion.github.io/CABLE-DUO/ |
| LUX DUO | Éclairage intérieur | https://deltapassion.github.io/LUX-DUO/ |
| GRAFCET DUO | GRAFCET, simulation, automates | https://deltapassion.github.io/GRAFCET-DUO/ |
| PDF DUO | PDF, schémas, plans | https://deltapassion.github.io/PDF-DUO/ |
| Solar Duo | Photovoltaïque | https://deltapassion.github.io/Solar-Duo/ |
| Platine DUO | Mix DJ (DJ LATIN JAZZ) | https://deltapassion.github.io/Platine-Duo/ |
| TIMELINE DJ MIX | Mix DJ sur timeline (DJ LATIN JAZZ & DJ CRISLATINO) | https://deltapassion.github.io/Timeline-DJ-Mix/ |

## Ce que contient la page
- un anneau 3D avec reflet : chaque logiciel se présente (capture, description, version, vidéo, site, code) ;
- la section **Tout télécharger** : les boutons de chaque logiciel pour Windows, Mac (Apple Silicon et Intel), Linux, Raspberry Pi et navigateur ; le fichier adapté à l'ordinateur du visiteur est mis en avant ;
- le compteur de téléchargements de tous les logiciels ;
- 12 langues : français, anglais, espagnol, portugais, italien, allemand, grec, chinois, russe, ukrainien, arabe, albanais.

Les versions et les fichiers sont lus en direct sur les Releases GitHub de chaque dépôt (mis en cache 15 minutes chez le visiteur) : **une nouvelle release apparaît toute seule sur la page**, rien à modifier ici.

## Suite DUO : un installateur à cases à cocher
La compilation `.github/workflows/suite-duo.yml` fabrique, dans les Releases de ce dépôt :

| Fichier | Système |
|---|---|
| `Suite-DUO-Windows-Setup.exe` | Windows (12 langues, une case par logiciel, chaque installateur lancé en silence) |
| `Suite-DUO-macOS-AppleSilicon.pkg` / `Suite-DUO-macOS-Intel.pkg` | Mac (bouton « Personnaliser » : cases à cocher, installation dans Applications) |
| `Suite-DUO-Linux-x64.run` | Linux (liste à cocher zenity / kdialog / terminal, raccourcis dans le menu, script de désinstallation) |
| `Suite-DUO-Linux-arm64.run` | Raspberry Pi (CÂBLE DUO, LUX DUO, GRAFCET DUO) |

Elle tourne **chaque nuit** : si un des logiciels a publié une nouvelle version, la suite est reconstruite et une release `suite-AAAA.MM.JJ` est publiée toute seule. On peut aussi la lancer à la main : Actions → *Suite DUO - installateurs* → *Run workflow*. Windows, Linux et Raspberry Pi sont publiés d'abord ; les fichiers Mac sont ajoutés ensuite. Si GitHub n'a pas de Mac libre, ils sont refaits au passage suivant. Le bloc « La suite complète » du portail apparaît dès la première release.

Fichiers : `tools/suite/fetch.py` (versions et téléchargements), `windows.py` (NSIS), `mac.py` + `build_mac.sh` (paquet .pkg), `linux.py` + `install.sh` (fichier .run).

## Mise en ligne
1. Créer le dépôt public **`deltapassion.github.io`** (en minuscules).
2. Envoyer le contenu de ce dossier à la racine du dépôt.
   Le dossier caché `.github` ne passe pas toujours par l'envoi web : créer alors `.github/workflows/suite-duo.yml` avec *Add file → Create new file* et y coller le contenu du fichier.
3. Settings → Pages → *Deploy from a branch* → `main` / `/ (root)`.

## Modifier la page
Les textes sont dans `tools/strings.py` (12 langues), la liste des logiciels dans `tools/make_hub.py`, les images dans `img/`. Régénérer : `python3 tools/make_hub.py`.

## Licence
GNU GPL v3 ou ultérieure — voir `LICENSE`. Photos : Pic du Midi de Bigorre, Pyrénées, Payolle ; lac de Génos-Loudenvielle par Patrick LEVERGER ; deltaplane à Rio de Janeiro et logo de Platine DUO : photos Nader COURI.
