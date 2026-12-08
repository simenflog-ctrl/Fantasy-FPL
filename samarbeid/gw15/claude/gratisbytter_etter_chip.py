"""Claude, R15 (8. des 2026). Gir en Free Hit- eller Wildcard-runde +1 gratisbytte til neste runde? (bare offentlige GET-kall)

For hver manager regnes gratisbyttene runde for runde fra R2 (FT(2) = 1, +1 per runde, maks 5, minus brukte; trekk når
byttene overstiger FT). Modellen må stemme med faktisk trekk i hver runde før chipen, ellers hoppes manageren over.
Ved første WC/FH i runde X regnes FT(X+1) under to hypoteser: H0 = FT(X) (ingen +1), H1 = min(5, FT(X)+1).
Faktisk trekk i X+1 avgjør når hypotesene gir ulikt trekk.
"""
import json, sys, time, urllib.request
from collections import Counter

UA = {'User-Agent': 'Mozilla/5.0 (fpl-analyse)'}
API = 'https://fantasy.premierleague.com/api/'


def hent(sti):
    for forsok in range(3):
        try:
            req = urllib.request.Request(API + sti, headers=UA)
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.load(r)
        except Exception:
            time.sleep(1 + forsok)
    return None


sider = [int(x) for x in sys.argv[1].split(',')]
ids = []
for side in sider:
    d = hent('leagues-classic/314/standings/?page_standings=%d' % side)
    if d:
        ids += [r['entry'] for r in d['standings']['results']]
    time.sleep(0.2)
print('managere:', len(ids), flush=True)

res = []
avvist = 0
for e in ids:
    h = hent('entry/%d/history/' % e)
    time.sleep(0.12)
    if not h:
        continue
    cur = {r['event']: r for r in h['current']}
    chips = {c['event']: c['name'] for c in h['chips']}
    if not cur or min(cur) != 1:
        continue   # startet senere enn R1
    ft, ok, X = 1, True, None
    n = 2
    while n in cur:
        if chips.get(n) in ('wildcard', 'freehit'):
            X = n
            break
        b, k = cur[n]['event_transfers'], cur[n]['event_transfers_cost']
        if k != max(0, b - ft) * 4:
            ok = False
            break
        ft = min(5, max(ft - b, 0) + 1)
        n += 1
    if not ok:
        avvist += 1
        continue
    if X is None or X + 1 not in cur or chips.get(X + 1) in ('wildcard', 'freehit'):
        continue
    b, k = cur[X + 1]['event_transfers'], cur[X + 1]['event_transfers_cost']
    h0 = max(0, b - ft) * 4
    h1 = max(0, b - min(5, ft + 1)) * 4
    if h0 == h1:
        dom = 'uavklart'
    elif k == h0:
        dom = 'H0 (ingen +1)'
    elif k == h1:
        dom = 'H1 (+1)'
    else:
        dom = 'ingen stemmer'
    res.append((chips[X], e, X, ft, b, k, h0, h1, dom))

nr = 0
for r in res:
    if r[8] != 'uavklart':
        nr += 1   # manager-ID skrives ikke ut (anonymisert)
        print('%-8s manager=#%02d X=%-2d FT(X)=%d | X+1: %d bytter trekk %d (H0 %d, H1 %d) -> %s' % ((r[0], nr) + r[2:]))
print('avvist (modell stemte ikke før chipen):', avvist)
for navn in ('freehit', 'wildcard'):
    print(navn, dict(Counter(r[8] for r in res if r[0] == navn)))
