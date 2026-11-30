"""Følsomhetstest (Claude, 30. nov), ikke modellendring: tydelige skjevheter fra kalibrering/oversikt.md lagt additivt til
spillerpoengene, regnet på motorens eierbaner (motor/planer.json, felles planer, vekter med autobytter og kaptein).
Skjevheter (faktisk − forventet per spiller og runde, fem runder R8–R12): codex MID < 5,0 +0,63; MID 5,0–7,4 +0,44;
MID 7,5–9,9 −0,93; FWD 5,0–7,4 +0,70. repo_hybrid MID 7,5–9,9 −1,40. Prisklasse etter dagens pris. Kjør fra repoets rot.
"""
import json
import pandas as pd

R = 'samarbeid/gw13/'
sp = pd.read_csv(R + 'motor/spillerpoeng.csv')
pos, pris = dict(zip(sp.id, sp.pos)), dict(zip(sp.id, sp.pris))
X = {c: sp.pivot_table(index='id', columns='gw', values=c) for c in ['codex', 'repo_hybrid']}
BIAS = {'codex': {('MID', '<5.0'): .63, ('MID', '5.0-7.4'): .44, ('MID', '7.5-9.9'): -.93, ('FWD', '5.0-7.4'): .70},
        'repo_hybrid': {('MID', '7.5-9.9'): -1.40}}


def klasse(i):
    p = pris[i]
    return '<5.0' if p < 5 else '5.0-7.4' if p < 7.5 else '7.5-9.9' if p < 10 else '>=10'


P = json.load(open(R + 'motor/planer.json'))['felles']['planer']
res = {}
for k in ['A', 'B', 'C', 'Codex_Enkel_GW', 'Codex_Barnes', 'Selg_Odegaard', 'Claude_P']:
    res[k] = {}
    for c in ['codex', 'repo_hybrid']:
        nom = adj = 0.0
        for r in P[k]['rows']:
            for i, w in zip(r['tropp'], r['vekter']):
                x = X[c].at[i, r['gw']] if i in X[c].index else 0.0
                nom += w * x
                adj += w * (x + BIAS[c].get((pos[i], klasse(i)), 0.0))
            nom -= r['trekk']
            adj -= r['trekk']
        res[k][c] = (nom, adj)
a = res['A']
print('Mot A (R13-R19, felles FH18): nominell -> med skjevheter')
for k, v in res.items():
    print('%-16s codex %+.2f -> %+.2f | repo_hybrid %+.2f -> %+.2f' % (
        k, v['codex'][0] - a['codex'][0], v['codex'][1] - a['codex'][1],
        v['repo_hybrid'][0] - a['repo_hybrid'][0], v['repo_hybrid'][1] - a['repo_hybrid'][1]))
g, b = res['Codex_Enkel_GW'], res['Codex_Barnes']
print('Gibbs-White - Barnes: codex %+.2f -> %+.2f | repo_hybrid %+.2f -> %+.2f' % (
    g['codex'][0] - b['codex'][0], g['codex'][1] - b['codex'][1],
    g['repo_hybrid'][0] - b['repo_hybrid'][0], g['repo_hybrid'][1] - b['repo_hybrid'][1]))
print('Kontroll C nominell: %.2f / %.2f (motor/alternativer_felles.csv: 428.85 / 481.59)' % (res['C']['codex'][0], res['C']['repo_hybrid'][0]))
