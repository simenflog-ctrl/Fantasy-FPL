# Kontroll R15

**Anbefaling: Tavernier (68) → Gibbs-White (480), ett gratisbytte, bank £0,1m.**
Enig i Claude_P. Kaptein Haaland, visekaptein Gibbs-White. Ved rull: Haaland / De Cuyper.
Claude_P − A: R15 og R15–R19 **+0.58 / +2.24**; blanding +1.41.
Råvinner B selger Ødegaard, men B − Claude_P = +1.73 / -0.87; Ødegaard-regelen blokkerer salget.
Blant tillatte planer er X = R = Claude_P; S = 1,00. Skjevhetsfølsomheten beholder positiv gevinst i begge sett.
Pris: én ugunstig £0,1m-bevegelse tåles; to gjør P ufinansierbar. Da er Trafford → Verbruggen beste ettbytte i stresstesten.
Paret skadetest: P − A = +0,48 / +2,21 ved rate 1 %; +0,43 / +2,15 ved 2 %. Motorstatus OK.

Tallpar er **codex / repo_hybrid**. Alle poeng er forventningsverdier etter trekk. Kilder er relative til `samarbeid/gw15/`, med mindre annet er angitt. Verifiserte API-data er øyeblikksbildet 8. desember; fremtidig spilletid, skader og byttebaner er modellantakelser. Ingen ny datafrysing, nettbruk eller kontoendring.

## 1. Status og avvik

Motorstatus: **OK**. Maskinvalg: **B**. Største interne gjenregningsavvik: **0.0**. Kilde: `motor/kontroll.json`.

Salgsprisene er kontrollert mot alle 15 priser i oppdraget: ingen avvik. Sum £98,9m + bank £1,5m = £100,4m (`data/salgspriser.json`, `motor/kontroll.json`). Ingen blanke/doble runder i horisonten.

Verifisert oppsett: R15–R19, 1 FT, vekt 0,5, ingen BB/FH, behold [15]; 200 skadetrekk ved ratene 0,01 og 0,02, frø 7089878. FT 2 er bare følsomhet. Kilde: `motor/oppsett.json`. Free Hit-retur og gratisbytter legges til grunn som verifisert i oppdraget og Claudes `forutsetninger.md`.

Motorens `behold` beskytter senere ordinære bytter, ikke søkets salg nå. Derfor er teknisk status OK ikke en godkjenning av Ødegaard-salget. Repo-runde 20 brukes ikke i beslutningshorisonten; input-hasher finnes i kontrollfilen og er kontrollert mot begge frosne inputfiler. A-troppen er også kontrollert mot de 15 ID-ene i salgsprisfilen.

## 2. Gjenregning

For hver runde: sum(spillerpoeng × planens `vekter`) − `trekk`; summer så R15–R19. Vektene inkluderer forventede innbyttere og kaptein/visekaptein. Brukte `motor/planer.json → felles.planer` og `motor/spillerpoeng.csv`, ikke motorens ferdige totalsum som regnegrunnlag. Resultat: `codex/etterregning.json`.

| Plan | R15 gjenregnet | R15–R19 gjenregnet |
| --- | --- | --- |
| A | 60.11 / 67.45 | 304.51 / 346.08 |
| B | 60.91 / 69.09 | 306.83 / 347.45 |
| Claude_P | 60.70 / 69.69 | 305.10 / 348.32 |

B − A: R15 +0.80 / +1.63; horisont +2.31 / +1.36. Alle åtte planer er gjenregnet; største rundeavvik 0.00000275 poeng, som skyldes CSV-avrunding.

A kjøper Gibbs-White og Muharemović i R16. P kjøper Gibbs-White nå og Muharemović i R16; resten av den ordinære eierbanen er lik. Derfor er P − A over horisonten lik gevinsten i R15, ikke fem ganger spillerforskjellen.

## 3. Toppspillernes nivå

Observert snitt = API-feltet `points_per_game` (avrundet per spilt kamp, ikke total/14). Modellgjennomsnittet er fem fremtidige runder, én kamp per runde. Rå repo-xP har ikke motorens minuttjustering. Kilder: `data/bootstrap.json`, `motor/spillerpoeng.csv`, `motor/input/expected_points.csv`.

| Spiller | Observert/kamp | Modell R15 | Modell snitt R15–19 | Rå repo R15 / horisont |
| --- | --- | --- | --- | --- |
| Haaland | 6.8 | 6.31 / 8.08 | 5.95 / 7.71 | 8.21 / 39.19 |
| B.Fernandes | 5.2 | 5.08 / 7.48 | 4.70 / 6.61 | 7.72 / 34.11 |
| Gibbs-White | 5.0 | 4.60 / 5.92 | 4.80 / 6.08 | 6.09 / 31.30 |
| Wirtz | 5.6 | 4.21 / 4.91 | 4.30 / 5.01 | 4.84 / 24.72 |
| Isak | 5.5 | 4.70 / 4.24 | 4.82 / 4.34 | 3.71 / 18.99 |

Repo_hybrid ligger særlig høyt for Haaland og B.Fernandes mot historisk snitt; codex ligger lavere for alle fem. Dette er en nivåkontroll, ikke bevis for feil: motstand og spilletid varierer. Gibbs-White/Wirtz tilhører den tydelig overvurderte repo-prisklassen; følsomhet følger i punkt 8. Claudes eldre formulering om tydelig repo-topp-ti-skjevhet i `forslag.md` er overstyrt av oppdragets nyere fakta.

## 4. Kjøpsunivers

Kontrollert alle kjøp i alle fem runder for de åtte fellesplanene mot `data/bootstrap.json`: alle har status `a`, og ingen har 0 % sjanse. `None` betyr manglende prosent, ikke 0 %. Ingen benkespillere i disse planene har p_start < 0,5. Kjøpsloggen og benkavvik finnes i `codex/etterregning.json`; dette gjelder de konkrete planene, ikke en påstand om alle teoretisk mulige spillere.

Unike kjøpte spillere: Ajayi, B.Fernandes, Calvert-Lewin, Diop, Evanilson, Gibbs-White, Gomez, Konsa, Muharemović, Mukiele, Roefs, Silva, Thomas-Asante, Wirtz, Ødegaard. Laveste p_start blant kjøpene: 0.5299 (Thomas-Asante). Motoren oppgir 216 spillere i kjøpsuniverset.

Ekstrakjøringene bank14, bank13 og dekning er kontrollert på samme måte: ingen status-/0 %-avvik og ingen benk med p_start <0,5. Kilde: `codex/ekstra_universkontroll.json`.

## 5. Søksdekning, Claude og paret skadetest

Kilde: `motor/alternativer_felles.csv`. R15 og horisont er netto etter trekk. A er rull; B–D4 er søkets råvinnere per antall bytter, før Ødegaard-regelen.

| Plan | Ut → inn | Trekk R15 | R15 | R15–R19 | Blanding |
| --- | --- | --- | --- | --- | --- |
| A | Rull | 0 | 60.11 / 67.45 | 304.51 / 346.08 | 325.30 |
| B | Ødegaard → Gibbs-White | 0 | 60.91 / 69.09 | 306.83 / 347.45 | 327.14 |
| C | Ødegaard, Justin → Ajayi, Gibbs-White | 4 | 56.76 / 65.36 | 302.77 / 343.99 | 323.38 |
| D3 | Ødegaard, Justin, Isak → Diop, Calvert-Lewin, B.Fernandes | 8 | 52.57 / 62.36 | 295.49 / 344.50 | 319.99 |
| D4 | Ødegaard, Tavernier, Isak, Silva → Thomas-Asante, Ajayi, B.Fernandes, Gibbs-White | 12 | 49.13 / 60.73 | 289.81 / 344.39 | 317.10 |
| Claude_P | Tavernier → Gibbs-White | 0 | 60.70 / 69.69 | 305.10 / 348.32 | 326.71 |
| Claude_P2 | Tavernier → Wirtz | 0 | 60.11 / 68.47 | 303.70 / 346.30 | 325.00 |
| Claude_P3 | Isak → Evanilson | 0 | 59.10 / 66.57 | 301.78 / 346.87 | 324.32 |

| Plan | R15 mot A | Horisont mot A | R15 mot B | Horisont mot B |
| --- | --- | --- | --- | --- |
| Claude_P | +0.58 / +2.24 | +0.58 / +2.24 | -0.22 / +0.60 | -1.73 / +0.87 |
| Claude_P2 | +0.00 / +1.02 | -0.81 / +0.21 | -0.80 / -0.62 | -3.12 / -1.15 |
| Claude_P3 | -1.01 / -0.88 | -2.73 / +0.78 | -1.81 / -2.52 | -5.05 / -0.58 |

Søket vurderte 1/15/27/8/8 kandidater med 0/1/2/3/4 bytter (`motor/byttesok.csv`); det er et begrenset søk, ingen global optimalitetsgaranti. Gibbs-White, Wirtz, Mbeumo, Dewsbury-Hall og forsvarsalternativene Mukiele/Muharemović/Hill er dekket. P3 ble ikke generert som ettbytte, men er eksplisitt vurdert og taper i blandingen. B.Fernandes er dekket i flerbytteplanene.

Ødegaard: beste undersøkte salg er B; beste bevaring er P. Forskjellen +1,73 / −0,87 oppfyller ikke >3 i begge sett. C, D3 og D4 selger også Ødegaard og ligger lavere. Ingen anbefaling om trekk.

FT 2, kun følsomhet (`motor/ft_folsomhet.csv`):

| Plan | R15–R19 med FT 2 | Endring fra FT 1 |
| --- | --- | --- |
| A | 304.77 / 346.23 | +0.25 / +0.15 |
| B | 306.02 / 346.71 | -0.81 / -0.74 |
| C | 306.77 / 347.99 | +4.00 / +4.00 |
| Claude_P | 304.54 / 347.67 | -0.56 / -0.65 |
| Claude_P2 | 304.52 / 347.10 | +0.81 / +0.80 |
| Claude_P3 | 302.51 / 347.40 | +0.73 / +0.54 |

Paret skadetest: 200 felles verdener ved hver rate, alle åtte planer; kilder `motor/parvise.csv`, `motor/skadesim.csv` og `motor/skadetrekk.csv`. Tabellen viser horisontgevinster. Differansene mot B er paret direkte på samme verdensnummer i `codex/skade_kontroll.csv`, ikke beregnet med uavhengige standardfeil.

| Rate | Plan | Mot A | Paret SE mot A | Mot B |
| --- | --- | --- | --- | --- |
| 0.01 | B | +2.11 / +1.42 | 0.04 / 0.04 | +0.00 / +0.00 |
| 0.01 | Claude_P | +0.48 / +2.21 | 0.03 / 0.03 | -1.63 / +0.79 |
| 0.01 | Claude_P2 | -0.90 / +0.17 | 0.05 / 0.04 | -3.01 / -1.25 |
| 0.01 | Claude_P3 | -2.76 / +0.74 | 0.04 / 0.05 | -4.87 / -0.69 |
| 0.02 | B | +2.01 / +1.47 | 0.05 / 0.04 | +0.00 / +0.00 |
| 0.02 | Claude_P | +0.43 / +2.15 | 0.04 / 0.04 | -1.58 / +0.68 |
| 0.02 | Claude_P2 | -0.93 / +0.08 | 0.06 / 0.06 | -2.94 / -1.39 |
| 0.02 | Claude_P3 | -2.66 / +0.65 | 0.06 / 0.07 | -4.67 / -0.81 |

P slår A i blanding i 98,5 % / 96,5 % av skadeverdenene ved rate 1 % / 2 %. Dette er andeler av simulerte skadescenarioer, ikke sannsynlighet for høyere faktisk FPL-poengsum. P er fortsatt positiv i begge poengsett. Råvinner B forblir blokkert: heller ikke med skade er B over tre poeng bedre i begge sett enn P.

Uavhengig kontroll av alle 3200 rålinjer, middelverdier og parede standardfeil mot A gir største avvik 1.7763568394002505e-15; kilder `codex/skadekontroll.py` og `codex/skade_kontroll.json`. Ingen skadesimulering ble kjørt for pris- eller dekningsvariantene.

Ekstra søkskontroll ved dagens bank (`codex/dekning/alternativer_felles.csv`, uten skadesimulering):
| Plan | Total | Mot A | Mot P | Bank etter |
| --- | --- | --- | --- | --- |
| Kontroll_keeper | 304.51 / 346.88 | -0.01 / +0.79 | -0.59 / -1.44 | 1.8 |
| Kontroll_Enciso | 303.36 / 345.94 | -1.15 / -0.14 | -1.73 / -2.38 | 2.6 |


## 6. Beslutningsregelen

Uten Ødegaard-filter: X = B (306.83 / 347.45; blanding 327.14); R = B fordi B også er positiv mot A i begge sett. S = max(1,00; 0,8061; 0,7415) = 1,00. X − R = 0 / 0; regelen velger X, men handlingen er blokkert av Ødegaard-regelen.

Etter det bindende Ødegaard-filteret: **X = R = Claude_P**, total 305.10 / 348.32, blanding 326.71. Med FT 2 faller P med 0.56 / 0.65; **S = 1,00**. X − R = 0 / 0, ingen fortegnsuenighet. Regelen velger derfor **X = P**, ikke rull. En gevinst under 1 i codex alene utløser ikke bytte til A etter den avtalte regelen.

## 7. Prisrisiko

Egne motorkjøringer, uendrede poengfiler og ingen skadesimulering: `codex/bank14/` og `codex/bank13/`. Bankreduksjonen er den etterspurte likviditetsproxyen, ikke en ny prisprognose. Sammenlign alltid mot A ved samme bank.

| Startbank | Plan | Handling | Bank etter | R15–R19 | Gevinst mot samme A |
| --- | --- | --- | --- | --- | --- |
| 1.40 | A | Rull | 1.4 | 303.57 / 345.09 | +0.00 / +0.00 |
| 1.40 | B | Ødegaard → Gibbs-White | 0.0 | 306.10 / 347.13 | +2.53 / +2.03 |
| 1.40 | Claude_P | Tavernier → Gibbs-White | 0.0 | 304.13 / 347.37 | +0.56 / +2.28 |
| 1.30 | A | Rull | 1.3 | 302.30 / 340.18 | +0.00 / +0.00 |
| 1.30 | B | Trafford → Verbruggen | 1.6 | 303.24 / 345.82 | +0.94 / +5.64 |

Bank 1,4: B er råbeste ettbytte, men også her blokkerer Ødegaard-regelen; P er beste ettbytte som beholder ham. Bank 1,3: B er Trafford → Verbruggen, som beholder Ødegaard. P/P2 koster £8,0m mot £7,9m tilgjengelig og er utelatt i denne kjøringen. Første forsøk stoppet nettopp med `Ikke råd til byttene`; dokumentert i `codex/prisrisiko.log`, korrigert oppsett i `codex/bank13_oppsett.json`, fullført kjøring i `codex/bank13.log`.

Dagens bytte tåler én ugunstig £0,1m-bevegelse (bank 0,0), men ikke to. Dette er ingen prognose om at prisene faktisk vil flytte seg. Prisvinduene 9.–11. desember og nyhetsoppfølging torsdag–fredag er forutsetninger fra Claude. Den lille gevinsten må ikke fremstilles som sikker realisert gevinst.

Et nært prisrobust alternativ ved dagens bank er Trafford (385) → Verbruggen (109), pris £4,8m og bank £1,8m. Ekstrakjøringen gir −0,01 / +0,79 mot A og ligger 1,02 blandingspoeng bak P. Kjøpet har langt mer margin enn P ved de to beskrevne prisbevegelsene. Ved bank 1,3 gir samme kjøp bank £1,6m. Forskjellene mellom bankvariantene inkluderer endrede fremtidige byttebaner; +5,64 repo i bank13 er ikke en isolert keepergevinst. Kilder: `codex/dekning/alternativer_felles.csv`, `codex/bank13/planer.json` og `data/bootstrap.json`.

## 8. Kaptein og skjevhetsfølsomhet

`motor/kapteiner.csv` gjelder råvalg B. P har samme relevante kapteinskandidater, og `motor/planer.json` bekrefter samme kaptein/vise for P. A er kontrollert fra egen ellever og samme poengfil. Ekstrakopi = kapteinpoeng + (1 − p_spiller for kaptein) × visepoeng; beregninger ligger i `codex/etterregning.json`.

| Plan | Kaptein | Vise | Ekstrakopi codex / repo |
| --- | --- | --- | --- |
| A | Haaland | De Cuyper | 6.58 / 8.37 |
| Claude_P | Haaland | Gibbs-White | 6.56 / 8.40 |

**Kun følsomhetstest, ingen modellendring:** legg til codex GKP <5 +0,81, MID <5 +0,54, MID 5–7,4 +0,32; repo GKP <5 +0,66 og MID 7,5–9,9 −1,07 per kamp. Klassifisert etter gjeldende markedspris i `spillerpoeng.csv`. Ingen topp-ti-korreksjon. Tallene kommer fra oppdragets oppsummering av `samarbeid/kalibrering/oversikt.md`.

Hold eierbaner og lagvekter faste når totalene justeres; dette er ikke et nytt optimert søk. Kaptein/vise rangeres på nytt innen den opprinnelige elleveren. Med alle korreksjonene er Haaland fortsatt kaptein, mens Tzolakis blir vise i både A og P. Det skyldes en liten modellmargin, ikke en ny lagnyhet.

| Plan | Justert ekstrakopi Haaland / vise | Vise i følsomheten |
| --- | --- | --- |
| A | 6.60 / 8.37 | Tzolakis |
| Claude_P | 6.60 / 8.37 | Tzolakis |

Med faste eierbaner blir justert P − A +0.55 / +1.11 (blanding 0.83). Begge fortegn forblir positive. Man skal ikke trekke fem fulle Gibbs-White-korreksjoner fra P − A: også A eier ham fra R16.

Uten korreksjon er viseforskjellen mellom Gibbs-White og De Cuyper bare omtrent 0,0045 poeng i forventet kapteinsekstrakopi ved blanding 0,5. Kapteinsvalget er klart mer robust enn visevalget. Anbefalingen følger den uendrede modellen: Haaland / Gibbs-White.

Isolert bruk av bare repo-skjevheten for MID 7,5–9,9 flytter vise fra Gibbs-White til De Cuyper. Hele den oppgitte skjevhetstesten flytter vise videre til Tzolakis; Haaland forblir kaptein i begge tilfeller.


## Runde 2

**Status: Tre nye motorvarianter startet; konklusjon og kildebelagte resultater fylles inn nedenfor.**

Kun nyhetsrisiko (ute R15 / R15–R17) og FT 2 kjøres på nytt, med skadesim.trekk = 0. Bank 1,3 analyseres fra eksisterende resultater. Ingen nettverk eller kontoendringer.

### 3. Fallback ved bank 1,3 (eksisterende kjøring)

Kilde: `codex/bank13/planer.json`, `hoved.A/B.rows` og `total_uten_BB`; kontrollert mot `codex/bank13/alternativer_felles.csv`. Ingen ny bankkjøring.

| Runde | A: rull | B: Trafford → Verbruggen | B − A |
| --- | --- | --- | --- |
| R15 | 60.1132 / 67.4545 | 60.1253 / 67.5139 | 0.0122 / 0.0594 |
| R16 | 62.7797 / 70.4523 | 62.8064 / 72.1715 | 0.0267 / 1.7193 |
| R17 | 58.5137 / 65.4137 | 59.2465 / 67.4211 | 0.7328 / 2.0074 |
| R18 | 58.6517 / 65.7425 | 58.6066 / 66.7266 | -0.0451 / 0.9841 |
| R19 | 62.2462 / 71.1184 | 62.4568 / 71.9889 | 0.2106 / 0.8706 |
| R15–R19 | 302.3045 / 340.1813 | 303.2416 / 345.8220 | 0.9372 / 5.6407 |

A ruller R15–R18; i R19 selges 112 og 249 for 79 og 533. B frigjør 0,3 i R15 (bank 1,6), kjøper 480 for 68 i R16 (bank 0,2), ruller R17–R18 og selger 109, 112 og 183 for 127, 334 og 529 i R19 (bank 0,0). Alle bytter er gratis. R15-elleveren er identisk; keeperforskjellen ligger på benken. R15-gevinsten er dermed bare motorens forventede reservebidrag.

R16–R19 står for +0,9250 / +5,5813. Dette er samlet effekt av endret keeper og senere byttebaner, ikke en isolert Verbruggen-gevinst. Motoren støtter B fremfor rull ved bank 1,3: positivt i begge sett og +3,2889 blandingspoeng. Jeg ville derfor valgt B som betinget fallback dersom pris- og spillerforutsetningene fortsatt gjelder; enkelhet alene er ikke grunn til å overstyre beslutningsregelen. Robustheten er begrenset: nesten hele gevinsten avhenger av senere planer, og bankproxyen er ingen test av faktiske endrede enkeltpriser. Ingen ny følsomhetstest av denne fallbacken er gjort.

### 1. Nyhetsrisiko ved tidlig kjøp

Tallpar er codex / repo_hybrid. Overstyringene er hypotetiske, ikke nyheter: ID 480 får faktor 0 i R15, henholdsvis R15–R17; øvrige overstyringsfelt er tomme. Kilder: `codex/gw_ute15.csv`, `codex/gw_ute15_17.csv`, tilhørende `_oppsett.json`, hver variants `alternativer_felles.csv`, `byttesok.csv` og `planer.json → felles.planer`.

| Scenario | Plan | R15 | R15–R19 |
| --- | --- | --- | --- |
| gw_ute15 | A | 60.1132 / 67.4545 | 304.5147 / 346.0833 |
| gw_ute15 | Claude_P | 59.9811 / 67.3688 | 304.3826 / 345.9976 |
| gw_ute15 | P − A | -0.1321 / -0.0857 | -0.1321 / -0.0857 |
| gw_ute15_17 | A | 60.1132 / 67.4545 | 302.3108 / 340.1820 |
| gw_ute15_17 | Claude_P | 59.9811 / 67.3688 | 302.3401 / 341.8663 |
| gw_ute15_17 | B | 59.9054 / 68.2587 | 303.0968 / 342.3471 |
| gw_ute15_17 | P − A | -0.1321 / -0.0857 | +0.0294 / +1.6843 |

**Bare ute R15:** Rull er beste tillatte søketreff (blanding 325,2990), og ingen annen undersøkt handling slår A. Tidlig kjøp taper 0,1321 / 0,0857 mot å vente og rulle; fra R16 er A og P like. Råvinner B selger Ødegaard for Wirtz og er ikke tillatt.

**Ute R15–R17:** B er Justin (332) → Mukiele (533), bank 0,7. B − A = +0,7860 / +2,1650; B − P = +0,7567 / +0,4807 over horisonten. Tidlig P taper altså 0,7567 / 0,4807 mot beste handling med informasjonen tilgjengelig før kjøpet. Mot A er P derimot +0,0294 / +1,6843 over horisonten, selv om R15 er −0,1321 / −0,0857. Det skyldes senere byttebaner: A ruller helt til R19, mens P kjøper Muharemović i R16 og beholder Gibbs-White til han igjen får poeng fra R18. Dette er ikke bevis for at et tidlig skadekjøp er lønnsomt.

Sammenlignet med frisk P fra `motor/alternativer_felles.csv` faller P med 0,7151 / 2,3235 ved bare R15-fravær og 2,7576 / 6,4548 ved R15–R17-fravær. Disse fallene inkluderer fraværseffekten som også rammer ventealternativene; de er ikke kostnaden ved å kjøpe tidlig. Den relevante informasjonskostnaden er forskjellen til beste tillatte handling i samme fraværsscenario, som vist ovenfor.

Motoren kjenner her hele det antatte fraværet og velger oppstilling og fremtidig bane deretter. P er tvunget som første kjøp; dette er ingen separat simulering av et ekstra angrebytte før R15. Faktor 0 endrer poengprognosen, mens p_start ikke er eksplisitt satt til 0. Resultatene gjelder den forespurte faktor-stresstesten, ikke en full fysisk skade-/autosubmodell. Søket er begrenset; «beste» betyr beste undersøkte plan som beholder Ødegaard.


### 2. To gratisbytter

**Beredskap ved bekreftet FT 2: Tavernier (68), Trafford (385) → Gibbs-White (480), Verbruggen (109).** To gratisbytter, ingen trekk og bank 0,4. Dette er beste undersøkte plan som beholder Ødegaard, ikke en garanti for globalt optimum. R15-elleveren og Haaland / Gibbs-White er som ved Claude_P; Verbruggen erstatter Trafford på keeperbenken.

Kilder: `codex/ft2/alternativer_felles.csv`, `codex/ft2_beste/alternativer_felles.csv`, begge `byttesok.csv` og `codex/ft2_beste/planer.json → felles.planer`. Begge oppsettene har gratisbytter 2, ft_folsomhet [1, 3], behold [15] og skadesim.trekk 0. Begge `kontroll.json` har status OK; fullføring står i `codex/runde2.log:32–41`. Ingen ny kjøring er gjort i runde 3.

| Plan, alle med FT 2 | Bank etter R15 | R15 codex / repo_hybrid | R15–R19 codex / repo_hybrid | Blanding R15–R19 |
| --- | --- | --- | --- | --- |
| A: rull | 1,5 | 60,1132 / 67,4545 | 304,7693 / 346,2337 | 325,5015 |
| Claude_P: Tavernier → Gibbs-White | 0,1 | 60,6962 / 69,6923 | 304,5407 / 347,6677 | 326,1042 |
| Claude_P_VH: P + Van Hecke → Muharemović | 0,0 | 60,2996 / 68,9595 | 304,9558 / 347,7388 | 326,3473 |
| FT2_beste_behold: P + Trafford → Verbruggen | 0,4 | 60,7084 / 69,7517 | 304,7953 / 349,0100 | 326,9027 |

De felles alternativene har identiske tall i de to FT2-kjøringene. Keeperplanen finnes allerede som beste Ødegaard-bevarende treff i `ft2/byttesok.csv`; `ft2_beste` gir eksplisitt evaluering under begge poengsett. Alle fire planer i tabellen har null trekk gjennom horisonten.

| FT2_beste_behold minus | R15 codex / repo_hybrid | R15–R19 codex / repo_hybrid | Blanding R15–R19 |
| --- | --- | --- | --- |
| A med FT 2 | +0,5952 / +2,2973 | +0,0260 / +2,7763 | +1,4012 |
| Claude_P med FT 2 | +0,0122 / +0,0594 | +0,2547 / +1,3423 | +0,7985 |
| Claude_P_VH med FT 2 | +0,4087 / +0,7922 | −0,1605 / +1,2712 | +0,5554 |

Forskjellene er beregnet før avrunding. Mot bare P er korrekt avrunding til to desimaler **+0,25 / +1,34**, ikke +0,26 / +1,34. Keeperplanen slår rull i begge sett, men codex-marginen på 0,0260 er svært liten. Den slår ikke Claude_P_VH i codex; den vinner på blandingen. Under den avtalte regelen blir likevel X = R = FT2_beste_behold blant de undersøkte tillatte planene.

Råvinner med FT 2 er C: Ødegaard, Justin → Ajayi, Gibbs-White, 306,7679 / 347,9931 (blanding 327,3805). Mot beste bevaring er dette +1,9726 / −1,0169; Ødegaard-regelen stopper salget. C er også høyest i hele det loggede søket, og blandingsfordelen 0,4778 er under 3, så ingen lavere rangert kandidat kan oppfylle kravet om mer enn 3 i begge sett mot beste bevaring.

**Søkestøy:** Claude_P med FT 1 gir 305,0977 / 348,3211 (`motor/alternativer_felles.csv`), mens FT 2 gir 304,5407 / 347,6677: **−0,5570 / −0,6534**, blanding −0,6052. Ekstra gratisbytter gjør ikke den gamle lovlige banen utilgjengelig. Fallet viser derfor at det begrensede søket velger en svakere fremtidig bane; det er ikke negativ verdi av et gratisbytte. `planer.json` viser at FT 1 kjøper Muharemović i R16, mens FT 2-P ruller R16–R18 og gjør fem gratisbytter i R19. Avviket er en observert søkesvakhet, ikke en statistisk feilmargin eller øvre grense for mulig søkefeil. Ingen paret skadetest er kjørt for FT2-planene. Den lille codex-fordelen mot rull bør derfor ikke omtales som robust.

### 4. Tidspunkt

**Betinget enig i å gjøre Tavernier → Gibbs-White før neste prisjustering, 9. desember 00:00 UTC (01:00 norsk tid), dersom det ikke foreligger nye negative nyheter før kjøpet.** Tidlig kjøp er et valg under usikkerhet; stresstestene alene beviser ikke at det lønner seg i forventning.

| Hendelse ved å vente eller kjøpe tidlig | Relevant tap codex / repo_hybrid | Tap i blandingen | Kilde og sammenligning |
| --- | --- | --- | --- |
| Kjøpt tidlig, deretter kjent fravær bare R15 | 0,1321 / 0,0857 | 0,1089 | `codex/gw_ute15/alternativer_felles.csv`: A minus Claude_P |
| Kjøpt tidlig, deretter kjent fravær R15–R17 | 0,7567 / 0,4807 | 0,6187 | `codex/gw_ute15_17/alternativer_felles.csv`: B minus Claude_P |
| Én ugunstig likviditetsendring på 0,1 før kjøpet | 0,9707 / 0,9502 | 0,9604 | Claude_P i `motor/alternativer_felles.csv` minus Claude_P i `codex/bank14/alternativer_felles.csv` |

De to fraværstapene er mot beste undersøkte tillatte handling med samme fraværsinformasjon. De er ikke hele fallet fra frisk spiller, og ikke resultat av en separat test av et angrebytte. Faktor 0 endrer poengene; p_start er ikke satt til 0 (`codex/gw_ute15.csv`, `codex/gw_ute15_17.csv`). Banktallet er én konkret proxy fra startbank 1,5 til 1,4 og inkluderer endrede senere byttebaner. Det er **ikke** en konstant kostnad på 0,96 for hver påfølgende prisbevegelse, og heller ikke en faktisk simulering av nye enkeltpriser.

En enkel betinget avveining kan skrives **0,9604 × q > 0,1089 × p1 + 0,6187 × p3**. Her er q antatt sannsynlighet for den ene likviditetsforverringen ved venting i et ellers friskt scenario; p1 og p3 er antatte sannsynligheter for ny informasjon om henholdsvis bare R15-fravær og R15–R17-fravær før det utsatte kjøpet. Scenarioene behandles her som gjensidig utelukkende. Omregnet kreves q > 0,1134 × p1 + 0,6442 × p3. Dette er en forenklet beslutningsgrense utledet fra tabellen, ikke en estimert sannsynlighetsmodell; overlappende pris-/skadehendelser, andre nyheter og lengre fravær er ikke verdsatt.

**Min kvalitative antakelse for anbefalingen er q ≥ p1 + p3 og q > 0**: risikoen for én ugunstig likviditetsendring ved å vente vurderes minst like stor som den samlede risikoen for disse to nye fraværsbeskjedene. Dette er en antakelse, ikke et funn fra nettoovergangene. Under den antakelsen støtter tallene tidlig kjøp. Uten en slik sannsynlighetsvurdering kan man ikke slutte «tidlig kjøp lønner seg derfor» bare fordi 0,96 er større enn 0,11 og 0,62. Ingen kalibrerte sannsynligheter for disse hendelsene finnes i det kontrollerte materialet.

`data/bootstrap.json → game_config.settings.price_change_deadlines` oppgir 9., 10. og 11. desember 00:00 UTC; 12. desember er fortsatt en antakelse. Samme fil, elements 480 og 68, gir netto **+87 505** og **−52 454**; +87 500 / −52 500 er avrundinger. Gibbs-White har cost_change_event = 1 og pris 8,0. `data/salgspriser.json`, ID 68, gir kjøpspris 6,2 og salg 6,6 ved markedspris 7,0; ved 6,9 blir salg 6,5. Med bank 1,5 tåles enten Gibbs-White 8,1 eller Tavernier-salg 6,5, men ikke begge samtidig. Mer presist tåles én reduksjon på 0,1 i kjøpsmarginen: to påfølgende Tavernier-fall til 6,8 gir fortsatt salg 6,5 og gjør ikke alene byttet ufinansierbart. To prisendringer er derfor ikke alltid to likviditetsendringer.

## Runde 3: kontroll av beslutning.md

**Enig i hovedbyttet og Haaland / Gibbs-White; betinget enig i tidlig kjøp.**
**FT2-beredskap: legg til Trafford → Verbruggen; riktig gevinst mot bare P er +0,25 / +1,34.**
**Må presiseres: sannsynligheter ved tidspunkt, bankproxy, fravær utover R17, usikker kaptein og lovlig benkedekning.**
**Øvrige kontrollerte hovedtotaler stemmer; enkelte historikk-/prosesspåstander kan ikke bekreftes fra resultatfilene.**

Kontrollen gjelder den uendrede `beslutning.md`, linjene nedenfor, og eksisterende filer. Tallpar er codex / repo_hybrid. Ingen nettverk, nye motor-/skadekjøringer eller kontoendringer. Bare denne kontrollfilen er skrevet. Alle tall nedenfor er enten kildeverdier, uttrykkelig merkede antakelser eller differanser beregnet fra de navngitte filene.

**Avvik, presiseringer og påstander jeg er uenig i**

| Fil og linje | Funn og riktig tall / formulering | Kilde |
| --- | --- | --- |
| `beslutning.md:119` | +0,26 i codex mot bare P er feil avrunding. 304,7953312942 − 304,5406511613 = **+0,2546801329 → +0,25**. Repo +1,34 er riktig. | `codex/ft2_beste/alternativer_felles.csv`, FT2_beste_behold og Claude_P |
| `beslutning.md:103–105`, også 27 og 129–130 | Uenig i ubetinget «Tidlig kjøp lønner seg derfor [modell]». 0,1089 / 0,6187 i betingede scenariotap mot 0,9604 i bankproxy gir ingen forventningsverdi uten sannsynligheter. Anbefalingen må merkes betinget og antakelsesbasert som i punkt 4. | `codex/gw_ute15/alternativer_felles.csv`, `codex/gw_ute15_17/alternativer_felles.csv`, `codex/bank14/alternativer_felles.csv`, `motor/alternativer_felles.csv` |
| `beslutning.md:104`, 130; presisering av 92–93 | «Per ugunstig prisbevegelse» generaliserer for langt. **0,9604** gjelder bare P ved bankproxy 1,5 → 1,4; neste trinn gjør P utilgjengelig. At R16-byttet bortfaller stemmer, men også senere planer endres. | `codex/bank14/planer.json → felles.planer.Claude_P`, `codex/bank13/alternativer_felles.csv`, `motor/planer.json` |
| `beslutning.md:28–29`, 93 | Netto +87 500 / −52 500 er avrundet; eksakt **+87 505 / −52 454**. Skriv «ca.» om nettoene. «To bevegelser» må bety to tap på 0,1 i kjøpsmargin, ikke nødvendigvis to markedsprisendringer: Tavernier 7,0 → 6,9 → 6,8 gir salg 6,6 → 6,5 → 6,5. Eksempelet med Gibbs-White 8,1 og Tavernier 6,9 er korrekt. | `data/bootstrap.json`, elements 480/68 og transfers_sell_on_fee; `data/salgspriser.json`, ID 68 |
| `beslutning.md:107` | «Ingen undersøkt handling slår rull» må avgrenses til **tillatte** planer. Råvinner B slår A i blandingen: 325,4792 mot 325,2990, men selger Ødegaard og er blokkert. Rull er riktig tillatt valg ved bare R15-fravær. | `codex/gw_ute15/alternativer_felles.csv`; punkt 1 i runde 2 |
| `beslutning.md:108` | Uenig i å utvide testen til «eller lenger». Justin → Mukiele er dokumentert ved **R15–R17**, med returpoeng fra R18. Fravær utover R17 er ikke undersøkt og krever ny vurdering. | `codex/gw_ute15_17.csv`, `codex/gw_ute15_17/planer.json` |
| `beslutning.md:110–111` | Beholde Gibbs-White støttes i de to testede banene, men er ikke bevist optimalt mot et ekstra angrebytte før R15. «Kjøpe tilbake koster 4» gjelder et nytt ordinært bytte før samme frist når FT 1 allerede er brukt; ikke alle senere bytter eller FT2-tilfellet. Etter kjent fravær setter testbanen Barry inn og **De Cuyper som vise**, med Gibbs-White sist på benken i R15. Dette bør fremgå av rådet. | `codex/gw_ute15/planer.json`, `codex/gw_ute15_17/planer.json → felles.planer.Claude_P.rows[0]`; runde 2 punkt 1 beskriver testbegrensningen |
| `beslutning.md:112–115` | Enig i betinget Verbruggen-reserve i bankproxyen. Uenig i at «rull er akseptabelt hvis tiden er knapp» følger av beslutningsregelen: B er +0,9372 / +5,6407 mot A og har høyere blanding. Faktiske endrede enkeltpriser er ikke testet; bank 1,3 er ikke i seg selv et nytt prisbilde. | Runde 2 punkt 3; `codex/bank13/alternativer_felles.csv`, `codex/bank13/planer.json` |
| `beslutning.md:116` | Gibbs-White / De Cuyper er en rimelig reserve ved **bekreftet Haaland-fravær**, forutsatt at de selv er tilgjengelige. «Tvilsom» er ikke tilstrekkelig til automatisk kapteinsbytte: ingen terskel eller Haaland-fraværstest er kjørt. `kapteiner.csv` viser dessuten Gibbs-White med Haaland som vise under friske forutsetninger; De Cuyper som reservevise er en utledning, ikke den lagrede kombinasjonen. | `motor/kapteiner.csv`, `motor/spillerpoeng.csv`, `codex/etterregning.json → kaptein` |
| `beslutning.md:117` | Benkerekkefølgen er riktig, men må følges innen en **lovlig formasjon**. Fra 3–5–2 kan Barry ikke erstatte en forsvarer og etterlate bare to forsvarere; da er Silva første aktuelle reserve. Keeper erstattes av keeper. | `motor/planer.json → felles.planer.Claude_P.rows[0]`; posisjoner og formasjonens grenser i `data/bootstrap.json → element_types` |
| `beslutning.md:118–121` | FT2-planen er riktig, men fordelen mot rull er bare **+0,0260 / +2,7763** og er ikke robust i codex. App-sjekken i punkt 8 må tilpasses valgt gren: FT2-planen har **bank 0,4 og Verbruggen på keeperbenken**, ikke bank 0,1. | `codex/ft2_beste/alternativer_felles.csv`, `codex/ft2_beste/planer.json` |
| `beslutning.md:68–69` | Ujustert visemargin er **0,004511** blandingspoeng. Med alle skjevhetene er Tzolakis' margin mot neste vise, Groß, **0,010146**; fortsatt liten, men ikke samme størrelse eller under 0,01. Påstanden ved linje 133 er riktig for det ujusterte Gibbs-White-valget. | `motor/spillerpoeng.csv`, R15 og P-elleveren; korreksjonene i kontrollpunkt 8; margin = (beste minus nest beste justerte blanding) × (1 − p_spiller for Haaland) |
| `beslutning.md:62–63` | **35 / 28,7 / 33,6** stemmer (eksakt forventet 28,7262 / 33,6328). At skjevheten derfor «trolig» treffer mindre fremover er ikke etablert av sju observasjoner; merk som antakelse, ikke som et motbevis mot klasseskjevheten. | `samarbeid/kalibrering/logg.csv`, ID 480, R8–R14; `claude/kritikk.md` |
| `beslutning.md:18`, 94–95 | **800** kontrollerte og **13** avgjørende tilfeller stemmer med loggen, men de 13 er **10 Free Hit + 3 Wildcard**, ikke 13 Free Hit-tilfeller. Presiser at de 800 stemte før første chip, og at mange tilfeller etter chip var uavklarte; dette er empiri, ikke direkte avlesning av lagets FT. | `claude/gratisbytter_etter_chip.log`, `claude/forutsetninger.md → Gratisbytter og bank` |
| `beslutning.md:41` | «2 FT» er korrekt dersom det betyr **to gratisbytter brukt**, men tilgjengelig beholdning før R19 er **3**, med **2** til neste runde etter kjøpene og ny opptjening. Ingen feil i de to kjøpene eller bank 0,0. | `motor/planer.json → felles.planer.Claude_P.rows[4]`, FT_for=3, to inn/ut, FT_etter=2, trekk=0 |

**Resten av tall- og påstandskontrollen**

| Linjer i `beslutning.md` | Kontroll og kilde |
| --- | --- |
| 1–8, 37–44, 101 | Sesong, R15–R22-frister og ukedager stemmer med `data/bootstrap.json → events` og kalenderen; norsk tid er UTC+1 på disse datoene. Lag 7089878, datatid 8. des 13:21 og R15-frist stemmer med `prognose/prognose_R15.json`. Ca. 96 timer passer til tidspunktet for datauttaket, ikke en kontrollert skrivetid for beslutningen. Prisvinduene er kontrollert i punkt 4. Vekt 0,5 og horisont R15–R19 stemmer med `motor/oppsett.json` og `motor/kontroll.json`. |
| 12–25, 33, 37–47 | Bytte-ID-er, klubber, posisjoner, priser, bankregning, ingen trekk, 3–5–2, ellever, kaptein/vise og benkerekkefølge stemmer med `data/bootstrap.json`, `data/salgspriser.json`, `motor/alternativer_felles.csv` og `motor/planer.json → felles.planer.Claude_P`. P kjøper Muharemović i R16 for 5,3 mot Van Heckes salgspris 5,2; bankbehov 0,1 stemmer. R17–R18 rull og R19 Konsa/Roefs stemmer. |
| 42, 46, 66 | TC R3, WC R9, BB R11 og FH R14 stemmer med `data/entry_history.json → chips`; `data/picks_gw14.json → active_chip` er freehit. Nytt sett WC/FH/BB/TC fra R20 stemmer med `data/bootstrap.json → chips`. Ingen tilgjengelige chips i første halvdel under disse opplysningene. |
| 51–57, 64–65, 75–81, 88–89, 96 | Alle oppgitte FT1-totaler, blandinger og differanser stemmer med `motor/alternativer_felles.csv` og kontrollpunkt 2/5/6. P − A er 0,5830 / 2,2378, blanding 1,4104; B − P er 1,7304 / −0,8733. X=R=P og S=1,00 stemmer med regelen og FT-fallet; se `samarbeid/RUTINE.md`, steg 5, og kontrollpunkt 6. C/D3/D4 selger Ødegaard og taper mot A i begge sett. Identiske baner fra R16 er bekreftet i `motor/planer.json`. ARS–BOU og SUN–NFO i R15 stemmer med `data/fixtures.json`. |
| 56–57 | De parede middelverdiene +0,48 / +2,21 og +0,43 / +2,15 samt 200 verdener stemmer med kontrollpunkt 5 og `motor/parvise.csv`. **92 % / 98,5 % ved rate 2 % er riktig for hvert sitt poengsett**; blandingens andel er 96,5 %. Dette er simulerte fraværsverdener, ikke sannsynligheten for å vinne i realisert FPL-score. |
| 58–61, 126–128 | De fem skjevhetene +0,81, +0,54, +0,32, +0,66 og −1,07 stemmer med `samarbeid/kalibrering/oversikt.md`, R8–R14. Justert P − A = 0,550878 / 1,109635, blanding 0,830257, stemmer med `codex/etterregning.json → skjevhet`. «Halveres» er riktig omtrent: repo 2,2378 → 1,1096. Den eldre topp-ti-verdien −1,22 står i `claude/forslag.md`; gjeldende −0,92 er ikke merket tydelig i oversikten. |
| 67–69, 125, 133 | Haaland/vise og kapteinsekstrakopiene 6,56 / 8,40 mot 6,58 / 8,37 stemmer med `codex/etterregning.json → kaptein`. Gibbs-White 4,60 / 5,92 stemmer med `motor/kapteiner.csv`; «nest best» gjelder blandingen, ikke codex isolert. Haaland forblir kaptein i de dokumenterte skjevhetsvariantene. Visejusteringen har presiseringen i avvikstabellen. |
| 83–84 | Alle frosne prognosetall og differanser stemmer med `prognose/prognose_R15.json`: P 57,79 / 66,90, A 57,53 / 65,05, B 58,17 / 66,49; P − A 0,26 / 1,85 og 0,83 / 4,73. Filen sier fast ellever/kaptein uten autobytter og uten planlagte R16-kjøp; dette er et annet sammenligningsgrunnlag enn motorbanene. |
| 90, 97 | Alle 15 opprinnelige spillere og Gibbs-White har status a og tom nyhet i `data/bootstrap.json`. Datatidspunktet er dokumentert i prognosefilen. Horisonten slutter i R19 i oppsett og planrader. Ingen separat sluttverdi fremgår av resultatene; påstanden om motorens interne verdsetting er ikke etterprøvd i kode, i tråd med forbudet mot kodelesing. |
| 103–115 | De oppgitte avrundede fraværstapene, Mukiele-pris 5,3, bank 0,7, +0,79 / +2,17 mot A og bank13-reservens +0,94 / +5,64 stemmer med runde 2 punkt 1/3, scenarienes CSV-er og `data/bootstrap.json`. Tolkningene må begrenses som i avvikstabellen. Verbruggen er BHA-keeper til 4,8 i dataene. |
| 118–120 | FT2-totalene 304,80 / 349,01, 304,54 / 347,67 og 304,96 / 347,74 stemmer med begge FT2-resultatene; bank 0,4 stemmer. Bare differansen +0,26 må rettes til +0,25; full sammenligning med A står i punkt 2 ovenfor. |
| 123–134, 141–144 | Codex' enighet i hovedbytte/kaptein og uenighet om prisreserve er dokumentert tidligere i denne filen. Wirtz/Evanilson taper mot P i begge sett. Runde 2-tekst og `codex/runde2.log` dokumenterer fraværs-, reserve- og FT2-arbeidet og at kjøringene var ferdige før dette tillegget. Tidspunktskonklusjonen må leses med den uttrykkelige sannsynlighetsantakelsen i punkt 4. |

**Ikke uavhengig bekreftet, og hvorfor:** Linje 5/91 om pressekonferanser torsdag–fredag og fravær av opplysninger fra Simen finnes som forutsetninger i `claude/forutsetninger.md`, men ingen bekreftet pressekonferansekalender eller full samtalelogg er kontrollert; behold dem som antakelser. Prosesshistorikken ved linje 138–145 (hvem som flettet `c34cb8d`, underagentens arbeid, eksakt forfatterfordeling, tokenforbruk 0,91/0,45 millioner og kvotetid 18:29) kan ikke fullt ut bekreftes fra motor-/kontrollresultatene. `claude/kritikk.md` omtaler 915 000 tokens for oppdrag 1, men er ikke en brukslogg. Det er derfor ikke grunnlag for å stemple disse detaljene som uavhengig verifiserte. Ingen nye data er hentet for å fylle hullene. FT2-loggene er lokalisert i **`codex/runde2.log`**, ikke separate `codex/ft2.log` eller `codex/ft2_beste.log`.

Punkt 2, 4 og kontrollen av beslutningen er dermed skrevet med sporbare kilder og uttrykkelige begrensninger. `beslutning.md` er ikke endret.
