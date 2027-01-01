"""Motorens Wildcard mot Codex' egne gw09-skript (samarbeid/gw09/codex/modell_r2.py, oktober 2026): WC i R9, R10 og R11."""
import sys, json
from pathlib import Path
W = Path('/Users/simenflogstad/Documents/GitHub/Fantasy-FPL/.claude/worktrees/agent-a771365e850923642')
sys.path[:0] = [str(W / 'samarbeid/motor'), str(W / 'samarbeid/motor/tester')]
import numpy as np, poeng
from uke import Uke, les_csv
from motor import Motor
from fasit_bane import spill
G = W / 'samarbeid/gw09'
head = les_csv(G / 'codex/minutter_antatt_r2.csv')[0]; print('minuttkolonner', list(head))
u = Uke.fra_mappe(G, 9, 19, bank=16, input_mappe=G / 'codex/input')
u.kontroller_input(); u.kontroller_tropp()
md, _ = poeng.lag_minutter(u, minuttabell=G / 'codex/minutter_antatt_r2.csv')
pr = poeng.prognose(u, md)
feil = n = 0
for fn in ('spillerpoeng_r2.csv', 'spillerpoeng_sen_r2.csv'):
    for r in les_csv(G / 'codex' / fn):
        i, t = u.ix[int(r['id'])], int(r['gw']) - 9
        feil = max(feil, abs(float(r['codex']) - pr.XP[i, t]), abs(float(r['repo_hybrid']) - pr.REPO[i, t])); n += 1
fp = max(abs(float(r['p_play']) - pr.PP[u.ix[int(r['id'])], int(r['gw']) - 9]) for r in les_csv(G / 'codex/p_play_r2.csv'))
print('spillerpoeng: %d rader, største avvik %.7f; p_play %.7f' % (n, feil, fp), ' budsjett', u.budsjett)
m = Motor(u, pr, ft=2, bb_runder=[19], fh_runder=[16], wc_runder=[9, 10, 11], tc_runder=[], tmp='/private/tmp/claude-501/s/661032352232/scratchpad')
m.lag_maler()
planer = json.load(open(G / 'codex/planer_r2.json')); tab = {r['alternativ']: r for r in les_csv(G / 'codex/alternativer_r2.csv')}
# 1. Codex' nøyaktige eierbaner, spilt på nytt med det uavhengige regnskapet og motorens spillerpoeng
xp = [{(q, g): float(M[u.ix[q], g - 9]) for q in u.ids for g in u.GWS} for M in (pr.XP, pr.REPO)]
pp = {(q, g): float(pr.PP[u.ix[q], g - 9]) for q in u.ids for g in u.GWS}
pos = {q: int(u.POS[u.ix[q]]) for q in u.ids}; lag = {q: int(u.TEAM[u.ix[q]]) for q in u.ids}
for navn in ('E', 'F_WC10', 'F_WC11_samme_C', 'A'):
    p = planer[navn]
    tot, logg = spill(p['rows'], [u.ids[i] for i in u.ORIG], {u.ids[i]: int(u.SALES[i]) for i in u.ORIG}, {q: int(u.COST[u.ix[q]]) for q in u.ids},
                      16, 2, pos, lag, xp, pp, dict(WC=p['WC'], FH=16, BB=19, TC=None))
    print('regnskap av Codex\' bane %-15s' % navn, [round(x, 2) for x in tot], 'Codex', tab[navn]['codex_R9_R19'], tab[navn]['repo_hybrid_R9_R19'],
          ' bank R9 %.1f/%s FT %d/%s' % (logg[0]['bank'] / 10, tab[navn]['bank_R9'], logg[0]['FT'], tab[navn]['FT_R10']))
# 2. Samme starttropp og WC-runde, men motorens egen byttepolitikk og WC-tropp
T = lambda navn: m.ordered(u.ix[q] for q in planer[navn]['rows'][0]['tropp'])
for navn, s, wc in [('E', T('E'), 9), ('A', u.ORIG, 11), ('F_WC10_samme_C', T('C'), 10), ('F_WC11_samme_C', T('C'), 11), ('F_WC10', T('F_WC10'), 10)]:
    p = m.bane(s, fh=16, wc=wc, full=True); v = m.total(p, 19); r = p['rows'][0]
    print('motorens bane %-15s R9 %.2f/%.2f (Codex %s/%s)  R9-R19 %.2f/%.2f (Codex %s/%s)  bank %s FT %d' % (navn, *r['poeng'], tab[navn]['codex_R9'],
          tab[navn]['repo_hybrid_R9'], *v, tab[navn]['codex_R9_R19'], tab[navn]['repo_hybrid_R9_R19'], r['bank'], r['FT_etter']))
# 3. Motorens egen WC-tropp i R9 mot Codex' anbefalte
m.FH = 16
s = m.wc_tropp(9, u.ORIG, m.SALES, 16, m.BLEND, m.PP, np.ones(u.N, bool)); p = m.bane(s, fh=16, wc=9, full=True)
print('motorens WC9-tropp', np.round(m.total(p, 19), 2), u.navn(s)); print('Codex\' E         ', u.navn(T('E')))
