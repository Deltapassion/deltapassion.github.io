#!/usr/bin/env python3
"""Suite DUO : lit la dernière version de chaque logiciel sur GitHub et télécharge ses fichiers.

  fetch.py check                 -> compare avec la dernière release de la suite (sorties GitHub Actions)
  fetch.py download <cible> <dossier>
       cibles : win, mac-arm, mac-x64, linux-x64, linux-arm64
       écrit <dossier>/manifest.json : [{id, name, ver, tag, fam, file}]
"""
import json, os, re, sys, time, datetime, urllib.request, urllib.error

APPS = [  # ordre d'installation et d'affichage
    {'id': 'ia', 'name': 'IA DUO', 'repo': 'IA-DUO', 'fam': 'ia'},
    {'id': 'cable', 'name': 'CÂBLE DUO', 'repo': 'CABLE-DUO', 'fam': 'elec'},
    {'id': 'lux', 'name': 'LUX DUO', 'repo': 'LUX-DUO', 'fam': 'elec'},
    {'id': 'grafcet', 'name': 'GRAFCET DUO', 'repo': 'GRAFCET-DUO', 'fam': 'elec'},
    {'id': 'pdf', 'name': 'PDF DUO', 'repo': 'PDF-DUO', 'fam': 'elec'},
    {'id': 'solar', 'name': 'Solar Duo', 'repo': 'Solar-Duo', 'fam': 'elec'},
    {'id': 'platine', 'name': 'Platine DUO', 'repo': 'Platine-Duo', 'fam': 'dj'},
    {'id': 'timeline', 'name': 'TIMELINE DJ MIX', 'repo': 'Timeline-DJ-Mix', 'fam': 'dj'},
]
OWNER = 'Deltapassion'
TOKEN = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN') or ''


def http(url, accept='application/vnd.github+json', tries=4):
    for k in range(tries):
        req = urllib.request.Request(url, headers={'Accept': accept, 'User-Agent': 'suite-duo'})
        if TOKEN and 'api.github.com' in url:
            req.add_header('Authorization', 'Bearer ' + TOKEN)
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if k == tries - 1:
                raise
        except Exception:
            if k == tries - 1:
                raise
        time.sleep(3 * (k + 1))


def latest_release(repo):
    data = http(f'https://api.github.com/repos/{OWNER}/{repo}/releases?per_page=30')
    rels = [r for r in json.loads(data or b'[]') if not r.get('draft')]
    rels.sort(key=lambda r: r.get('published_at') or '', reverse=True)
    rels = [r for r in rels if not r.get('prerelease')] or rels
    # la plus récente dont tous les fichiers sont prêts : une release en cours de compilation est laissée pour le prochain passage
    ready = [r for r in rels if {'win', 'mac-arm', 'mac-x64', 'linux-x64'} <= set(pick(r.get('assets') or []))]
    return (ready or rels or [None])[0]


def version_of(rel):
    t = str(rel.get('tag_name') or rel.get('name') or '')
    return re.sub(r'^(version[_ -]?|v)', '', t, flags=re.I).replace('_', '.')


def pick(assets):
    """Choisit, pour chaque système, le meilleur fichier de la release (même logique que la page du portail)."""
    best, score = {}, {}

    def put(k, a, s):
        if k not in score or s > score[k]:
            best[k], score[k] = a, s
    for a in assets:
        n = a['name'].lower()
        if re.search(r'sha256|\.blockmap$|\.yml$|\.txt$|\.sig$', n):
            continue
        mac = bool(re.search(r'mac|osx|darwin|\.dmg$', n))
        arm = bool(re.search(r'arm64|aarch64|applesilicon|apple-silicon', n))
        x64 = bool(re.search(r'x64|x86_64|amd64|intel', n))
        if n.endswith('.exe') and not mac:
            put('win', a, 3 if re.search(r'setup|install', n) else 1)   # l'installateur avant le portable
        elif mac and re.search(r'\.(zip|dmg)$', n):
            s = 2 if n.endswith('.zip') else 1                           # zip : plus simple à décompresser
            if arm or not x64:
                put('mac-arm', a, s)
            if x64 or not arm:
                put('mac-x64', a, s)
        elif n.endswith('.appimage'):
            put('linux-arm64' if arm else 'linux-x64', a, 2)
    return best


def versions():
    out = {}
    for app in APPS:
        rel = latest_release(app['repo'])
        if not rel:
            print(f'  ! {app["name"]} : aucune release', file=sys.stderr)
            continue
        files = pick(rel.get('assets') or [])
        out[app['id']] = {'name': app['name'], 'repo': app['repo'], 'fam': app['fam'], 'tag': rel['tag_name'],
                          'ver': version_of(rel), 'targets': sorted(files),
                          'files': {k: {'name': v['name'], 'url': v['browser_download_url'], 'size': v.get('size', 0)} for k, v in files.items()}}
        print(f'  {app["name"]:<16} {out[app["id"]]["ver"]:<10} {", ".join(sorted(files))}', file=sys.stderr)
    return out


def output(**kv):
    path = os.environ.get('GITHUB_OUTPUT')
    for k, v in kv.items():
        print(f'{k}={v}')
        if path:
            with open(path, 'a') as f:
                f.write(f'{k}={v}\n')


NAMES = {'win': 'Windows', 'mac-arm': 'Mac Apple Silicon', 'mac-x64': 'Mac Intel', 'linux-x64': 'Linux', 'linux-arm64': 'Raspberry Pi'}


def notes(cur, tag):
    lines = [f'# Suite DUO {tag.replace("suite-", "")}', '',
             'Un seul installateur pour les logiciels libres DUO de Jacques Branas : cochez ceux que vous voulez installer.',
             'One installer for the DUO free software by Jacques Branas: tick the programs you want to install.', '',
             '| Logiciel | Version | Windows | Mac Apple Silicon | Mac Intel | Linux | Raspberry Pi |', '|---|---|---|---|---|---|---|']
    for app in APPS:
        v = cur.get(app['id'])
        if not v:
            continue
        cells = ['✔' if t in v['targets'] else '—' for t in ['win', 'mac-arm', 'mac-x64', 'linux-x64', 'linux-arm64']]
        lines.append(f'| {app["name"]} | {v["ver"]} | ' + ' | '.join(cells) + ' |')
    lines += ['', '**Fichiers** : `Suite-DUO-Windows-Setup.exe` · `Suite-DUO-macOS-AppleSilicon.pkg` · `Suite-DUO-macOS-Intel.pkg` · '
              '`Suite-DUO-Linux-x64.run` · `Suite-DUO-Linux-arm64.run` (Raspberry Pi).', '',
              'Linux : `chmod +x Suite-DUO-Linux-x64.run` puis `./Suite-DUO-Linux-x64.run`.',
              'Mac : installateur non signé par Apple. S’il est bloqué : Réglages Système → Confidentialité et sécurité → Ouvrir quand même.',
              'Les fichiers Mac sont ajoutés un peu après les autres.', '',
              'Licence GNU GPL v3 — https://deltapassion.github.io/']
    return '\n'.join(lines) + '\n'


def check():
    cur = versions()
    json.dump(cur, open('versions.json', 'w'), ensure_ascii=False, indent=1)
    repo = os.environ.get('GITHUB_REPOSITORY', f'{OWNER}/deltapassion.github.io')
    prev, old = {}, None
    rel = http(f'https://api.github.com/repos/{repo}/releases/latest')
    if rel:
        rel = json.loads(rel)
        asset = next((a for a in rel.get('assets', []) if a['name'] == 'versions.json'), None)
        if asset:
            prev = json.loads(http(asset['browser_download_url'], accept='application/octet-stream') or b'{}')
        old = rel.get('tag_name')
    key = lambda d: {k: (v.get('tag'), v.get('targets')) for k, v in d.items()}
    changed = key(cur) != key(prev)
    force = os.environ.get('FORCE', '').lower() in ('1', 'true', 'yes')
    day = datetime.datetime.utcnow().strftime('%Y.%m.%d')
    tag, n = f'suite-{day}', 2
    while http(f'https://api.github.com/repos/{repo}/releases/tags/{tag}'):
        tag, n = f'suite-{day}-{n}', n + 1
    open('notes.md', 'w').write(notes(cur, tag))
    print(f'dernière suite : {old} — changement : {changed} — forcé : {force}', file=sys.stderr)
    output(build='true' if (changed or force) else 'false', tag=tag)


def download(target, outdir):
    os.makedirs(outdir, exist_ok=True)
    cur = versions()
    manifest = []
    for app in APPS:
        v = cur.get(app['id'])
        if not v or target not in v['files']:
            continue
        f = v['files'][target]
        ext = re.search(r'(\.tar\.gz|\.[A-Za-z0-9]+)$', f['name']).group(1).lower()
        dest = os.path.join(outdir, app['id'] + ext)
        print(f'  ↓ {f["name"]} ({round(f["size"] / 1e6)} Mo)', file=sys.stderr)
        data = http(f['url'], accept='application/octet-stream')
        if not data:
            print(f'  ! téléchargement impossible : {f["url"]}', file=sys.stderr)
            continue
        open(dest, 'wb').write(data)
        manifest.append({'id': app['id'], 'name': app['name'], 'ver': v['ver'], 'tag': v['tag'], 'fam': app['fam'], 'file': os.path.basename(dest), 'source': f['name']})
    json.dump(manifest, open(os.path.join(outdir, 'manifest.json'), 'w'), ensure_ascii=False, indent=1)
    print(f'{len(manifest)} logiciels pour {NAMES[target]}', file=sys.stderr)
    if not manifest:
        sys.exit(1)


if __name__ == '__main__':
    if len(sys.argv) >= 2 and sys.argv[1] == 'check':
        check()
    elif len(sys.argv) == 4 and sys.argv[1] == 'download':
        download(sys.argv[2], sys.argv[3])
    else:
        print(__doc__)
        sys.exit(2)
