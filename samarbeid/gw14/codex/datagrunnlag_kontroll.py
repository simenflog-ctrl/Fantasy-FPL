"""Etterkontroll av rådata og motorens kjøpsunivers, ingen alternativ poengmodell."""
import csv, json, sys, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]; U=ROOT/'samarbeid/gw14'; OUT=U/'codex'
sys.path.insert(0,str(ROOT/'samarbeid/motor'))
from uke import Uke
import poeng

def write(name, rows):
    with (OUT/name).open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def read(p): return list(csv.DictReader(p.open()))
u=Uke.fra_mappe(U,14,19,bank=15,input_mappe=U/'motor/input');u.kontroller_input();u.kontroller_tropp()
md,ret=poeng.lag_minutter(u,overstyringer=U/'claude/minutter_overstyring.csv');pr=poeng.prognose(u,md,ret)
rows=[]
for i in pr.UI:
    p=u.ids[i];e=u.E[p]
    rows.append(dict(id=p,navn=e['web_name'],status=e['status'],sjanse=e.get('chance_of_playing_next_round'),p_start_R14=md[p,14][0],p_start_R15=md[p,15][0],min_p_start=min(md[p,g][0] for g in u.GWS)))
write('kjopsunivers.csv',rows)
raw=read(U/'motor/input/expected_points.csv');xp=read(U/'motor/spillerpoeng.csv')
tr=[]
for name in ['Haaland','B.Fernandes','Isak','Gibbs-White']:
    e=next(e for e in u.E.values() if e['web_name']==name);p=e['id'];h=u.history[p]['history'];played=[r for r in h if r['minutes']>0];last=[r for r in h if r['round']>=9]
    for x in [r for r in xp if int(r['id'])==p]:
        rr=[r for r in raw if int(r['element'])==p and int(r['gw'])==int(x['gw'])]
        tr.append(dict(id=p,navn=name,gw=x['gw'],poeng_bootstrap=e['total_points'],poeng_historikk=sum(r['total_points'] for r in h),spilte=len(played),snitt_spilt=sum(r['total_points'] for r in played)/len(played),snitt_runde=sum(r['total_points'] for r in h)/13,snitt_siste_fem=sum(r['total_points'] for r in last)/5,codex=x['codex'],repo_hybrid=x['repo_hybrid'],repo_raa=sum(float(r['xp']) for r in rr) if rr else '',motor_min=x['forventede_min'],repo_min=sum(float(r['exp_minutes']) for r in rr) if rr else ''))
write('toppspillere.csv',tr)
files=list((ROOT/'samarbeid/motor').glob('*.py'))+list((ROOT/'.claude/worktrees/xenodochial-swartz-6de304/samarbeid/motor').glob('*.py'))+list((U/'motor/input').glob('*.csv'))+[U/'motor/oppsett.json',U/'claude/minutter_overstyring.csv']
result=dict(kjopsunivers=len(rows),ulovlig_status=[r for r in rows if r['status'] in ['u','n','i','s'] or r['sjanse']==0],under_halv_start=[r for r in rows if r['min_p_start']<.5],lagstyrke_kamper=sorted(set(v[2] for v in pr.tm.values())),lagstyrke_siste=max(f['event'] for f in u.fx if f['finished'] and f['event']<=13),spillerhistorikk_siste=max(r['round'] for h in u.history.values() for r in h['history']),repo_R19_lik_codex=all(r['codex']==r['repo_hybrid'] for r in xp if r['gw']=='19'),inputkontroll='OK',kilde_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files})
(OUT/'datakontroll.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='kilde_sha256'},ensure_ascii=False,indent=2))
print([r for r in tr if r['gw']=='14'])
