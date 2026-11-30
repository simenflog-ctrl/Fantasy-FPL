"""Runde 2: uendret motor; skriver bare i denne mappen. Ingen nettverk."""
import json
import sys
from pathlib import Path
import numpy as np
import pandas as pd

W = Path(__file__).resolve().parents[1]
O = W / 'codex'
sys.path.insert(0, str(W.parent / 'motor'))
import kjor
from motor import Motor
from lag import select, LUT, PERMS

def save(name, obj):
    (O/name).write_text(json.dumps(obj, ensure_ascii=False, indent=2, default=kjor.tall))

def csv(name, rows):
    pd.DataFrame(rows).to_csv(O/name, index=False)

def setup():
    o=json.loads((W/'motor/oppsett.json').read_text())
    r=kjor.kjor(W, ut=O/'runde2_poeng', oppsett=o, bare_poeng=True)
    u,pr=r['uke'],r['prognose']
    m=Motor(u,pr,ft=2,vekt=.5,bb_runder=[],fh_runder=[18],fh_start=18,tmp=O)
    return u,pr,m

def audit():
    u,pr,m=setup()
    plans=json.loads((W/'motor/planer.json').read_text())['felles']['planer']
    names=['A','C','Codex_Barnes','Codex_Enkel_GW','Selg_Odegaard']
    squads={k:m.ordered(u.ix[i] for i in plans[k]['rows'][0]['tropp']) for k in names}
    checks=[]
    for folder,mapping in [('codex/fh18_egne',{'A':'A','C':'C','Codex_Barnes':'Codex_Barnes','Codex_Enkel_GW':None,'Selg_Odegaard':None}),('codex/kortliste_skadesim',{'A':'A','C':'Behold_Odegaard','Codex_Enkel_GW':'Enkel_GW','Selg_Odegaard':'Selg_Odegaard'})]:
        other=json.loads((W/folder/'planer.json').read_text())['felles']['planer']
        for k,v in mapping.items():
            # Also match by exact initial squad, independent of labels.
            candidates=[(kk,p) for kk,p in other.items() if p['rows'][0]['tropp']==plans[k]['rows'][0]['tropp']]
            for kk,p in candidates:
                checks.append(dict(kilde=folder,plan=k,annen_plan=kk,maks_poengavvik=float(np.max(np.abs(np.array(p['normal'])-plans[k]['normal']))),like_rader=p['rows']==plans[k]['rows']))
    csv('runde2_samsvar.csv',checks)
    errors=[]
    for k,p in plans.items():
        for r in p['rows']:
            s=[u.ix[i] for i in r['tropp']]
            m.legal(np.array(s))
            val=(m.M[:,s,r['gw']-13]*np.array(r['vekter'])).sum(axis=1)-r['trekk']
            errors.append(dict(plan=k,gw=r['gw'],maks_avvik=float(np.max(np.abs(val-r['poeng'])))))
    csv('runde2_gjenregning.csv',errors)
    par=pd.read_csv(W/'motor/parvise.csv')
    par[par.alternativ.isin(names)&(par.referanse=='A')].to_csv(O/'runde2_parvise.csv',index=False)
    old=pd.read_csv(O/'kortliste_skadesim/parvise.csv')
    pairs=[]
    for a,b in [('C','Behold_Odegaard'),('Codex_Enkel_GW','Enkel_GW'),('Selg_Odegaard','Selg_Odegaard')]:
        x=par[(par.alternativ==a)&(par.referanse=='A')].sort_values(['p','poengsett'])
        y=old[(old.alternativ==b)&(old.referanse=='A')].sort_values(['p','poengsett'])
        if len(y):
            cols=['delta_snitt','andel_vinner','p10','p90','paret_SE','n']
            pairs.append(dict(plan=a,kortliste=b,rader=len(x),maks_avvik=float(np.max(np.abs(x[cols].values-y[cols].values)))))
    save('runde2_parvis_samsvar.json',pairs)
    # Fixed squads, no transfers/chips. Both separately optimized sets and common blend selection.
    fixed=[]
    for k in names[:4]:
        s=squads[k]
        for t in range(5):
            for mode,pred in [('codex',m.M[0]),('repo_hybrid',m.M[1]),('felles_blend',m.BLEND)]:
                z=select(s,pred[:,t],m.PP[:,t],u.POS,LUT,PERMS,True,False)
                vals=(m.M[:,s,t]*z[1]).sum(axis=1)
                fixed.append(dict(plan=k,gw=t+13,valg=mode,codex=vals[0],repo_hybrid=vals[1],blend=vals.mean(),elleve=u.navn(s[z[2]]),benk=u.navn(s[z[3]]),kaptein=u.navn([s[z[4]]]),vise=u.navn([s[z[5]]])))
    csv('runde2_fast_tropp.csv',fixed)
    # Generate missing FT1 and FT3 ownership paths using exactly the original engine.
    m.lag_maler()
    ftplans={2:{k:plans[k] for k in names}}
    for ft in [1,3]:
        ftplans[ft]={k:m.bane(s,ft0=ft,fh=18,full=True) for k,s in squads.items()}
    save('runde2_ft_planer.json',ftplans)
    reference=pd.read_csv(W/'motor/ft_folsomhet.csv')
    ftcheck=[]
    for ft in [1,3]:
        for k,p in ftplans[ft].items():
            ref=reference[(reference.FT==ft)&(reference.alternativ==k)].iloc[0]
            ftcheck.append(dict(FT=ft,plan=k,avvik_codex=p['total_uten_BB'][0]-ref.codex_horisont,avvik_repo=p['total_uten_BB'][1]-ref.repo_hybrid_horisont))
    csv('runde2_ft_samsvar.csv',ftcheck)
    bias=np.zeros((2,u.N))
    classes=[]
    for i,p in enumerate(u.ids):
        pos=u.POS[i]; price=u.COST[i]/10
        cls='<5.0' if price<5 else '5.0-7.4' if price<7.5 else '7.5-9.9' if price<10 else '>=10'
        if pos==3:
            bias[0,i]=.63 if price<5 else .44 if price<7.5 else -.93 if price<10 else 0
            bias[1,i]=-1.4 if 7.5<=price<10 else 0
        if pos==4 and 5<=price<7.5: bias[0,i]=.7
        classes.append(dict(id=p,navn=u.E[p]['web_name'],pos=int(pos),pris=price,klasse=cls,codex=bias[0,i],repo=bias[1,i]))
    csv('runde2_bias_klasser.csv',classes)
    rows=[]
    contributions=[]
    for ft,pp in ftplans.items():
        for k,p in pp.items():
            delta=np.zeros(2)
            for r in p['rows']:
                for pid,weight in zip(r['tropp'],r['vekter']):
                    i=u.ix[pid]
                    d=bias[:,i]*weight
                    delta+=d
                    contributions.append(dict(FT=ft,plan=k,gw=r['gw'],id=pid,navn=u.E[pid]['web_name'],vekt=weight,p_spiller=m.PP[i,r['gw']-13],bias_codex=d[0],bias_repo=d[1]))
            v=np.array(p['total_uten_BB'])
            rows.append(dict(FT=ft,plan=k,codex=v[0],repo=v[1],blend=v.mean(),justert_codex=(v+delta)[0],justert_repo=(v+delta)[1],justert_blend=(v+delta).mean()))
    csv('runde2_bias_total.csv',rows)
    csv('runde2_bias_bidrag.csv',contributions)
    save('runde2_status.json',dict(status='OK',maks_gjenregning=max(r['maks_avvik'] for r in errors)))
    print('AUDIT FERDIG',flush=True)

def search():
    """All legal specified-sale pairs/singles; all one-transfer extensions of C retaining Odegaard.

    Screen every squad with engine approx across four windows and three sets, then bane(full=False);
    exact exhaustive selection for top 20 per score set.
    Search still inherits the engine's heuristic future transfer policy.
    """
    u,pr,m=setup()
    m.lag_maler()
    original_templates=m.TEMPLATES.copy()
    cases=[('barnes_ute',{453},2),('silva_ute',{566},2),('tre_ft',set(),3)]
    for case,banned,ft in cases:
        m.UI=np.array([i for i in pr.UI if u.ids[i] not in banned])
        # Templates are built with unavailable players excluded, so later FH cannot reintroduce them.
        m.TEMPLATES=[]
        m.lag_maler()
        squads={tuple(m.ORIG):m.ORIG.copy()}
        def add(out,inc):
            try:
                s=m.tropp_etter(out,inc)
            except (AssertionError,ValueError):
                return
            squads[tuple(s)]=s
        if case=='tre_ft':
            base=m.tropp_etter([330,427],[453,566]); add([330,427],[453,566])
            for out in base:
                pid=u.ids[out]
                if pid in [15,453,566]: continue
                for inc in m.UI:
                    if inc in base or u.POS[inc]!=u.POS[out]: continue
                    add([330,427,pid],[453,566,u.ids[inc]])
        else:
            defs=[u.ids[i] for i in m.UI if u.POS[i]==2 and i not in m.ORIG]
            mids=[u.ids[i] for i in m.UI if u.POS[i]==3 and i not in m.ORIG]
            for d in defs:
                add([330],[d])
                for mid in mids: add([330,427],[d,mid])
            for mid in mids: add([427],[mid])
        print(case,'lovlige tropper',len(squads),flush=True)
        quick=[]; index=list(squads.values()); ss=np.array(index)
        shortlist=set(); screening=[]
        for model,pred in [('codex',m.M[0]),('repo_hybrid',m.M[1]),('blend',m.BLEND)]:
            for cols in [[0],list(range(4)),list(range(5)),[0,1,2,3,4,6]]:
                values=m.approx(ss,pred,m.PP,cols)
                shortlist.update(np.argsort(-values,kind='stable')[:25].tolist())
                for j,v in enumerate(values): screening.append(dict(kandidat=j,poengsett=model,vindu=' '.join(str(t+13) for t in cols),tilnaerming=v))
        # All legal single transfers are evaluated, including doing nothing.
        for j,s in enumerate(index):
            if len(set(s)-set(m.ORIG))<=1 or {u.ids[i] for i in s if i not in m.ORIG}=={453,566}:shortlist.add(j)
        csv('runde2_'+case+'_siling.csv',screening)
        print(case,'baner etter siling',len(shortlist),flush=True)
        for count,j in enumerate(sorted(shortlist)):
            s=index[j]
            p=m.bane(s,ft0=ft,fh=18,full=False)
            row=m.alternativ(str(j),p,None,case); row['sok']='kort_elleverliste'
            quick.append(row)
            if count%50==0: print(case,count,flush=True)
        csv('runde2_'+case+'_alle.csv',quick)
        q=pd.DataFrame(quick)
        top=set()
        for col in ['codex_horisont','repo_hybrid_horisont','blend_horisont']:
            top.update(q.nlargest(20,col).alternativ.astype(int))
        # Explicit controls: zero, Barnes/Silva-only where legal, and same C for FT3.
        for j,s in enumerate(index):
            ins={u.ids[i] for i in s if i not in m.ORIG}
            if ins in [set(),{453},{566},{453,566}]:top.add(j)
        final=[]; plans={}
        for j in sorted(top):
            p=m.bane(index[j],ft0=ft,fh=18,full=True)
            row=m.alternativ(str(j),p,None,case); final.append(row); plans[str(j)]=p
        csv('runde2_'+case+'_finale.csv',final)
        save('runde2_'+case+'_planer.json',plans)
        save('runde2_'+case+'_oppsett.json',dict(FT=ft,FH=18,skadesim=False,utestengt_fra_kjopsunivers=sorted(banned),antall_lovlige=len(index),antall_baner=len(shortlist),antall_uttommende=len(final),begrensning='Alle enkeltbytter og par med salg bare Bogle/Mbeumo; tre_ft: alle ettbytteutvidelser av C som beholder Odegaard. Siling: topp 25 per poengsett i fire vinduer med Motor.approx, pluss alle enkeltbytter. Beste testede, ikke bevist globalt optimum. Utestengte spillere kan ikke kjopes i R13-R19.'))
        print(case,'FERDIG',pd.DataFrame(final).nlargest(5,'blend_horisont')[['ut','inn','blend_horisont']].to_string(index=False),flush=True)

if __name__=='__main__':
    (search if len(sys.argv)>1 and sys.argv[1]=='search' else audit)()
