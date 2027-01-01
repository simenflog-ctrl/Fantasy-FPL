"""Fordelen «WC nå» får av å rangere flere tropper på hele banen, mot samme bygger som «WC senere» bruker."""
import sys
sys.path.insert(0, '/Users/simenflogstad/Documents/GitHub/Fantasy-FPL/.claude/worktrees/agent-a771365e850923642/samarbeid/motor')
import numpy as np, poeng, chips
from types import SimpleNamespace
from uke import Uke
from motor import Motor
S = '/private/tmp/claude-501/s/661032352232/scratchpad'
u = Uke.fra_mappe(S + '/proverun/gw20_proj', 20, 29, bank=19)
md, r = poeng.lag_minutter(u); pr = poeng.prognose(u, md, r); A = list(range(20, 30)); rng = np.random.RandomState(11)
ut = []
for forst in range(6):
    q = SimpleNamespace(**vars(pr))
    if forst:
        f = np.exp(rng.normal(0, .15, (u.N, 1)) + rng.normal(0, .10, (u.N, u.H))); q.XP = pr.XP * f; q.REPO = pr.REPO * f
    m = Motor(u, q, ft=2, bb_runder=A, fh_runder=A, fh_start=21, wc_runder=[20], tc_runder=A, tmp=S)
    tropper, rader = chips.wc_naa(m, lambda s: None)
    m.FH = 21; s = m.wc_tropp(20, m.ORIG, m.SALES, u.bank, m.BLEND, m.PP, np.ones(u.N, bool))
    def v(t):
        p = m.bane(t, fh=21, wc=20); return float(m.bland(m.total(p, *m.velg_bb_tc(p))))
    a, b = v(tropper['A_WC20']), v(s); ut.append(a - b)
    print('forstyrrelse', forst, 'rangert på banen %.2f, byggeren alene %.2f, fordel %.2f (%d kandidater)' % (a, b, a - b, len(rader)), flush=True)
print('snitt fordel for «nå»: %.2f poeng' % np.mean(ut))
