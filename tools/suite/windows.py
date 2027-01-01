#!/usr/bin/env python3
"""Écrit le script NSIS de Suite-DUO-Windows-Setup.exe à partir de <dossier>/manifest.json.
Usage : windows.py <dossier>   puis   makensis -INPUTCHARSET UTF8 <dossier>/suite.nsi
Chaque logiciel est une case à cocher ; son propre installateur est lancé en mode silencieux."""
import json, os, sys, importlib.util
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
spec = importlib.util.spec_from_file_location('strings', os.path.join(ROOT, 'tools', 'strings.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
H = m.H
NSIS_LANG = [('fr', 'French'), ('en', 'English'), ('es', 'Spanish'), ('pt', 'Portuguese'), ('it', 'Italian'), ('de', 'German'),
             ('el', 'Greek'), ('zh', 'SimpChinese'), ('ru', 'Russian'), ('uk', 'Ukrainian'), ('ar', 'Arabic'), ('sq', 'Albanian')]


def q(s):
    """Chaîne NSIS entre guillemets doubles."""
    return '"' + str(s).replace('$', '$$').replace('"', '$\\"').replace('\r', '$\\r').replace('\n', '$\\n') + '"'


def kind(path):
    data = open(path, 'rb').read()
    if b'Inno Setup' in data:
        return 'inno'
    if b'Nullsoft' in data or b'NSIS' in data:
        return 'nsis'
    return 'other'


SILENT = {'nsis': '/S', 'inno': '/VERYSILENT /SUPPRESSMSGBOXES /NORESTART /SP-', 'other': ''}


def main(d):
    man = json.load(open(os.path.join(d, 'manifest.json'), encoding='utf-8'))
    Image.open(os.path.join(ROOT, 'icon.png')).save(os.path.join(d, 'suite.ico'), sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    lic = open(os.path.join(ROOT, 'LICENSE'), encoding='utf-8').read()
    open(os.path.join(d, 'LICENSE.txt'), 'w', encoding='utf-8-sig', newline='\r\n').write(lic)
    vers = ' · '.join(f'{a["name"]} {a["ver"]}' for a in man)
    L = []
    w = L.append
    w('Unicode true')
    w('ManifestDPIAware true')
    w('SetCompressor zlib')
    w('!include "MUI2.nsh"')
    w('Name "Suite DUO"')
    w('Caption "Suite DUO"')
    w('BrandingText "Suite DUO — Jacques Branas — GNU GPL v3"')
    w('OutFile "Suite-DUO-Windows-Setup.exe"')
    w('RequestExecutionLevel user')
    w('InstallDir "$LOCALAPPDATA\\Suite DUO"')
    w('ShowInstDetails show')
    w('VIProductVersion "1.0.0.0"')
    w('VIAddVersionKey /LANG=0 "ProductName" "Suite DUO"')
    w('VIAddVersionKey /LANG=0 "CompanyName" "Jacques Branas"')
    w('VIAddVersionKey /LANG=0 "FileDescription" "Suite DUO — installateur"')
    w('VIAddVersionKey /LANG=0 "FileVersion" "1.0.0"')
    w('VIAddVersionKey /LANG=0 "LegalCopyright" "GNU GPL v3"')
    w('!define MUI_ICON "suite.ico"')
    w('!define MUI_ABORTWARNING')
    w('!define MUI_COMPONENTSPAGE_SMALLDESC')
    w('!define MUI_LANGDLL_ALLLANGUAGES')
    w('!define MUI_WELCOMEPAGE_TITLE "Suite DUO"')
    w('!define MUI_WELCOMEPAGE_TEXT "$(I_WELCOME)$\\r$\\n$\\r$\\n' + vers.replace('"', "'") + '"')
    w('!insertmacro MUI_PAGE_WELCOME')
    w('!insertmacro MUI_PAGE_LICENSE "LICENSE.txt"')
    w('!define MUI_COMPONENTSPAGE_TEXT_TOP "$(I_COMP)"')
    w('!insertmacro MUI_PAGE_COMPONENTS')
    w('!insertmacro MUI_PAGE_INSTFILES')
    w('!define MUI_FINISHPAGE_TEXT "$(I_DONE)"')
    w('!define MUI_FINISHPAGE_LINK "deltapassion.github.io"')
    w('!define MUI_FINISHPAGE_LINK_LOCATION "https://deltapassion.github.io/"')
    w('!insertmacro MUI_PAGE_FINISH')
    for _, n in NSIS_LANG:
        w(f'!insertmacro MUI_LANGUAGE "{n}"')
    w('!insertmacro MUI_RESERVEFILE_LANGDLL')
    for code, n in NSIS_LANG:
        h = H[code]
        for key, val in [('I_WELCOME', h['i_welcome']), ('I_COMP', h['i_comp']), ('I_DONE', h['i_done']), ('I_INSTALLING', h['i_installing']),
                         ('FAM_ELEC', h['fam_elec']), ('FAM_DJ', h['fam_dj']), ('FAM_IA', h['fam_ia'])] + [('DESC_' + a['id'], h['d_' + a['id']]) for a in man]:
            w(f'LangString {key} ${{LANG_{n.upper()}}} {q(val)}')
    w('Function .onInit')
    w('  InitPluginsDir')
    w('  !insertmacro MUI_LANGDLL_DISPLAY')
    w('FunctionEnd')
    for fam, key in [('ia', 'FAM_IA'), ('elec', 'FAM_ELEC'), ('dj', 'FAM_DJ')]:
        apps = [a for a in man if a['fam'] == fam]
        if not apps:
            continue
        w(f'SectionGroup /e "$({key})"')
        for a in apps:
            k = kind(os.path.join(d, a['file']))
            print(f'  {a["name"]:<16} {a["ver"]:<10} installateur {k}', file=sys.stderr)
            w(f'Section {q(a["name"] + " " + a["ver"])} SEC_{a["id"]}')
            w('  SetOutPath "$PLUGINSDIR"')
            w('  SetCompress off')
            w(f'  File "/oname={a["id"]}-setup.exe" "{a["file"]}"')
            w('  SetCompress auto')
            w(f'  DetailPrint "$(I_INSTALLING) {a["name"]} {a["ver"]}…"')
            args = SILENT[k]
            w(f"  ExecWait '\"$PLUGINSDIR\\{a['id']}-setup.exe\"" + (' ' + args if args else '') + "' $0")
            w(f'  DetailPrint "{a["name"]} : $0"')
            w(f'  Delete "$PLUGINSDIR\\{a["id"]}-setup.exe"')
            w('SectionEnd')
        w('SectionGroupEnd')
    w('!insertmacro MUI_FUNCTION_DESCRIPTION_BEGIN')
    for a in man:
        w(f'  !insertmacro MUI_DESCRIPTION_TEXT ${{SEC_{a["id"]}}} $(DESC_{a["id"]})')
    w('!insertmacro MUI_FUNCTION_DESCRIPTION_END')
    open(os.path.join(d, 'suite.nsi'), 'w', encoding='utf-8-sig').write('\n'.join(L) + '\n')
    print(os.path.join(d, 'suite.nsi'), file=sys.stderr)


if __name__ == '__main__':
    main(sys.argv[1])
