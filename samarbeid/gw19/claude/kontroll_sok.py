"""Claudes egen kontroll (Codex var utilgjengelig): fullt søk over enkeltbytter og par, fast ellever + kaptein, ingen autobytter.
R19 = motorens blanding. R20-R24 = repoets rå xP (bare ett poengsett). Skriver kontroll_sok.csv."""
import json, itertools, pandas as pd
G = 'samarbeid/gw19/'
B = {e['id']: e for e in json.load(open(G + 'data/bootstrap.json'))['elements']}
S = {x['id']: round(x['salgspris'] * 10) for x in json.load(open(G + 'data/salgspriser.json'))}; T = list(S); BANK = 39
sp = pd.read_csv(G + 'motor/spillerpoeng.csv').set_index('id')
ep = pd.read_csv(G + 'motor/input/expected_points.csv').pivot_table(index='element', columns='gw', values='xp', aggfunc='sum')
V = {'codex': sp.codex.to_dict(), 'repo_h': sp.repo_hybrid.to_dict(), 'blend': sp.blend.to_dict()}
V.update({g: ep[g].fillna(0).to_dict() for g in range(20, 25)})
pos = {i: e['element_type'] for i, e in B.items()}
F = [(x, y, z) for x in (3, 4, 5) for y in (2, 3, 4, 5) for z in (1, 2, 3) if x + y + z == 10]
def val(s, k):
    v = V[k]; d = {1: [], 2: [], 3: [], 4: []}
    for i in s: d[pos[i]].append(v.get(i, 0))
    for p in d: d[p].sort(reverse=True)
    c = {p: [0] + list(itertools.accumulate(d[p])) for p in d}
    return d[1][0] + max(c[2][x] + c[3][y] + c[4][z] for x, y, z in F) + max(max(q) for q in d.values() if q)
K = {}
for p in (1, 2, 3, 4):
    c = [i for i, e in B.items() if e['element_type'] == p and i not in S and e['status'] in 'ad' and i in sp.index and sp.p_start[i] >= .5]
    K[p] = sorted(set(sorted(c, key=lambda i: -V['blend'][i])[:22]) | set(sorted(c, key=lambda i: -sum(V[g].get(i, 0) for g in range(20, 25)))[:22]))
def lovlig(s):
    n = {}
    for i in s: n[B[i]['team']] = n.get(B[i]['team'], 0) + 1
    return max(n.values()) <= 3
base = {k: val(T, k) for k in V}; R = []
E1 = [(u, i) for u in T if u != 15 for i in K[pos[u]]]
def legg(ut, inn):
    if sum(B[i]['now_cost'] for i in inn) > BANK + sum(S[u] for u in ut) or len(set(inn)) < len(inn): return
    s = [x for x in T if x not in ut] + list(inn)
    if not lovlig(s): return
    d = {k: val(s, k) - base[k] for k in V}
    R.append(dict(ut=', '.join(B[u]['web_name'] for u in ut), inn=', '.join(B[i]['web_name'] for i in inn), n=len(ut), codex19=d['codex'], repo19=d['repo_h'], blend19=d['blend'],
                  **{f'r{g}': d[g] for g in range(20, 25)}, r20_21=d[20] + d[21], r20_24=sum(d[g] for g in range(20, 25))))
for u, i in E1: legg([u], [i])
for (u, i), (w, j) in itertools.combinations(E1, 2):
    if u != w: legg([u, w], [i, j])
D = pd.DataFrame(R).drop_duplicates(['ut', 'inn']); D['sum19_21'] = D.blend19 + D.r20_21; D['sum19_24'] = D.blend19 + D.r20_24
D.round(3).sort_values('blend19', ascending=False).head(3000).to_csv(G + 'claude/kontroll_sok.csv', index=False)
pd.set_option('display.width', 220)
print(len(D), 'planer')
for s in ('blend19', 'sum19_21', 'sum19_24'): print('\nBEST', s); print(D.sort_values(s, ascending=False).head(12).round(2).to_string(index=False))
print('\nENKELT'); print(D[D.n == 1].sort_values('sum19_21', ascending=False).head(8).round(2).to_string(index=False))
q = D[(D.inn.isin(['Thiago, Szoboszlai', 'Szoboszlai, Thiago', 'N.Jackson, Szoboszlai', 'Szoboszlai, N.Jackson', 'Isak', 'Szoboszlai', 'N.Jackson'])) & D.ut.isin(['Barnes, Barry', 'Barry, Barnes', 'Barry, Rudoni', 'Rudoni, Barry', 'Barry', 'Rudoni'])]
print('\nVALGTE'); print(q.round(2).to_string(index=False))
