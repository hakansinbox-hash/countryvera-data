"""CountryVera weekly data check (runs on GitHub Actions every Monday).

Reads World Bank indicators again. A changed value is held for 7 days (D67):
it is published only if the World Bank still shows the same value a week later.
Big jumps in population or area are never published automatically; they are
listed in v3/report.md for a person to check. Nothing personal is involved.
"""
import datetime, hashlib, json, os, sys, time, urllib.request

# v3 serves build 3; v4 serves build 4 and later (run once per folder).
ROOT = os.path.join(os.path.dirname(__file__), '..', os.environ.get('CV_DIR', 'v4'))
SHARED = os.path.join(os.path.dirname(__file__), '..', 'v3')
TODAY = datetime.date.today().isoformat()
HOLD_DAYS = 7
IND = {'pop': 'SP.POP.TOTL', 'popgrow': 'SP.POP.GROW', 'density': 'EN.POP.DNST', 'urban': 'SP.URB.TOTL.IN.ZS', 'lifeexp': 'SP.DYN.LE00.IN',
       'fertility': 'SP.DYN.TFRT.IN', 'age014': 'SP.POP.0014.TO.ZS', 'age1564': 'SP.POP.1564.TO.ZS', 'age65': 'SP.POP.65UP.TO.ZS',
       'literacy': 'SE.ADT.LITR.ZS', 'gdp': 'NY.GDP.MKTP.CD', 'gdppc': 'NY.GDP.PCAP.CD', 'gdppcppp': 'NY.GDP.PCAP.PP.CD',
       'gdpgrow': 'NY.GDP.MKTP.KD.ZG', 'inflation': 'FP.CPI.TOTL.ZG', 'unemp': 'SL.UEM.TOTL.ZS', 'gini': 'SI.POV.GINI',
       'exports': 'NE.EXP.GNFS.ZS', 'imports': 'NE.IMP.GNFS.ZS', 'fx': 'PA.NUS.FCRF', 'area': 'AG.SRF.TOTL.K2', 'land': 'AG.LND.TOTL.K2',
       'forest': 'AG.LND.FRST.ZS', 'agri': 'AG.LND.AGRI.ZS', 'female': 'SP.POP.TOTL.FE.ZS'}
CAREFUL = {'pop': 0.15, 'area': 0.05, 'land': 0.05}


def get(u):
    for k in range(4):
        try:
            req = urllib.request.Request(u, headers={'User-Agent': 'CountryVera data check by HKThings (hkthings.app@gmail.com)'})
            return json.load(urllib.request.urlopen(req, timeout=90))
        except Exception as e:
            print('retry', u, e)
            time.sleep(5 * (k + 1))
    raise SystemExit('World Bank not reachable; nothing changed.')


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def manifest(version):
    files = [{'name': 'countries.json', 'sha256': sha(f'{ROOT}/countries.json'), 'size': os.path.getsize(f'{ROOT}/countries.json')}]
    extras = [{'name': 'extras/bluemarble.jpg', 'sha256': sha(f'{SHARED}/extras/bluemarble.jpg'), 'size': os.path.getsize(f'{SHARED}/extras/bluemarble.jpg'),
               'source': 'NASA Blue Marble Next Generation via NASA GIBS (public domain)'}]
    m = {'version': version, 'schema': 2, 'files': files, 'extras': extras,
         'borders10m': {'path': 'borders10m/{CC}.json', 'source': 'Natural Earth 1:10m admin 0 (public domain)', 'count': len(os.listdir(f'{SHARED}/borders10m'))},
         'languagePacks': [], 'holdDays': HOLD_DAYS}
    json.dump(m, open(f'{ROOT}/manifest.json', 'w'), indent=1)


def main():
    data = json.load(open(f'{ROOT}/countries.json'))
    pend_path = f'{ROOT}/pending.json'
    pending = json.load(open(pend_path)) if os.path.exists(pend_path) else {}
    new, meta = {}, {}
    for k, code in IND.items():
        d = get(f'https://api.worldbank.org/v2/country/all/indicator/{code}?format=json&mrnev=1&per_page=500')
        for r in d[1] or []:
            if r['value'] is not None:
                new.setdefault(r['countryiso3code'], {})[k] = {'v': r['value'], 'y': r['date']}
        meta[k] = d[0].get('lastupdated')
    applied, held, check = [], [], []
    seen = set()
    for c in data['countries']:
        wb = c.setdefault('wb', {})
        for k, nv in new.get(c['a3'], {}).items():
            key = f"{c['id']}.{k}"
            ov = wb.get(k)
            if ov == nv:
                continue
            seen.add(key)
            p = pending.get(key)
            if p is None or p['value'] != nv:
                pending[key] = {'value': nv, 'old': ov, 'first': TODAY}
                held.append(key)
                continue
            jump = ov and isinstance(ov.get('v'), (int, float)) and ov['v'] and abs(nv['v'] - ov['v']) / abs(ov['v']) > CAREFUL.get(k, 9e9)
            if jump:
                check.append(f"{key}: {ov['v']} ({ov['y']}) -> {nv['v']} ({nv['y']})")
                continue
            if (datetime.date.fromisoformat(TODAY) - datetime.date.fromisoformat(p['first'])).days >= HOLD_DAYS:
                wb[k] = nv
                applied.append(key)
                del pending[key]
            else:
                held.append(key)
    for key in list(pending):
        if key not in seen:
            del pending[key]
    for k, v in meta.items():
        if k in data['meta'].get('wb', {}) and v:
            data['meta']['wb'][k]['lastupdated'] = v
    json.dump(pending, open(pend_path, 'w'), indent=0, sort_keys=True)
    if applied:
        data['meta']['built'] = TODAY
        json.dump(data, open(f'{ROOT}/countries.json', 'w'), ensure_ascii=False, separators=(',', ':'))
        manifest(TODAY)
    elif not os.path.exists(f'{ROOT}/manifest.json'):
        manifest(data['meta']['built'])
    with open(f'{ROOT}/report.md', 'w') as f:
        f.write(f'# Weekly data check {TODAY}\n\nPublished after the {HOLD_DAYS}-day hold: {len(applied)}\n\nWaiting in the hold: {len(held)}\n\n')
        f.write('Needs a person to check (big jump, not published):\n' + ''.join(f'- {x}\n' for x in check) if check else 'Nothing needs a person to check.\n')
    print('applied', len(applied), 'held', len(held), 'check', len(check))


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'manifest':
        manifest(json.load(open(f'{ROOT}/countries.json'))['meta']['built'])
    else:
        main()
