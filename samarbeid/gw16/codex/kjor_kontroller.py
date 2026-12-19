import sys,json,copy,csv
from pathlib import Path
sys.path.insert(0,'samarbeid/motor')
import kjor
b=Path('samarbeid/gw16'); out=b/'codex'
o=copy.deepcopy(json.load(open(b/'motor/oppsett.json'))); o['skadesim']['trekk']=0
sp=list(csv.DictReader(open(b/'motor/spillerpoeng.csv')))
e={r['id']:r for r in json.load(open(b/'data/bootstrap.json'))['elements']}
owned={r['id'] for r in json.load(open(b/'data/salgspriser.json'))}
top=[]
for r in sp:
 i=int(r['id'])
 if r['gw']=='16' and r['pos']=='MID' and float(r['pris'])<=6.8 and i not in owned and e[i]['status'] not in ['u','n','i','s'] and e[i]['chance_of_playing_next_round']!=0 and float(r['p_start'])>=.5:
  top.append((sum(float(x['blend']) for x in sp if x['id']==r['id']),i,r['navn']))
top=sorted(top,reverse=True)[:3]
o['alternativer'] += [{'navn':'Codex_ONien','ut':[112],'inn':[539]}, {'navn':'Codex_Keeper','ut':[385],'inn':[109]}, {'navn':'Codex_Justin','ut':[332],'inn':[598]}]+[{'navn':f'Codex_Odegaard_{i}','ut':[15],'inn':[i]} for _,i,_ in top]
(out/'utvidet_oppsett.json').write_text(json.dumps(o,ensure_ascii=False,indent=2))
print('Tillegg',o['alternativer'],flush=True)
kjor.kjor(str(b),ut=str(out/'utvidet'),oppsett=o)
# Uttalt følsomhet, ingen ny lagnyhet: Van Hecke samme startnivå som stabile friske startere.
rows=list(csv.DictReader(open(b/'motor/minutter.csv')))
for r in rows:
 if r['id']=='112':
  r['forventede_min']=str(round(float(r['forventede_min'])*.9463/float(r['p_start']),2)); r['p_start']='0.9463'; r['kilde']='Codex følsomhet: frisk fast starter, ikke verifisert lagnyhet'
f=out/'van_hecke_frisk_minutter.csv'
with open(f,'w') as h:
 w=csv.DictWriter(h,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
o['minuttabell']=str(f.resolve())
(out/'van_hecke_frisk_oppsett.json').write_text(json.dumps(o,ensure_ascii=False,indent=2))
kjor.kjor(str(b),ut=str(out/'van_hecke_frisk'),oppsett=o)
print('Begge kontrollkjøringer ferdige',flush=True)
