"""Bygg kontrollrapporten fra lagrede motorresultater og etterkontroller."""
import csv,json
from pathlib import Path
O=Path(__file__).resolve().parent;U=O.parent

def j(p):return json.loads(p.read_text())
def csvr(p):return list(csv.DictReader(p.open()))
def fmt(x):return ('%.3f'%float(x)).replace('.',',')
def pair(r,cols=('codex_horisont','repo_hybrid_horisont')):return ' / '.join(fmt(r[k]) for k in cols)
def table(headers,rows):return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(str(v) for v in r)+' |' for r in rows])
def alts(name):return {r['alternativ']:r for r in csvr((U/'motor' if name=='main' else O/name)/'alternativer_felles.csv')}
def delta(a,b,window='horisont'):return ' / '.join(fmt(float(a[s+'_'+window])-float(b[s+'_'+window])) for s in ['codex','repo_hybrid'])
def simtable(name,comparisons):
 p=O/(name+'_skadepar.csv')
 if not p.exists():return '**Gjenstår:** skadesimuleringen er ikke ferdig.'
 rs=csvr(p);out=[]
 for plan,ref in comparisons:
  for rate in ['0.01','0.02']:
   rr={r['sett']:r for r in rs if r['plan']==plan and r['referanse']==ref and r['p']==rate}
   if not rr:continue
   out.append([plan+' − '+ref,rate,pair(rr['codex'],('snitt',))+' / '+fmt(rr['repo_hybrid']['snitt']),fmt(rr['blend']['snitt']),fmt(rr['blend']['paret_SE']),fmt(rr['blend']['andel_vinner'])])
 return table(['Forskjell','Rate','codex / repo','Blanding','Paret SE blanding','Andel > 0 blanding'],out)+f'\n\nKilde: `{name}_skadepar.csv`, beregnet fra `{name}/skadetrekk.csv`.'

main=alts('main');fh=alts('fh_naa');own=alts('egne');hold=alts('behold_odegaard');hold2=alts('behold_odegaard_ft2');fh15=alts('fh15')
status={n:(j((U/'motor' if n=='main' else O/n)/'kontroll.json').get('status') if ((U/'motor' if n=='main' else O/n)/'kontroll.json').exists() else 'pågår') for n in ['main','fh_naa','fh15','egne','behold_odegaard','behold_odegaard_ft2','behold_skade_ft1','behold_skade_ft2']}
finished=all(v=='OK' for v in status.values())
parts=[]
parts.append('''# Codex-kontroll R14, 2026/27

**Status: %s.** Ingen lagendringer er gjennomført. Tallpar er codex / repo_hybrid; blandingen er 50/50, og plantall er etter poengtrekk. Alle beregninger bygger på frosne data fra 4. desember. Kontrollen bruker ingen nye nyheter.

## Grunnlag og avgrensning

**Verifisert i lokale API-filer:** lag 7089878, bank £1,5m, troppen i `../grunnlag.md`, frist 5. desember 2026 kl. 11:00 UTC (12:00 norsk tid), ingen u/n/i/s-flagg i egen tropp og ingen blanke/doble runder i horisonten. R13 er spilt foreløpig, ikke `data_checked`. Kilder: `../data/bootstrap.json`, `../data/picks_gw13.json`, `../data/fixtures.json`, `../data/salgspriser.json`.

**Antakelser:** ett gratisbytte, eventuelt to; uendrede priser/kamper; Claudes minuttfaktor for Van Hecke og Justin; gratisbytter beholdes gjennom FH uten ukens +1. Nyheter og spilletid er Claudes ansvar (`../claude/forutsetninger.md`, `../claude/minutter_overstyring.csv`).

**Modellresultater:** R14–R19. Motoren verdsetter ikke tropp, bank eller gratisbytter etter R19. Dette er et rullerende beslutningsgrunnlag for sesongmålet, ikke en bevist optimering av hele resten av sesongen. Senere modellbytter er scenarioer, ikke ordre.

Lest: ukens grunnlag, Claudes forutsetninger/forslag, R13-beslutningen og Codex-kontrollen, motorens README og kalibreringsoversikten. Ingen AGENTS.md funnet. Ingen kodeendringer i motorene, pakkeinstallasjon, ny frysing, nettverk, fletting eller commit. `%s` viser kildekontroll.
'''%('FERDIG' if finished else 'UNDER ARBEID — nominell kontroll ferdig, skadetester pågår','samsvar.json'))
parts.append('''## 1. Motorstatus og avvik

%s

Hovedkjøringen bruker Claudes uendrede `../motor/oppsett.json`; logg `main_kjoring.log`. Bare denne kjøringen skriver i `../motor/`. Alle varianter har eget `oppsett.json` og `kjoring.log`; `kjor_variant.py` viser importsti og bruker `kjor.kjor`. Inputhashene er bevart i `datakontroll.json` og motorenes kontrollfiler.

Avvik/begrensninger:

- Lagstyrke bruker ferdigmarkerte kamper til R12, mens spillerhistorikken tar med foreløpig R13. Tolv kamper per lag i `../motor/lagstyrke.csv`; kontrollert i `datakontroll.json`.
- Repo-input har R13–R18; R13 brukes ikke til fremtidsprognosen. R19 repo_hybrid er lik codex for alle spillere. `repo_rader_uten_bruk=895` betyr kombinasjoner med null repo-minutter eller ulikt kampantall, ikke 895 uavhengige datatap. Ved manglende råprognose brukes også codex; dette tallet teller ikke alle slike tilfeller. Kilder: `../motor/kontroll.json`, `../../motor/poeng.py`, `datakontroll.json`.
- Kjøpsfilteret tillater d-spillere ned til 0,35 (punkt 4). Hovedmotorens senere byttepolitikk håndhever ikke Ødegaard-regelen (punkt 7).
- Avgrenset heuristisk søk, ingen prisprognose eller sluttverdi for lag/bank/FT. Flere FT kan gi en svakere funnet bane, selv om mulighetsrommet egentlig blir større (punkt 7 og 9).
'''%table(['Kjøring','Status','Skadesim'],[[n,v,'200 verdener per rate' if n in ['main','fh_naa','behold_skade_ft1','behold_skade_ft2'] else 'av (trekk=0)'] for n,v in status.items()]))
recalc=csvr(O/'main_gjenregning_total.csv')
parts.append('''## 2. Uavhengig gjenregning av planpoeng

`etterkontroll.py` summerer eksportert spillerpoeng × eksportert vekt − trekk per runde. Vektene inkluderer autobytter og kaptein/vise. Dette er en uavhengig kontroll av eksport/regning, ikke en ny implementasjon av autobyttealgoritmen.

%s

B − A = %s. Største totalavvik for hovedkjøringen er %.3g poeng; seks desimaler i spillerpoeng.csv forklarer dette. Alle felles planer er gjenregnet, også grenens FH14 og egne varianter. Lagstørrelse, formasjon, klubbgrense, ikke-negativ bank, kaptein/vise, nye kjøps status og benk er kontrollert. Kilder: `main_gjenregning.csv`, `main_gjenregning_total.csv`, `main_etterkontroll.json`; tilsvarende prefikser for øvrige kjøringer. Motorens egen uavrundede kontroll står i `../motor/kontroll.json`.
'''%(table(['Plan','Gjenregnet codex / repo','Lagret codex / repo'],[[r['plan'],pair(r,('codex','repo_hybrid')),pair(r,('lagret_codex','lagret_repo'))] for r in recalc if r['plan'] in ['A','B']]),delta(main['B'],main['A']),j(O/'main_etterkontroll.json')['max_avvik_total']))
top=[r for r in csvr(O/'toppspillere.csv') if r['gw']=='14']
parts.append('''## 3. Toppspillernes nivå

%s

Kilde: `toppspillere.csv`, fra `../data/element_summary/`, bootstrap, `../motor/spillerpoeng.csv` og frosset `../motor/input/expected_points.csv`. Sesongssnittet er per kamp med minutter; siste fem er per runde R9–R13, inkludert nuller. Historikkens poengsummer stemmer med bootstrap. Observerte snitt er ikke motstanderjusterte fasiter.

Haaland er lavere i codex enn sesongsnittet, men høyere i repo. B.Fernandes har særlig høyt repo-nivå mot både historikken og codex; dette driver FH14-kapteinsvalget. Isaks rå repo-xP er lav delvis fordi repo bruker færre minutter; motorskaleringen løfter ham. Gibbs-Whites siste fem støtter et høyere nivå enn hans codex-prognose, men hans prisklasse overvurderes systematisk i repo. Ingen av disse observasjonene alene beviser at spilleren er feilpriset i modellen. Claudes rå-xP-argument for Isak-salg er derfor ikke tilstrekkelig.
'''%table(['Spiller','Snitt/spilt','Siste fem','R14 codex / hybrid','Rå repo R14','Motor-/repo-minutter'],[[r['navn'],fmt(r['snitt_spilt']),fmt(r['snitt_siste_fem']),pair(r,('codex','repo_hybrid')),fmt(r['repo_raa']),pair(r,('motor_min','repo_min'))] for r in top]))
parts.append('''## 4. Kjøpsunivers og benk

212 kjøpbare, ingen status u/n/i/s eller 0 prosent (`kjopsunivers.csv`, `datakontroll.json`). Tre d-spillere har p_start under 0,5: Gudmundsson 0,3716, Milenković 0,4582 og Yirenkyi 0,3604. Motoren tester normalt R15 og har en 0,35-grense for d-spillere. Dette er et reelt avvik fra en absolutt 0,5-regel og er dokumentert uten kodeendring.

Ingen av disse tre er kjøpt i de kontrollerte felles planene. Alle benkespillere i hovedkjøringen, FH14 og de egne nominelle variantene har p_start ≥ 0,5 i alle runder, og alle nye kjøp har tillatt status. Kilder: `*_benk.csv`, `*_etterkontroll.json`. Skadeverdener kan selvfølgelig gi senere fravær; kravet her gjelder den nominelle kjøps-/minuttmodellen.
''')
parts.append('''## 5. Søksdekning: spare, ett bytte, trekk og FH15–19

Hovedsøket fullvurderte 1/13/22/7/7 kandidater med henholdsvis 0/1/2/3/4 bytter etter siling (`main_kjoring.log`, `../motor/byttesok.csv`). Ny FH15-kjøring har 25 tobyttekandidater. Alle enkeltbytter innen universet undersøkes i silingen, og finansieringspar bygges fra de beste enkeltkandidatene; dette er ikke uttømmende søk over alle pakker.

%s

Kilde: `../motor/alternativer_felles.csv`. C har ett poengtrekk med 1 FT; D3/D4 har flere. Ingen av dem forsvarer trekkene. Den bedre C funnet ved ny FH15-kjøring gir %s, fortsatt svakere enn A med ett FT.

%s

FH-tabellen viser A og B fra `../motor/chiprutenett.csv`, etter lik byttepolitikk. B foretrekker FH16 i codex alene og FH15 i repo/blanding; FH18 er ikke lenger førstevalg. De egne alternativenes beste chipdatoer er også kontrollert i `egne/chiprutenett_egne.csv` og `behold_odegaard*/chiprutenett_egne.csv`; ingen oversett senere chipdato gjør dem bedre enn FH14 i blandingen blant de testede tillatte valgene.
'''%(table(['Plan','Handling','Trekk nå','R14–R19','Mot A'],[[k,(main[k]['ut']+' → '+main[k]['inn']) if k!='A' else 'Spare',main[k]['poengtrekk_runde'],pair(main[k]),delta(main[k],main['A'])] for k in ['A','B','C','D3','D4']]),pair(fh15['C']),table(['FH-runde','A codex / repo','B codex / repo'],[[g,pair(next(r for r in csvr(U/'motor/chiprutenett.csv') if r['FH']==str(g) and r['bytter']=='0'),('codex','repo_hybrid')),pair(next(r for r in csvr(U/'motor/chiprutenett.csv') if r['FH']==str(g) and r['bytter']=='1'),('codex','repo_hybrid'))] for g in range(15,20)])))
parts.append('''## 6. Claudes tre forslag

%s

Kilde: `../motor/alternativer_felles.csv`, differanser i `main_sammenligning.csv`. P = Barry → Evanilson, P2 = Isak → Evanilson, P3 = Barry → Calvert-Lewin. P/P3 taper over horisonten i begge sett; P2 taper codex og vinner repo mot A, og taper blandingen. Ingen slår B eller FH14 i begge sett. Med 2 FT står P2 sterkere i repo, men poengsettene er fortsatt uenige (`../motor/ft_folsomhet.csv`).
'''%table(['Plan','R14–R19','Mot A, horisont','Mot B, horisont','Mot A, R14','Mot B, R14'],[[k,pair(main[k]),delta(main[k],main['A']),delta(main[k],main['B']),delta(main[k],main['A'],'runde'),delta(main[k],main['B'],'runde')] for k in ['Claude_P','Claude_P2','Claude_P3']]))
parts.append('''## 7. Egne alternativer, Ødegaard-regelen og 1/2 FT

Egne alternativer er kjørt med den uendrede hovedmotoren, `kjor.kjor(..., ut=.../egne, oppsett=...)`; se `kjor_variant.py` og `egne/oppsett.json`. Ingen alternativ poengmodell er skrevet.

%s

Kilde: `egne/alternativer_felles.csv`, med 1 FT og FH15. Beste egne ordinære er Van Hecke → Muharemović; gevinsten mot A er %s. Den er liten og gir ikke et sterkt argument for et permanent bytte dersom FH ikke brukes.

**Ødegaard-regelen kontrolleres mot en plan som faktisk beholder ham.** Hoved-A selger ham i R16. Hoved-Bs gevinst mot A er derfor ikke alene en gyldig langtidskontroll. Grenens eksisterende `behold=[15]` er brukt i `behold_odegaard/` og `behold_odegaard_ft2/`; det hindrer senere ordinært salg så lenge han er tilgjengelig. Midlertidig utelatelse i FH er ikke permanent salg. I skadeverdener kan motoren fortsatt selge ham hvis han er ute, en eksplisitt begrensning i testen.

%s

Kilder: `behold_odegaard/alternativer_felles.csv`, `behold_odegaard_ft2/alternativer_felles.csv`, tilhørende `*_eierbane.csv` og `oppsett.json`. Med 2 FT er C den nye søkevinneren (Ødegaard/Van Hecke → Gibbs-White/Muharemović). B med 1 FT og C med 2 FT gir henholdsvis %s og %s mot beste ordinære beholdeplan — begge under **strengt mer enn 3 poeng i begge sett**. Ingen permanent Ødegaard-salgsplan godkjennes. Mot FH14 er salgsplanene enda mindre attraktive.

FT2 er et nytt søk, ikke bare en omprising av FT1-kandidater. Det endrer likevel ikke FH14-troppen. Økt FT-antall senker FH14 med %s i de låste behold-kjøringene: dette er søkestøy i fremtidspolitikken, ikke negativ reell verdi av et ekstra gratisbytte. Senere optimalisering kan alltid velge å ikke bruke det ekstra byttet.

Parede skadetester med Ødegaard beholdt:

%s

%s
'''%(table(['Eget alternativ','Ut → inn','Horisont','Mot A'],[[k,r['ut']+' → '+r['inn'],pair(r),delta(r,own['A'])] for k,r in own.items() if k.startswith('Codex_')]),delta(own['Codex_VH_Muh'],own['A']),table(['FT','Plan','Horisont','Mot A samme behold-test'],[[str(ft),k,pair(a[k]),delta(a[k],a['A'])] for ft,a,ks in [(1,hold,['A','Codex_VH_Muh','B','A_FH14']),(2,hold2,['A','Codex_Tav_Gibbs_VH_Muh','C','A_FH14'])] for k in ks]),delta(hold['B'],hold['Codex_VH_Muh']),delta(hold2['C'],hold2['Codex_Tav_Gibbs_VH_Muh']),delta(hold2['A_FH14'],hold['A_FH14']),simtable('behold_skade_ft1',[('A_FH14','A'),('A_FH14','Codex_VH_Muh')]),simtable('behold_skade_ft2',[('A_FH14','A'),('A_FH14','Codex_Tav_Gibbs_VH_Muh')])) )
parts.append('''## 8. Ny kjøring med fh_start=15

`fh15/kontroll.json` er OK. Samme input og oppsett som hovedkjøringen, bortsett fra `fh_start=15` og `skadesim.trekk=0`. Skadesimulering er ikke gjentatt for denne isolerte søkekontrollen. B, A og Claudes alternativer har identiske felles hovedtall; C og D4 endrer handling. C blir Ødegaard/Van Hecke → Muharemović/Gibbs-White og bedres med %s mot hoved-C. B er fortsatt beste ordinære plan; Ødegaard-regelen avviser den. FH15 forblir beste senere dato, så ingen ytterligere datoiterasjon er nødvendig. Kilder: `fh15/oppsett.json`, `fh15/alternativer_felles.csv`, `fh15/chiprutenett.csv`.
'''%delta(fh15['C'],main['C']))
parts.append('''## 9. Free Hit nå (FH14), separat grenberegning

Import fra `.claude/worktrees/xenodochial-swartz-6de304/samarbeid/motor`, uten endring i arbeidskopien. `fh_naa/oppsett.json` er nøyaktig Claudes oppsett med FH-listen utvidet til R14–R19. `fh_naa/kjoring.log` dokumenterer faktisk importsti. FH14 starter fra samme tropp, salgspriser og bank som R13-picks; kontrollen ligger i `fh_naa/kontroll.json`.

%s

Kilder: `fh_naa/alternativer_felles.csv`, `fh_naa_sammenligning.csv`. Sammenlikningen over er den bestilte, uendrede modellpolitikken; behold-testen i punkt 7 er mer egnet for anbefalingen.

%s

Skadetestene har 200 parede verdener ved hver av ratene 1 og 2 prosent, frø 7089878. Nye fravær begynner i R15: de rammer ikke selve FH14-laget. Dette er en stressantakelse, ikke en estimert skadeprognose. Kampflaks og modellfeil er ikke med; paret SE må ikke tolkes som total prognoseusikkerhet.

**Samsvar med main:** `%s` viser %s. Alle eksisterende plannøkler er identiske; ekstra metadata og FH14-rader er forventet. De felles spillerpoengene, minuttene, lagstyrken, søket, chiprutene, kapteinsradene, FT-følsomheten og skaderadene sammenliknes i `main_mot_fh14_filer.csv`. Kjøretid og grenens ekstra FH-/behold-metadata er ikke identiske og skal heller ikke være det.

`bank_etter` i FH14-raden er **den permanente banken £1,5m**. Faktisk midlertidig FH-bank er **£0,0m**, regnet fra utgående salgspriser og innkommende kjøpspriser (`fh14_handling.json`). Prisendringer kan derfor gjøre akkurat denne troppen utilgjengelig; det krever ny motorberegning med riktige priser, ikke et påstått prisrobust lag.
'''%(table(['Plan','Horisont','R14','Mot A horisont','Mot B horisont','Mot A R14','Mot B R14'],[['A_FH14',pair(fh['A_FH14']),pair(fh['A_FH14'],('codex_runde','repo_hybrid_runde')),delta(fh['A_FH14'],fh['A']),delta(fh['A_FH14'],fh['B']),delta(fh['A_FH14'],fh['A'],'runde'),delta(fh['A_FH14'],fh['B'],'runde')]]),simtable('fh_naa',[('A_FH14','A'),('A_FH14','B')]),'samsvar.json','fullført kontroll uten tallavvik' if j(O/'samsvar.json')['csv_ferdig'] and not j(O/'samsvar.json')['csv_avvik'] else 'ingen avvik i ferdige filer; skadesammenlikningen avventes'))
caps=[]
for n,plan in [('main','B'),('fh_naa','A_FH14')]:
 rr=csvr(O/(n+'_kaptein_folsomhet.csv'))
 for sc in ['nominell','klasse','topp10','klasse_og_topp10']:
  r=max((r for r in rr if r['plan']==plan and r['scenario']==sc),key=lambda r:float(r['ekstra_blend']))
  caps.append([plan,sc,r['kaptein'],r['vise'],pair(r,('ekstra_codex','ekstra_repo')),fmt(r['ekstra_blend'])])
parts.append('''## 10. Kaptein/vise og kalibreringsfølsomhet

Hovedmotorens `../motor/kapteiner.csv`: Haaland/Tavernier, ekstrakopi 5,974 / 7,795 (blanding 6,884). FH14 fra `fh_naa/kapteiner_fh_naa.csv`: B.Fernandes/Haaland, ekstrakopi 5,673 / 8,406 (7,039); omvendt par gir 5,973 / 7,898 (6,935). Codex foretrekker altså Haaland på FH14, repo Fernandes; blandingsforskjellen er bare 0,104.

**Følsomhetstest, ikke korrigert hovedprognose:** På låst R14-ellever legges codex MID <5 +0,48 og MID 5–7,4 +0,40 til ubetinget xP. Repo MID 7,5–9,9 får −1,16. I separat test får de ti høyeste repo-prognosene i hele R14-universet −1,22. Begge brukes også sammen som et sterkere stress; de to repo-utvalgene overlapper og er ikke uavhengige korreksjoner. Prisgrupper bruker dagens pris, slik at Rudoni på 5,0 får +0,40, ikke +0,48. Underliggende måling har seks runder, inkludert foreløpig R13 (`../../kalibrering/oversikt.md`).

Kapteinsekstrakopi = xP(kaptein) + (1 − P(spiller kaptein)) × xP(vise). xP er allerede ubetinget og multipliseres ikke med P(spiller) på nytt. Beste vise velges på nytt i hvert scenario.

%s

Kilder: `main_kaptein_folsomhet.csv`, `fh_naa_kaptein_folsomhet.csv`; individuelle tillegg i `*_kaptein_bias.csv`, regnemåten i `etterkontroll.py`. FH14-paret står i alle fire scenarioer, men marginen er liten. Uten FH står Haaland, mens vise skifter fra Tavernier til Barnes i topp-ti-testen. Brukes nominell modell, er Tavernier vise; Barnes er et begrunnet følsomhetsvalg. Ingen bredere minuttendring eller nyhetsvurdering er gjort av Codex.
'''%table(['Plan','Test','Kaptein','Vise','Ekstrakopi codex / repo','Blanding'],caps))
parts.append('''## Konkret handling og avslutning

%s

**FH14-tropp fra motoren (3–4–3):** Trafford; Hill, Muharemović, Silva; Tavernier, B.Fernandes, Barnes, Gibbs-White; N.Jackson, Calvert-Lewin, Haaland. **Kaptein B.Fernandes, vise Haaland.** Benk: Leno (keeper); 1 Hall, 2 O'Shea, 3 Crooks.

Midlertidig ut: Tzolakis, Gabriel, Van Hecke, De Cuyper, Justin, Groß, Rudoni, Ødegaard, Barry og Isak. Midlertidig inn: Leno, Hill, Muharemović, Hall, O'Shea, Crooks, B.Fernandes, Gibbs-White, N.Jackson og Calvert-Lewin. Ingen permanent Ødegaard-handel. Ingen trekk med aktiv FH. FH-bank £0,0m; opprinnelig tropp og £1,5m tilbake etter runden. Kilder: `fh_naa/planer.json` → `felles.planer.A_FH14.rows[0]`, `fh14_handling.json`. Samme lag ved 1 og 2 FT; modellen beholder henholdsvis 1 eller 2 FT til R15.

**Hvis FH utsettes:** planlegg FH15, ikke FH18. Et forsiktig reservevalg er å spare, siden gevinsten av beste tillatte ordinære kjøp er under ett poeng per sett mot A. Uendret ellever: Trafford; Gabriel, Justin, Silva; Tavernier, Groß, Rudoni, Barnes; Barry, Isak, Haaland. Kaptein Haaland, vise Tavernier nominelt (Barnes ved topp-ti-følsomheten). Benk Tzolakis; De Cuyper, Ødegaard, Van Hecke. Kilde: `../motor/planer.json` → A, første rad. Dette reservevalget gir avkall på modellens lille forbedring fra Van Hecke → Muharemović; det er skjønn under modellusikkerhet, ikke den nominelle maksimeringen.

Ingen prognose er fryst og ingen beslutningsfil utenfor `codex/` er endret; oppdraget var beregning og kontroll. Claude må sammenholde anbefalingen med lagnyheter/minutter og faktisk FT-antall før brukerens handling. Alle ti kontrollpunkter er behandlet; %s
'''%('**Foreløpig retning: FH14 med både 1 og 2 FT. Endelig anbefaling avventer de parede skadetestene.**' if not finished else '**Endelig anbefaling settes etter vurdering av de ferdige skadetabellene nedenfor/over; se siste vurderingsavsnitt.**','gjenstående arbeid er å fullføre og tolke skadetestene samt kontrollere identiske skadetall mot main.' if not finished else 'alle motorkjøringer er fullført.'))
(O/'kontroll.md').write_text('\n'.join(parts))
print('Rapport skrevet. Status:',status)
