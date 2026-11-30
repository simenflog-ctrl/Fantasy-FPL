"""Reserver ved ukjent fraværslengde: tilbake R14 eller ikke kjøpbar ut R19.
Uendret motor. Alle nye filer i codex/."""
import json
import numpy as np
import pandas as pd
from runde2 import setup,O,save,csv

u,pr,m=setup()
for case,banned in [('barnes_ute',453),('silva_ute',566)]:
    candidates=pd.read_csv(O/f'runde2_{case}_alle.csv').fillna('')
    def ids(value):
        return [int(x) for x in str(value).split()] if value!='' else []
    squads={str(r.alternativ):m.tropp_etter(ids(r.ut_id),ids(r.inn_id)) for r in candidates.itertuples()}
    ns={str(r.alternativ):len(ids(r.inn_id)) for r in candidates.itertuples()}
    for duration in ['retur_R14','ute_til_R19']:
        m.UI=pr.UI.copy() if duration=='retur_R14' else np.array([i for i in pr.UI if u.ids[i]!=banned])
        m.TEMPLATES=[];m.lag_maler()
        out=[];paths={}
        # Every legal single, including zero, with 1 FT, exhaustive selection.
        for key,s in squads.items():
            if ns[key]>1:continue
            p=m.bane(s,ft0=1,fh=18,full=True)
            out.append(m.alternativ(key,p,None,case));paths['1_'+key]=p
        # All screened candidates with 2 FT; exact selection for the leading pairs and singles.
        quick=[]
        for key,s in squads.items():
            p=m.bane(s,ft0=2,fh=18,full=False)
            quick.append(m.alternativ(key,p,None,case))
        q=pd.DataFrame(quick)
        csv(f'runde2_{case}_{duration}_alle.csv',quick)
        top=set()
        for col in ['codex_horisont','repo_hybrid_horisont','blend_horisont']:
            top.update(q.nlargest(15,col).alternativ)
            singles=q[q.alternativ.map(ns)<=1]
            top.update(singles.nlargest(5,col).alternativ)
        for key,s in squads.items():
            if ns[key]==0 or {u.ids[i] for i in s if i not in m.ORIG}=={453}:top.add(key)
        for key in sorted(top,key=int):
            p=m.bane(squads[key],ft0=2,fh=18,full=True)
            out.append(m.alternativ(key,p,None,case));paths['2_'+key]=p
        csv(f'runde2_{case}_{duration}_finale.csv',out)
        save(f'runde2_{case}_{duration}_planer.json',paths)
        print(case,duration,'FERDIG',pd.DataFrame(out).sort_values('blend_horisont',ascending=False).groupby('FT').head(3)[['FT','ut','inn','blend_horisont']].to_string(index=False),flush=True)
