"""Hvor god blir WC-troppen fra maler (MILP over alle runder fra w) + reparasjon + nabosøk, mot beste kjente?"""
import sys, time, json, pickle
sys.path.insert(0, '/Users/simenflogstad/Documents/GitHub/Fantasy-FPL/.claude/worktrees/agent-a771365e850923642/samarbeid/motor')
import numpy as np, poeng, pulp
from uke import Uke
from motor import Motor, INGEN
from lag import obj_batch, LUT, PERMS
S = '/private/tmp/claude-501/s/661032352232/scratchpad'
u = Uke.fra_mappe(S + '/proverun/gw20_proj', 20, 29, bank=19)
md, retur = poeng.lag_minutter(u)
pr = poeng.prognose(u, md, retur)
m = Motor(u, pr, ft=2, fh_runder=list(range(20, 30)), tmp=S)
AV = np.ones(u.N, bool)

def exact(ss, cols):
    return obj_batch(np.atleast_2d(ss), m.BLEND, m.PP, np.array(cols), INGEN, m.POS, LUT, PERMS)

def milp(cols, model=2, benk=(0., 0.), keep=(), sv=None, liquid=None, kand=None):
    sv = m.SALES if sv is None else sv; liquid = u.budsjett if liquid is None else liquid
    c0 = sorted(set(int(i) for i in m.UI) | set(keep) | set(int(i) for i in (kand if kand is not None else [])))
    pred = m.BLEND if model == 2 else m.M[model]
    P = pulp.LpProblem('wc', pulp.LpMaximize)
    x = pulp.LpVariable.dicts('s', c0, cat='Binary')
    for k, n in [(1, 2), (2, 5), (3, 5), (4, 3)]:
        P += pulp.lpSum(x[i] for i in c0 if m.POS[i] == k) == n
    for t in u.T:
        P += pulp.lpSum(x[i] for i in c0 if m.TEAM[i] == t) <= 3
    P += pulp.lpSum(int(sv[i]) * x[i] for i in c0) <= liquid
    for i in keep: P += x[i] == 1
    obj = []
    for t_ in cols:
        y = pulp.LpVariable.dicts('y%d' % t_, c0, 0, 1); c = pulp.LpVariable.dicts('c%d' % t_, c0, 0, 1)
        P += pulp.lpSum(y.values()) == 11; P += pulp.lpSum(c.values()) == 1
        for i in c0:
            P += y[i] <= x[i]; P += c[i] <= y[i]
        for k, lo, hi in [(1, 1, 1), (2, 3, 5), (3, 2, 5), (4, 1, 3)]:
            P += pulp.lpSum(y[i] for i in c0 if m.POS[i] == k) >= lo
            P += pulp.lpSum(y[i] for i in c0 if m.POS[i] == k) <= hi
        for i in c0:
            v = float(pred[i, t_]); b = benk[0] if m.POS[i] == 1 else benk[1]
            obj.append(v * (1 - b) * y[i] + v * c[i] + b * v * x[i])
    P += pulp.lpSum(obj)
    sol = pulp.PULP_CBC_CMD(msg=False, timeLimit=20, gapRel=.0001, threads=1); sol.tmpDir = S
    P.solve(sol)
    return m.ordered(i for i in c0 if x[i].value() and x[i].value() > .5)

def sok(seeds, cols, sv, liquid, runder=12, topp=5, par=True, verbose=False):
    ss = np.unique(np.array(seeds), axis=0)
    vv = exact(ss, cols); best = ss[vv.argmax()].copy(); value = vv.max(); start = value
    ps = m.pools(m.BLEND, cols, AV); nit = 0
    for _ in range(runder):
        nn = m.neighbors(best, ps, sv, liquid); nit += 1
        ap = m.approx(nn, m.BLEND, m.PP, cols)
        kort = nn[np.argsort(-ap)[:topp]]
        v1 = exact(kort, cols)
        if v1.max() > value + 1e-7:
            best = kort[v1.argmax()].copy(); value = v1.max(); continue
        if not par: break
        ekstra = [q for j in np.argsort(-ap)[:8] for q in m.neighbors(nn[j], ps, sv, liquid)]
        # også par som starter med å spare penger: de åtte billigste byttene med minst tap per krone
        ekstra = np.unique(np.array(ekstra), axis=0)
        ap = m.approx(ekstra, m.BLEND, m.PP, cols); kort = ekstra[np.argsort(-ap)[:topp]]
        v1 = exact(kort, cols)
        if v1.max() > value + 1e-7:
            best = kort[v1.argmax()].copy(); value = v1.max(); continue
        break
    return best, value, start, nit

B = [(0., 0.), (.03, .08), (.05, .15)]
res = []
for w in (20, 21, 23, 25, 27, 29):
    cols_alle = list(range(w - 20, 10))
    t = time.time(); maler = [milp(cols_alle, mo, b) for mo in (0, 1, 2) for b in B]; tm = time.time() - t
    for f in (None, w + 1 if w < 29 else None, 28 if w < 28 else None):
        cols = [c for c in cols_alle if f is None or c != f - 20]
        if f is not None or True:
            direkte = [milp(cols, mo, b) for mo in (0, 1, 2) for b in B + [(.1, .25)]]
            bk, bv, _, _ = sok(direkte, cols, m.SALES, u.budsjett, runder=30, topp=25)
            t = time.time(); a, av, st, nit = sok([u.ORIG] + maler, cols, m.SALES, u.budsjett, par=False); t1 = time.time() - t
            t = time.time(); a2, av2, st2, nit2 = sok([u.ORIG] + maler, cols, m.SALES, u.budsjett, par=True); t2 = time.time() - t
            t = time.time(); a3, av3, st3, nit3 = sok([u.ORIG] + maler[6:], cols, m.SALES, u.budsjett, par=True); t3 = time.time() - t
            m.FH = f
            gml = m.ny_tropp(w, u.ORIG, m.SALES, 19, m.BLEND, m.PP, AV, fh=False)
            print('WC%d FH %s beste kjente %.3f | maler %.3f enkelt %.3f (%.2fs) par %.3f (%.2fs, %d it) | bare blanding-maler %.3f (%.2fs) | gammel gren %.3f' % (
                w, f, bv, st, av, t1, av2, t2, nit2, av3, t3, exact(gml, cols)[0]), 'maletid %.1f' % tm, flush=True)
