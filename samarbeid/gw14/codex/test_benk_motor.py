"""Avgrenset kandidatliste; all lagvurdering/autobytte/kaptein via uendret grenmotor lag.select.
Ingen egen poengmodell. Frozen spillerpoeng brukes; kun troppsforslag endres.
"""
import csv,json,sys,itertools
from pathlib import Path
import numpy as np
O=Path(__file__).resolve().parent;U=O.parent;ROOT=U.parents[1]
sys.path.insert(0,str(ROOT/'.claude/worktrees/xenodochial-swartz-6de304/samarbeid/motor'))
import lag
from uke import Uke
u=Uke.fra_mappe(U,14,19,bank=15)
rows={int(r['id']):r for r in csv.DictReader((O/'fh_naa/spillerpoeng.csv').open()) if r['gw']=='14'}
orig=json.loads((O/'fh_naa/planer.json').read_text())['felles']['planer']['A_FH14']['rows'][0]
base=tuple(u.ix[x] for x in orig['tropp']);base_set=set(base)
xp=np.array([[float(rows[x][k]) for x in u.ids] for k in ['codex','repo_hybrid']]);blend=xp.mean(axis=0);pp=np.array([float(rows[x]['p_spiller']) for x in u.ids])
prices=u.COST.copy()
for i in u.ORIG:prices[i]=u.SALES[i]
bench=set(u.ix[x] for x in orig['benk']);budget=u.budsjett
eligible=[u.ix[int(r['id'])] for r in csv.DictReader((O/'kjopsunivers.csv').open()) if float(rows[int(r['id'])]['p_start'])>=.5]
def evaluate(s,full):
 s=np.array(sorted(s,key=lambda i:(u.POS[i],u.ids[i])),dtype=np.int64)
 val,w,xi,bn,c,v=lag.select(s,blend,pp,u.POS,lag.LUT,lag.PERMS,exhaustive=full)
 return dict(tropp=[u.ids[i] for i in s],elleve=[u.ids[s[i]] for i in xi],benk=[u.ids[s[i]] for i in bn],kaptein=u.ids[s[c]],vise=u.ids[s[v]],poeng=(xp[:,s]@w).tolist(),benk_brutto=xp[:,s[bn]].sum(axis=1).tolist(),benk_bidrag=(xp[:,s[bn]]@w[bn]).tolist(),blend=float(val),kostnad=int(prices[s].sum())/10)
baseline=evaluate(base,True)
assert baseline["kostnad"] == 100.0, baseline["kostnad"]
assert max(abs(np.array(baseline['poeng'])-orig['poeng']))<.000004,(baseline,orig['poeng'])
pools={}
for old in base:
 opts=[i for i in eligible if u.POS[i]==u.POS[old] and i not in base_set]
 pools[old]=set(sorted(opts,key=lambda i:blend[i],reverse=True)[:12]+sorted(opts,key=lambda i:(prices[i],-blend[i]))[:5])
seen=set();rank=[]
for a,b in itertools.combinations(base,2):
 if not ({a,b}&bench):continue
 for ia in pools[a]|{a}:
  for ib in pools[b]|{b}:
   s=tuple(sorted((base_set-{a,b})|{ia,ib}))
   if len(s)!=15 or s in seen:continue
   seen.add(s)
   if prices[list(s)].sum()>budget or max(np.bincount(u.TEAM[list(s)]))>3:continue
   d=evaluate(s,True);rank.append((d['blend'],s,d))
rank.sort(key=lambda x:x[0],reverse=True)
strong=[r for r in rank if all(a>b for a,b in zip(r[2]['benk_brutto'],baseline['benk_brutto']))]
final={s:d for _,s,d in rank}
strong_exact=[d for d in final.values() if all(a>b for a,b in zip(d['benk_brutto'],baseline['benk_brutto']))]
strong_exact.sort(key=lambda d:d['blend'],reverse=True)
res={'metode':'Uendret grenmotor lag.select; frosne R14-poeng. 1/2 spillerbytter, minst én opprinnelig benkespiller. Per plass topp 12 etter blend og 5 billigste. Uttømmende lagvalg for alle lovlige forslag. Ikke globalt optimum.', 'vurderte_lovlige':len(rank),'uttommende_lagvalg':len(final),'baseline':baseline,'beste_sterkere_benk':strong_exact[:5],'beste_totalt':sorted(final.values(),key=lambda d:d['blend'],reverse=True)[:3]}
res['beste_prisreserver']={str(b):max((d for d in final.values() if d['kostnad']<=b),key=lambda d:d['blend']) for b in [99.9,99.6]}
for d in [baseline]+res['beste_sterkere_benk']+res['beste_totalt']+list(res['beste_prisreserver'].values()):
 for k in ['tropp','elleve','benk']:d[k+'_navn']=[u.E[i]['web_name'] for i in d[k]]
 d['ut']=[u.E[i]['web_name'] for i in set(orig['tropp'])-set(d['tropp'])];d['inn']=[u.E[i]['web_name'] for i in set(d['tropp'])-set(orig['tropp'])]
(O/'benk_motor_resultat.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n')
print('Vurdert',len(rank),'nøyaktig',len(final),'baseline',baseline['poeng'])
for d in res['beste_sterkere_benk'][:2]:print('Sterkere benk',d['ut'],d['inn'],d['poeng'],d['benk_brutto'])
for d in res['beste_totalt'][:1]:print('Beste',d['ut'],d['inn'],d['poeng'])

for b,d in res['beste_prisreserver'].items():print('Prisreserve',b,d['ut'],d['inn'],d['poeng'],d['kostnad'])
