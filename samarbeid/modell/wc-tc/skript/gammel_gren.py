"""Den gamle wildcard-grenen (`ny_tropp(fh=False)`) mot heltallsforslag, som fast tropp med eksakte autobytter. Kjøres mot motoren fra
fa8168b (`git archive fa8168b samarbeid/motor`), der grenen fortsatt finnes."""
import sys, time, json
sys.path.insert(0, '/private/tmp/claude-501/s/661032352232/scratchpad/motor_main/samarbeid/motor')
import numpy as np, poeng, pulp
from uke import Uke
from motor import Motor, INGEN
from lag import obj_batch, LUT, PERMS
S = '/private/tmp/claude-501/s/661032352232/scratchpad'
u = Uke.fra_mappe(S + '/proverun/gw20_proj', 20, 29, bank=19)
md, retur = poeng.lag_minutter(u)
pr = poeng.prognose(u, md, retur)
m = Motor(u, pr, ft=2, fh_runder=list(range(20, 30)), tmp=S)
m.lag_maler()

def statisk(s, runder):
    return obj_batch(np.atleast_2d(s), m.BLEND, m.PP, np.array([g - 20 for g in runder]), INGEN, m.POS, LUT, PERMS)

def milp(runder, model=2, benk=(0., 0.), keep=(), budsjett=None, rel=True):
    """fri tropp, benkevekt (keeper, ute); y og c kontinuerlige"""
    c0 = list(m.UI); c0 = sorted(set(c0) | set(keep)); 
    pred = m.BLEND if model == 2 else m.M[model]
    P = pulp.LpProblem('wc', pulp.LpMaximize)
    x = pulp.LpVariable.dicts('s', c0, cat='Binary')
    for k, n in [(1, 2), (2, 5), (3, 5), (4, 3)]:
        P += pulp.lpSum(x[i] for i in c0 if m.POS[i] == k) == n
    for t in u.T:
        P += pulp.lpSum(x[i] for i in c0 if m.TEAM[i] == t) <= 3
    P += pulp.lpSum(int(m.SALES[i]) * x[i] for i in c0) <= (budsjett or u.budsjett)
    for i in keep: P += x[i] == 1
    obj = []
    for g in runder:
        cat = 'Continuous' if rel else 'Binary'
        y = pulp.LpVariable.dicts('y%d' % g, c0, 0, 1, cat=cat)
        c = pulp.LpVariable.dicts('c%d' % g, c0, 0, 1, cat=cat)
        P += pulp.lpSum(y.values()) == 11
        P += pulp.lpSum(c.values()) == 1
        for i in c0:
            P += y[i] <= x[i]; P += c[i] <= y[i]
        for k, lo, hi in [(1, 1, 1), (2, 3, 5), (3, 2, 5), (4, 1, 3)]:
            P += pulp.lpSum(y[i] for i in c0 if m.POS[i] == k) >= lo
            P += pulp.lpSum(y[i] for i in c0 if m.POS[i] == k) <= hi
        for i in c0:
            v = float(pred[i, g - 20]); b = benk[0] if m.POS[i] == 1 else benk[1]
            obj.append(v * (y[i] + c[i]) + b * v * (x[i] - y[i]))
    P += pulp.lpSum(obj)
    sol = pulp.PULP_CBC_CMD(msg=False, timeLimit=20, gapRel=.0001, threads=1); sol.tmpDir = S
    P.solve(sol)
    return m.ordered(i for i in c0 if x[i].value() and x[i].value() > .5)

for w in (20, 23, 27):
    runder = [g for g in range(w, 30)]
    print('=== WC', w, 'runder', len(runder), ' dagens tropp statisk', round(statisk(u.ORIG, runder)[0], 2))
    m.FH = None
    t = time.time()
    a = m.ny_tropp(w, u.ORIG, m.SALES, 19, m.BLEND, m.PP, np.ones(u.N, bool) & True, fh=False)
    print('ny_tropp som den er', round(statisk(a, runder)[0], 3), round(time.time() - t, 2), 's', u.navn(a))
    beste = {}
    for model in (0, 1, 2):
        for benk in [(0., 0.), (.03, .08), (.05, .15), (.05, .25)]:
            t = time.time(); s = milp(runder, model, benk); dt = time.time() - t
            v = statisk(s, runder)[0]; beste[v] = s
            print('  MILP model', model, 'benk', benk, round(v, 3), round(dt, 1), 's', 'pris', m.SALES[s].sum())
    print('beste MILP', round(max(beste), 3), u.navn(beste[max(beste)]))
