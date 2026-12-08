"""Kontrollerer parede differanser fra motorens allerede genererte skadeverdener."""
from pathlib import Path
import csv,json,statistics,math
p=Path(__file__).resolve().parents[1]
raw=list(csv.DictReader(open(p/'motor/skadetrekk.csv')));paired=list(csv.DictReader(open(p/'motor/parvise.csv')))
world={(r['p'],r['verden'],r['alternativ']):r for r in raw};rows=[];maxerr=0
for rate in ['0.01','0.02']:
 worlds=sorted({r['verden'] for r in raw if r['p']==rate})
 assert len(worlds)==200
 for plan in ['A','B','C','D3','D4','Claude_P','Claude_P2','Claude_P3']:
  for ref in ['A','B']:
   for m in ['codex','repo_hybrid','blend']:
    d=[float(world[rate,w,plan][m])-float(world[rate,w,ref][m]) for w in worlds]
    mean=statistics.mean(d);se=statistics.stdev(d)/math.sqrt(len(d))
    rows.append({'p':rate,'alternativ':plan,'referanse':ref,'poengsett':m,'delta_snitt':mean,'paret_SE':se,'andel_vinner':sum(x>0 for x in d)/len(d),'n':len(d)})
    if ref=='A':
     original=next(r for r in paired if r['p']==rate and r['alternativ']==plan and r['poengsett']==m)
     maxerr=max(maxerr,abs(mean-float(original['delta_snitt'])),abs(se-float(original['paret_SE'])))
with open(p/'codex/skade_kontroll.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
(p/'codex/skade_kontroll.json').write_text(json.dumps({'rader':len(raw),'verdener_per_rate':200,'maks_avvik_snitt_og_SE':maxerr},indent=2)+'\n')
print('Paret kontroll:',len(raw),'rader; maks avvik',maxerr)
