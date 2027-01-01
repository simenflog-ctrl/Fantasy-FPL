"""Henter rundens data fra det offentlige FPL-API-et (steg 1). Få samtidige kall, tidsgrense og nye forsøk."""
import datetime
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

API = 'https://fantasy.premierleague.com/api/'
LAG, FORRIGE = 7089878, 18
UT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')


def hent(sti, fil):
    mal = os.path.join(UT, fil)
    for forsok in range(4):
        r = subprocess.run(['curl', '-sS', '-f', '--connect-timeout', '8', '-m', '25', '--compressed',
                            '-A', 'Mozilla/5.0', API + sti], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if r.returncode == 0:
            try:
                d = json.loads(r.stdout)
            except ValueError:
                d = None
            if d is not None:
                with open(mal, 'wb') as f:
                    f.write(r.stdout)
                return d
        time.sleep(1 + 2 * forsok)
    print('FEIL', sti, r.stderr.decode()[:100], flush=True)
    return None


os.makedirs(os.path.join(UT, 'element_summary'), exist_ok=True)
t = time.time()
faste = [('bootstrap-static/', 'bootstrap.json'), ('fixtures/', 'fixtures.json'),
         (f'entry/{LAG}/', 'entry.json'), (f'entry/{LAG}/history/', 'entry_history.json'),
         (f'entry/{LAG}/transfers/', 'transfers.json'),
         (f'entry/{LAG}/event/{FORRIGE}/picks/', f'picks_gw{FORRIGE}.json'),
         (f'event/{FORRIGE}/live/', f'live_gw{FORRIGE}.json')]
with ThreadPoolExecutor(6) as ex:
    svar = list(ex.map(lambda a: hent(*a), faste))
    if any(s is None for s in svar):
        sys.exit('Faste filer mangler')
    ider = [e['id'] for e in svar[0]['elements'] if e['minutes'] >= 300]
    es = list(ex.map(lambda i: hent(f'element-summary/{i}/', f'element_summary/{i}.json'), ider))
mangler = [i for i, s in zip(ider, es) if s is None]
with open(os.path.join(UT, 'fetched_at.txt'), 'w') as f:
    f.write(datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ') + '\n')
print(len(ider), 'spillere, mangler', mangler, round(time.time() - t), 's')
