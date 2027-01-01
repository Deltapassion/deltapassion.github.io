#!/usr/bin/env python3
"""Écrit distribution.xml et les ressources (12 langues) du paquet Suite-DUO-macOS-<arch>.pkg.
Usage : mac.py <dossier> <arm64|x86_64>   (le dossier contient manifest.json et comps/<id>.pkg)"""
import json, os, sys, shutil, html, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
spec = importlib.util.spec_from_file_location('strings', os.path.join(ROOT, 'tools', 'strings.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
H = m.H
LPROJ = {'fr': 'fr', 'en': 'en', 'es': 'es', 'pt': 'pt', 'it': 'it', 'de': 'de', 'el': 'el', 'zh': 'zh_CN', 'ru': 'ru', 'uk': 'uk', 'ar': 'ar', 'sq': 'sq'}


def strings_file(d):
    out = ''
    for k, v in d.items():
        out += '"' + k + '" = "' + v.replace('\\', '\\\\').replace('"', '\\"').replace('\r\n', '\\n').replace('\n', '\\n') + '";\n'
    return out


def main(d, arch):
    man = json.load(open(os.path.join(d, 'manifest.json'), encoding='utf-8'))
    comps = os.path.join(d, 'comps')
    if os.path.isdir(comps):
        man = [a for a in man if os.path.exists(os.path.join(comps, a['id'] + '.pkg'))]
    res = os.path.join(d, 'res')
    shutil.rmtree(res, ignore_errors=True)
    os.makedirs(res)
    for code, lp in LPROJ.items():
        h = H[code]
        ld = os.path.join(res, lp + '.lproj')
        os.makedirs(ld)
        rtl = ' dir="rtl"' if code == 'ar' else ''
        items = ''.join(f'<li><b>{html.escape(a["name"])} {html.escape(a["ver"])}</b> — {html.escape(h["d_" + a["id"]])}</li>' for a in man)
        welcome = (f'<!doctype html><html{rtl}><head><meta charset="utf-8"><style>body{{font:13px -apple-system,Helvetica,sans-serif;margin:0 4px}}'
                   f'li{{margin:0 0 6px}}</style></head><body><h2>Suite DUO</h2><p>{html.escape(h["i_welcome"]).replace(chr(13) + chr(10), "<br>")}</p>'
                   f'<ul>{items}</ul><p style="color:#666">Jacques Branas — GNU GPL v3 — deltapassion.github.io</p></body></html>')
        open(os.path.join(ld, 'welcome.html'), 'w', encoding='utf-8').write(welcome)
        conc = (f'<!doctype html><html{rtl}><head><meta charset="utf-8"></head><body style="font:13px -apple-system,Helvetica,sans-serif">'
                f'<h2>Suite DUO</h2><p>{html.escape(h["i_done"])}</p><p>https://deltapassion.github.io/</p></body></html>')
        open(os.path.join(ld, 'conclusion.html'), 'w', encoding='utf-8').write(conc)
        tbl = {'SUITE_TITLE': 'Suite DUO', 'FAM_ELEC': h['fam_elec'], 'FAM_DJ': h['fam_dj'], 'FAM_IA': h['fam_ia']}
        for a in man:
            tbl['T_' + a['id']] = f'{a["name"]} {a["ver"]}'
            tbl['D_' + a['id']] = h['d_' + a['id']]
        open(os.path.join(ld, 'Localizable.strings'), 'wb').write(strings_file(tbl).encode('utf-16'))
    shutil.copy(os.path.join(ROOT, 'LICENSE'), os.path.join(res, 'LICENSE.txt'))

    x = ['<?xml version="1.0" encoding="utf-8"?>', '<installer-gui-script minSpecVersion="2">',
         '  <title>SUITE_TITLE</title>',
         '  <welcome file="welcome.html" mime-type="text/html"/>',
         '  <license file="LICENSE.txt" mime-type="text/plain"/>',
         '  <conclusion file="conclusion.html" mime-type="text/html"/>',
         f'  <options customize="always" require-scripts="false" hostArchitectures="{arch}" rootVolumeOnly="true"/>',
         '  <domains enable_localSystem="true"/>',
         '  <choices-outline>']
    for fam, key in [('ia', 'FAM_IA'), ('elec', 'FAM_ELEC'), ('dj', 'FAM_DJ')]:
        apps = [a for a in man if a['fam'] == fam]
        if not apps:
            continue
        x.append(f'    <line choice="fam_{fam}">')
        x += [f'      <line choice="{a["id"]}"/>' for a in apps]
        x.append('    </line>')
    x.append('  </choices-outline>')
    for fam, key in [('ia', 'FAM_IA'), ('elec', 'FAM_ELEC'), ('dj', 'FAM_DJ')]:
        if any(a['fam'] == fam for a in man):
            x.append(f'  <choice id="fam_{fam}" title="{key}"/>')
    for a in man:
        x.append(f'  <choice id="{a["id"]}" title="T_{a["id"]}" description="D_{a["id"]}" start_selected="true">')
        x.append(f'    <pkg-ref id="io.github.deltapassion.suite.{a["id"]}"/>')
        x.append('  </choice>')
        x.append(f'  <pkg-ref id="io.github.deltapassion.suite.{a["id"]}" version="{html.escape(a["ver"])}" onConclusion="none">{a["id"]}.pkg</pkg-ref>')
    x.append('</installer-gui-script>')
    open(os.path.join(d, 'distribution.xml'), 'w', encoding='utf-8').write('\n'.join(x) + '\n')
    print(os.path.join(d, 'distribution.xml'), file=sys.stderr)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
