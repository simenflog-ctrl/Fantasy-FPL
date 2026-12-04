import csv,json,hashlib,math
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];U=ROOT/'samarbeid/gw14';O=U/'codex'
def rows(p):return list(csv.DictReader(p.open()))
out=[]
for fn in ['spillerpoeng.csv','minutter.csv','lagstyrke.csv','alternativer.csv','alternativer_felles.csv','byttesok.csv','chiprutenett.csv','chiprutenett_egne.csv','ft_folsomhet.csv','kapteiner.csv','skadesim.csv','parvise.csv','skadetrekk.csv']:
 a=U/'motor'/fn;b=O/'fh_naa'/fn
 if not a.exists() or not b.exists():out.append(dict(fil=fn,status='VENTER',main_rader='',gren_rader='',main_rader_som_avviker='',ekstra_grenrader='',identiske_bytes=False));continue
 aa=rows(a);bb=rows(b);keys=list(aa[0]);ac=Counter(tuple(r[k] for k in keys) for r in aa);bc=Counter(tuple(r.get(k,'') for k in keys) for r in bb)
 missing=sum((ac-bc).values());extra=sum((bc-ac).values())
 out.append(dict(fil=fn,status='OK' if missing==0 else 'AVVIK',main_rader=len(aa),gren_rader=len(bb),main_rader_som_avviker=missing,ekstra_grenrader=extra,identiske_bytes=a.read_bytes()==b.read_bytes()))
with (O/'main_mot_fh14_filer.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
# Rekursiv sammenlikning av eksisterende plannøkler. Bare nye grennøkler tillates.
a=json.loads((U/'motor/planer.json').read_text());b=json.loads((O/'fh_naa/planer.json').read_text());diff=[]
def cmp(a,b,path=''):
 if isinstance(a,dict):
  for k,v in a.items():
   if k not in b:diff.append(path+'/'+k)
   else:cmp(v,b[k],path+'/'+k)
 elif isinstance(a,list):
  if len(a)!=len(b):diff.append(path+'/lengde')
  else:
   for i,(x,y) in enumerate(zip(a,b)):cmp(x,y,path+'/'+str(i))
 elif isinstance(a,float) and math.isnan(a):
  if not (isinstance(b,float) and math.isnan(b)):diff.append(path)
 elif a!=b:diff.append(path)
cmp(a,b)
initial=json.loads((O/'datakontroll.json').read_text())['kilde_sha256']
changed=[p for p,v in initial.items() if hashlib.sha256((ROOT/p).read_bytes()).hexdigest()!=v]
(O/'samsvar.json').write_text(json.dumps(dict(main_mot_fh14_planavvik=diff,beskyttede_kilder_endret=changed,kontrollerte_kilder=len(initial),csv_ferdig=all(x['status']!='VENTER' for x in out),csv_avvik=[r for r in out if r['status']=='AVVIK']),ensure_ascii=False,indent=2))
print(json.loads((O/'samsvar.json').read_text()))
