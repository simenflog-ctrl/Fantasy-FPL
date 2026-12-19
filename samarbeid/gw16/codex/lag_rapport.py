import csv,json
from pathlib import Path
from datetime import datetime,timezone
b=Path('samarbeid/gw16'); out=b/'codex'
rd=lambda f:list(csv.DictReader(open(b/f)))
a={r['alternativ']:r for r in rd('motor/alternativer_felles.csv')}
f={r['alternativ']:r for r in rd('motor/ft_folsomhet.csv')}
u={r['alternativ']:r for r in rd('codex/utvidet/alternativer_felles.csv')}
v={r['alternativ']:r for r in rd('codex/van_hecke_frisk/alternativer_felles.csv')}
sp={(int(r['id']),int(r['gw'])):r for r in rd('motor/spillerpoeng.csv')}
j=json.load(open(out/'kontrollberegninger.json'))
num=lambda x,n=3:f'{float(x):.{n}f}'.replace('.',',')
pair=lambda xs,n=3:' / '.join(num(x,n) for x in xs)
vals=lambda r,s='horisont':[float(r[m+'_'+s]) for m in ['codex','repo_hybrid']]
delta=lambda x,y,s='horisont':[v-w for v,w in zip(vals(x,s),vals(y,s))]
lines=[]
def add(s=''):lines.append(s)
add('# Kontroll R16 – 19. desember 2026')
add('''
**Anbefalt etter den oppgitte, parede hovedtabellen: Van Hecke (112) → Jacquet (362), bank £0,0m, ett gratisbytte.**
Enig i Claude_P på dette beslutningsgrunnlaget; kaptein **Haaland**, vise **De Cuyper** (Groß er praktisk talt likt).
X = B/P2, R = P: X − R = −1,796 / +3,260; blanding +0,732 < S = 1,000, derfor R.
P − A over R16–R19: +0,294 / +0,852; paret ved 1 %: +0,259 / +0,574; ved 2 %: +0,177 / +0,370.
**Kritisk funn:** utvidet motorprøve finner Van Hecke → O’Nien (£1,3m bank), +0,014 / +0,112 bedre enn P; ingen paret test for denne.
Utvides beslutningstabellen uten krav om paret test, blir O’Nien R; P er dermed ikke dokumentert globalt best.
Van Hecke er modellert frisk; høyere startanslag 94,63 % lar fortsatt P slå A med +0,134 / +0,699.
Motorstatus og gjenregning består. Bank i oppdraget korrigeres: Jackson £2,2m, Evanilson £2,5m.

Tallpar er **codex / repo_hybrid**. Blandingen er 50/50. Horisonten er R16–R19; alle plantotaler inkluderer trekk og fremtidig byttepolitikk. «Verifisert» betyr kontrollert mot lokale kilder, ikke nye lagnyheter. Ingen kontohandling er utført.
''')
add('## 1. Status og avvik')
add('''
**Verifisert:** [`../motor/kontroll.json`](../motor/kontroll.json) har `status: OK`, `valg: B`, `maks_avvik_gjenregning: 0.0`. FT = 1, bank £0,1m, budsjett £100,5m, `behold: [15]`. Ingen BB/FH, blanke eller doble runder. Skadesimuleringen har 200 parede verdener ved hver av ratene 1 % og 2 %. Motorens B er blandingsmaksimum, ikke sluttvalget etter beslutningsregelen.

Begge inndata-hashene (`player_matches.csv`, `expected_points.csv`) er gjenberegnet og stemmer med kontrollfilen; se [`kontrollberegninger.json`](kontrollberegninger.json), `hashkontroll`. Ingen ny innfrysing eller hovedkjøring.

**Rettet regneavvik i oppdraget/Claudes tillegg, ikke motorfeil:** [`../data/salgspriser.json`](../data/salgspriser.json) gir Isaks salg £9,2m. Med £0,1m bank blir Jackson (£7,1m) **£2,2m**, Evanilson (£6,8m) **£2,5m**. Van Hecke (£5,1m) → Jacquet (£5,2m) gir **£0,0m**. Prisene kommer fra [`../data/bootstrap.json`](../data/bootstrap.json). Ingen prisrisiko før fristen er lagt til modellen.
''')
add('## 2. Uavhengig gjenregning av A og B')
add('''
Fra [`../motor/planer.json`](../motor/planer.json), `felles.planer.<navn>.rows`, og [`../motor/spillerpoeng.csv`](../motor/spillerpoeng.csv): for hver runde og hvert poengsett beregnes `sum(vekter[i] × spillerpoeng[i, gw]) − trekk`. Vektene inkluderer kaptein, vise og forventede automatiske bytter. Summering over fire runder gir horisonten; verken kapteinstillegg eller trekk legges til to ganger.

| Plan | Gjenregnet R16 | Gjenregnet R16–R19 | Lagret R16–R19 |
|---|---:|---:|---:|''')
for n in ['A','B']:
 r=j['gjenregning'][n];add(f"| {n} | {pair(r['runder'][0]['gjenregnet'],6)} | {pair(r['sum'],6)} | {pair(r['lagret'],6)} |")
add(f"\nB − A = **{pair(delta(a['B'],a['A'],'runde'))} i R16**, **{pair(delta(a['B'],a['A']))} over horisonten**. Jeg gjenregnet også de øvrige seks hovedalternativene. Største rundeavvik er {num(j['maks_avvik_csv'],9)} poeng, forenlig med seks desimaler i CSV-eksporten. Alle rå kontrollsummer ligger i `kontrollberegninger.json`, `gjenregning`. Dette verifiserer aritmetikken, ikke modellantakelsene.")
add('\n## 3. Nivåkontroll for toppspillere')
add('''
Kilder: `../motor/spillerpoeng.csv`, API-feltet `points_per_game` i `../data/bootstrap.json`, samt `xp` summert per spiller i [`../motor/input/expected_points.csv`](../motor/input/expected_points.csv). Alle har én kamp per runde i horisonten. Observert snitt er API-ets avrundede poeng per opptreden; modellanslag er per fremtidig runde, inkludert fraværsrisiko. De er derfor ikke identiske størrelser.

| Spiller (ID) | Observert snitt | Modell R16 | Modell snitt R16–R19 | Rå repo-xP R16 | Rå repo-xP snitt R16–R19 |
|---|---:|---:|---:|---:|---:|''')
for r in j['toppspillere']:
 add(f"| {r['navn']} ({r['id']}) | {num(r['observert_ppg'],1)} | {pair(r['R16'],2)} | {pair([x/4 for x in r['horisont']],2)} | {num(r['repo_xp16'],2)} | {num(r['repo_xp_horisont']/4,2)} |")
add('''
**Vurdering:** repo_hybrid ligger vesentlig over codex for Haaland, B.Fernandes og Gibbs-White. B.Fernandes’ horisontsnitt 6,47 i repo_hybrid mot observert 5,1 og codex 4,64 er en viktig nivåusikkerhet; det er ingen aritmetisk feil. Groß er høy i R16 i begge sett, mens Isak er lavere enn historisk snitt. Rå repo-xP og repo_hybrid er forskjellige kolonner; særlig Isak skal ikke vurderes som om rå xP 3,77 er motorens 4,29. Historikk med andre motstandere er en rimelighetskontroll, ikke et bevis på feil prognose.
''')
add('## 4. Kjøpsunivers og benk')
add('''
**Verifisert:** alle 38 kjøpshendelser, 15 unike innkjøpte spillere, i de åtte hovedplanenes R16–R19 er kontrollert mot dagens bootstrap. Ingen kjøpes med status `u/n/i/s` eller 0 %. `null` i sjansefeltet er ikke tolket som 0 %. Laveste p_start blant kjøpene er 0,6015. Alle benkespillere i alle disse planene/rundene har p_start ≥ 0,5.

Samme kontroll på de to egne kjøringene gir 61 kjøpshendelser i hver og ingen status- eller benkavvik. Spor: `kontrollberegninger.json`, feltene `kjop`, `benkavvik`, `utvidet_univers` og `van_hecke_frisk_univers`.

| Kjøpskandidat | API-status / sjanse | p_start R16 | Poeng R16 |
|---|---|---:|---:|
| Jacquet (362) | a / 100 % | 0,9463 | 4,121 / 4,392 |
| N.Jackson (166) | a / ikke oppgitt | 0,9327 | 4,212 / 4,898 |
| Evanilson (79) | a / ikke oppgitt | 0,9463 | 4,492 / 4,992 |
| O’Nien (539) | a / ikke oppgitt | 0,7905 | 3,250 / 4,137 |

Dette kontrollerer spillerne planene faktisk kjøper, ikke et ueksportert univers på 208 spillere eller samtlige kjøp i alle skadeverdener.
''')
add('## 5. Søksdekning, Claude-alternativer og skadetest')
add('''
Kilde: [`../motor/alternativer_felles.csv`](../motor/alternativer_felles.csv). R16 og horisont inkluderer trekk. P2 er nøyaktig samme plan som B, ikke en ekstra uavhengig bekreftelse.

| Plan og bytte nå | Trekk nå | Bank | R16 | R16–R19 | Blanding R16–R19 |
|---|---:|---:|---:|---:|---:|''')
for n,r in a.items():
 desc='Rull' if n=='A' else r['ut']+' → '+r['inn']
 add(f"| {n}: {desc} | {r['poengtrekk_runde']} | {num(r['bank_etter'],1)} | {pair(vals(r,'runde'))} | {pair(vals(r))} | {num(r['blend_horisont'])} |")
add('''
| Claude-plan | R16 mot A | Horisont mot A | R16 mot B | Horisont mot B |
|---|---:|---:|---:|---:|''')
for n in ['Claude_P','Claude_P2','Claude_P3']:
 add(f"| {n} | {pair(delta(a[n],a['A'],'runde'))} | {pair(delta(a[n],a['A']))} | {pair(delta(a[n],a['B'],'runde'))} | {pair(delta(a[n],a['B']))} |")
add('''
**FT2 er følsomhet, ikke faktisk antall gratisbytter.** [`../motor/ft_folsomhet.csv`](../motor/ft_folsomhet.csv): med FT2 blir C gratis og får 242,760 / 283,833, blanding 263,296; med faktisk FT1 er C 238,760 / 279,833 etter −4. B får 241,219 / 283,378. A får 242,929 / 278,945; P er uendret. Gratisbytter og senere søk påvirker eierbanen, ikke bare første rundes trekk.

**Paret skadetest:** 200 verdener per rate, samme verden for plan og referanse. Kilder [`../motor/parvise.csv`](../motor/parvise.csv), [`../motor/skadesim.csv`](../motor/skadesim.csv), og for ny referanse B/P direkte differanser i [`../motor/skadetrekk.csv`](../motor/skadetrekk.csv).

| Plan | Rate | Horisontgevinst mot A | Blanding mot A | Blanding vinner mot A |
|---|---:|---:|---:|---:|''')
pr=rd('motor/parvise.csv')
for n in ['B','C','Claude_P','Claude_P2','Claude_P3']:
 for rate in ['0.01','0.02']:
  z={r['poengsett']:r for r in pr if r['alternativ']==n and r['p']==rate}
  add(f"| {n} | {int(float(rate)*100)} % | {pair([z[m]['delta_snitt'] for m in ['codex','repo_hybrid']])} | {num(z['blend']['delta_snitt'])} | {num(100*float(z['blend']['andel_vinner']),1)} % |")
add('''
Mot B er P ved 1 % **+1,814 / −3,154** (blanding −0,670) og ved 2 % **+1,854 / −3,072** (−0,609). P2 − B = 0 i hver verden. P3 − B er **+0,374 / −1,491** (−0,558) og **+0,393 / −1,474** (−0,541). Se `kontrollberegninger.json`, `paret_egen_gjenregning`. B − P har paret SE i blandingen 0,0347 og 0,0545; søkestøygrensen S nedenfor er en annen størrelse og skal ikke erstattes med disse SE-ene. Modelluenigheten om B består i skadetesten.

**Dekningskritikk:** [`../motor/byttesok.csv`](../motor/byttesok.csv) har 44 kandidater, hvorav 11 med ett bytte. Jackson, Evanilson, Jacquet, O’Nien, Bogle, Hall, N.Williams, Elvedi, keeperbytte og Rudoni → Gomez er vurdert. D3/D4 dekker en vei til B.Fernandes, men trekkene gjør dem svakere. Søket er begrenset; dette dokumenterer ikke et globalt optimum.

En viktig kandidat er vurdert i søket, men **ikke tatt med i hovedtabellen eller skadetesten**: Van Hecke → O’Nien har blanding 261,525, høyere enn P 261,462. Jeg kjørte den eksplisitt som `Codex_ONien` i `utvidet/`. Se punkt 6 og 8; en tabell med bare beste énbytteplan B kan skjule et bedre R-alternativ.

**Ødegaard:** ingen Ødegaard-salg forekommer i de 44 eksporterte søkskandidatene. Alle hovedbanene beholder ham. Den egne kjøringen tester tre tilgjengelige, rimelige midtbanekandidater med høyest summert blandingspoeng blant dem som kan kjøpes for £6,8m: Dewsbury-Hall, Gomez og Rayan. Ingen er bedre enn A i noe sett; dermed gir disse ingen grunn til å fravike Simens regel om >3 poeng i begge sett. Dette er en eksplisitt kandidatsjekk, ikke et bevis for alle mulige flerbytteplaner som selger ham.
''')
add('## 6. Beslutningsregelen: X, R og S')
add(f'''
**På det avtalte, parede hovedgrunnlaget** (`../motor/alternativer_felles.csv`):

- **X = B = Claude_P2**, {pair(vals(a['B']))}; blanding {num(a['B']['blend_horisont'],6)}.
- **R = Claude_P**, {pair(vals(a['Claude_P']))}; blanding {num(a['Claude_P']['blend_horisont'],6)}. A og P er de eneste hovedalternativene som ikke er dårligere enn A i noe sett.
- **X − R = {pair(delta(a['B'],a['Claude_P']),6)}**, blanding **{num(float(a['B']['blend_horisont'])-float(a['Claude_P']['blend_horisont']),6)}**.
- FT1 → FT2: B endres **−0,164941 / +0,374716**; P **0 / 0**. Største fall er 0,164941, så **S = max(1,0; 0,164941) = 1,000000**.
- Fortegnene er ulike og blandingsfordelen er mindre enn S: **velg R = P**. Det finnes ingen ekstra regel om at P må slå A med minst ett poeng; Claudes løse sparekriterium ville være en annen regel.

Skadetesten bekrefter fortegnsuenigheten. B − P i blandingen er 0,669882 ved 1 % og 0,609022 ved 2 %, begge under S; P slår A i begge sett i gjennomsnitt ved begge rater. Ratene behandles separat, ikke som én vilkårlig sammenslått skadeprognose.

**Utvidet kandidatgrunnlag:** i [`utvidet/alternativer_felles.csv`](utvidet/alternativer_felles.csv) er X fortsatt B, men beste ikke-underlegne plan er **R = Codex_ONien**, {pair(vals(u['Codex_ONien']))}, blanding {num(u['Codex_ONien']['blend_horisont'],6)}. X − R = **{pair(delta(u['B'],u['Codex_ONien']),6)}**, blanding **{num(float(u['B']['blend_horisont'])-float(u['Codex_ONien']['blend_horisont']),6)}**. O’Nien er uendret ved FT2, så S er fortsatt 1. Den deterministiske regelen på den utvidede tabellen velger derfor O’Nien.

**Avgrensning av anbefalingen:** jeg beholder P som anbefaling etter oppdragets eksisterende parede hovedgrunnlag. Det er ikke grunnlag for å hevde at P er bedre enn O’Nien: sistnevnte slår P med {pair(delta(u['Codex_ONien'],u['Claude_P']),6)}, bare {num(float(u['Codex_ONien']['blend_horisont'])-float(u['Claude_P']['blend_horisont']),6)} i blandingen. O’Nien mangler paret skadetest, fordi egne kjøringer etter oppdraget skal ha `trekk: 0`. Dersom regelen skal gjelde også nye, ikke-parede alternativer, er den konkrete handlingen i stedet **Van Hecke → O’Nien (539), bank £1,3m**. Det er en begrensning i kandidatgrunnlaget, ikke en ny terskel som overstyrer beslutningsregelen.
''')
add('## 7. Van Hecke og Justin: friske minutter eller gammel skade?')
add('''
**Verifisert fra API:** Van Hecke er `a`, 100 %, uten nyhet. Justin er `d`, 75 %, «Knock». [`../motor/minutter.csv`](../motor/minutter.csv) beskriver Van Hecke med «vektede starter R1–R15 + prior; egne min/start», uten API-skadefaktor. Justin har i tillegg «API d-prosent holdt konstant».

| Spiller | Runde | p_start | Forventede minutter | Poeng |
|---|---:|---:|---:|---:|''')
for i in [112,332]:
 for g in range(16,20):
  r=sp[i,g];add(f"| {r['navn']} | {g} | {num(r['p_start'],4)} | {num(r['forventede_min'],2)} | {pair([r['codex'],r['repo_hybrid']])} |")
add('''
**Vurdering:** motoren regner Van Hecke som frisk nå, men frisk er ikke det samme som sikkert startende. Historikken omfatter sykdomsfraværet/null minutter i R15. Det kan fortsatt trekke ned et datadrevet startanslag selv om 75 %-flagget er fjernet. Derfor er Claudes bekymring om lave minutter relevant som følsomhet, men det er feil å beskrive grunnkjøringen som om sykdomsflagget fortsatt gjelder. Justin beholder derimot 75 %-rabatten i alle fire runder; det er en vedvarende modellantakelse, ikke verifisert skadevarighet.

**Egen motortest:** [`van_hecke_frisk_minutter.csv`](van_hecke_frisk_minutter.csv) endrer bare Van Heckes p_start til **0,9463** og forventede minutter til **82,12** i R16–R19. Minutter per start holdes omtrent uendret (68,81 × 0,9463 / 0,7929). Dette er en antakelse om en stabil frisk starter, ikke en nyhet fra Claude. Alle andre minuttrader beholdes.

I [`van_hecke_frisk/alternativer_felles.csv`](van_hecke_frisk/alternativer_felles.csv) øker A til **243,046543 / 279,044118**. P er uendret, og P − A blir **+0,133508 / +0,699056**; R16 +0,165653 / +0,133830. O’Nien − A blir **+0,147846 / +0,810593**. Konklusjon: P/O’Nien-salg er ikke bare drevet av foreldet sykdomsrabatt, men gevinsten mot sparing er svært liten i codex. Hovedsøket B selger Isak; D3/D4 selger Van Hecke som del av en større omlegging.
''')
add('## 8. Samlet kritikk og egne motorkjøringer')
add('''
Kjøringene er gjort med den eksisterende ukemotoren, uten skadesimulering eller ny innfrysing. [`kjor_kontroller.py`](kjor_kontroller.py), [`kontrollkjoringer.log`](kontrollkjoringer.log) og de to lagrede oppsettene gjør opplegget etterprøvbart. Begge kjøringer har `status: OK`, internt gjenregningsavvik 0,0. Grunnalternativene i `utvidet/` gjenskaper hovedkjøringen.

| Eget alternativ i utvidet/ | R16 mot A | Horisont mot A | Blanding horisont |
|---|---:|---:|---:|''')
for n,r in u.items():
 if n.startswith('Codex_'):add(f"| {n}: {r['ut']} → {r['inn']} | {pair(delta(r,u['A'],'runde'))} | {pair(delta(r,u['A']))} | {num(r['blend_horisont'])} |")
add('''
**P:** jeg er enig i valget fra den parede hovedtabellen, men uenig i at Jacquet er dokumentert beste robuste kandidat. O’Nien-innvendingen er testet med motoren og vinner marginalt i begge sett. Jacquet gir bedre codex R16, mens O’Nien gir mer bank og en annen fremtidig byttebane. O’Nien-planen bytter Justin → Muharemović i R17 og Rudoni/Silva → Gomez/Jacquet i R19; det er ikke en ren sammenligning av Jacquet og O’Nien som spillere. Disse er modellbaner, ikke forhåndsautoriserte fremtidige handler.

**P2/P3:** høyere repo_hybrid men lavere codex enn A; de kan ikke kalles sikre forbedringer. B vinner blandingen også i skadetesten, men regelens S-vern velger P. **Kaptein:** enig med Claude i Haaland; ingen innvending å motorteste. Visevalget er et tilnærmet likt regnestykke, se punkt 9.

**Uttalt kalibreringsfølsomhet, uten å endre modellen:** de oppgitte codex-tilleggene fra [`../../kalibrering/oversikt.md`](../../kalibrering/oversikt.md) er +0,47 for MID <£5,0m, +0,36 for MID £5,0–7,4m og +0,62 for FWD £5,0–7,4m. Som ren etterregning legger jeg disse til spillerpoengene og bruker eksisterende planvekter. Ingen ny optimalisering eller skadesimulering. Da får A +6,270457, B +8,363133 og P +5,719280 i codex over horisonten. B − P skifter fra −1,795898 til **+0,847955 codex**, mens repo-forskjellen står på **+3,260132**; blandingsfordelen blir **2,054044**. Denne følsomheten støtter Jackson, men er ikke en tillatt automatisk korreksjon av grunnmodellen. Skjevhetene gjelder grupper og er ikke bevist å gjelde akkurat Jackson.
''')
add('## 9. Kaptein, visekaptein og følsomhet i R16')
add('''
[`../motor/kapteiner.csv`](../motor/kapteiner.csv) rangerer følgende kapteinspar. «Ekstrakopi» er kapteinens tillegg inkludert forventet viseovertakelse, ikke hele lagets score. `../motor/planer.json` bekrefter **Haaland/De Cuyper for både A og anbefalt P**. Den egne O’Nien-planen har også samme par.

| Kaptein | Vise | Spillerpoeng | Ekstrakopi | Ekstrakopi blanding |
|---|---|---:|---:|---:|''')
for r in rd('motor/kapteiner.csv'):
 add(f"| {r['navn']} | {r['vise']} | {pair([r['codex'],r['repo_hybrid']])} | {pair([r['ekstrakopi_codex'],r['ekstrakopi_repo']])} | {num(r['ekstrakopi_blend'],6)} |")
add('''
**Haaland står klart:** ekstrakopi 6,619840 / 8,368491, blanding 7,494166; nest best i tabellen er Gibbs-White/Haaland, 6,231263 i blandingen. Forskjell 1,262903. Rå spillerpoeng alene skal ikke brukes til å rangere kapteinspar: fraværssannsynlighet og vise teller.

**Vise er nesten dødt løp.** Med Haaland som kaptein gir De Cuyper **6,619840 / 8,368492**, Groß **6,608826 / 8,377879** i ekstrakopi. Formelen er `xP(Haaland) + (1 − 0,9463) × xP(vise)`. Blandingsforskjellen er bare **0,000813** til De Cuypers fordel. Dette gir ikke grunnlag for en sterk praktisk innvending mot Claudes Groß.

**Følsomhet:** +0,36 codex til Groß, kun som uttalt gruppefølsomhet, gir Haaland/Groß **6,628158 / 8,377879**, blanding **7,503019**. Det er **0,008853** bedre enn Haaland/De Cuyper. Groß/Haaland som kapteinspar øker bare til **6,377443** i blandingen og slår ikke Haaland. MID <£5,0m og billige spisser endrer ikke disse fire parene direkte; ingen av Haaland, De Cuyper eller Gibbs-White tilhører disse gruppene. Følsomheten er lagret i `kontrollberegninger.json`, `kaptein_folsomhet`.

**Konkret ellever for P fra motoren:** Trafford; Gabriel, De Cuyper, Jacquet, Silva; Ødegaard, Groß, Barnes, Gibbs-White; Isak, Haaland (K). Vise De Cuyper. Benk: Tzolakis (keeper), deretter Justin, Barry, Rudoni. For A starter Justin i Jacquets plass; benk Tzolakis, Barry, Rudoni, Van Hecke. For O’Nien-alternativet starter O’Nien i Jacquets plass, ellers samme R16-oppsett som P. Dette er R16-beregningen og erstatter den gamle R15-elleveren.

**Dekning og mangler:** alle ni kontrollpunkter er behandlet. Ingen nye pressekonferanser eller lagnyheter er kontrollert; dette ligger hos Claude. Den nye O’Nien-kandidaten og Van Hecke-følsomheten mangler paret skadetest fordi egne kjøringer var pålagt uten skadesimulering. Søket er ikke uttømmende, og kalibreringsfølsomheten er etterregning på faste baner. Ingen filer utenfor `codex/` er skrevet, ingen pakker installert, ingen commit eller kontoendring.
''')
add('\nFerdigstilt '+datetime.now(timezone.utc).strftime('%Y-%m-%d kl. %H:%M UTC')+'.')
(out/'kontroll.md').write_text('\n'.join(lines)+'\n')
print('Skrev kontroll.md:',len('\n'.join(lines)),'tegn;',len('\n'.join(lines).splitlines()),'linjer')
