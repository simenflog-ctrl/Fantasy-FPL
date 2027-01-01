"""Hvilke rundevekter i WC-troppens målfunksjon gir best BANE i snitt? Ingen fasit fra virkeligheten, bare motorens egen banesum."""
import sys, time, json, itertools
from types import SimpleNamespace
sys.path.insert(0, '/Users/simenflogstad/Documents/GitHub/Fantasy-FPL/.claude/worktrees/agent-a771365e850923642/samarbeid/motor')
import numpy as np, poeng, pulp
from uke import Uke
import motor as mm
from motor import Motor, INGEN, WC_BENK
from lag import obj_batch, LUT, PERMS
S = '/private/tmp/claude-501/s/661032352232/scratchpad'
W = '/Users/simenflogstad/Documents/GitHub/Fantasy-FPL/.claude/worktrees/agent-a771365e850923642'

class V(Motor):
    """Motor der WC-objektet har rundevekter d(k), k = runder etter WC."""
    def sett(self, d): self.d = d; self.WC_MALER = {}
    def vektet(self, pred, g):
        w = np.array([self.d(t - (g - self.g0)) if t >= g - self.g0 else 0. for t in range(self.H)])
        return pred * w[None, :]
    def lag_wc_maler(self):
        for g in self.wc_runder:
            if g in self.WC_MALER: continue
            m0, b0 = self.M, self.BLEND
            self.M = np.array([self.vektet(x, g) for x in m0]); self.BLEND = self.vektet(b0, g)
            runder = [h for h in self.GWS if h >= g and self.d(h - g) > 0]
            uten = [h for h in runder if h != self.fh_start]
            maler = self.wc_forslag(runder, [], (2,)) + self.wc_forslag(runder, [], (0, 1), WC_BENK[:1])
            if uten and uten != runder: maler += self.wc_forslag(uten, [], (2,), WC_BENK[:1])
            self.M, self.BLEND = m0, b0
            self.WC_MALER[g] = list(np.unique(np.array(maler), axis=0))
    def wc_tropp(self, g, s, sv, cash, pred, pp, avail, behold=None):
        return super().wc_tropp(g, s, sv, cash, self.vektet(pred, g), pp, avail, behold)

def last(navn):
    if navn == 'gw20':
        u = Uke.fra_mappe(S + '/proverun/gw20_proj', 20, 29, bank=19); md, r = poeng.lag_minutter(u); return u, poeng.prognose(u, md, r)
    u = Uke.fra_mappe(W + '/samarbeid/gw10', 10, 19, input_mappe=W + '/samarbeid/gw10/codex/input')
    md, r = poeng.lag_minutter(u, minuttabell=W + '/samarbeid/gw10/codex/minutter_antatt.csv'); return u, poeng.prognose(u, md, r)

vekter = {'alle 1,0': lambda k: 1., '0,95': lambda k: .95 ** k, '0,90': lambda k: .9 ** k, '0,85': lambda k: .85 ** k, '0,80': lambda k: .8 ** k,
          '0,70': lambda k: .7 ** k, 'vindu 4': lambda k: float(k < 4), 'vindu 6': lambda k: float(k < 6), 'vindu 8': lambda k: float(k < 8)}
rng = np.random.RandomState(3)
res = []
for navn in ('gw20', 'gw10'):
    u, pr = last(navn); g0 = u.g0
    for forst in range(4):
        q = SimpleNamespace(**vars(pr))
        if forst:
            f = np.exp(rng.normal(0, .15, (u.N, 1)) + rng.normal(0, .10, (u.N, u.H)))
            q.XP = pr.XP * f; q.REPO = pr.REPO * f
        m = V(u, q, ft=2, bb_runder=[], fh_runder=[g0 + 1, g0 + 5], fh_start=g0 + 5, wc_runder=[g0, g0 + 1, g0 + 3, g0 + 5 - 1, g0 + 6], tmp=S)
        m.sett(vekter['alle 1,0']); m.TEMPLATES = []; Motor.lag_maler(m)
        ref = {fh: m.bland(np.array(m.bane(u.ORIG, fh=fh)['total_uten_BB'])) for fh in (None, g0 + 5)}
        for vn, d in vekter.items():
            m.sett(d); m.lag_wc_maler()
            for wc in m.wc_runder:
                for fh in (None, g0 + 5):
                    if wc == g0:
                        m.FH = fh; s = m.wc_tropp(g0, u.ORIG, m.SALES, u.bank, m.BLEND, m.PP, np.ones(u.N, bool))
                    else: s = u.ORIG
                    p = m.bane(s, fh=fh, wc=wc)
                    res.append((navn, forst, vn, wc - g0, fh is not None, m.bland(np.array(p['total_uten_BB'])) - ref[fh]))
        print(navn, forst, 'ferdig', time.strftime('%H:%M:%S'), flush=True)
import collections
for sett_ in ('gw20', 'gw10', None):
    print('\nsnitt gevinst av WC mot samme bane uten WC,', sett_ or 'begge')
    for vn in vekter:
        a = collections.defaultdict(list)
        for r in res:
            if r[2] == vn and (sett_ is None or r[0] == sett_): a[r[3]].append(r[5]); a['alle'].append(r[5])
        print('  %-9s' % vn, ' '.join('WC+%s %6.2f' % (k, np.mean(v)) for k, v in a.items() if k != 'alle'), ' | alle %.2f' % np.mean(a['alle']), ' min %.2f' % min(a['alle']))
json.dump(res, open(S + '/wc_vekt.json', 'w'))
