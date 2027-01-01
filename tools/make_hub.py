# Génère la page du portail DUO (index.html) : python3 tools/make_hub.py
import json, os, importlib.util
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, 'tools')
spec = importlib.util.spec_from_file_location('strings', os.path.join(TOOLS, 'strings.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
H = m.H
BASE = json.load(open(os.path.join(TOOLS, 'base.json'), encoding='utf-8'))
KEEP = ['dl', 'unsigned', 'k_h', 'k_btn', 'k_mail', 'foot', 'loc', 'd1', 'dn', 'dlFor', 'pick', 'mob', 'ok', 'allv', 'cached', 'counter_title', 'scroll', 'st1', 'st4']

# Les logiciels, dans l'ordre de l'anneau. video : identifiants YouTube par langue.
APPS = [
 {'id': 'ia', 'name': 'IA DUO', 'repo': 'IA-DUO', 'fam': 'ia', 'color': '#2ecc71', 'video': {}},
 {'id': 'cable', 'name': 'CÂBLE DUO', 'repo': 'CABLE-DUO', 'fam': 'elec', 'color': '#c87533', 'video': {}},
 {'id': 'lux', 'name': 'LUX DUO', 'repo': 'LUX-DUO', 'fam': 'elec', 'color': '#e0a100', 'video': {'fr': 'qN-FYihgXnk', 'en': 'qLAAUhhFQJk'}},
 {'id': 'grafcet', 'name': 'GRAFCET DUO', 'repo': 'GRAFCET-DUO', 'fam': 'elec', 'color': '#1f6feb', 'video': {'fr': '1c9ry7XGq6Q', 'en': 'XAFYucfxG_k'}},
 {'id': 'pdf', 'name': 'PDF DUO', 'repo': 'PDF-DUO', 'fam': 'elec', 'color': '#d62f2f', 'video': {'fr': 'OatcJE2GpC4', 'en': 'qOMJktpqROg', 'es': 'vnHaMbehKwI', 'pt': 'Qw_rL4B1X8k', 'de': 'KwNSbKjitwA', 'it': 'pnuw2y_WtdQ', 'el': 'Y7o87z3NJSM', 'zh': 'yVreVES9zY0', 'ru': 'El2x1I2sRRw', 'uk': 'jv1A-prtDYs', 'ar': 'kJA8bMN6Uuc'}},
 {'id': 'solar', 'name': 'Solar Duo', 'repo': 'Solar-Duo', 'fam': 'elec', 'color': '#f08c00', 'video': {'fr': '0DwFtQnNzbk', 'en': 'aGeFV34_Xz8'}},
 {'id': 'platine', 'name': 'Platine DUO', 'repo': 'Platine-Duo', 'fam': 'dj', 'color': '#7b2ff7', 'photo': True, 'credit': 'Nader Couri', 'video': {'fr': 'https://deltapassion.github.io/Platine-Duo/#video'}},
 {'id': 'timeline', 'name': 'TIMELINE DJ MIX', 'repo': 'Timeline-DJ-Mix', 'fam': 'dj', 'color': '#e5397f', 'video': {'fr': 'T9sFCirk3xE', 'en': 'opb0kQBPYgY'}},
]
for a in APPS:
    a['site'] = 'https://deltapassion.github.io/' + a['repo'] + '/'

D = {}
for l in H:
    D[l] = {k: BASE[l][k] for k in KEEP}
    D[l].update(H[l])
missing = {l: sorted(set(D['fr']) - set(D[l])) for l in D}
assert not any(missing.values()), missing

page = open(os.path.join(TOOLS, 'page.html'), encoding='utf-8').read()
css = open(os.path.join(TOOLS, 'base.css'), encoding='utf-8').read() + '\n' + open(os.path.join(TOOLS, 'hub.css'), encoding='utf-8').read()
js = open(os.path.join(TOOLS, 'hub.js'), encoding='utf-8').read()
dump = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
page = page.replace('/*__CSS__*/', css).replace('/*__D__*/', dump(D)).replace('/*__APPS__*/', dump(APPS)).replace('/*__JS__*/', js)
open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(page)
print('index.html', round(len(page.encode()) / 1024), 'Ko —', len(APPS), 'logiciels,', len(D), 'langues')
