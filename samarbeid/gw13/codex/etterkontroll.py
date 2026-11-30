"""Kontroller eksporterte filer; ingen egen spiller- eller byttemodell.

Bruk: python samarbeid/gw13/codex/etterkontroll.py [utmappe ...]
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

W = Path(__file__).resolve().parents[1]
OUT = W / 'codex'
E = {e['id']: e for e in json.loads((W/'data/bootstrap.json').read_text())['elements']}
OWN = {r['id'] for r in json.loads((W/'data/salgspriser.json').read_text())}
SETS = ['codex', 'repo_hybrid']

def read(p):
    with p.open() as f:
        return list(csv.DictReader(f))

def write(p, rows):
    if not rows:
        return
    with p.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

def check(folder):
    plans = json.loads((folder/'planer.json').read_text())
    xp = {(int(r['id']), int(r['gw'])): r for r in read(folder/'spillerpoeng.csv')}
    alts = read(folder/'alternativer_felles.csv')
    best = max((r for r in alts if r['alternativ'] in ['A','B','C','D3','D4']), key=lambda r:float(r['blend_horisont']))
    refs = {'A': next(r for r in alts if r['alternativ']=='A'), 'sok_beste': best}
    rec, bench, captain, deltas, totals = [], [], [], [], []
    maxerr = 0
    for name,p in plans['felles']['planer'].items():
        acc = [0., 0.]
        for row in p['rows']:
            ids = row['tropp']; g = row['gw']
            assert len(set(ids)) == 15
            assert Counter(E[i]['element_type'] for i in ids) == {1:2,2:5,3:5,4:3}
            assert max(Counter(E[i]['team'] for i in ids).values())<=3
            assert row['bank']>=0
            for s,k in enumerate(SETS):
                v=sum(float(xp[i,g][k])*wt for i,wt in zip(ids,row['vekter']))-row['trekk']
                err=v-row['poeng'][s]; maxerr=max(maxerr,abs(err)); acc[s]+=v
                rec.append(dict(alternativ=name,gw=g,poengsett=k,gjenregnet=v,lagret=row['poeng'][s],avvik=err,trekk=row['trekk']))
            for i in ids:
                q=xp[i,g]; bad=E[i]['status'] in ['u','n','i','s'] or E[i].get('chance_of_playing_next_round')==0
                if i not in OWN:
                    assert not bad, ('Blokkert kjøp',name,g,i)
                if i in row['benk']:
                    bench.append(dict(alternativ=name,gw=g,id=i,navn=E[i]['web_name'],p_start=q['p_start'],status=E[i]['status'],opprinnelig_eid=int(i in OWN),under_halv=int(float(q['p_start'])<.5)))
        for s,k in enumerate(SETS):
            totals.append(dict(alternativ=name,poengsett=k,gjenregnet=sum(r['gjenregnet'] for r in rec if r['alternativ']==name and r['poengsett']==k),lagret=p['total_uten_BB'][s],avvik=acc[s]-p['total_uten_BB'][s]))
        # Kun kapteinsfølsomhet på den eksporterte R13-elleveren. Ingen nye planpoeng.
        xi=p['rows'][0]['elleve']
        for scenario in ['original','kalibreringsfolsomhet']:
            vals={}
            for i in xi:
                q=xp[i,13]; c=float(q['codex']); r=float(q['repo_hybrid']); price=float(q['pris']); pos=q['pos']
                dc=dr=0.
                if scenario!='original':
                    if pos=='MID':
                        dc=.63 if price<5 else .44 if price<7.5 else -.93 if price<10 else 0.
                        dr=-1.4 if 7.5<=price<10 else 0.
                    if pos=='FWD' and 5<=price<7.5: dc=.7
                vals[i]=(c+dc,r+dr,dc,dr)
            for i in xi:
                v=max((j for j in xi if j!=i), key=lambda j:(vals[j][0]+vals[j][1])/2)
                pp=float(xp[i,13]['p_spiller']); c,r,dc,dr=vals[i]
                ec=c+(1-pp)*vals[v][0]; er=r+(1-pp)*vals[v][1]
                captain.append(dict(alternativ=name,scenario=scenario,id=i,navn=E[i]['web_name'],vise=E[v]['web_name'],p_spiller=pp,codex=c,repo_hybrid=r,justering_codex=dc,justering_repo=dr,ekstrakopi_codex=ec,ekstrakopi_repo=er,ekstrakopi_blend=(ec+er)/2))
    for a in alts:
        for ref,b in refs.items():
            for horizon in ['runde','4r','horisont']:
                dc=float(a['codex_'+horizon])-float(b['codex_'+horizon]); dr=float(a['repo_hybrid_'+horizon])-float(b['repo_hybrid_'+horizon])
                deltas.append(dict(alternativ=a['alternativ'],referanse=ref,referanse_navn=b['alternativ'],horisont=horizon,delta_codex=dc,delta_repo=dr,delta_blend=(dc+dr)/2))
    tag='hoved' if folder==W/'motor' else folder.name
    write(OUT/(tag+'_gjenregning.csv'),rec)
    write(OUT/(tag+'_gjenregning_total.csv'),totals)
    write(OUT/(tag+'_benk.csv'),bench)
    write(OUT/(tag+'_kapteinsfolsomhet.csv'),captain)
    write(OUT/(tag+'_sammenligning.csv'),deltas)
    summary=dict(mappe=str(folder),antall_planer=len(plans['felles']['planer']),maks_rundeavvik=maxerr,maks_totalavvik=max(abs(r['avvik']) for r in totals),benk_under_halv=[r for r in bench if r['under_halv']],kjop_med_blokkert_status=0,sok_beste=best['alternativ'])
    (OUT/(tag+'_etterkontroll.json')).write_text(json.dumps(summary,ensure_ascii=False,indent=2))
    print(tag,'maks avvik',maxerr,'total',summary['maks_totalavvik'],'benkavvik',len(summary['benk_under_halv']))

for folder in [Path(p).resolve() for p in sys.argv[1:]] or [W/'motor']:
    check(folder)
