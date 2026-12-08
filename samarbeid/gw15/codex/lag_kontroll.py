"""Formaterer kontrollen fra frosne data og motorutdata; ingen egen poengmodell."""
from pathlib import Path
import json,csv
P=Path(__file__).resolve().parents[1]
def j(f):return json.load(open(P/f))
def c(f):return list(csv.DictReader(open(P/f)))
def index(rows):return {r['alternativ']:r for r in rows}
def fmt(x):return f'{float(x):.2f}'
def pair(v,signed=False):return ' / '.join((f'{float(x):+.2f}' if signed else fmt(x)) for x in v)
def vals(r,s='horisont'):return [float(r[m+'_'+s]) for m in ['codex','repo_hybrid']]
def diff(r,b,s='horisont'):return [x-y for x,y in zip(vals(r,s),vals(b,s))]
def table(head,rows):return '\n'.join(['| '+' | '.join(head)+' |','| '+' | '.join(['---']*len(head))+' |']+['| '+' | '.join(map(str,r))+' |' for r in rows])
a=index(c('motor/alternativer_felles.csv'));ft=index(c('motor/ft_folsomhet.csv'));check=j('motor/kontroll.json');audit=j('codex/etterregning.json')
bs={r['id']:r for r in j('data/bootstrap.json')['elements']};sp=c('motor/spillerpoeng.csv');xp=c('motor/input/expected_points.csv')
lines=['# Kontroll R15',
'**Anbefaling: Tavernier (68) → Gibbs-White (480), ett gratisbytte, bank £0,1m.**',
'Enig i Claude_P. Kaptein Haaland, visekaptein Gibbs-White. Ved rull: Haaland / De Cuyper.',
f"Claude_P − A: R15 og R15–R19 **{pair(diff(a['Claude_P'],a['A']),True)}**; blanding +{fmt(float(a['Claude_P']['blend_horisont'])-float(a['A']['blend_horisont']))}.",
f"Råvinner B selger Ødegaard, men B − Claude_P = {pair(diff(a['B'],a['Claude_P']),True)}; Ødegaard-regelen blokkerer salget.",
'Blant tillatte planer er X = R = Claude_P; S = 1,00. Skjevhetsfølsomheten beholder positiv gevinst i begge sett.',
'Pris: én ugunstig £0,1m-bevegelse tåles; to gjør P ufinansierbar. Da er Trafford → Verbruggen beste ettbytte i stresstesten.',
'**Skadetest: avventer sluttresultat.**' if check.get('status')!='OK' else '**Skadetest: se punkt 5; maskinens råvalg er ikke den tillatte anbefalingen.**',
'', 'Tallpar er **codex / repo_hybrid**. Alle poeng er forventningsverdier etter trekk. Kilder er relative til `samarbeid/gw15/`, med mindre annet er angitt. Verifiserte API-data er øyeblikksbildet 8. desember; fremtidig spilletid, skader og byttebaner er modellantakelser. Ingen ny datafrysing, nettbruk eller kontoendring.',
'', '## 1. Status og avvik',
f"Motorstatus: **{check.get('status')}**. Maskinvalg: **{check.get('valg','B (fra planer.json)')}**. Største interne gjenregningsavvik: **{check.get('maks_avvik_gjenregning','avventer')}**. Kilde: `motor/kontroll.json`.",
'Salgsprisene er kontrollert mot alle 15 priser i oppdraget: ingen avvik. Sum £98,9m + bank £1,5m = £100,4m (`data/salgspriser.json`, `motor/kontroll.json`). Ingen blanke/doble runder i horisonten.',
'Verifisert oppsett: R15–R19, 1 FT, vekt 0,5, ingen BB/FH, behold [15]; 200 skadetrekk ved ratene 0,01 og 0,02, frø 7089878. FT 2 er bare følsomhet. Kilde: `motor/oppsett.json`. Free Hit-retur og gratisbytter legges til grunn som verifisert i oppdraget og Claudes `forutsetninger.md`.',
'Motorens `behold` beskytter senere ordinære bytter, ikke søkets salg nå. Derfor er teknisk status OK ikke en godkjenning av Ødegaard-salget. Repo-runde 20 brukes ikke i beslutningshorisonten; input-hasher finnes i kontrollfilen og er kontrollert mot begge frosne inputfiler. A-troppen er også kontrollert mot de 15 ID-ene i salgsprisfilen.',
'', '## 2. Gjenregning',
'For hver runde: sum(spillerpoeng × planens `vekter`) − `trekk`; summer så R15–R19. Vektene inkluderer forventede innbyttere og kaptein/visekaptein. Brukte `motor/planer.json → felles.planer` og `motor/spillerpoeng.csv`, ikke motorens ferdige totalsum som regnegrunnlag. Resultat: `codex/etterregning.json`.',
table(['Plan','R15 gjenregnet','R15–R19 gjenregnet'],[[n,pair(audit['gjenregning'][n]['runder'][0]['poeng']),pair(audit['gjenregning'][n]['horisont'])] for n in ['A','B','Claude_P']]),
f"B − A: R15 {pair(diff(a['B'],a['A'],'runde'),True)}; horisont {pair(diff(a['B'],a['A']),True)}. Alle åtte planer er gjenregnet; største rundeavvik {max(r['maks_avvik'] for r in audit['gjenregning'].values()):.8f} poeng, som skyldes CSV-avrunding.",
'A kjøper Gibbs-White og Muharemović i R16. P kjøper Gibbs-White nå og Muharemović i R16; resten av den ordinære eierbanen er lik. Derfor er P − A over horisonten lik gevinsten i R15, ikke fem ganger spillerforskjellen.',
'', '## 3. Toppspillernes nivå',
'Observert snitt = API-feltet `points_per_game` (avrundet per spilt kamp, ikke total/14). Modellgjennomsnittet er fem fremtidige runder, én kamp per runde. Rå repo-xP har ikke motorens minuttjustering. Kilder: `data/bootstrap.json`, `motor/spillerpoeng.csv`, `motor/input/expected_points.csv`.']
rows=[]
for i in [411,426,480,366,379]:
 rr=[r for r in sp if int(r['id'])==i and 15<=int(r['gw'])<=19];r=next(r for r in rr if r['gw']=='15');xx=[r for r in xp if int(r['element'])==i and 15<=int(r['gw'])<=19]
 rows.append([bs[i]['web_name'],bs[i]['points_per_game'],pair([r['codex'],r['repo_hybrid']]),pair([sum(float(z[m]) for z in rr)/5 for m in ['codex','repo_hybrid']]),fmt(sum(float(z['xp']) for z in xx if z['gw']=='15'))+' / '+fmt(sum(float(z['xp']) for z in xx))])
lines += [table(['Spiller','Observert/kamp','Modell R15','Modell snitt R15–19','Rå repo R15 / horisont'],rows),
'Repo_hybrid ligger særlig høyt for Haaland og B.Fernandes mot historisk snitt; codex ligger lavere for alle fem. Dette er en nivåkontroll, ikke bevis for feil: motstand og spilletid varierer. Gibbs-White/Wirtz tilhører den tydelig overvurderte repo-prisklassen; følsomhet følger i punkt 8. Claudes eldre formulering om tydelig repo-topp-ti-skjevhet i `forslag.md` er overstyrt av oppdragets nyere fakta.',
'', '## 4. Kjøpsunivers',
'Kontrollert alle kjøp i alle fem runder for de åtte fellesplanene mot `data/bootstrap.json`: alle har status `a`, og ingen har 0 % sjanse. `None` betyr manglende prosent, ikke 0 %. Ingen benkespillere i disse planene har p_start < 0,5. Kjøpsloggen og benkavvik finnes i `codex/etterregning.json`; dette gjelder de konkrete planene, ikke en påstand om alle teoretisk mulige spillere.',
f"Unike kjøpte spillere: {', '.join(sorted({r['navn'] for r in audit['kjop']}))}. Laveste p_start blant kjøpene: {min(float(r['p_start']) for r in audit['kjop']):.4f} (Thomas-Asante). Motoren oppgir {check.get('kjopsunivers')} spillere i kjøpsuniverset.",
'', 'Ekstrakjøringene bank14, bank13 og dekning er kontrollert på samme måte: ingen status-/0 %-avvik og ingen benk med p_start <0,5. Kilde: `codex/ekstra_universkontroll.json`.', '', '## 5. Søksdekning, Claude og paret skadetest',
'Kilde: `motor/alternativer_felles.csv`. R15 og horisont er netto etter trekk. A er rull; B–D4 er søkets råvinnere per antall bytter, før Ødegaard-regelen.',
table(['Plan','Ut → inn','Trekk R15','R15','R15–R19','Blanding'],[[n,(r['ut']+' → '+r['inn']) if r['ut'] else 'Rull',r['poengtrekk_runde'],pair(vals(r,'runde')),pair(vals(r)),fmt(r['blend_horisont'])] for n,r in a.items()]),
table(['Plan','R15 mot A','Horisont mot A','R15 mot B','Horisont mot B'],[[n,pair(diff(a[n],a['A'],'runde'),True),pair(diff(a[n],a['A']),True),pair(diff(a[n],a['B'],'runde'),True),pair(diff(a[n],a['B']),True)] for n in ['Claude_P','Claude_P2','Claude_P3']]),
'Søket vurderte 1/15/27/8/8 kandidater med 0/1/2/3/4 bytter (`motor/byttesok.csv`); det er et begrenset søk, ingen global optimalitetsgaranti. Gibbs-White, Wirtz, Mbeumo, Dewsbury-Hall og forsvarsalternativene Mukiele/Muharemović/Hill er dekket. P3 ble ikke generert som ettbytte, men er eksplisitt vurdert og taper i blandingen. B.Fernandes er dekket i flerbytteplanene.',
'Ødegaard: beste undersøkte salg er B; beste bevaring er P. Forskjellen +1,73 / −0,87 oppfyller ikke >3 i begge sett. C, D3 og D4 selger også Ødegaard og ligger lavere. Ingen anbefaling om trekk.',
'FT 2, kun følsomhet (`motor/ft_folsomhet.csv`):',
table(['Plan','R15–R19 med FT 2','Endring fra FT 1'],[[n,pair(vals(ft[n])),pair(diff(ft[n],a[n]),True)] for n in ['A','B','C','Claude_P','Claude_P2','Claude_P3']]),
'Paret skadetest: avventer `motor/parvise.csv` og `motor/skadesim.csv`.',
'', '## 6. Beslutningsregelen',
f"Uten Ødegaard-filter: X = B ({pair(vals(a['B']))}; blanding {fmt(a['B']['blend_horisont'])}); R = B fordi B også er positiv mot A i begge sett. S = max(1,00; 0,8061; 0,7415) = 1,00. X − R = 0 / 0; regelen velger X, men handlingen er blokkert av Ødegaard-regelen.",
f"Etter det bindende Ødegaard-filteret: **X = R = Claude_P**, total {pair(vals(a['Claude_P']))}, blanding {fmt(a['Claude_P']['blend_horisont'])}. Med FT 2 faller P med {pair([-x for x in diff(ft['Claude_P'],a['Claude_P'])])}; **S = 1,00**. X − R = 0 / 0, ingen fortegnsuenighet. Regelen velger derfor **X = P**, ikke rull. En gevinst under 1 i codex alene utløser ikke bytte til A etter den avtalte regelen.",
'', '## 7. Prisrisiko',
'Egne motorkjøringer, uendrede poengfiler og ingen skadesimulering: `codex/bank14/` og `codex/bank13/`. Bankreduksjonen er den etterspurte likviditetsproxyen, ikke en ny prisprognose. Sammenlign alltid mot A ved samme bank.']
rows=[]
for bank,n in [(1.4,'bank14'),(1.3,'bank13')]:
 aa=index(c('codex/'+n+'/alternativer_felles.csv'))
 for key in (['A','B','Claude_P'] if n=='bank14' else ['A','B']):
  r=aa[key];rows.append([fmt(bank),key,(r['ut']+' → '+r['inn']) if r['ut'] else 'Rull',r['bank_etter'],pair(vals(r)),pair(diff(r,aa['A']),True)])
lines += [table(['Startbank','Plan','Handling','Bank etter','R15–R19','Gevinst mot samme A'],rows),
'Bank 1,4: B er råbeste ettbytte, men også her blokkerer Ødegaard-regelen; P er beste ettbytte som beholder ham. Bank 1,3: B er Trafford → Verbruggen, som beholder Ødegaard. P/P2 koster £8,0m mot £7,9m tilgjengelig og er utelatt i denne kjøringen. Første forsøk stoppet nettopp med `Ikke råd til byttene`; dokumentert i `codex/prisrisiko.log`, korrigert oppsett i `codex/bank13_oppsett.json`, fullført kjøring i `codex/bank13.log`.',
'Dagens bytte tåler én ugunstig £0,1m-bevegelse (bank 0,0), men ikke to. Dette er ingen prognose om at prisene faktisk vil flytte seg. Prisvinduene 9.–11. desember og nyhetsoppfølging torsdag–fredag er forutsetninger fra Claude. Den lille gevinsten må ikke fremstilles som sikker realisert gevinst.',
'', 'Et nært prisrobust alternativ ved dagens bank er Trafford (385) → Verbruggen (109), pris £4,8m og bank £1,8m. Ekstrakjøringen gir −0,01 / +0,79 mot A og ligger 1,02 blandingspoeng bak P. Kjøpet har langt mer margin enn P ved de to beskrevne prisbevegelsene. Ved bank 1,3 gir samme kjøp bank £1,6m. Forskjellene mellom bankvariantene inkluderer endrede fremtidige byttebaner; +5,64 repo i bank13 er ikke en isolert keepergevinst. Kilder: `codex/dekning/alternativer_felles.csv`, `codex/bank13/planer.json` og `data/bootstrap.json`.', '', '## 8. Kaptein og skjevhetsfølsomhet',
'`motor/kapteiner.csv` gjelder råvalg B. P har samme relevante kapteinskandidater, og `motor/planer.json` bekrefter samme kaptein/vise for P. A er kontrollert fra egen ellever og samme poengfil. Ekstrakopi = kapteinpoeng + (1 − p_spiller for kaptein) × visepoeng; beregninger ligger i `codex/etterregning.json`.',
table(['Plan','Kaptein','Vise','Ekstrakopi codex / repo'],[[n,audit['kaptein'][n]['topp'][0]['kaptein'],audit['kaptein'][n]['topp'][0]['vise'],pair(audit['kaptein'][n]['topp'][0]['ekstrakopi'])] for n in ['A','Claude_P']]),
'**Kun følsomhetstest, ingen modellendring:** legg til codex GKP <5 +0,81, MID <5 +0,54, MID 5–7,4 +0,32; repo GKP <5 +0,66 og MID 7,5–9,9 −1,07 per kamp. Klassifisert etter gjeldende markedspris i `spillerpoeng.csv`. Ingen topp-ti-korreksjon. Tallene kommer fra oppdragets oppsummering av `samarbeid/kalibrering/oversikt.md`.',
'Hold eierbaner og lagvekter faste når totalene justeres; dette er ikke et nytt optimert søk. Kaptein/vise rangeres på nytt innen den opprinnelige elleveren. Med alle korreksjonene er Haaland fortsatt kaptein, mens Tzolakis blir vise i både A og P. Det skyldes en liten modellmargin, ikke en ny lagnyhet.',
table(['Plan','Justert ekstrakopi Haaland / vise','Vise i følsomheten'],[[n,pair(audit['kaptein'][n]['folsomhet'][0]['ekstrakopi']),audit['kaptein'][n]['folsomhet'][0]['vise']] for n in ['A','Claude_P']]),
f"Med faste eierbaner blir justert P − A {pair([x-y for x,y in zip(audit['skjevhet']['Claude_P']['justert_horisont'],audit['skjevhet']['A']['justert_horisont'])],True)} (blanding {fmt(sum(x-y for x,y in zip(audit['skjevhet']['Claude_P']['justert_horisont'],audit['skjevhet']['A']['justert_horisont']))/2)}). Begge fortegn forblir positive. Man skal ikke trekke fem fulle Gibbs-White-korreksjoner fra P − A: også A eier ham fra R16.",
'Uten korreksjon er viseforskjellen mellom Gibbs-White og De Cuyper bare omtrent 0,0045 poeng i forventet kapteinsekstrakopi ved blanding 0,5. Kapteinsvalget er klart mer robust enn visevalget. Anbefalingen følger den uendrede modellen: Haaland / Gibbs-White.']
# Supplementary coverage check, when ready.
f=P/'codex/dekning/alternativer_felles.csv'
if f.exists():
 dd=index(c('codex/dekning/alternativer_felles.csv'))
 lines.insert(lines.index('## 6. Beslutningsregelen')-1,'Ekstra søkskontroll ved dagens bank (`codex/dekning/alternativer_felles.csv`, uten skadesimulering):\n'+table(['Plan','Total','Mot A','Mot P','Bank etter'],[[n,pair(vals(dd[n])),pair(diff(dd[n],dd['A']),True),pair(diff(dd[n],dd['Claude_P']),True),dd[n]['bank_etter']] for n in ['Kontroll_keeper','Kontroll_Enciso']])+'\n')
# Add the completed paired injury checks without changing the decision model.
if (P/'codex/skade_kontroll.csv').exists():
 injury=c('codex/skade_kontroll.csv')
 def ir(rate,name,ref,m):return next(r for r in injury if r['p']==rate and r['alternativ']==name and r['referanse']==ref and r['poengsett']==m)
 rr=[]
 for rate in ['0.01','0.02']:
  for name in ['B','Claude_P','Claude_P2','Claude_P3']:
   aa=[ir(rate,name,'A',m) for m in ['codex','repo_hybrid']];bb=[ir(rate,name,'B',m) for m in ['codex','repo_hybrid']]
   rr.append([rate,name,pair([r['delta_snitt'] for r in aa],True),pair([r['paret_SE'] for r in aa]),pair([r['delta_snitt'] for r in bb],True)])
 text='Paret skadetest: 200 felles verdener ved hver rate, alle åtte planer; kilder `motor/parvise.csv`, `motor/skadesim.csv` og `motor/skadetrekk.csv`. Tabellen viser horisontgevinster. Differansene mot B er paret direkte på samme verdensnummer i `codex/skade_kontroll.csv`, ikke beregnet med uavhengige standardfeil.\n\n'+table(['Rate','Plan','Mot A','Paret SE mot A','Mot B'],rr)
 text+='\n\nP slår A i blanding i 98,5 % / 96,5 % av skadeverdenene ved rate 1 % / 2 %. Dette er andeler av simulerte skadescenarioer, ikke sannsynlighet for høyere faktisk FPL-poengsum. P er fortsatt positiv i begge poengsett. Råvinner B forblir blokkert: heller ikke med skade er B over tre poeng bedre i begge sett enn P.'
 text+='\n\nUavhengig kontroll av alle 3200 rålinjer, middelverdier og parede standardfeil mot A gir største avvik '+str(j('codex/skade_kontroll.json')['maks_avvik_snitt_og_SE'])+'; kilder `codex/skadekontroll.py` og `codex/skade_kontroll.json`. Ingen skadesimulering ble kjørt for pris- eller dekningsvariantene.'
 lines=[text if x=='Paret skadetest: avventer `motor/parvise.csv` og `motor/skadesim.csv`.' else x for x in lines]
 lines[7]='Paret skadetest: P − A = +0,48 / +2,21 ved rate 1 %; +0,43 / +2,15 ved 2 %. Motorstatus OK.'
 lines.append('Isolert bruk av bare repo-skjevheten for MID 7,5–9,9 flytter vise fra Gibbs-White til De Cuyper. Hele den oppgitte skjevhetstesten flytter vise videre til Tzolakis; Haaland forblir kaptein i begge tilfeller.')

(P/'codex/kontroll.md').write_text(lines[0]+'\n\n'+'\n'.join(lines[1:8])+'\n\n'+'\n\n'.join(x for x in lines[8:] if x)+'\n')
print('Skrevet kontroll.md; status',check.get('status'))
