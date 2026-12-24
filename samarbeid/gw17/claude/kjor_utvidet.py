"""Utvidet kjøring: flere trygge enkeltbytter. Bruk: python kjor_utvidet.py <ut> <trekk> [overstyringsfil] [kun navn,...]"""
import sys,json;sys.path.insert(0,'samarbeid/motor');import kjor
b={e['id']:e for e in json.load(open('samarbeid/gw17/data/bootstrap.json'))['elements']}
o=json.load(open('samarbeid/gw17/motor/oppsett.json'));o['skadesim']['trekk']=int(sys.argv[2])
if len(sys.argv)>3 and sys.argv[3]!='-': o['overstyringer']='claude/'+sys.argv[3]
f=lambda n:[i for i,e in b.items() if e['web_name']==n and e['element_type']==2 and e['status']=='a']
th,br=f('Thomas'),f('Branthwaite');assert len(br)==1,br
E=[('Barry_CL',249,346),('Justin_Branthwaite',332,br[0])]+[('ONien_Thomas%s'%(i if len(th)>1 else ''),539,i) for i in th if b[i]['now_cost']<=52]
o['alternativer']+=[dict(navn=n,ut=[u],inn=[i]) for n,u,i in E]
if len(sys.argv)>4: o['alternativer']=[a for a in o['alternativer'] if a['navn'] in sys.argv[4].split(',')]
kjor.kjor('samarbeid/gw17',ut='samarbeid/gw17/claude/'+sys.argv[1],oppsett=o)
