"""Sett sammen kontrollrapport fra lagrede motorutdata og kontrollfiler."""
import csv
import json
from pathlib import Path

D = Path(__file__).resolve().parent
W = D.parent
def read(p):
    with p.open() as f: return list(csv.DictReader(f))
def js(p): return json.loads(p.read_text())
def fmt(x): return f'{float(x):.2f}'.replace('.',',')
def pair(a,b): return fmt(a)+' / '+fmt(b)
def table(head, rows):
    return '\n'.join(['| '+' | '.join(head)+' |','| '+' | '.join(['---']*len(head))+' |']+['| '+' | '.join(map(str,r))+' |' for r in rows])
def diff(a,b):
    return pair(float(a['codex_horisont'])-float(b['codex_horisont']),float(a['repo_hybrid_horisont'])-float(b['repo_hybrid_horisont']))
main={r['alternativ']:r for r in read(W/'motor/alternativer_felles.csv')}
own={r['alternativ']:r for r in read(D/'fh18_egne/alternativer_felles.csv')}
A=main['A']; C0=main['C']; C=own['C']
kc=js(W/'motor/kontroll.json')
done=kc['status']=='OK'
s=[]
s.append('''# Codex-kontroll R13, 2026/27

**Status: %s.** Dette er beregningskontrollen til Claude; ingen bytter er gjennomført. Tallpar viser codex / repo_hybrid, og blandingen er 50/50. Alle forventede poeng er etter poengtrekk.

**Foreløpig anbefaling med minst to gratisbytter: Bogle (330) → Silva (566, BOU), Mbeumo (427) → Barnes (453, NEW).** Ingen trekk; bank £1,5m. Behold Ødegaard og Isak nå. Med ett gratisbytte: Mbeumo → Gibbs-White, uten trekk, bank £0,0m. FH18 er planleggingsdato, med FH14 som nært alternativ som må vurderes igjen før R14-fristen.

**Elleve ved hovedanbefalingen (3–4–3):** Tzolakis; Gabriel, Van Hecke, Silva; Tavernier, Groß, Rudoni, Barnes; Barry, Isak, Haaland. **Kaptein Haaland, vise Tavernier. Benk:** Trafford (keeper); 1. Ødegaard, 2. De Cuyper, 3. Justin. Kilde: `fh18_egne/planer.json`, felles plan C, første rad; navn/lag i `beslutningstall.json`. Med bare ett FT brukes i stedet elleveren i `../motor/planer.json`, felles B: se FT-avsnittet nedenfor.

## Grunnlag, data og antakelser

- **Verifisert lokalt:** Frosne `../data/`-filer, tropp, bank og salgspriser fra `../grunnlag.md`; ingen ny API-henting. Frister R13 1. desember 18:30 UTC og R14 5. desember 11:00 UTC står i `../data/bootstrap.json`. R12 er foreløpig, ikke `data_checked`.
- **Antakelser:** To FT (ett til tre mulig), Claudes minutter i `../claude/minutter_overstyring.csv`, uendrede priser og kampoppsett. Bogle tilbake R14; Mbeumo redusert R13–R15. Ingen ytterligere nyhetsvurdering fra Codex.
- **Modellresultater:** Beregningene dekker R13–R19. Motoren verdsetter ikke tropp, bank eller FT etter R19, og er ikke en optimering av hele R13–R38. Fremtidige modellbytter er scenarioer som skal regnes på nytt hver uke.
- Lest først: `../grunnlag.md`, `../claude/forutsetninger.md`, `../../gw12/beslutning.md`, `../../gw12/codex/kontroll.md`. Dessuten motorens README, kontrollen fra 23. november, ukens oppgaver og kalibreringsoversikten. Ingen AGENTS.md funnet i arbeidsmappen eller overordnede mapper. Arbeidsgren: main.

## 1. Motorstatus og avvik

`../motor/kontroll.json` viser **%s**. Fullkjøringen bruker uendret Claude-oppsett og logger til `hovedkjoring.log`. %s

Input er ikke fryst på nytt. `datakontroll.json` bekrefter at motorens minutt/xG-kontroll mot bootstrap består, og at inputhashene stemmer med den opprinnelige poengkjøringen:

- player_matches.csv: `e0e6fb980b51db9a0a0dc5885d5062236db1a1867b6b320e5a64cc28284b09f9`
- expected_points.csv: `f3a7bfb0339ae0018b2added1ea5d08393eb77f22aed8f7f9f8cbd6f439f1ca0`

Opphavet er Claudes lokale kjøring av repoets kode; `../oppgaver.md` dokumenterer API-samsvar og reproduksjon av botens eldre tall innen 1,5e-5. Jeg har kontrollert de frosne filenes konsistens, ikke gjentatt byggingen i den separate arbeidskopien.

**Avvik og begrensninger som består uten kodeendring:**

1. Lagstyrken bruker bare elleve ferdigmarkerte kamper per lag, selv om alle ti R12-kamper er ferdigspilt foreløpig. `poeng.lagstyrke` krever `finished`; spillerhistorikk, starter og rater tar med R12. Dette gir ulike datavinduer. Kilder: `datakontroll.json`, `../motor/lagstyrke.csv`, `../../motor/poeng.py`.
2. Repo-input dekker R13–R18. I R19 er repo_hybrid lik codex for alle spillere. De to poengsettene er derfor ikke uavhengige hele horisonten. `repo_rader_uten_bruk=1062` teller spiller/runde-kombinasjoner med null repo-minutter eller kampantall som ikke passer; disse bruker codex. Kilder: `datakontroll.json`, `../motor/input/expected_points.csv`, `../../motor/poeng.py`.
3. Kjøpsfilteret har et unntak under p_start 0,5 for tvilsomme spillere; se punkt 4.
4. Den senere byttepolitikken håndhever ikke Ødegaard-terskelen. I anbefalt C selger den Ødegaard til Gibbs-White i R14 og kjøper Ødegaard tilbake i R16. Det er **ikke** en anbefaling om disse senere byttene, og hele horisontgevinsten kan ikke tilskrives bare dagens to bytter. Kilde: `fh18_egne/planer.json`, også oppsummert i `beslutningstall.json`.
5. FT-følsomheten er ikke monoton: flere FT kan gi lavere poeng fordi den heuristiske senere politikken velger en annen bane. Det viser søkestøy, ikke at ekstra FT i seg selv er ugunstig. Se tabellen i punkt 7.

Motorkoden er ikke endret. Ingen pakker installert og ingen commit laget.
''' % ('full hovedkjøring ferdig' if done else 'arbeid pågår; skadesimulering og endelig konklusjon gjenstår',kc['status'],
       ('Intern gjenregning: største avvik '+str(kc.get('maks_avvik_gjenregning'))+'. Skadesim: '+str(kc.get('skadesim'))+'.') if done else 'Statusfilen viser fortsatt den tidligere bare-poeng-kjøringen til fullkjøringen er ferdig.'))

audit=js(D/'hoved_etterkontroll.json'); total=read(D/'hoved_gjenregning_total.csv')
s.append('''## 2. Uavhengig gjenregning fra eksportene

`etterkontroll.py` bruker bare `planer.json` og de avrundede CSV-spillerpoengene: per runde og poengsett summeres **spillerpoeng × eksportert vekt − trekk**. Vektene inneholder autobytter og ekstra kaptein-/visekopi. Alle felles planer er regnet på nytt; også antall spillere, posisjonsfordeling, klubbgrense, bank og nye kjøps statuser kontrolleres. Dette kontrollerer eksport/regning, ikke en uavhengig implementasjon av autobyttealgoritmen.

''' + table(['Plan i hovedkjøringen','Gjenregnet R13–R19 codex / repo','Lagret codex / repo'],[[k,pair(*[next(r['gjenregnet'] for r in total if r['alternativ']==k and r['poengsett']==m) for m in ['codex','repo_hybrid']]),pair(main[k]['codex_horisont'],main[k]['repo_hybrid_horisont'])] for k in ['A','C']])+f'''

Største absolutt avvik er {audit['maks_rundeavvik']:.3g} per runde og {audit['maks_totalavvik']:.3g} over horisonten. Det samsvarer med seks desimaler i spillerpoeng.csv. Hoved-C minus A er **{diff(C0,A)}**; ny C minus A er **{diff(C,A)}**. Den nye C er også gjenregnet med samme kontroll.

Sporing: `hoved_gjenregning.csv`, `hoved_gjenregning_total.csv`, `hoved_etterkontroll.json`; tilsvarende filer med prefiks `fh18_egne_` for den nye anbefalingen. Ingen egen modell brukes til alternative planpoeng.
''')

top=read(D/'toppspillere.csv')
s.append('''## 3. Toppspillernes nivå

Observerte snitt er historiske, ikke motstanderjusterte fasiter for R13. Alle fire historikksummer stemmer med bootstrap-poengene. Repo-rå xP skaleres med motorens minutter før det blir repo_hybrid.

'''+table(['Spiller','Snitt/spilt kamp','Siste fem runder','R13 codex / hybrid','Repo rå R13','Motor-/repo-minutter'],[[r['navn'],fmt(r['snitt_per_spilt']),fmt(r['siste_5_snitt']),pair(r['codex'],r['repo_hybrid']),fmt(r['repo_raa']),pair(r['motor_min'],r['repo_min'])] for r in top if r['gw']=='13'])+'''

Kilde: `toppspillere.csv`, med separate rader for hver horisontrunde og både snitt per spilt kamp og per kalenderunde. Haalands R13-hybrid er høyere enn sesongsnittet, mens codex er lavere. Fernandes og Rogers har særlig høyt repo-nivå mot både codex og siste fem observerte runder. Isaks lave rå repo-xP skyldes delvis lavere repo-minutter; skaleringen løfter ham merkbart. Det er derfor ikke holdbart å selge Isak utelukkende fra Claudes grove rå-xP-tabell. Kalibreringen trekker dessuten ned Rogers' prisklasse, men gir ingen tilsvarende tydelig korreksjon for Fernandes' dyrere klasse. Ingen skjevheter er lagt inn som ny hovedmodell.
''')
s.append('''## 4. Kjøpsunivers og benk

`kjopsunivers.csv` og `datakontroll.json`: 201 kjøpbare spillere; ingen status u/n/i/s eller 0 prosent blant dem. De 177 blokkerte er ekskludert. Bogle har null poeng/tilgjengelighet i R13, og retur er satt for R14–R19; han kan beholdes, men ikke gjenkjøpes av søket.

**Streng startandelkontroll har ett avvik i universet:** Yirenkyi (575), d/75 prosent, p_start 0,4293. Motoren tillater 0,35 for d-spillere og tester normalt neste runde, ikke bare R13. Han er ikke kjøpt i noen av de kontrollerte felles planene. I hovedplanenes benkekontroll er eneste avvik eid Bogle, p_start 0 i R13, i planene som beholder ham. Dette er ikke et ulovlig nytt kjøp.

Anbefalt C har ingen benkespiller under 0,5 i R13–R19. Alle nye kjøp i kontrollerte felles planer har lovlig API-status. Kilder: `hoved_benk.csv`, `fh18_egne_benk.csv` og tilhørende `*_etterkontroll.json`. Kjøpsuniversets unntak bør strammes i en senere motorrevisjon dersom 0,5 skal være en absolutt regel; ingen rettelse midt i runden.
''')
s.append('''## 5. Søksdekning: spare, ett/to FT, trekk og FH

Hovedsøket vurderte 1/11/23/6/5 konkrete sluttkandidater med henholdsvis 0/1/2/3/4 bytter. Det skanner enkeltbytter, finansieringspar og heltallsforslag, men sluttlisten og senere politikk er avgrenset; dette er ikke et bevist optimum. Kilder: `hovedkjoring.log`, `../motor/byttesok.csv`, `../../motor/motor.py`.

Hovedkjøring, alle med FH18 og to FT:

'''+table(['Plan','Ut → inn','Trekk nå','R13 codex / repo','R13–R19 codex / repo','Δ mot A'],[[k,(main[k]['ut']+' → '+main[k]['inn']) if k!='A' else 'Spare',main[k]['poengtrekk_runde'],pair(main[k]['codex_runde'],main[k]['repo_hybrid_runde']),pair(main[k]['codex_horisont'],main[k]['repo_hybrid_horisont']),diff(main[k],A)] for k in ['A','B','C','D3','D4']])+'''

Kilde: `../motor/alternativer_felles.csv`. Ett trekk (D3) er dårligere enn beste gratisalternativ, og D4 med to trekk er svakere igjen. Hoved-C bryter Ødegaard-terskelen; det er ikke den anbefalte C fra omkjøringen. Å spare er en reell sammenligning med senere modellbytter, ikke en tropp som er låst hele horisonten.

Søket overså ikke Barnes/Silva helt: pakken finnes i `../motor/byttesok.csv`, men tapte med fh_start=15 og ble derfor ikke valgt til rutenettet. Med fh_start=18 blir den vinneren. Det bekrefter at kandidatvalg og FH-dato må testes sammen. Egne tester av flere midtbaner, oppgradering av Rudoni og Barry, og Ødegaard-salg står i punkt 7. Alle FH14–FH19 er med i både standardrutenettet og rutenettet for egne alternativer.
''')
s.append('''## 6. Claudes alternativer på felles chipdato

Samme FH18, to FT og senere politikk. Her betyr «hoved-C» vinneren fra Claudes opprinnelige oppsett, og «ny C» anbefalt Barnes/Silva fra omkjøringen.

'''+table(['Plan','R13–R19 codex / repo','Δ mot A','Δ mot hoved-C','Δ mot ny C'],[[k,pair(main[k]['codex_horisont'],main[k]['repo_hybrid_horisont']),diff(main[k],A),diff(main[k],C0),diff(main[k],C)] for k in ['Claude_P','Claude_P2','Claude_P3']])+'''

Kilder: `../motor/alternativer_felles.csv`, `hoved_sammenligning.csv`, `fh18_egne_sammenligning.csv`. P selger Isak/Mbeumo til Jackson/Rogers; P2 selger Isak/Bogle til Jackson/Konsa; P3 er Isak til Jackson alene. Alle er negative i codex mot å spare, men positive i repo over horisonten. De vinner ikke blandingen mot ny C. Det er derfor ingen robust støtte i begge poengsett for Isak-salget.

Med egen beste FH-dato velger P R18, P2 R14 og P3 R15, men ingen slår ny C. Kilder: `../motor/chiprutenett_egne.csv` og `fh18_egne/chiprutenett_egne.csv`.
''')
s.append('''## 7. Egne motorkjøringer, Ødegaard-regel og FT

`kjor_egne.py` kaller uendret `kjor.kjor(uke, ut=.../codex/fh18_egne, oppsett=...)`. Endringer fra Claude: fh_start=18, felles FH18, egne alternativer, skadesim slått av i denne sammenligningen. Oppsett, status og alle resultater er lagret i `fh18_egne/`; skadestress for kortlisten kjøres separat med `kjor_kortliste.py`. Ingen egne modellskript brukes til byttealternativene.

'''+table(['Eget alternativ','Ut → inn','R13–R19 codex / repo','Δ mot A','Δ mot ny C'],[[k.replace('Codex_',''),own[k]['ut']+' → '+own[k]['inn'],pair(own[k]['codex_horisont'],own[k]['repo_hybrid_horisont']),diff(own[k],A),diff(own[k],C)] for k in own if k.startswith('Codex_')])+'''

Kilde: `fh18_egne/alternativer_felles.csv`. Barnes/Silva er best av de testede lovlige startvalgene med Ødegaard beholdt. Oppgraderingen Rudoni → Dewsbury-Hall gir ikke gevinst; Barry → Jackson heller ikke nok. Wirtz, Barnes og Dewsbury-Hall alene er kontrollert, og den opprinnelige Mbeumo → Gibbs-White er med i kortlisten.

**Ødegaard-regelen:** Jeg bruker samme referanse som i R12-beslutningen: gevinst >3 i begge poengsett over horisonten mot beste alternativ som beholder ham. Hoved-C gir bare +2,55/+4,19 mot A og −0,30/+0,19 mot ny C. Ødegaard → Barnes alene gir +1,85/+2,94 mot A. Pakken med Rogers gir +1,71/+3,77 mot A. Ingen passerer. Med tre FT gir D3 +3,39/+4,44 mot A, men bare +0,56/+0,89 mot ny C. Et salg kan derfor se godkjent ut hvis man bare sammenligner med å spare, men merverdien av salget mot beste behold er for liten. Anbefalingen er å beholde Ødegaard nå.

**FT-følsomhet, samme FH18.** Tabellen inkluderer kostnaden ved å ha bare ett FT, og senere politikk; den er ikke bare et flatt trekk fra alle totaler.

''')
short=D/'kortliste_skadesim'
if (short/'ft_folsomhet.csv').exists():
    rr=read(short/'ft_folsomhet.csv')+read(short/'alternativer_felles.csv')
    rr=[r for r in rr if r['alternativ'] in ['A','Enkel_GW','Behold_Odegaard']]
    s.append(table(['FT','Handling','Trekk R13','R13–R19 codex / repo','Blend'],[[r['FT'],r['alternativ'],r['poengtrekk_runde'],pair(r['codex_horisont'],r['repo_hybrid_horisont']),fmt(r['blend_horisont'])] for r in sorted(rr,key=lambda r:(int(r['FT']),r['alternativ']))]))
else:
    s.append('Kortlistens FT-tabell er ennå ikke skrevet; tallene finnes også for pakkene i hoved- og egenkjøringens `ft_folsomhet.csv`.')
s.append('''

Kilder: `kortliste_skadesim/ft_folsomhet.csv` og `alternativer_felles.csv`, samt `../motor/ft_folsomhet.csv` og `fh18_egne/ft_folsomhet.csv`. Med ett FT anbefales Mbeumo → Gibbs-White, og tobyttepakken med trekk forkastes. Elleve da: Tzolakis; Gabriel, Van Hecke, De Cuyper; Tavernier, Groß, Rudoni, Gibbs-White; Barry, Isak, Haaland. Haaland kaptein, Tavernier vise; benk Trafford, Ødegaard, Justin, Bogle (utestengt). Kilde: `../motor/planer.json`, felles B.

Med to eller tre FT anbefales Barnes/Silva, med henholdsvis ett eller to FT til R14. Tre-FT-planen D3 er nominelt høyere, men selger Ødegaard uten å klare terskelen mot beste behold. Merk at hoved-C får lavere total med tre enn to FT: et konkret utslag av senere heuristisk politikk, dokumentert i `../motor/ft_folsomhet.csv`. Kontroller faktisk FT-antall i appen før gjennomføring; dette er en uavklart inputantakelse, ikke et tall det offentlige uttrekket bekrefter.
''')
s.append('''## 8. FH-rutenettet og påkrevd omkjøring

Hovedrutenettet valgte R18, forskjellig fra fh_start=15. Omkjøring med fh_start=18 er **ferdig** (`fh18_egne/kontroll.json`, status OK). Antall sluttkandidater ble 1/10/21/6/5; B endret seg til Ødegaard → Barnes, C til Bogle/Mbeumo → Silva/Barnes. Ny C er +0,30/−0,19, bare +0,06 i blandingen, mot gammel C. Dette er innenfor støy, men ny C beholder Ødegaard nå og er derfor det relevante valget.

FH-ruter for anbefalt Barnes/Silva:

'''+table(['FH-runde','Codex','Repo_hybrid','Blend'],[[r['FH'],fmt(r['codex']),fmt(r['repo_hybrid']),fmt(r['blend'])] for r in read(D/'fh18_egne/chiprutenett.csv') if r['bytter']=='2'])+'''

Kilde: `fh18_egne/chiprutenett.csv`. Codex foretrekker R14 svakt, repo R18. R18 slår R14 med 0,89 i blandingen og R15 med 1,35. **FH18 er en foreløpig planleggingsdato, ikke en sikker optimal dato.** A har sin egen beste FH i R14; anbefalt pakke/FH18 slår A/FH14 med +1,75/+2,15 (blend +1,95), mindre enn fordelen mot A på felles FH18. Kilder: de to `chiprutenett.csv`-filene. FH i R13 er ikke implementert, og er heller ikke blant tilgjengelige runder i oppsettet. Ingen BB gjenstår.
''')
caps=read(D/'fh18_egne_kapteinsfolsomhet.csv')
s.append('''## 9. Kaptein/vise og kalibreringsfølsomhet

`../motor/kapteiner.csv` velger Haaland med Tavernier som vise. `fh18_egne/kapteiner.csv` bekrefter samme par for anbefalt tropp. Kapteinsverdien er **xP(C) + (1−P(spiller C)) × xP(V)**. Isak kan ligge foran Tavernier som kaptein med egen vise, samtidig som Tavernier er bedre vise til Haaland; det er to forskjellige rangeringer.

**Følsomhetstest, ikke ny hovedprognose:** På samme eksporterte ellever og uendrede spilleprobabiliteter legges de oppgitte skjevhetene til de ubetingede spillerpoengene. Codex: MID under 5,0 +0,63; MID 5,0–7,4 +0,44; MID 7,5–9,9 −0,93; FWD 5,0–7,4 +0,70. Repo: MID 7,5–9,9 −1,40. Dagens pris avgjør klasse. Ingen korreksjon for øvrige klasser. Dette er en additiv stressprøve av kaptein/vise, ikke en ny optimering av hele elleveren eller byttene. Kilde: `../../kalibrering/oversikt.md`; beregning og alle kandidater i `etterkontroll.py` og `fh18_egne_kapteinsfolsomhet.csv`.

'''+table(['Scenario','Kaptein','Vise','Ekstrakopi codex / repo','Blend'],[[mode,r['navn'],r['vise'],pair(r['ekstrakopi_codex'],r['ekstrakopi_repo']),fmt(r['ekstrakopi_blend'])] for mode in ['original','kalibreringsfolsomhet'] for r in sorted([r for r in caps if r['alternativ']=='C' and r['scenario']==mode],key=lambda r:-float(r['ekstrakopi_blend']))[:3]])+'''

Haaland/Tavernier består. Følsomheten løfter Tavernier foran Isak som alternativ kaptein. Tydelige gruppeavvik brukes ikke som en sikker individuell fasit; R12-tallene i kalibreringen er dessuten foreløpige. Justeringen av dyre midtbaner svekker Gibbs-White/Rogers i denne testen, men hele transferbanen er ikke beregnet på nytt med korrigerte poeng.
''')

s.append('## Paret skadestress og endelig vurdering\n')
for folder,label in [(W/'motor','Hovedkjøring'),(short,'Kortliste med anbefalt handling')]:
    if (folder/'parvise.csv').exists():
        r=read(folder/'parvise.csv')
        names=['B','C','Claude_P','Claude_P2','Claude_P3'] if folder==W/'motor' else ['Behold_Odegaard','Enkel_GW','Selg_Odegaard']
        s.append('**'+label+'**, forskjell mot A på felles FH18:\n\n'+table(['Rate','Plan','Δ codex','Δ repo','Δ blend','Blend p10–p90','Paret SE','Andel over A'],[[rate,n,fmt(next(x['delta_snitt'] for x in r if x['p']==rate and x['alternativ']==n and x['poengsett']=='codex')),fmt(next(x['delta_snitt'] for x in r if x['p']==rate and x['alternativ']==n and x['poengsett']=='repo_hybrid')),fmt(z['delta_snitt']),fmt(z['p10'])+'–'+fmt(z['p90']),fmt(z['paret_SE']),fmt(100*float(z['andel_vinner']))+' %'] for rate in sorted(set(x['p'] for x in r)) for n in names for z in r if z['p']==rate and z['alternativ']==n and z['poengsett']=='blend'])+'\n\nKilde: `'+('../motor/' if folder==W/'motor' else 'kortliste_skadesim/')+'parvise.csv`, med rådata i `skadetrekk.csv`.\n')
    else:
        s.append('**'+label+': pågår.** Resultatene fra `parvise.csv` og endelig status gjenstår. Se `hovedkjoring.log` / `kortliste.log`.\n')
s.append('''Skaderatene er stressantakelser, ikke estimerte skaderater. Hver rate bruker parede verdener med samme frø og nye fravær fra R14; kampflaks, prisendringer og modellfeil er ikke inkludert. Kortlisten bruker maks_bytter=0 for å unngå å simulere overflødige standardalternativer; alle tre konkrete handlinger er eksplisitte alternativer. Derfor er kortlistens standardvalg A/FH14, men **felles planer og skadesim bruker eksplisitt FH18**. Det er ingen motsigelse mellom disse feltene i kontroll.json.

Den anbefalte pakken gir allerede i R13 +1,86/+1,76 mot A, uten å være avhengig av senere bytter. Den større horisontgevinsten er betinget av motorens senere politikk, inklusive Ødegaard-rundturen. Det finnes ikke et konfigurasjonsvalg som håndhever Ødegaard-regelen i alle fremtidige runder; en separat fullhorisontbane med den restriksjonen er **ikke beregnet**, og skal ikke antydes å være verifisert. På nytt datagrunnlag før R14 må både bytter og FH vurderes igjen.

## Leveranse og sporbarhet

Hovedutdata ligger i `../motor/`; egne komplette nominelle utdata i `fh18_egne/`; kortlistens simulering i `kortliste_skadesim/`. Oppsett og logger er bevart. `etterkontroll.py` gjenregner eksportene og lager kontroll-CSV; `skriv_rapport.py` bygger denne rapporten fra filene. Alle tabelltall over kommer fra de navngitte lokale filene; avrunding er kun i rapporten.
''')
if not done or not (short/'kontroll.json').exists():
    s.append('**Ikke ferdig:** Venter fortsatt på avsluttet hovedkjøring og/eller kortlistens skadesimulering. Anbefalingen over er foreløpig til disse er vurdert.\n')
else:
    s.append('Alle ni påkrevde kontroller er gjennomført. De oppgitte modellbegrensningene og uavklarte FT-/minuttantakelsene består; de er ikke skjult av motorens status OK.\n')
(D/'kontroll.md').write_text('\n'.join(s))
print('Skrev',D/'kontroll.md')
