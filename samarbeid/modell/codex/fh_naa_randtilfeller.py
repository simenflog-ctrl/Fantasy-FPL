"""Små syntetiske kontroller av urørt motor. Ingen store simuleringer."""
import copy
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE / 'motorkontroll-data/fh-naa'
os.environ['TMPDIR'] = str(OUT / 'tmp')
sys.path[:0] = [str(ROOT / 'samarbeid/motor'), str(ROOT / 'samarbeid/motor/tester')]
import numpy as np
import poeng
import kjor
import syntetisk
from motor import Motor
from test_fh_naa import BLANK_NAA


def league(blank=False):
    u = syntetisk.bygg(kommende=BLANK_NAA if blank else None)
    md, ret = poeng.lag_minutter(u)
    return u, md, ret


out = {}
# FH now is valuable, but the only legal BB date is now too. Dropping BB is
# supported by velg_bb/chipdatoer/F rows, yet the grid omits that FH branch.
u, md, ret = league(True)
pr = poeng.prognose(u, md, ret)
m = Motor(u, pr, ft=1, bb_runder=[6], fh_runder=[6], tmp=OUT / 'tmp')
r = m.standardanalyse(maks_bytter=0, logg=lambda s: None)
grid = m.rutenett_for({'A': u.ORIG})
frow = next(x for x in r['alternativer'] if x['alternativ'] == 'F_FH6')
out['only_bb_now'] = dict(grid=r['rutenett'], own_grid=grid, fh_beste=r['fh_beste'],
                          FH_now_blend=frow['blend_horisont'],
                          chipdatoer=m.chipdatoer({'A': u.ORIG, 'A_FH6': u.ORIG}, 6, None, r['fh_naa']))
assert not any(x['FH'] == 6 for x in r['rutenett'] + grid)
assert frow['FH'] == 6 and frow['BB'] == ''
assert frow['blend_horisont'] > max(x['blend'] for x in r['rutenett'])

# With no BB, FH-only-now works end to end at the standardanalyse layer.
m2 = Motor(u, pr, ft=1, bb_runder=[], fh_runder=[6], tmp=OUT / 'tmp')
r2 = m2.standardanalyse(maks_bytter=0, logg=lambda s: None)
assert r2['fh'] is None and r2['fh_beste'] == 6
out['only_fh_now_without_bb'] = dict(fh=r2['fh'], fh_beste=r2['fh_beste'], grid=r2['rutenett'])

# Probe a player available now, but overridden to no starts next round.
u, md, ret = league()
target = syntetisk.pid(1, 7)  # Non-owned midfielder.
assert target not in u.orig
md[target, 6] = (1., 90.)
md[target, 7] = (0., 0.)
pr = poeng.prognose(u, md, ret)
idx = u.ix[target]
assert idx not in pr.UI and pr.PP[idx, 0] > 0
# Make exclusion unmistakable; both runs use identical synthetic points.
pr.XP[idx, 0] = pr.REPO[idx, 0] = 100.
m = Motor(u, pr, ft=1, bb_runder=[], fh_runder=[6], tmp=OUT / 'tmp')
m.lag_maler()
p = m.bane(u.ORIG, fh=6, full=True)
pr2 = copy.deepcopy(pr)
pr2.UI = np.array(sorted(set(pr.UI) | {idx}), dtype=np.int64)
m2 = Motor(u, pr2, ft=1, bb_runder=[], fh_runder=[6], tmp=OUT / 'tmp')
m2.lag_maler()
p2 = m2.bane(u.ORIG, fh=6, full=True)
assert target not in p['rows'][0]['tropp'] and target in p2['rows'][0]['tropp']
out['next_round_filter'] = dict(id=target, current_start=md[target, 6][0], next_start=md[target, 7][0],
                               original_round_points=p['normal'][0], expanded_round_points=p2['normal'][0])

# Unequal sale and purchase values: inspect the actual state entering round 7.
u, md, ret = league()
u.SALES[u.ORIG] -= 3
u.budsjett = int(u.SALES[u.ORIG].sum() + u.bank)
pr = poeng.prognose(u, md, ret)
m = Motor(u, pr, ft=2, bb_runder=[], fh_runder=[6], tmp=OUT / 'tmp')
m.lag_maler()
captured = []
original = m.rullering
def inspect(g, s, sv, cash, ft, *args, **kwargs):
    if g == 7:
        captured.append(dict(tropp=s.copy(), salg=sv.copy(), bank=cash, ft=ft))
    return original(g, s, sv, cash, ft, *args, **kwargs)
m.rullering = inspect
p = m.bane(u.ORIG, fh=6, full=True)
assert len(captured) == 1
c = captured[0]
assert np.array_equal(c['tropp'], u.ORIG) and np.array_equal(c['salg'], u.SALES)
assert (c['bank'], c['ft']) == (u.bank, 2)
cost = sum(int(u.SALES[u.ix[i]]) for i in p['rows'][0]['tropp'])
assert cost <= u.budsjett
out['sale_discount_preserved'] = dict(all_sale_values_equal=True, all_original_ids_equal=True,
                                     bank=c['bank'] / 10, ft=c['ft'], fh_cost=cost / 10,
                                     budget=u.budsjett / 10)

# Positive remaining FT is accepted; no input field records already-made moves.
o = dict(runde=6, horisont_til=9, gratisbytter=2, chips={'BB': [], 'FH': [6, 8]})
kjor.kontroller_oppsett(o)
out['positive_ft_validation'] = dict(accepted=True, setup=o,
                                    note='No provenance check for squad at start of gameweek.')
(OUT / 'randtilfeller.json').write_text(json.dumps(out, ensure_ascii=False, indent=2))
print(json.dumps(out, ensure_ascii=False, indent=2))
