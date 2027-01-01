import sys, json, pickle
sys.path.insert(0, '/Users/simenflogstad/Documents/GitHub/Fantasy-FPL/.claude/worktrees/agent-a771365e850923642/samarbeid/motor')
import numpy as np, poeng
from uke import Uke
from motor import Motor
from lag import obj_batch, LUT, PERMS
S = '/private/tmp/claude-501/s/661032352232/scratchpad'
u = Uke.fra_mappe(S + '/proverun/gw20_proj', 20, 29, bank=19)
md, r = poeng.lag_minutter(u); pr = poeng.prognose(u, md, r)
A = list(range(20, 30))
m = Motor(u, pr, ft=2, bb_runder=A, fh_runder=A, fh_start=21, wc_runder=A, tc_runder=A, behold=[15], tmp=S)
print([(e['id'], e['web_name'], u.T[e['team']], e['now_cost']) for e in u.b['elements'] if 'Jackson' in e['web_name']])
C = m.tropp_etter([4, 368], [next(e['id'] for e in u.b['elements'] if e['web_name'] == 'Van Hecke'), next(e['id'] for e in u.b['elements'] if e['web_name'] == 'B.Fernandes')])
m.lag_maler()
N = lambda ids: ', '.join(u.E[i]['web_name'] for i in ids)
for fh in (21, 26):
    ref = m.bane(C, fh=fh)
    rn = np.array([m.bland(np.array(x)) for x in ref['normal']])
    print('\nFH', fh, 'uten WC', round(rn.sum(), 2), [round(x, 1) for x in rn], 'FT', [q['FT_for'] for q in ref['rows']])
    print('   bytter', [(q['gw'], N(q['ut']), '->', N(q['inn'])) for q in ref['rows'][1:] if q['inn'] and q['chip'] != 'FH'])
    for wc in (21, 22, 23, 24, 25, 27):
        if wc == fh: continue
        p = m.bane(C, fh=fh, wc=wc); v = np.array([m.bland(np.array(x)) for x in p['normal']])
        print('WC', wc, round(v.sum() - rn.sum(), 2), 'per runde', [round(x, 1) for x in v - rn], 'FT', [q['FT_for'] for q in p['rows']])
        print('   bytter', [(q['gw'], q['chip'], N(q['ut']), '->', N(q['inn'])) for q in p['rows'][1:] if q['inn'] and q['chip'] != 'FH'])
