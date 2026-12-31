#!/usr/bin/env python3
"""Prépare le dossier de Suite-DUO-Linux-<arch>.run : écrit install.sh (liste à cocher) à côté des AppImage.
Usage : linux.py <dossier>   puis   makeself --nocomp <dossier> Suite-DUO-Linux-x64.run "Suite DUO" ./install.sh"""
import json, os, sys, shutil, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
spec = importlib.util.spec_from_file_location('strings', os.path.join(ROOT, 'tools', 'strings.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
H = m.H
CAT = {'ia': 'Education;Utility;', 'elec': 'Education;Engineering;Science;', 'dj': 'AudioVideo;Audio;'}


def sh(s):
    return "'" + str(s).replace("'", "'\\''") + "'"


def main(d):
    man = json.load(open(os.path.join(d, 'manifest.json'), encoding='utf-8'))
    shutil.copy(os.path.join(HERE, 'install.sh'), os.path.join(d, 'install.sh'))
    shutil.copy(os.path.join(ROOT, 'icon.png'), os.path.join(d, 'suite-duo.png'))
    shutil.copy(os.path.join(ROOT, 'LICENSE'), os.path.join(d, 'LICENSE'))
    lines = ['# Fichier généré par tools/suite/linux.py']
    for a in man:
        lines.append(f"APPS+=({sh(a['id'])})")
        lines.append(f"NAME_{a['id']}={sh(a['name'])}; VER_{a['id']}={sh(a['ver'])}; FILE_{a['id']}={sh(a['file'])}; CAT_{a['id']}={sh(CAT[a['fam']])}")
    for code, h in H.items():
        lines.append(f"T_{code}=({sh(h['i_pick'])} {sh(h['i_installing'])} {sh(h['i_done'])} {sh(h['i_none'])} {sh(h['i_uninst'])})")
        for a in man:
            lines.append(f"D_{code}_{a['id']}={sh(h['d_' + a['id']])}")
    open(os.path.join(d, 'apps.sh'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    os.chmod(os.path.join(d, 'install.sh'), 0o755)
    for a in man:
        os.chmod(os.path.join(d, a['file']), 0o755)
    print(f'{len(man)} logiciels prêts dans {d}', file=sys.stderr)


if __name__ == '__main__':
    main(sys.argv[1])
