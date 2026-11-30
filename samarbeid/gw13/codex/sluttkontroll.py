"""Verifiser ferdigleveransen og sammenlign parede skadeverdener mellom kjøringer."""
import csv
import hashlib
import json
from pathlib import Path
import numpy as np

D=Path(__file__).resolve().parent
W=D.parent
def read(p):
    with p.open() as f: return list(csv.DictReader(f))
def js(p): return json.loads(p.read_text())
def trials(p):
    return {(r['alternativ'],float(r['p']),int(r['verden'])):np.array([float(r[k]) for k in ['codex','repo_hybrid','blend']]) for r in read(p)}
paths=[W/'motor',D/'fh18_egne',D/'kortliste_skadesim']
checks={str(p.relative_to(W)):js(p/'kontroll.json') for p in paths}
assert all(c['status']=='OK' for c in checks.values())
initial=js(D/'datakontroll.json')['hash']
hashes={}
root=W.parents[1]
for filename,h in initial.items():
    actual=hashlib.sha256((root/filename).read_bytes()).hexdigest()
    assert actual==h, filename
    hashes[filename]=actual
m=trials(W/'motor/skadetrekk.csv')
q=trials(D/'kortliste_skadesim/skadetrekk.csv')
errors={}
for main,short in [('A','A'),('B','Enkel_GW'),('C','Selg_Odegaard')]:
    err=max(float(np.abs(m[main,rate,n]-q[short,rate,n]).max()) for rate in [.01,.02] for n in range(200))
    assert err<1e-9
    errors[main+'='+short]=err
rows=[]
for rate in [.01,.02]:
    recommended=np.array([q['Behold_Odegaard',rate,n] for n in range(200)])
    for name in ['A','B','C','D3','Claude_P','Claude_P2','Claude_P3']:
        v=recommended-np.array([m[name,rate,n] for n in range(200)])
        for j,k in enumerate(['codex','repo_hybrid','blend']):
            a=v[:,j]
            rows.append(dict(rate=rate,plan='Barnes_Silva',referanse=name,poengsett=k,n=len(a),delta_snitt=float(a.mean()),p10=float(np.quantile(a,.1)),p90=float(np.quantile(a,.9)),paret_SE=float(a.std(ddof=1)/np.sqrt(len(a))),andel_vinner=float((a>1e-9).mean())))
with (D/'paret_anbefaling.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
required=['spillerpoeng.csv','minutter.csv','lagstyrke.csv','alternativer.csv','alternativer_felles.csv','chiprutenett.csv','chiprutenett_egne.csv','kapteiner.csv','ft_folsomhet.csv','byttesok.csv','planer.json','skadesim.csv','parvise.csv','skadetrekk.csv','kontroll.json']
assert all((W/'motor'/p).exists() for p in required)
text=(D/'kontroll.md').read_text()
assert all(('## '+str(n)+'.') in text for n in range(1,10))
out=dict(status='OK',status_kjoringer={p:c['status'] for p,c in checks.items()},inndata_uendret=hashes,samme_skadeverdener_maks_avvik=errors,antall_simulerte_rader_hoved=len(m),antall_simulerte_rader_kortliste=len(q),antall_pakrevde_punkter=9,alle_hovedutdata_finnes=True)
(D/'sluttkontroll.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print(json.dumps(out,ensure_ascii=False,indent=2))
