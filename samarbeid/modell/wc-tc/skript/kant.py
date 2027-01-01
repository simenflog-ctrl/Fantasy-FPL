import sys, json, traceback, shutil, itertools, warnings
warnings.filterwarnings('ignore')
from pathlib import Path
W = Path('/Users/simenflogstad/Documents/GitHub/Fantasy-FPL/.claude/worktrees/agent-a771365e850923642')
sys.path[:0] = [str(W / 'samarbeid/motor'), str(W / 'samarbeid/motor/tester')]
import numpy as np
import syntetisk, kjor, chips, poeng
from motor import Motor
from test_wc import regnskap
from uke import les_csv, les_json
S = Path('/private/tmp/claude-501/s/661032352232/scratchpad/kant'); shutil.rmtree(S, ignore_errors=True)
st = dict(logg=lambda s: None)
def prov(navn, o, **bygg):
    w = S / navn.replace(' ', '_'); u = syntetisk.bygg(**bygg); syntetisk.skriv_uke(u, w)
    try:
        r = kjor.kjor(w, oppsett=dict(dict(maks_bytter=1, skadesim=dict(trekk=1, rater=[.05])), **o), **st)
    except Exception as e:
        print('%-46s %s: %s' % (navn, type(e).__name__, str(e)[:170])); return
    k, m = r['kontroll'], r['motor']; d = les_json(w / 'motor/planer.json')['felles']['chipdatoer']; rad = {x['alternativ']: x for x in r['felles']}
    verst = 0
    for n, p in r['planer'].items():
        if 'WC' not in p: p = dict(p, WC=None)
        tot, _ = regnskap(m, p, d[n]['BB'], d[n].get('TC'))
        verst = max(verst, *(abs(a - rad[n][s + '_horisont']) for a, s in zip(tot, ('codex', 'repo_hybrid'))))
    print('%-46s OK  felles %s  avvik %.1e  %s' % (navn, {c: k.get('felles_' + c) for c in chips.CHIPS}, verst, {n: tuple(d[n].get(c) for c in chips.CHIPS) for n in d}))
A = [6, 7, 8, 9]
prov('siste runde, alle fire', dict(runde=9, horisont_til=9, gratisbytter=2, chips={c: [9] for c in chips.CHIPS}), runde=9)
prov('to runder igjen, alle fire', dict(runde=8, horisont_til=9, gratisbytter=2, chips={c: [8, 9] for c in chips.CHIPS}), runde=8)
prov('bare WC naa', dict(runde=6, horisont_til=9, gratisbytter=5, chips=dict(WC=[6], FH=[], BB=[], TC=[]), ft_folsomhet=[4]))
prov('BB og WC bare naa', dict(runde=6, horisont_til=9, gratisbytter=1, chips=dict(WC=[6], FH=[], BB=[6], TC=[])))
prov('BB og TC bare i R8', dict(runde=6, horisont_til=9, gratisbytter=1, chips=dict(WC=[], FH=[], BB=[8], TC=[8])))
prov('alle i R8', dict(runde=6, horisont_til=9, gratisbytter=1, chips={c: [8] for c in chips.CHIPS}, fh_start=8))
prov('felles alle null', dict(runde=6, horisont_til=9, gratisbytter=1, chips={c: A for c in chips.CHIPS}, felles_chip={c: None for c in chips.CHIPS}))
prov('felles delvis', dict(runde=6, horisont_til=9, gratisbytter=1, chips={c: A for c in chips.CHIPS}, felles_chip={'WC': 8, 'BB': None, 'TC': 6}))
prov('felles TC ulovlig med WC', dict(runde=6, horisont_til=9, gratisbytter=1, chips={c: A for c in chips.CHIPS}, felles_chip={'WC': 8, 'TC': 8}))
prov('egne chips', dict(runde=6, horisont_til=9, gratisbytter=1, chips={c: A for c in chips.CHIPS},
     alternativer=[dict(navn='x1', ut=[3], inn=[4], chips={'BB': 6, 'TC': None}), dict(navn='x2', ut=[], inn=[], chips={'FH': 6, 'WC': 7}), dict(navn='x3', ut=[3, 28, 84], inn=[4, 74, 55], chips={'WC': 6, 'BB': 7})]))
prov('egen WC for dyr', dict(runde=6, horisont_til=9, gratisbytter=1, chips={c: A for c in chips.CHIPS}, alternativer=[dict(navn='x', ut=[16], inn=[1], chips={'WC': 6})]), bank=-20)
prov('TC som tall i stedet for liste', dict(runde=6, horisont_til=9, gratisbytter=1, chips=dict(TC=7)))
prov('WC i horisont forbi vinduet', dict(runde=6, horisont_til=20, gratisbytter=1, chips=dict(WC=[20])))
prov('bare TC, ingen BB/FH-noekler', dict(runde=6, horisont_til=9, gratisbytter=1, chips=dict(TC=[7])))
prov('runde 20 i vinduet', dict(runde=20, horisont_til=21, gratisbytter=2, chips={c: [20, 21] for c in chips.CHIPS}), runde=20, slutt=21, kommende={20: [(1, 2), (3, 4), (5, 6)], 21: [(2, 1), (4, 3), (6, 5)]})
