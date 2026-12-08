"""Prøvekjøring A mot den offisielle R13-kjøringen: alt som ikke er Free Hit nå (R13), skal være likt."""
import csv
import json
import sys
from pathlib import Path

ny, gammel = Path(sys.argv[1]), Path(sys.argv[2])
NAA = 'A_FH13'


def les(p):
    with p.open() as f:
        return list(csv.DictReader(f))


def er_ny(fn, r):
    """Rader som bare finnes fordi R13 står i chips FH."""
    if r.get('alternativ') in (NAA, 'F_FH13'):
        return True
    return fn == 'chiprutenett.csv' and r['FH'] == '13'


ok = True
for fn in ['spillerpoeng.csv', 'minutter.csv', 'lagstyrke.csv', 'byttesok.csv', 'chiprutenett.csv', 'alternativer.csv',
           'alternativer_felles.csv', 'chiprutenett_egne.csv', 'ft_folsomhet.csv', 'kapteiner.csv', 'skadesim.csv',
           'parvise.csv', 'skadetrekk.csv']:
    a, b = les(ny / fn), les(gammel / fn)
    nye = [r for r in a if er_ny(fn, r)]
    rest = [r for r in a if not er_ny(fn, r)]
    lik = rest == b
    ok &= lik
    print('%-26s %s  (%d rader som før, %d nye)' % (fn, 'LIK' if lik else 'ULIK', len(rest), len(nye)))
    if not lik:
        for x, y in zip(rest, b):
            if x != y:
                print('   første avvik:', {k: (x[k], y.get(k)) for k in x if x[k] != y.get(k)})
                break
pa, pb = json.loads((ny / 'planer.json').read_text()), json.loads((gammel / 'planer.json').read_text())
lik = pa['hoved'] == pb['hoved'] and all(pa['felles']['planer'][k] == v for k, v in pb['felles']['planer'].items())
lik &= all(pa['FH_planer'][k] == v for k, v in pb['FH_planer'].items())
ok &= lik
print('planer.json (hoved, felles, FH_planer) ', 'LIK' if lik else 'ULIK')
ka, kb = json.loads((ny / 'kontroll.json').read_text()), json.loads((gammel / 'kontroll.json').read_text())
for k in ['status', 'valg', 'BB', 'FH', 'felles_BB', 'felles_FH', 'kjopsunivers', 'inndata_sha256', 'maks_avvik_gjenregning']:
    print('kontroll %-24s ny=%s gammel=%s' % (k, ka.get(k), kb.get(k)))
print('kontroll FH_rutenett_beste', ka.get('FH_rutenett_beste'), ' FH_naa', ka.get('FH_naa'), ' sekunder', ka.get('sekunder'),
      'mot', kb.get('sekunder'))
print('ALT ANNET LIKT' if ok else 'AVVIK FUNNET')
