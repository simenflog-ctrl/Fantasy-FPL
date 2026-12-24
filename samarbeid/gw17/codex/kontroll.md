# Kontroll R17 – anbefaling
**Anbefalt handling:** O’Nien (539) → Thomas (173), ett gratisbytte, bank 1,3. Ingen chip.
**Uenig i X som ubetinget anbefaling:** Isak → Calvert-Lewin er best i forventet blanding, men regelvalget er følsomt.
Med Haaland-hvile: deterministisk X−R +1,148 mot S=1,000; regelen velger X.
Med paret skadetest er R Thomas: X−R +1,042 ved 1 % (velg X), +0,968 ved 2 % (velg Thomas).
Uten hvile velges Thomas både deterministisk og ved begge skaderater.
Ingen vekting mellom skaderatene er gitt; Thomas er min robusthetsvurdering, ikke et entydig påbud fra regelen.
**Kaptein R17: Haaland. Vise: Gibbs-White**, for rull, X og anbefalt Thomas-bytte.
689 enkeltbytter undersøkt i begge hvilevarianter; ingen bedre deterministisk R funnet.

Tallpar er **codex / repo_hybrid**, alle planpoeng etter trekk. Filbaner er relative til `samarbeid/gw17/`. «Verifisert» betyr kontrollert mot lokale filer; nyheter er Claudes ansvar og er ikke uavhengig bekreftet her. Prognoser og simulerte gevinster er modellresultater, ikke observerte fakta. Kontrollkjøringene skriver bare til `codex/`; hovedkjøringen er ikke kjørt på nytt eller fryst.

## 1. Kontrollstatus og inndata

**Verifisert:** `motor/kontroll.json` har status `OK (bare poeng)`, 686 spillere, 200 i kjøpsuniverset, 186 ute, ingen blanke/doble runder og horisont 17–19. Den filen mangler både `maks_avvik_gjenregning` og ferdig plan-/simuleringsstatus. Den beviser derfor ikke alene at hele kjøringen bestod. `claude/utvidet/kontroll.json` har derimot status `OK`, `maks_avvik_gjenregning: 0.0` og eksplisitt «ikke kjørt» for skadesimulering.

SHA-256 er selv beregnet fra `motor/input/` og samsvarer med begge kontrollfilene:

- `player_matches.csv`: `56b8653319c3047b74ffd36352c16999c3e5298cd5e307b75a327937adf7b8f3`
- `expected_points.csv`: `1cbff8e1ff4af626523cf084b804ed946d9d826840981a22e595da126c3af574`

Dette verifiserer filidentitet, ikke korrektheten til rådataleverandøren eller Claudes isolerte rekonstruksjon. Kilden til den er `claude/forutsetninger.md`. Ingen motorkode er lest eller endret.


Sluttkontroll: alle seks egne tilleggskjøringer og begge parede skadekjøringer har FERDIG, status OK, gjenregningsavvik 0, samsvarende input-hasher og ingen ugyldige kjøp, benkspillere under p_start 0,5, negativ bank eller Ødegaard-salg. Dokumentert i `codex/egenkontroll.json`. Rå simuleringsverdener gjenskaper `skadesim.csv` og `parvise.csv` med maksimalt avvik 8.62e-14 poeng.

## 2. Uavhengig gjenregning av A og X

For hver runde: `sum(spillerpoeng[id, gw] × vekter)` over `tropp`, minus `trekk`. Kaptein, vise og forventet automatisk innbytte ligger allerede i vektene; de skal ikke legges til en gang til. Kilder: `motor/planer.json`, `motor/spillerpoeng.csv`; beregninger lagret i `codex/gjenregning.json`.

| Plan | R17 | R18 | R19 | R17–R19 |
|---|---:|---:|---:|---:|
| A, rull nå | 58.934 / 66.039 | 56.953 / 64.640 | 63.572 / 73.021 | 179.459 / 203.701 |
| X, Isak → Calvert-Lewin | 58.740 / 66.547 | 58.193 / 68.750 | 61.920 / 72.357 | 178.852 / 207.655 |

Største avvik for horisonttotalen er 0.000002110 poeng, forenlig med seks desimaler i CSV. Ingen poengtrekk i A eller X.

**A betyr rull i R17, ikke uendret lag i tre runder.** A ruller også R18, og bytter Rudoni/Barry/O’Nien → Gomez/Calvert-Lewin/Hume i R19 med tre gratisbytter. X bruker ett gratisbytte hver runde. Denne forskjellen er avgjørende for tolkningen av horisontgevinsten.

## 3. Spillernivå mot observasjoner og rå repo-xP

Observerte snitt bruker kamper med minutter > 0, R1–R16 og R8–R16; nullminuttkamper er utelatt. Prognoser er derimot ubetinget på deltakelse og påvirkes av motstander og hvile. Snittene er derfor en rimelighetskontroll, ikke en direkte kalibreringstest. Kilder: `motor/input/player_matches.csv`, `motor/input/expected_points.csv`, `motor/spillerpoeng.csv`; avledet i `codex/analyse.json`.

| Spiller | Kamper R1–16 | Faktisk R1–16 / R8–16 | R17 modell | R18 modell | R19 modell | Rå repo-xP R17 / R18 / R19 |
|---|---:|---:|---:|---:|---:|---:|
| Haaland | 16 | 7.125 / 6.222 | 5.542 / 7.252 | 3.952 / 5.122 | 5.442 / 7.380 | 7.930 / 8.014 / 8.156 |
| B.Fernandes | 15 | 5.733 / 6.625 | 5.240 / 7.772 | 5.598 / 8.081 | 4.699 / 6.228 | 7.989 / 8.307 / 6.402 |
| Gibbs-White | 15 | 4.600 / 4.333 | 4.712 / 5.745 | 4.476 / 5.730 | 5.038 / 6.781 | 5.895 / 5.879 / 6.958 |
| Isak | 15 | 5.067 / 3.778 | 4.575 / 3.971 | 4.603 / 4.014 | 5.246 / 4.829 | 3.487 / 3.525 / 4.240 |
| Calvert-Lewin | 16 | 5.188 / 5.556 | 4.480 / 4.582 | 4.450 / 4.604 | 5.070 / 5.428 | 4.604 / 4.626 / 5.455 |

Repo_hybrid er høyt for B.Fernandes og Gibbs-White sammenlignet med sesongsnittet. Isaks svake nyere faktiske snitt støtter et lavere nivå enn sesongsnittet, men codex og repo_hybrid er fortsatt uenige om han er svakere enn Calvert-Lewin. Rå repo-xP gir Calvert-Lewin **+3,433** over Isak; hybridiseringen reduserer dette til **+1,800**. Claudes grove rå-xP-regnestykke kan ikke brukes som motorens forventede spissgevinst.

Haalands hvilefaktorer 0,93 / 0,65 / 0,92 er **antakelser** (`claude/minutter_overstyring.csv`). De er ikke estimerte sannsynligheter for hvilken runde han hviler. Modellens `p_spiller` blir 0,8806 / 0,6155 / 0,8712.

## 4. Kjøpsunivers, benk og Ødegaard

**Verifisert:** alle kjøp og alle runder i de felles planene i `motor`, `claude/utvidet`, `claude/utvidet_uten_hvile`, `claude/utvidet_hvile_r18` og `claude/hvile_r17` er kontrollert mot ukens `data/bootstrap.json` og den aktuelle kjøringens `spillerpoeng.csv`. Ingen kjøp har status u/n/i/s eller 0 % spillemulighet. Ingen benkspiller har `p_start < 0,5`. Ingen plan selger Ødegaard. Liste over kjøpte ID-er og avvik ligger i `codex/analyse.json`, felt `universe`.

`motor/byttesok.csv` inneholder et vurdert Ødegaard-salg, men dette ligger ikke i de endelige planene: «vurdert i søkelogg» er ikke det samme som «tillatt valgt plan». `behold: [15]` er bevart i egne oppsett.

## 5. Søksdekning

Første kontroll omfatter **227** eksplisitte enkeltbytter: O’Nien 55, Justin 69, Rudoni 61, Barry 9, Trafford 17 og Tzolakis 16. Samme posisjon, utenfor egen tropp, kjøpspris høyst salgspris + 1,3, godkjent status fra ukens bootstrap og `p_start ≥ 0,5` i alle tre runder. Hver kandidat får motorens senere planlegging og FT-følsomhet. Kilder: `codex/sok_kandidater.json`, `codex/sok_0..2_oppsett.json`, `codex/sok_0..2/alternativer_felles.csv`, `codex/sok_resultater.json`.

Ingen av disse slår Justin → Branthwaite i blanding samtidig som begge sett minst matcher A. Nærmest er O’Nien → Thomas (+0,350 / +0,671; blanding +0,510), mot Branthwaites +0,019 / +1,033; +0,526. Beste undersøkte keeperbytte som består kravet er Trafford → Petrović (+0,088 / +0,675; +0,381). Alle tre kjøringer sluttet med FERDIG og status OK.

Utvidet kontroll omfatter **689** enkeltbytter over alle 14 salgbare spillere (Ødegaard er låst), både med grunnantakelsen og uten Haaland-hvile. Ingen ny kandidat endrer X eller R: med hvile er R Justin → Branthwaite, uten hvile O’Nien → Thomas. Kilder: `codex/alle_sok_kandidater.json`, `codex/sok_resten/alternativer_felles.csv`, `codex/uten_hvile_0/alternativer_felles.csv`, `codex/uten_hvile_1/alternativer_felles.csv`, og sammenstillingene `codex/fullt_sok_hvile.json` og `codex/fullt_sok_uten.json`. «Alle» gjelder dette eksplisitte status-, pris- og startfilteret; det er ikke alle kombinasjoner av flere bytter. Søket er uttømmende innen kandidatfilteret, men motorens senere planlegging er fortsatt heuristisk: dette er ikke et bevis for globalt optimal eierbane. Kandidater med lavere p_start er ikke inkludert.

## 6. Er Isak → Calvert-Lewin riktig, og hvor kommer gevinsten fra?

**Spiller isolert:** Isak summerer til 14,424 / 12,814, Calvert-Lewin til 13,999 / 14,614 i R17–R19. Rent spissbytte: **−0,425 / +1,800**, blanding **+0,687**. Dette er uavhengig av Haaland-antakelsen når laguttak og kaptein holdes like.

**Fast lag-test:** behold R17-elleveren i alle tre runder, Haaland kaptein og Gibbs-White vise, ingen senere bytter. Ta med visebidrag `(1−p_spiller_Haaland) × xP_Gibbs-White`, men utelat automatiske innbytter. A = 168,559 / 191,587; X = 168,134 / 193,387. Forskjellen er igjen −0,425 / +1,800. Dette er en kontrollert direkteffekt, ikke en ny optimalisert FPL-plan. Kilde: `codex/analyse.json`, `fixed_XI_no_autosubs`.

Den faktiske planforskjellen X−A fordeler seg slik (`codex/analyse.json`, `scoring_ledger`):

| Runde | Vanlig ellever | Kaptein og vise ekstra | Automatiske innbytter | Total X−A |
|---|---:|---:|---:|---:|
| 17 | -0.095 / 0.611 | 0.000 / 0.000 | -0.099 / -0.103 | -0.194 / 0.508 |
| 18 | 0.969 / 2.940 | 0.343 / 1.244 | -0.072 / -0.074 | 1.240 / 4.110 |
| 19 | -1.163 / -0.301 | 0.000 / 0.000 | -0.489 / -0.362 | -1.652 / -0.664 |

I R18 alene gir B.Fernandes minus Gibbs-White i den ordinære elleveren **+1,122 / +2,351**. Kapteinbyttet Haaland → B.Fernandes, inklusive ny vise Barnes, gir ytterligere **+0,343 / +1,244**. Samlet brutto finansierings-/kapteinsbidrag i R18 er dermed **+1,465 / +3,594**. Det er før forskjellig spiss, innbytter og alternativkostnaden i R19.

Repo-gevinsten +3,954 er derfor **ikke** +3,954 fra Calvert-Lewin: R17 gir bare +0,508, R18 +4,110 og R19 −0,664. Summen domineres av R18. Den kontrollerte spissgevinsten +1,800 og resten +2,154 er en nyttig nettodeling, men ikke to uavhengige kausale effekter: A kjøper også Calvert-Lewin i R19, og laguttak/innbytter endres.

**Gjennomførbarhet:** `motor/planer.json` gir bank 3,9 etter spissbyttet, 0,2 etter Gibbs-White (8,0) → B.Fernandes (11,7), og 3,9 etter reversering. Hvert bytte er gratis, og Ødegaard beholdes. Prisene holdes faste i modellen. R18-bytte har bare 0,2 prismargin; senere pris- og salgsverdiendringer, skader eller nye lagnyheter kan endre gjennomførbarhet og prioritering. Reverseringen er økonomisk mulig ved dagens priser, men bruker R19-gratisbyttet. Det er ikke en garanti om at tre planlagte handlinger fortsatt er best ved de senere fristene.

**Hvilefølsomhet:** X−A i blanding går fra +1,061 uten hvile til +1,674 med grunnantakelsen, og +2,325 ved streng R18-hvile (faktor 0,35). Forskjellen med/uten hvile er +0,613 blandet, eller +0,263 / +0,963 i settene. Flyttes mest hvile til R17 (faktorer 0,60 / 0,90 / 0,92), faller X−A til +1,081 blandet. Kilder: de fire `claude/*/alternativer_felles.csv` angitt i punkt 7 og tilhørende `minutter_*.csv`. R17-hvilens kandidatdekning er mindre, så dens R er ikke direkte sammenlignbar med det utvidede søket.

**Uttalt skjevhetsfølsomhet, ikke endret modell:** bruker de oppgitte historiske avvikene per spilt kamp som additive korreksjoner på eksisterende planer, med `vekter × p_spiller × avvik`. Prisgrupper bruker `pris` i spillerpoengfilen. Da endres X−A med +1,171 / +1,216, og X−Branthwaite med +2,094 / +1,216. Dette styrker X i denne mekaniske testen. Det validerer ikke B.Fernandes-nivået: han tilhører ikke repo-gruppen MID 7,5–9,9, og ingen individuell korreksjon for ham er gitt. Ingen planer er optimalisert på disse korrigerte poengene. Kilde: oppgavens oppgitte skjevheter og `codex/analyse.json`, `bias_sensitivity_fixed_plans`.

## 7. Beslutningsregel, med og uten skader

For hver variant er X høyest 50/50-blanding. R er høyest blanding blant planer med begge poengsett ≥ A. For hver av X og R måles fallet fra FT=1 til FT=2 i samme poengsett. `S = max(1, alle disse fallene)`. Velg R bare hvis X−R har ulikt fortegn og blandingsfordelen er **strengt mindre** enn S. Et negativt fall er en forbedring, ikke støy som skal tas med absoluttverdi.

**Deterministiske eksisterende kandidatsett**, kilder `alternativer_felles.csv` og `ft_folsomhet.csv` i angitt mappe; avledet i `codex/regel.json`:

| Mappe under claude/ | X | R | X−A | R−A | X−R blanding | S | Valg |
|---|---|---|---:|---:|---:|---:|---|
| utvidet | B | Justin_Branthwaite | -0.607 / +3.954 | +0.019 / +1.033 | 1.148 | 1.000 | B |
| utvidet_uten_hvile | B | ONien_Thomas | -0.870 / +2.991 | +0.330 / +0.545 | 0.623 | 1.000 | ONien_Thomas |
| utvidet_hvile_r18 | B | ONien_Thomas | -0.046 / +4.696 | +0.364 / +0.779 | 1.753 | 1.000 | B |
| hvile_r17 | B | Claude_P3 | -0.849 / +3.011 | +0.147 / +0.517 | 0.749 | 1.000 | Claude_P3 |

B = Isak → Calvert-Lewin; Claude_P3 = Rudoni → Gomez. Med grunnantakelsen er de fire FT-fallene for X (codex/repo), R (codex/repo): **−0,503 / +0,022; +0,681 / +0,341**. Maksimalt positivt fall er 0,681, så S gulves til 1,000. Uten hvile: **+0,133 / +0,560; +0,146 / +0,376**, igjen S = 1,000. Branthwaite er ikke R uten hvile: codex-differansen mot A er svakt negativ.

**Paret skadetest, ferdig:** begge logger slutter med FERDIG, begge kontrollfiler sier OK og bruker 200 trekk ved hver av ratene 0,01 og 0,02. Ingen BB/FH. Kilder: `claude/skadesim_utvidet/{skadesim,parvise,skadetrekk,ft_folsomhet}.csv` og samme filer i `claude/skadesim_uten_hvile/`. Gjennomsnitt og X−R er selv beregnet fra samme verden i `skadetrekk.csv`; avledet i `codex/skadekontroll.json`.

X er B i alle fire tilfeller; **R er O’Nien → Thomas** i alle fire. R er altså revurdert mot A etter skader, ikke låst til deterministisk Branthwaite.

| Hvile | Skaderate | X−A | R−A | X−R | Blandet X−R | S | Regelvalg |
|---|---:|---:|---:|---:|---:|---:|---|
| Ja | 1% | -0.776 / +3.464 | +0.220 / +0.385 | -0.995 / +3.079 | 1.042 | 1.000 | X |
| Ja | 2% | -0.938 / +3.106 | +0.102 / +0.130 | -1.040 / +2.975 | 0.968 | 1.000 | Thomas |
| Nei | 1% | -0.955 / +2.635 | +0.203 / +0.306 | -1.158 / +2.330 | 0.586 | 1.000 | Thomas |
| Nei | 2% | -0.995 / +2.414 | +0.122 / +0.125 | -1.118 / +2.289 | 0.586 | 1.000 | Thomas |

S bruker den foreskrevne `ft_folsomhet.csv` for X og den aktuelle R; det finnes ikke en separat paret skadesimulering med FT=2. FT-fall og paret standardfeil er:

| Hvile / rate | FT-fall X codex / repo | FT-fall R codex / repo | Paret SE for blandet X−R | Ca. 95 % MC-intervall |
|---|---:|---:|---:|---:|
| Ja / 1% | -0.503 / +0.022 | +0.110 / +0.453 | 0.032 | [0.979, 1.105] |
| Ja / 2% | -0.503 / +0.022 | +0.110 / +0.453 | 0.048 | [0.873, 1.063] |
| Nei / 1% | +0.133 / +0.560 | +0.146 / +0.376 | 0.021 | [0.544, 0.628] |
| Nei / 2% | +0.133 / +0.560 | +0.146 / +0.376 | 0.033 | [0.521, 0.651] |

Intervallene viser bare Monte Carlo-usikkerhet ved disse modellantakelsene, ikke usikkerhet om lagnyheter eller modellkalibrering. Begge intervallene med hvile krysser S=1: forskjellen i regelvalg ved 1 % og 2 % er derfor ikke numerisk robust med 200 trekk. Det er ingen oppgitt hovedrate eller vekting mellom ratene; regelen gir ingen unik samlet anbefaling. **Min anbefaling Thomas bygger på robusthet på tvers av scenarioene.** Hvis 1 % fastsettes som styrende og Claudes hvilefordeling godtas, er det korrekte bokstavelige regelvalget fortsatt X.

Skadesøket dekker Claudes ni navngitte alternativer, ikke alle de 689 ekstra kandidatene. Derfor er R i skadetesten best blant de simulerte planene; det er ikke bevist at ingen annen kandidat ville blitt bedre under skade. Å simulere hele det utvidede universet er ikke gjort innen dette oppdragets kjørebudsjett.

Branthwaite mister robuststatus i den parede testen: ved 1% er forskjellen mot A -0.110 / +0.742; ved 2% er forskjellen mot A -0.245 / +0.461.


## 8. Kaptein og vise i R17

**Haaland (C), Gibbs-White (VC)** i både A og X. Bekreftet i R17-radene i `motor/planer.json` og Thomas-planen i `claude/utvidet/planer.json`; tabellgrunnlag i `motor/kapteiner.csv`.

| Kaptein / vise | Forventet ekstrakopi codex / repo_hybrid | Blanding |
|---|---:|---:|
| Haaland / Gibbs-White | 6,105 / 7,938 | 7,021 |
| Gibbs-White / Haaland | 5,183 / 6,362 | 5,773 |
| Groß / Haaland | 4,795 / 5,984 | 5,389 |
| Gabriel / Haaland | 4,633 / 5,717 | 5,175 |

Haalands `p_spiller = 0,8806`, altså **11,94 %** sannsynlighet for null minutter i modellen. Ekstrakopien er `xP_Haaland + 0,1194 × xP_Gibbs-White`; fraværsrisikoen er allerede regnet inn. Haaland-alternativet leder Gibbs-White-alternativet med **0,921 / 1,576**, blanding **1,249**. Ikke trekk 12 % fra Haalands allerede justerte poeng en gang til. En kort innhopping utløser ikke vise; sannsynlighetsmodellen beskriver ikke nødvendigvis dette godt ved planlagt hvile, noe Claude bør vurdere med lagnyhetene.

## Begrensning for sesongmålet

Alle konklusjoner over gjelder R17–R19, ikke en optimalisering av resten av sesongen. X slutter med bank 3,9 og én FT; A slutter med bank 0,1 og én FT, med ulik tropp. Motoren har ingen oppgitt terminalverdi for disse forskjellene. Verken høyere bank eller ulik tropp kan oversettes til sesongpoeng uten flere antakelser. Det er derfor rimelig å bruke planen som beslutningsstøtte nå og revurdere ved neste frist, ikke love den fullstendige senere bytterekken.
