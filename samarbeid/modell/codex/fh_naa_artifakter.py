"""Uavhengig artefaktkontroll; bare standardbibliotek, ingen motorimport/nettverk.

Kjør fra vilkårlig mappe. Skriver bare under codex/motorkontroll-data/fh-naa.
"""
import csv
import hashlib
import json
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE / 'motorkontroll-data/fh-naa'
OUT.mkdir(parents=True, exist_ok=True)
A = ROOT / 'samarbeid/modell/fh-naa/a-gw13-fh13'
B = ROOT / 'samarbeid/modell/fh-naa/b-r14-fra-gw13'
OLD = ROOT / 'samarbeid/gw13/motor'
manifest = {}


def read(p):
    raw = p.read_bytes()
    manifest[str(p)] = hashlib.sha256(raw).hexdigest()
    return raw.decode()


def js(p):
    return json.loads(read(p))


def rows(p):
    return list(csv.DictReader(read(p).splitlines()))


def same(a, b):
    # JSON-planene inneholder NaN i ulovlige BB-kolonner.
    return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


ak = js(A / 'kontroll.json')
scratch = Path(ak['overstyringsfil']).parents[1] / 'motor'
archive = OUT / 'r13-tilleggsfiler'
archive.mkdir(exist_ok=True)
checks = []
for fn in ['spillerpoeng.csv', 'minutter.csv', 'lagstyrke.csv', 'byttesok.csv',
           'chiprutenett.csv', 'chiprutenett_egne.csv', 'alternativer.csv',
           'alternativer_felles.csv', 'ft_folsomhet.csv', 'kapteiner.csv',
           'skadesim.csv', 'parvise.csv', 'skadetrekk.csv']:
    if (A / fn).exists():
        source = A / fn
    else:
        source = archive / fn
        if (scratch / fn).exists():
            content = read(scratch / fn)
            if source.exists():
                assert read(source) == content
            else:
                source.write_text(content)
    new, old = rows(source), rows(OLD / fn)
    if (A / fn).exists() and (scratch / fn).exists():
        assert read(A / fn) == read(scratch / fn), fn
    def added(r):
        return (r.get('alternativ') in ('A_FH13', 'F_FH13')
                or fn.startswith('chiprutenett') and r['FH'] == '13')
    extra = [r for r in new if added(r)]
    retained = [r for r in new if not added(r)]
    assert retained == old, fn
    checks.append(dict(file=fn, source=str(source), old_rows=len(old), new_rows=len(extra), exact=True))

ap, op = js(A / 'planer.json'), js(OLD / 'planer.json')
if (scratch / 'planer.json').exists():
    assert same(ap, js(scratch / 'planer.json'))
assert same(ap['hoved'], op['hoved'])
assert same(ap['kollisjon'], op['kollisjon'])
for key in ['valg', 'BB', 'FH']:
    assert ap[key] == op[key]
for section, extra in [('FH_planer', {'13'}), ('felles', {'A_FH13'})]:
    new = ap[section] if section != 'felles' else ap[section]['planer']
    old = op[section] if section != 'felles' else op[section]['planer']
    assert set(new) - set(old) == extra
    assert all(same(new[k], v) for k, v in old.items())
ok = js(OLD / 'kontroll.json')
for key, value in ok.items():
    if key not in ['sekunder', 'overstyringsfil', 'alternativer', 'skadesim']:
        assert same(ak[key], value), key
assert [x for x in ak['alternativer'] if x != 'A_FH13'] == ok['alternativer']
assert {k: v for k, v in ak['skadesim'].items() if k != 'FH_naa'} == ok['skadesim']
ao, oo = js(A / 'oppsett.json'), js(OLD / 'oppsett.json')
assert ao['chips']['FH'] == [13] + oo['chips']['FH']
ao['chips']['FH'] = oo['chips']['FH']
assert ao == oo

bp = js(B / 'planer.json')
xp = {(int(r['id']), int(r['gw'])): r for r in rows(B / 'spillerpoeng.csv')}
alts = {r['alternativ']: r for r in rows(B / 'alternativer_felles.csv')}
recalc = []
summaries = {}
for name, plan in bp['felles']['planer'].items():
    sums = [0., 0.]
    first4 = [0., 0.]
    bounds = [0., 0.]
    for index, r in enumerate(plan['rows']):
        assert len(r['tropp']) == len(r['vekter']) == 15
        for m, model in enumerate(['codex', 'repo_hybrid']):
            value = math.fsum(w * float(xp[p, r['gw']][model]) for p, w in zip(r['tropp'], r['vekter'])) - r['trekk']
            error = value - r['poeng'][m]
            bound = .5e-6 * sum(abs(w) for w in r['vekter']) + 1e-10
            assert abs(error) <= bound
            assert r['poeng'][m] == plan['normal'][index][m]
            recalc.append(dict(plan=name, gw=r['gw'], model=model, recalculated=value,
                               recorded=r['poeng'][m], delta=error, rounding_bound=bound))
            sums[m] += value
            bounds[m] += bound
            if index < 4:
                first4[m] += value
            if index == 0:
                assert abs(value - float(alts[name][model + '_runde'])) <= bound
    for m, model in enumerate(['codex', 'repo_hybrid']):
        assert abs(sums[m] - plan['total_uten_BB'][m]) <= bounds[m]
        assert abs(sums[m] - float(alts[name][model + '_horisont'])) <= bounds[m]
        assert abs(first4[m] - float(alts[name][model + '_4r'])) <= bounds[m]
    summaries[name] = dict(recalculated=sums, recorded=plan['total_uten_BB'],
                          delta=[sums[m] - plan['total_uten_BB'][m] for m in range(2)])

bootstrap = js(ROOT / 'samarbeid/gw13/data/bootstrap.json')
players = {r['id']: r for r in bootstrap['elements']}
filter_crossings = []
for pid, player in players.items():
    threshold = .35 if player['status'] == 'd' else .5
    if float(xp[pid, 14]['p_start']) >= threshold > float(xp[pid, 15]['p_start']):
        filter_crossings.append(pid)
assert not filter_crossings
sales = {r['id']: round(r['salgspris'] * 10) for r in js(B / 'salgspriser.json')}
opts = js(B / 'oppsett.json')
budget = sum(sales.values()) + round(opts['bank'] * 10)
fh = bp['felles']['planer']['A_FH14']
r0 = fh['rows'][0]
positions = Counter(players[p]['element_type'] for p in r0['tropp'])
clubs = Counter(players[p]['team'] for p in r0['tropp'])
assert len(set(r0['tropp'])) == 15 and positions == {1: 2, 2: 5, 3: 5, 4: 3} and max(clubs.values()) <= 3
cost = sum(sales.get(p, players[p]['now_cost']) for p in r0['tropp'])
assert cost <= budget
assert set(r0['permanent']) == set(sales)
assert r0['bank'] == 1.5 and (r0['FT_for'], r0['FT_etter']) == (1, 1) and r0['trekk'] == 0
assert set(r0['inn']) == set(r0['tropp']) - set(sales)
assert set(r0['ut']) == set(sales) - set(r0['tropp'])
# Replay the permanent transfer ledger using sale prices, not the temporary FH squad.
permanent, cash, ft = set(sales), 15, 1
sale_values = dict(sales)
ledger = []
for r in fh['rows'][1:]:
    assert r['FT_for'] == ft
    assert set(r['ut']) <= permanent
    start_cash, start_ft = cash, ft
    cash += sum(sale_values[p] for p in r['ut']) - sum(players[p]['now_cost'] for p in r['inn'])
    permanent = permanent - set(r['ut']) | set(r['inn'])
    for p in r['inn']:
        sale_values[p] = players[p]['now_cost']
    assert permanent == set(r['permanent']) == set(r['tropp'])
    assert round(r['bank'] * 10) == cash and cash >= 0
    assert r['trekk'] == 4 * max(0, len(r['inn']) - ft)
    ft = min(5, max(0, ft - len(r['inn'])) + 1)
    assert r['FT_etter'] == ft
    ledger.append(dict(gw=r['gw'], bank_before=start_cash / 10, FT_before=start_ft,
                       bank_after=cash / 10, FT_after=ft, incoming=r['inn'], outgoing=r['ut']))
previous = js(ROOT / 'samarbeid/gw13/data/salgspriser.json')
previous = {r['id']: round(r['salgspris'] * 10) for r in previous}
before = set(previous)
assert set(sales) - before == {566, 453}
assert before - set(sales) == {330, 427}
assert 1 + sum(previous[p] for p in before - set(sales)) - sum(players[p]['now_cost'] for p in set(sales) - before) == 15
legality = dict(cost=cost / 10, budget=budget / 10, positions=dict(positions), max_per_club=max(clubs.values()),
                players=[dict(id=p, name=players[p]['web_name'], owned=p in sales,
                              cost=sales.get(p, players[p]['now_cost']) / 10, status=players[p]['status']) for p in r0['tropp']])
result = dict(r13_csv=checks, r13_planer_exact=True, r13_kontroll_consistent=True,
              r14_recalculation=summaries, max_round_error=max(abs(r['delta']) for r in recalc),
              r14_legality=legality, r14_ledger=ledger, r14_filter_crossings=filter_crossings)
(OUT / 'artefakter.json').write_text(json.dumps(result, ensure_ascii=False, indent=2))
with (OUT / 'gjenregning.csv').open('w') as f:
    w = csv.DictWriter(f, fieldnames=list(recalc[0]))
    w.writeheader()
    w.writerows(recalc)
(OUT / 'manifest.json').write_text(json.dumps(manifest, indent=2))
print(json.dumps(result, ensure_ascii=False, indent=2))
