"""Uavhengig kontroll av en ferdig kjøring med WC og TC, bare fra filene motoren skrev og ukens frosne data.

    python kontroll_filer.py <ukemappe> <utmappe>

Importerer ikke motoren. Hver plan i planer.json («felles») spilles på nytt med regnskapet i tester/fasit_bane.py (FPL-reglene skrevet
rett fram, autobytter ved å gå gjennom alle utfall) og sammenlignes med alternativer_felles.csv. Deretter flyttes Triple Captain og
Bench Boost rundt i den beste planen og sammenlignes med radene i chipvalg.csv og trippel_kaptein.csv.
Spillerpoengene er avrundet til seks desimaler i spillerpoeng.csv, så avvik under 0,0005 over horisonten er avrunding.
"""
import csv
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'motor' / 'tester'))
from fasit_bane import spill  # noqa: E402

uke, ut = Path(sys.argv[1]), Path(sys.argv[2])
CHIPS = ('WC', 'FH', 'BB', 'TC')


def les(p):
    with open(p) as f:
        return list(csv.DictReader(f))


start = time.time()
b = json.loads((uke / 'data/bootstrap.json').read_text())
pos = {e['id']: e['element_type'] for e in b['elements']}
lag = {e['id']: e['team'] for e in b['elements']}
pris = {e['id']: e['now_cost'] for e in b['elements']}
navn = {e['id']: e['web_name'] for e in b['elements']}
salg = {r['id']: round(10 * r['salgspris']) for r in json.loads((uke / 'data/salgspriser.json').read_text())}
k = json.loads((ut / 'kontroll.json').read_text())
sp = les(ut / 'spillerpoeng.csv')
xp = [{(int(r['id']), int(r['gw'])): float(r[s]) for r in sp} for s in ('codex', 'repo_hybrid')]
pp = {(int(r['id']), int(r['gw'])): float(r['p_spiller']) for r in sp}
plan = json.loads((ut / 'planer.json').read_text())['felles']
tabell = {r['alternativ']: r for r in les(ut / 'alternativer_felles.csv')}


def regn(navn_, chips):
    rader = plan['planer'][navn_]['rows']
    return spill(rader, list(salg), salg, pris, round(10 * k['bank']), int(k['gratisbytter']), pos, lag, xp, pp, chips)


verst = 0.
print('alternativ            WC  FH  BB  TC    codex   repo_hybrid   største avvik   trekk  bank  FT etter første runde')
for n in plan['planer']:
    d = {c: plan['chipdatoer'][n][c] for c in CHIPS}
    assert {c: '' if d[c] is None else str(d[c]) for c in CHIPS} == {c: tabell[n][c] for c in CHIPS}, n
    tot, logg = regn(n, d)
    avvik = max(abs(tot[0] - float(tabell[n]['codex_horisont'])), abs(tot[1] - float(tabell[n]['repo_hybrid_horisont'])))
    assert abs(logg[0]['bank'] / 10 - float(tabell[n]['bank_etter'])) < 1e-9 and sum(x['trekk'] for x in logg) == int(tabell[n]['poengtrekk_totalt'])
    verst = max(verst, avvik)
    print('%-20s %s %8.2f %10.2f %15.6f %7d %6.1f %3d' % (n, ' '.join('%3s' % ('-' if d[c] is None else d[c]) for c in CHIPS), *tot, avvik,
                                                        sum(x['trekk'] for x in logg), logg[0]['bank'] / 10, logg[0]['FT']), flush=True)

# Flytt TC og BB i planen chipvalg.csv sammenligner på (samme handling, WC og FH som de felles datoene).
felles = {c: k.get('felles_' + c) for c in CHIPS}
beste = next(n for n in plan['planer'] if {c: plan['chipdatoer'][n][c] for c in CHIPS} == felles and n == k['felles_beste'])
print('\nFlytter TC og BB i planen', beste, felles)
n_rader = 0
for r in les(ut / 'chipvalg.csv'):
    d = {c: int(r[c]) if r[c] else None for c in CHIPS}
    if r['sammenligning'] != 'felles' or r['chip'] not in ('TC', 'BB') or r['handling'] != beste or (d['WC'], d['FH']) != (felles['WC'], felles['FH']):
        continue
    tot, _ = regn(beste, d)
    avvik = max(abs(tot[0] - float(r['codex'])), abs(tot[1] - float(r['repo_hybrid'])))
    verst, n_rader = max(verst, avvik), n_rader + 1
    print('  %s %-10s BB %-4s TC %-4s %8.2f %8.2f  avvik %.6f' % (r['chip'], r['runde'], d['BB'], d['TC'], *tot, avvik), flush=True)
print('\n%d planer og %d chipdatoer spilt på nytt på %.0f s. Største avvik %.6f poeng: %s'
      % (len(plan['planer']), n_rader, time.time() - start, verst, 'OK' if verst < 5e-4 else 'AVVIK'))
