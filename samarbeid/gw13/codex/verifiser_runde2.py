"""Verifiser egne eksportfiler; ingen skriving utenfor codex/."""
import json
from pathlib import Path
from collections import Counter
import numpy as np
import pandas as pd

O=Path(__file__).resolve().parent
W=O.parent
E={e['id']:e for e in json.loads((W/'data/bootstrap.json').read_text())['elements']}
sales={r['id']:round(10*r['salgspris']) for r in json.loads((W/'data/salgspriser.json').read_text())}
sp=pd.read_csv(W/'motor/spillerpoeng.csv').set_index(['id','gw'])
rows=[]
for f in sorted(O.glob('runde2_*_planer.json')):
    obj=json.loads(f.read_text())
    plans=[(k,p) for k,p in obj.items()] if f.name!='runde2_ft_planer.json' else [(ft+'_'+k,p) for ft,pp in obj.items() for k,p in pp.items()]
    for key,p in plans:
        error=0.
        first=p['rows'][0]
        actual_bank=1+sum(sales[i] for i in first['ut'])-sum(E[i]['now_cost'] for i in first['inn'])
        assert actual_bank==round(first['bank']*10)
        assert first['trekk']==4*max(0,len(first['inn'])-p['FT'])
        for r in p['rows']:
            ids=r['tropp']
            assert len(set(ids))==15
            assert Counter(E[i]['element_type'] for i in ids)=={1:2,2:5,3:5,4:3}
            assert max(Counter(E[i]['team'] for i in ids).values())<=3
            assert len(r['elleve'])==11 and len(r['benk'])==4
            assert set(r['elleve']).isdisjoint(r['benk']) and set(r['elleve']+r['benk'])==set(ids)
            assert r['kaptein'] in r['elleve'] and r['visekaptein'] in r['elleve'] and r['kaptein']!=r['visekaptein']
            for i in set(ids)-set(sales):
                assert E[i]['status'] not in ['u','n','i','s']
                assert E[i].get('chance_of_playing_next_round')!=0
            xp=sp.loc[[(i,r['gw']) for i in ids],['codex','repo_hybrid']].values
            calc=(xp*np.array(r['vekter'])[:,None]).sum(axis=0)-r['trekk']
            error=max(error,float(np.max(np.abs(calc-r['poeng']))))
        assert error<1e-5
        rows.append(dict(fil=f.name,plan=key,maks_avvik_avrundet_csv=error,status='OK'))
pd.DataFrame(rows).to_csv(O/'runde2_sluttverifikasjon.csv',index=False)
print('OK:',len(rows),'planer. Maks CSV-avvik',max(r['maks_avvik_avrundet_csv'] for r in rows))
