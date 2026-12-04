"""Kontroller eksportregning/laglovlighet og regn deklarerte følsomheter, ingen ny byttemodell."""
import csv,json,sys,math
from pathlib import Path
from collections import Counter
import numpy as np
U=Path(__file__).resolve().parents[1];O=U/'codex'
E={r['id']:r for r in json.loads((U/'data/bootstrap.json').read_text())['elements']}
orig={r['element'] for r in json.loads((U/'data/picks_gw13.json').read_text())['picks']}
def read(p):return list(csv.DictReader(p.open()))
def write(p,rows):
 if not rows:return
 with p.open('w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def audit(name):
 d=U/'motor' if name=='main' else O/name
 xp={(int(r['id']),int(r['gw'])):r for r in read(d/'spillerpoeng.csv')}
 plans=json.loads((d/'planer.json').read_text())['felles']['planer']
 sums=[];rounds=[];bench=[];owner=[];errors=[]
 for label,p in plans.items():
  total=[0.,0.];prev=orig
  for r in p['rows']:
   g=r['gw'];s=r['tropp'];xi=r['elleve'];b=r['benk'];counts=Counter(E[i]['element_type'] for i in s);clubs=Counter(E[i]['team'] for i in s)
   assert len(set(s))==15 and counts=={1:2,2:5,3:5,4:3} and max(clubs.values())<=3
   assert len(xi)==11 and len(b)==4 and set(xi).isdisjoint(b) and set(xi+b)==set(s)
   c=Counter(E[i]['element_type'] for i in xi)
   assert c[1]==1 and 3<=c[2]<=5 and 2<=c[3]<=5 and 1<=c[4]<=3 and r['bank']>=0
   assert r['kaptein'] in xi and r['visekaptein'] in xi and r['kaptein']!=r['visekaptein']
   for i in set(s)-prev:
    if E[i]['status'] in ['u','n','i','s'] or E[i].get('chance_of_playing_next_round')==0:errors.append(dict(plan=label,gw=g,id=i,feil='ulovlig status'))
   for j,i in enumerate(b):bench.append(dict(plan=label,gw=g,plass=j,id=i,navn=E[i]['web_name'],p_start=xp[i,g]['p_start']))
   owner.append(dict(plan=label,gw=g,chip=r['chip'],odegaard_permanent=15 in r['permanent'],inn=';'.join(E[i]['web_name'] for i in r['inn']),ut=';'.join(E[i]['web_name'] for i in r['ut']),bank=r['bank'],FT_for=r['FT_for'],FT_etter=r['FT_etter'],trekk=r['trekk']))
   for k,model in enumerate(['codex','repo_hybrid']):
    val=sum(float(xp[i,g][model])*w for i,w in zip(s,r['vekter']))-r['trekk'];total[k]+=val
    rounds.append(dict(plan=label,gw=g,sett=model,gjenregnet=val,lagret=r['poeng'][k],avvik=val-r['poeng'][k]))
   prev=set(r['permanent'])
  sums.append(dict(plan=label,codex=total[0],repo_hybrid=total[1],lagret_codex=p['total_uten_BB'][0],lagret_repo=p['total_uten_BB'][1],avvik_codex=total[0]-p['total_uten_BB'][0],avvik_repo=total[1]-p['total_uten_BB'][1]))
 write(O/(name+'_gjenregning.csv'),rounds);write(O/(name+'_gjenregning_total.csv'),sums);write(O/(name+'_benk.csv'),bench);write(O/(name+'_eierbane.csv'),owner)
 result=dict(max_avvik_runde=max(abs(r['avvik']) for r in rounds),max_avvik_total=max(abs(r[k]) for r in sums for k in ['avvik_codex','avvik_repo']),lovlighet='OK',ulovlige_kjop=errors,benk_under_halv=[r for r in bench if float(r['p_start'])<.5])
 (O/(name+'_etterkontroll.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2))
 rows=read(d/'alternativer_felles.csv');best=max((r for r in rows if r['alternativ'] in ['A','B','C','D3','D4']),key=lambda r:float(r['blend_horisont']))
 refs={r['alternativ']:r for r in rows if r['alternativ'] in ['A',best['alternativ'],'Codex_VH_Muh','Codex_Tav_Gibbs_VH_Muh']};comp=[]
 for r in rows:
  for ref,rr in refs.items():
   comp.append(dict(plan=r['alternativ'],referanse=ref,**{f'{s}_{w}':float(r[f'{s}_{w}'])-float(rr[f'{s}_{w}']) for s in ['codex','repo_hybrid'] for w in ['runde','4r','horisont']}))
 write(O/(name+'_sammenligning.csv'),comp)
 # Kaptein/vise på låst ellever. Ubetinget xP justeres, p_spiller beholdes.
 cap=[];biasrows=[]
 for label in [k for k in ['A',best['alternativ'],'A_FH14'] if k in plans]:
  r=plans[label]['rows'][0];xi=r['elleve'];g=14
  top=set(int(x['id']) for x in sorted((x for (i,gw),x in xp.items() if gw==g),key=lambda x:-float(x['repo_hybrid']))[:10])
  for scenario in ['nominell','klasse','topp10','klasse_og_topp10']:
   score={}
   for i in xi:
    x=xp[i,g];price=float(x['pris']);mid=x['pos']=='MID';bc=(.48 if price<5 else .4 if price<7.5 else 0) if mid and 'klasse' in scenario else 0
    br=(-1.16 if mid and 7.5<=price<10 else 0) if 'klasse' in scenario else 0
    if 'topp10' in scenario and i in top:br-=1.22
    score[i]=[float(x['codex'])+bc,float(x['repo_hybrid'])+br]
    biasrows.append(dict(plan=label,scenario=scenario,id=i,navn=E[i]['web_name'],codex_tillegg=bc,repo_tillegg=br,repo_topp10=i in top))
   for i in xi:
    v=max((j for j in xi if j!=i),key=lambda j:sum(score[j]));q=1-float(xp[i,g]['p_spiller']);ex=[score[i][k]+q*score[v][k] for k in range(2)]
    cap.append(dict(plan=label,scenario=scenario,id=i,kaptein=E[i]['web_name'],vise=E[v]['web_name'],ekstra_codex=ex[0],ekstra_repo=ex[1],ekstra_blend=sum(ex)/2))
 write(O/(name+'_kaptein_folsomhet.csv'),cap);write(O/(name+'_kaptein_bias.csv'),biasrows)
 # Sammenlikn de samme skadeverdenene mot både A og søkets beste.
 if (d/'skadetrekk.csv').exists():
  trials=read(d/'skadetrekk.csv');out=[]
  for rate in sorted(set(r['p'] for r in trials)):
   tr={(r['alternativ'],r['verden']):r for r in trials if r['p']==rate};worlds=sorted(set(r['verden'] for r in trials if r['p']==rate))
   for label in sorted(set(r['alternativ'] for r in trials)):
    for ref in refs:
     for sett in ['codex','repo_hybrid','blend']:
      a=np.array([float(tr[label,w][sett])-float(tr[ref,w][sett]) for w in worlds]);out.append(dict(p=rate,plan=label,referanse=ref,sett=sett,snitt=a.mean(),paret_SE=a.std(ddof=1)/len(a)**.5,p10=np.quantile(a,.1),p90=np.quantile(a,.9),andel_vinner=(a>1e-9).mean(),n=len(a)))
  write(O/(name+'_skadepar.csv'),out)
 print(name,result['max_avvik_total'],'benkavvik',len(result['benk_under_halv']),'statusfeil',len(errors))
for name in sys.argv[1:]:audit(name)
