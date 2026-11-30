# Codex-kontroll R13, 2026/27

**Status: Runde 2 nesten ferdig. Hovedkontroll og 3 FT er ferdige; siste kontroll av fraværslengde og 1 FT-reserver pågår.** Dette er beregningskontrollen til Claude; ingen bytter er gjennomført. Tallpar viser codex / repo_hybrid, og blandingen er 50/50. Alle forventede poeng er etter poengtrekk.

**Anbefaling etter runde 2:** Med **1 FT: Mbeumo → Barnes**, bank £1,8m. Med **2 eller 3 FT: Bogle → Silva og Mbeumo → Barnes**, bank £1,5m, henholdsvis ett eller to FT til R14. Ingen trekk. Ødegaard beholdes. Haaland kaptein, Tavernier vise. Full ellever/benk og forbehold står i «Runde 2», punkt 6. Reservekontrollen avsluttes før status settes ferdig.

**Lesemerknad:** Avsnittene fra første kontroll nedenfor er historikk. «Hovedkjøringen» og dens henvisninger gjelder arkivet `../claude/motor_fh15/`. Ny offisiell FH18-kjøring er `../motor/`. **«Runde 2» nederst erstatter første kontrolls status, talltolkning og 1 FT-anbefaling.**

## Grunnlag, data og antakelser

- **Verifisert lokalt:** Frosne `../data/`-filer, tropp, bank og salgspriser fra `../grunnlag.md`; ingen ny API-henting. Frister R13 1. desember 18:30 UTC og R14 5. desember 11:00 UTC står i `../data/bootstrap.json`. R12 er foreløpig, ikke `data_checked`.
- **Antakelser:** To FT (ett til tre mulig), Claudes minutter i `../claude/minutter_overstyring.csv`, uendrede priser og kampoppsett. Bogle tilbake R14; Mbeumo redusert R13–R15. Ingen ytterligere nyhetsvurdering fra Codex.
- **Modellresultater:** Beregningene dekker R13–R19. Motoren verdsetter ikke tropp, bank eller FT etter R19, og er ikke en optimering av hele R13–R38. Fremtidige modellbytter er scenarioer som skal regnes på nytt hver uke.
- Lest først: `../grunnlag.md`, `../claude/forutsetninger.md`, `../../gw12/beslutning.md`, `../../gw12/codex/kontroll.md`. Dessuten motorens README, kontrollen fra 23. november, ukens oppgaver og kalibreringsoversikten. Ingen AGENTS.md funnet i arbeidsmappen eller overordnede mapper. Arbeidsgren: main.

## 1. Motorstatus og avvik

`../claude/motor_fh15/kontroll.json` viser **OK (bare poeng)**. Fullkjøringen bruker uendret Claude-oppsett og logger til `hovedkjoring.log`. Statusfilen viser fortsatt den tidligere bare-poeng-kjøringen til fullkjøringen er ferdig.

Input er ikke fryst på nytt. `datakontroll.json` bekrefter at motorens minutt/xG-kontroll mot bootstrap består, og at inputhashene stemmer med den opprinnelige poengkjøringen:

- player_matches.csv: `e0e6fb980b51db9a0a0dc5885d5062236db1a1867b6b320e5a64cc28284b09f9`
- expected_points.csv: `f3a7bfb0339ae0018b2added1ea5d08393eb77f22aed8f7f9f8cbd6f439f1ca0`

Opphavet er Claudes lokale kjøring av repoets kode; `../oppgaver.md` dokumenterer API-samsvar og reproduksjon av botens eldre tall innen 1,5e-5. Jeg har kontrollert de frosne filenes konsistens, ikke gjentatt byggingen i den separate arbeidskopien.

**Avvik og begrensninger som består uten kodeendring:**

1. Lagstyrken bruker bare elleve ferdigmarkerte kamper per lag, selv om alle ti R12-kamper er ferdigspilt foreløpig. `poeng.lagstyrke` krever `finished`; spillerhistorikk, starter og rater tar med R12. Dette gir ulike datavinduer. Kilder: `datakontroll.json`, `../claude/motor_fh15/lagstyrke.csv`, `../../motor/poeng.py`.
2. Repo-input dekker R13–R18. I R19 er repo_hybrid lik codex for alle spillere. De to poengsettene er derfor ikke uavhengige hele horisonten. `repo_rader_uten_bruk=1062` teller spiller/runde-kombinasjoner med null repo-minutter eller kampantall som ikke passer; disse bruker codex. Kilder: `datakontroll.json`, `../claude/motor_fh15/input/expected_points.csv`, `../../motor/poeng.py`.
3. Kjøpsfilteret har et unntak under p_start 0,5 for tvilsomme spillere; se punkt 4.
4. Den senere byttepolitikken håndhever ikke Ødegaard-terskelen. I anbefalt C selger den Ødegaard til Gibbs-White i R14 og kjøper Ødegaard tilbake i R16. Det er **ikke** en anbefaling om disse senere byttene, og hele horisontgevinsten kan ikke tilskrives bare dagens to bytter. Kilde: `fh18_egne/planer.json`, også oppsummert i `beslutningstall.json`.
5. FT-følsomheten er ikke monoton: flere FT kan gi lavere poeng fordi den heuristiske senere politikken velger en annen bane. Det viser søkestøy, ikke at ekstra FT i seg selv er ugunstig. Se tabellen i punkt 7.

Motorkoden er ikke endret. Ingen pakker installert og ingen commit laget.

## 2. Uavhengig gjenregning fra eksportene

`etterkontroll.py` bruker bare `planer.json` og de avrundede CSV-spillerpoengene: per runde og poengsett summeres **spillerpoeng × eksportert vekt − trekk**. Vektene inneholder autobytter og ekstra kaptein-/visekopi. Alle felles planer er regnet på nytt; også antall spillere, posisjonsfordeling, klubbgrense, bank og nye kjøps statuser kontrolleres. Dette kontrollerer eksport/regning, ikke en uavhengig implementasjon av autobyttealgoritmen.

| Plan i hovedkjøringen | Gjenregnet R13–R19 codex / repo | Lagret codex / repo |
| --- | --- | --- |
| A | 426,00 / 477,58 | 426,00 / 477,58 |
| C | 428,55 / 481,78 | 428,55 / 481,78 |

Største absolutt avvik er 2.46e-06 per runde og 6.76e-06 over horisonten. Det samsvarer med seks desimaler i spillerpoeng.csv. Hoved-C minus A er **2,55 / 4,19**; ny C minus A er **2,86 / 4,00**. Den nye C er også gjenregnet med samme kontroll.

Sporing: `hoved_gjenregning.csv`, `hoved_gjenregning_total.csv`, `hoved_etterkontroll.json`; tilsvarende filer med prefiks `fh18_egne_` for den nye anbefalingen. Ingen egen modell brukes til alternative planpoeng.

## 3. Toppspillernes nivå

Observerte snitt er historiske, ikke motstanderjusterte fasiter for R13. Alle fire historikksummer stemmer med bootstrap-poengene. Repo-rå xP skaleres med motorens minutter før det blir repo_hybrid.

| Spiller | Snitt/spilt kamp | Siste fem runder | R13 codex / hybrid | Repo rå R13 | Motor-/repo-minutter |
| --- | --- | --- | --- | --- | --- |
| Haaland | 6,75 | 4,60 | 5,92 / 7,69 | 7,83 | 84,05 / 85,60 |
| B.Fernandes | 4,64 | 3,60 | 4,54 / 6,65 | 6,89 | 77,66 / 80,50 |
| Isak | 6,18 | 5,20 | 5,34 / 4,83 | 4,18 | 74,23 / 64,30 |
| Rogers | 4,92 | 3,80 | 4,54 / 6,16 | 6,48 | 83,35 / 87,70 |

Kilde: `toppspillere.csv`, med separate rader for hver horisontrunde og både snitt per spilt kamp og per kalenderunde. Haalands R13-hybrid er høyere enn sesongsnittet, mens codex er lavere. Fernandes og Rogers har særlig høyt repo-nivå mot både codex og siste fem observerte runder. Isaks lave rå repo-xP skyldes delvis lavere repo-minutter; skaleringen løfter ham merkbart. Det er derfor ikke holdbart å selge Isak utelukkende fra Claudes grove rå-xP-tabell. Kalibreringen trekker dessuten ned Rogers' prisklasse, men gir ingen tilsvarende tydelig korreksjon for Fernandes' dyrere klasse. Ingen skjevheter er lagt inn som ny hovedmodell.

## 4. Kjøpsunivers og benk

`kjopsunivers.csv` og `datakontroll.json`: 201 kjøpbare spillere; ingen status u/n/i/s eller 0 prosent blant dem. De 177 blokkerte er ekskludert. Bogle har null poeng/tilgjengelighet i R13, og retur er satt for R14–R19; han kan beholdes, men ikke gjenkjøpes av søket.

**Streng startandelkontroll har ett avvik i universet:** Yirenkyi (575), d/75 prosent, p_start 0,4293. Motoren tillater 0,35 for d-spillere og tester normalt neste runde, ikke bare R13. Han er ikke kjøpt i noen av de kontrollerte felles planene. I hovedplanenes benkekontroll er eneste avvik eid Bogle, p_start 0 i R13, i planene som beholder ham. Dette er ikke et ulovlig nytt kjøp.

Anbefalt C har ingen benkespiller under 0,5 i R13–R19. Alle nye kjøp i kontrollerte felles planer har lovlig API-status. Kilder: `hoved_benk.csv`, `fh18_egne_benk.csv` og tilhørende `*_etterkontroll.json`. Kjøpsuniversets unntak bør strammes i en senere motorrevisjon dersom 0,5 skal være en absolutt regel; ingen rettelse midt i runden.

## 5. Søksdekning: spare, ett/to FT, trekk og FH

Hovedsøket vurderte 1/11/23/6/5 konkrete sluttkandidater med henholdsvis 0/1/2/3/4 bytter. Det skanner enkeltbytter, finansieringspar og heltallsforslag, men sluttlisten og senere politikk er avgrenset; dette er ikke et bevist optimum. Kilder: `hovedkjoring.log`, `../claude/motor_fh15/byttesok.csv`, `../../motor/motor.py`.

Hovedkjøring, alle med FH18 og to FT:

| Plan | Ut → inn | Trekk nå | R13 codex / repo | R13–R19 codex / repo | Δ mot A |
| --- | --- | --- | --- | --- | --- |
| A | Spare | 0 | 57,97 / 64,85 | 426,00 / 477,58 | 0,00 / 0,00 |
| B | Mbeumo → Gibbs-White | 0 | 58,78 / 66,25 | 426,56 / 480,08 | 0,56 / 2,49 |
| C | Ødegaard, Mbeumo → Barnes, Gibbs-White | 0 | 59,53 / 66,80 | 428,55 / 481,78 | 2,55 / 4,19 |
| D3 | Ødegaard, Bogle, Mbeumo → Barnes, Gibbs-White, Silva | 4 | 56,39 / 63,51 | 425,41 / 478,48 | -0,59 / 0,90 |
| D4 | Ødegaard, Bogle, Isak, Mbeumo → Evanilson, Gomez, B.Fernandes, Silva | 8 | 50,76 / 59,96 | 416,15 / 478,54 | -9,85 / 0,96 |

Kilde: `../claude/motor_fh15/alternativer_felles.csv`. Ett trekk (D3) er dårligere enn beste gratisalternativ, og D4 med to trekk er svakere igjen. Hoved-C bryter Ødegaard-terskelen; det er ikke den anbefalte C fra omkjøringen. Å spare er en reell sammenligning med senere modellbytter, ikke en tropp som er låst hele horisonten.

Søket overså ikke Barnes/Silva helt: pakken finnes i `../claude/motor_fh15/byttesok.csv`, men tapte med fh_start=15 og ble derfor ikke valgt til rutenettet. Med fh_start=18 blir den vinneren. Det bekrefter at kandidatvalg og FH-dato må testes sammen. Egne tester av flere midtbaner, oppgradering av Rudoni og Barry, og Ødegaard-salg står i punkt 7. Alle FH14–FH19 er med i både standardrutenettet og rutenettet for egne alternativer.

## 6. Claudes alternativer på felles chipdato

Samme FH18, to FT og senere politikk. Her betyr «hoved-C» vinneren fra Claudes opprinnelige oppsett, og «ny C» anbefalt Barnes/Silva fra omkjøringen.

| Plan | R13–R19 codex / repo | Δ mot A | Δ mot hoved-C | Δ mot ny C |
| --- | --- | --- | --- | --- |
| Claude_P | 421,61 / 481,69 | -4,39 / 4,11 | -6,94 / -0,09 | -7,24 / 0,10 |
| Claude_P2 | 420,62 / 480,65 | -5,37 / 3,07 | -7,93 / -1,12 | -8,23 / -0,93 |
| Claude_P3 | 421,00 / 481,67 | -5,00 / 4,08 | -7,56 / -0,11 | -7,86 / 0,08 |

Kilder: `../claude/motor_fh15/alternativer_felles.csv`, `hoved_sammenligning.csv`, `fh18_egne_sammenligning.csv`. P selger Isak/Mbeumo til Jackson/Rogers; P2 selger Isak/Bogle til Jackson/Konsa; P3 er Isak til Jackson alene. Alle er negative i codex mot å spare, men positive i repo over horisonten. De vinner ikke blandingen mot ny C. Det er derfor ingen robust støtte i begge poengsett for Isak-salget.

Med egen beste FH-dato velger P R18, P2 R14 og P3 R15, men ingen slår ny C. Kilder: `../claude/motor_fh15/chiprutenett_egne.csv` og `fh18_egne/chiprutenett_egne.csv`.

## 7. Egne motorkjøringer, Ødegaard-regel og FT

`kjor_egne.py` kaller uendret `kjor.kjor(uke, ut=.../codex/fh18_egne, oppsett=...)`. Endringer fra Claude: fh_start=18, felles FH18, egne alternativer, skadesim slått av i denne sammenligningen. Oppsett, status og alle resultater er lagret i `fh18_egne/`; skadestress for kortlisten kjøres separat med `kjor_kortliste.py`. Ingen egne modellskript brukes til byttealternativene.

| Eget alternativ | Ut → inn | R13–R19 codex / repo | Δ mot A | Δ mot ny C |
| --- | --- | --- | --- | --- |
| Barnes | Mbeumo → Barnes | 427,02 / 478,67 | 1,02 / 1,09 | -1,83 / -2,91 |
| Wirtz | Mbeumo → Wirtz | 426,85 / 478,93 | 0,85 / 1,34 | -2,01 / -2,66 |
| DH | Mbeumo → Dewsbury-Hall | 426,04 / 478,36 | 0,04 / 0,77 | -2,81 / -3,23 |
| Barnes_Silva | Bogle, Mbeumo → Barnes, Silva | 428,85 / 481,59 | 2,86 / 4,00 | 0,00 / 0,00 |
| Barnes_DH | Rudoni, Mbeumo → Dewsbury-Hall, Barnes | 423,51 / 476,64 | -2,48 / -0,95 | -5,34 / -4,95 |
| Barnes_Jackson | Barry, Mbeumo → N.Jackson, Barnes | 425,86 / 478,55 | -0,14 / 0,96 | -3,00 / -3,04 |
| Odegaard | Ødegaard → Barnes | 427,84 / 480,53 | 1,85 / 2,94 | -1,01 / -1,06 |
| Odegaard_Rogers | Ødegaard, Mbeumo → Rogers, Barnes | 427,71 / 481,35 | 1,71 / 3,77 | -1,14 / -0,23 |

Kilde: `fh18_egne/alternativer_felles.csv`. Barnes/Silva er best av de testede lovlige startvalgene med Ødegaard beholdt. Oppgraderingen Rudoni → Dewsbury-Hall gir ikke gevinst; Barry → Jackson heller ikke nok. Wirtz, Barnes og Dewsbury-Hall alene er kontrollert, og den opprinnelige Mbeumo → Gibbs-White er med i kortlisten.

**Ødegaard-regelen:** Jeg bruker samme referanse som i R12-beslutningen: gevinst >3 i begge poengsett over horisonten mot beste alternativ som beholder ham. Hoved-C gir bare +2,55/+4,19 mot A og −0,30/+0,19 mot ny C. Ødegaard → Barnes alene gir +1,85/+2,94 mot A. Pakken med Rogers gir +1,71/+3,77 mot A. Ingen passerer. Med tre FT gir D3 +3,39/+4,44 mot A, men bare +0,56/+0,89 mot ny C. Et salg kan derfor se godkjent ut hvis man bare sammenligner med å spare, men merverdien av salget mot beste behold er for liten. Anbefalingen er å beholde Ødegaard nå.

**FT-følsomhet, samme FH18.** Tabellen inkluderer kostnaden ved å ha bare ett FT, og senere politikk; den er ikke bare et flatt trekk fra alle totaler.


| FT | Handling | Trekk R13 | R13–R19 codex / repo | Blend |
| --- | --- | --- | --- | --- |
| 1 | A | 0 | 426,00 / 477,58 | 451,79 |
| 1 | Behold_Odegaard | 4 | 424,85 / 477,59 | 451,22 |
| 1 | Enkel_GW | 0 | 426,56 / 480,08 | 453,32 |
| 2 | A | 0 | 426,00 / 477,58 | 451,79 |
| 2 | Behold_Odegaard | 0 | 428,85 / 481,59 | 455,22 |
| 2 | Enkel_GW | 0 | 426,56 / 480,08 | 453,32 |
| 3 | A | 0 | 426,02 / 478,04 | 452,03 |
| 3 | Behold_Odegaard | 0 | 428,85 / 481,59 | 455,22 |
| 3 | Enkel_GW | 0 | 426,56 / 480,08 | 453,32 |


Kilder: `kortliste_skadesim/ft_folsomhet.csv` og `alternativer_felles.csv`, samt `../claude/motor_fh15/ft_folsomhet.csv` og `fh18_egne/ft_folsomhet.csv`. Med ett FT anbefales Mbeumo → Gibbs-White, og tobyttepakken med trekk forkastes. Elleve da: Tzolakis; Gabriel, Van Hecke, De Cuyper; Tavernier, Groß, Rudoni, Gibbs-White; Barry, Isak, Haaland. Haaland kaptein, Tavernier vise; benk Trafford, Ødegaard, Justin, Bogle (utestengt). Kilde: `../claude/motor_fh15/planer.json`, felles B.

Med to eller tre FT anbefales Barnes/Silva, med henholdsvis ett eller to FT til R14. Tre-FT-planen D3 er nominelt høyere, men selger Ødegaard uten å klare terskelen mot beste behold. Merk at hoved-C får lavere total med tre enn to FT: et konkret utslag av senere heuristisk politikk, dokumentert i `../claude/motor_fh15/ft_folsomhet.csv`. Kontroller faktisk FT-antall i appen før gjennomføring; dette er en uavklart inputantakelse, ikke et tall det offentlige uttrekket bekrefter.

## 8. FH-rutenettet og påkrevd omkjøring

Hovedrutenettet valgte R18, forskjellig fra fh_start=15. Omkjøring med fh_start=18 er **ferdig** (`fh18_egne/kontroll.json`, status OK). Antall sluttkandidater ble 1/10/21/6/5; B endret seg til Ødegaard → Barnes, C til Bogle/Mbeumo → Silva/Barnes. Ny C er +0,30/−0,19, bare +0,06 i blandingen, mot gammel C. Dette er innenfor støy, men ny C beholder Ødegaard nå og er derfor det relevante valget.

FH-ruter for anbefalt Barnes/Silva:

| FH-runde | Codex | Repo_hybrid | Blend |
| --- | --- | --- | --- |
| 14 | 428,94 | 479,72 | 454,33 |
| 15 | 427,65 | 480,09 | 453,87 |
| 16 | 427,21 | 477,25 | 452,23 |
| 17 | 426,37 | 478,31 | 452,34 |
| 18 | 428,85 | 481,59 | 455,22 |
| 19 | 427,92 | 475,47 | 451,69 |

Kilde: `fh18_egne/chiprutenett.csv`. Codex foretrekker R14 svakt, repo R18. R18 slår R14 med 0,89 i blandingen og R15 med 1,35. **FH18 er en foreløpig planleggingsdato, ikke en sikker optimal dato.** A har sin egen beste FH i R14; anbefalt pakke/FH18 slår A/FH14 med +1,75/+2,15 (blend +1,95), mindre enn fordelen mot A på felles FH18. Kilder: de to `chiprutenett.csv`-filene. FH i R13 er ikke implementert, og er heller ikke blant tilgjengelige runder i oppsettet. Ingen BB gjenstår.

## 9. Kaptein/vise og kalibreringsfølsomhet

`../claude/motor_fh15/kapteiner.csv` velger Haaland med Tavernier som vise. `fh18_egne/kapteiner.csv` bekrefter samme par for anbefalt tropp. Kapteinsverdien er **xP(C) + (1−P(spiller C)) × xP(V)**. Isak kan ligge foran Tavernier som kaptein med egen vise, samtidig som Tavernier er bedre vise til Haaland; det er to forskjellige rangeringer.

**Følsomhetstest, ikke ny hovedprognose:** På samme eksporterte ellever og uendrede spilleprobabiliteter legges de oppgitte skjevhetene til de ubetingede spillerpoengene. Codex: MID under 5,0 +0,63; MID 5,0–7,4 +0,44; MID 7,5–9,9 −0,93; FWD 5,0–7,4 +0,70. Repo: MID 7,5–9,9 −1,40. Dagens pris avgjør klasse. Ingen korreksjon for øvrige klasser. Dette er en additiv stressprøve av kaptein/vise, ikke en ny optimering av hele elleveren eller byttene. Kilde: `../../kalibrering/oversikt.md`; beregning og alle kandidater i `etterkontroll.py` og `fh18_egne_kapteinsfolsomhet.csv`.

| Scenario | Kaptein | Vise | Ekstrakopi codex / repo | Blend |
| --- | --- | --- | --- | --- |
| original | Haaland | Tavernier | 6,22 / 8,00 | 7,11 |
| original | Isak | Haaland | 6,01 / 5,70 | 5,85 |
| original | Tavernier | Haaland | 5,64 / 5,95 | 5,79 |
| kalibreringsfolsomhet | Haaland | Tavernier | 6,25 / 8,00 | 7,12 |
| kalibreringsfolsomhet | Tavernier | Haaland | 6,08 / 5,95 | 6,01 |
| kalibreringsfolsomhet | Isak | Haaland | 6,01 / 5,70 | 5,85 |

Haaland/Tavernier består. Følsomheten løfter Tavernier foran Isak som alternativ kaptein. Tydelige gruppeavvik brukes ikke som en sikker individuell fasit; R12-tallene i kalibreringen er dessuten foreløpige. Justeringen av dyre midtbaner svekker Gibbs-White/Rogers i denne testen, men hele transferbanen er ikke beregnet på nytt med korrigerte poeng.

## Paret skadestress og endelig vurdering

**Hovedkjøring: pågår.** Resultatene fra `parvise.csv` og endelig status gjenstår. Se `hovedkjoring.log` / `kortliste.log`.

**Kortliste med anbefalt handling: pågår.** Resultatene fra `parvise.csv` og endelig status gjenstår. Se `hovedkjoring.log` / `kortliste.log`.

Skaderatene er stressantakelser, ikke estimerte skaderater. Hver rate bruker parede verdener med samme frø og nye fravær fra R14; kampflaks, prisendringer og modellfeil er ikke inkludert. Kortlisten bruker maks_bytter=0 for å unngå å simulere overflødige standardalternativer; alle tre konkrete handlinger er eksplisitte alternativer. Derfor er kortlistens standardvalg A/FH14, men **felles planer og skadesim bruker eksplisitt FH18**. Det er ingen motsigelse mellom disse feltene i kontroll.json.

Den anbefalte pakken gir allerede i R13 +1,86/+1,76 mot A, uten å være avhengig av senere bytter. Den større horisontgevinsten er betinget av motorens senere politikk, inklusive Ødegaard-rundturen. Det finnes ikke et konfigurasjonsvalg som håndhever Ødegaard-regelen i alle fremtidige runder; en separat fullhorisontbane med den restriksjonen er **ikke beregnet**, og skal ikke antydes å være verifisert. På nytt datagrunnlag før R14 må både bytter og FH vurderes igjen.

## Leveranse og sporbarhet

Hovedutdata ligger i `../claude/motor_fh15/`; egne komplette nominelle utdata i `fh18_egne/`; kortlistens simulering i `kortliste_skadesim/`. Oppsett og logger er bevart. `etterkontroll.py` gjenregner eksportene og lager kontroll-CSV; `skriv_rapport.py` bygger denne rapporten fra filene. Alle tabelltall over kommer fra de navngitte lokale filene; avrunding er kun i rapporten.

**Ikke ferdig:** Venter fortsatt på avsluttet hovedkjøring og/eller kortlistens skadesimulering. Anbefalingen over er foreløpig til disse er vurdert.


## Runde 2

**Status: punkt 1–6 og 3 FT kontrollert; siste reservekontroll kjører.** Tallpar nedenfor er codex / repo_hybrid; blanding er 50/50. Alle plantotaler er etter trekk. Ingen bytter er gjennomført.

### 1. Ny hovedkjøring, avvik og paret skadestress

**Verifisert:** `../motor/kontroll.json`: OK, fh_start=18 i oppsettet, valgt og felles FH18, 200 verdener per rate, motoravvik 0. Jeg har regenerert spillerpoengene med uendret `kjor.kjor(..., ut=codex/runde2_poeng, bare_poeng=True)` og gjenregnet samtlige 12 felles planer fra fullpresisjonspoeng og eksporterte vekter: største avvik **0,0**. Kilder: `runde2.py`, `runde2_gjenregning.csv`, `runde2_status.json`. Hashene er uendret fra første kontroll. Gammel hovedkjøring ligger i `../claude/motor_fh15/`, ny i `../motor/`.

| Plan minus A, 2 FT | Nominelt R13–R19 codex / repo / blanding | Skade 1 % codex / repo / blanding | Skade 2 % codex / repo / blanding |
|---|---|---|---|
| C = Barnes/Silva | +2,86 / +4,00 / +3,43 | +2,70 / +3,32 / +3,01 | +2,50 / +2,82 / +2,66 |
| Selg_Odegaard | +2,55 / +4,19 / +3,37 | +2,40 / +3,54 / +2,97 | +2,25 / +3,13 / +2,69 |
| Codex_Barnes | +1,02 / +1,09 / +1,06 | +1,04 / +1,04 / +1,04 | +1,00 / +0,96 / +0,98 |
| Codex_Enkel_GW | +0,56 / +2,49 / +1,53 | +0,59 / +2,30 / +1,44 | +0,57 / +2,17 / +1,37 |

Kilder: `../motor/alternativer_felles.csv`, `../motor/parvise.csv`; utvalg med full presisjon og SE i `runde2_parvise.csv`. C slår A i blandingen i 99,0 % / 94,5 % av skadeverdenene. **Dette betyr ikke at C er best av alle planer i 99 %**, slik formuleringen i kritikk punkt 1 kan leses. Referansen i filen er bare A. Selg_Odegaard er −0,042 / +0,026 i blandingen mot C ved 1 % / 2 %; dette er ingen støtte for et Ødegaard-salg etter terskelregelen.

**Samsvar:** A, C (og duplikatet Codex_Barnes_Silva) og Codex_Barnes har helt identiske rader og poeng med `fh18_egne/`. A, C/Behold_Odegaard, Codex_Enkel_GW/Enkel_GW og Selg_Odegaard er identiske med kortlisten. Parvise tall for de tre felles aktive kortlisteplanene er også identiske ved begge rater, i alle seks statistikkfelt. Barnes alene finnes ikke i kortlisten; Enkel_GW og Selg_Odegaard finnes ikke som samme starttropp i `fh18_egne/`. Kilder: `runde2_samsvar.csv`, `runde2_parvis_samsvar.json`. Det er derfor riktig samsvar for de planene som faktisk er felles, ikke fire planer i alle mapper.

Skadestresset gjelder **2 FT**, nye fravær først fra R14, uavhengig risiko per spiller/runde, varighet 1/2/3/6 runder med lik sannsynlighet. Ingen kampflaks, prisrisiko eller modellfeil inngår. Samme frø betyr samme kontroll, ikke en uavhengig bekreftelse. SE beskriver Monte Carlo-usikkerhet innen denne modellen. Kilde: `../../motor/skadesim.py`.

### 2. Fast tropp, eksakte autobytter R13–R17

Jeg holder hver R13-tropp helt fast, uten senere bytter, FH eller trekk. `lag.select(..., exhaustive=True)` søker alle lovlige ellevere og benkerekkefølger og regner autobytter og kaptein/vise eksakt under motorens antakelse om uavhengig deltakelse. Ingen motorkode er endret. Først optimeres hvert poengsett separat, som i Claudes enkle kontroll:

| Fast tropp | R13–R17 codex / repo, separat beste lagvalg | Differanse mot A |
|---|---|---|
| A | 299,04 / 336,38 | 0,00 / 0,00 |
| C | 302,50 / 340,10 | +3,46 / +3,72 |
| Codex_Barnes | 300,13 / 337,70 | +1,09 / +1,32 |
| Codex_Enkel_GW | 302,15 / 343,80 | +3,11 / +7,42 |

For **ett felles lagvalg etter blandingen**, som kan gjennomføres i praksis, blir C−A **+3,40/+3,60**, Barnes−A **+0,97/+1,27** og Gibbs-White−A **+3,13/+7,41**. Totalene er henholdsvis A 299,01/336,03, C 302,41/339,62, Barnes 299,98/337,29 og Gibbs-White 302,13/343,44. Kilder: `runde2_fast_tropp.csv` (alle runder, lagvalg og benk), `runde2_fast_tropp_total.csv` (summer og differanser), generert av `runde2.py`.

Jeg gjentok også kontrollen **uten autobytter eller visearv**, med separat beste ellever og ekstra kopi av beste kaptein: C−A **+2,4173/+2,4268**, altså +2,42/+2,43 avrundet. Claudes +2,41/+2,43 er i praksis gjenskapt, men første tall avrundes til 2,42 fra eksportfilen. Kilde: `runde2_uten_autobytter.csv`.

**Konsekvens:** Pakken slår å spare uten Ødegaard-rundturen. Men denne kontrollen beviser ikke at pakken er beste valg: Gibbs-White alene slår C med **+1,77 i blandingen** når troppen låses til R17 med felles lagvalg. Barnes alene gir nesten bare R13-gevinsten. Anbefalingen om Barnes/Silva forutsetter at laget følges opp; fremtidig byttepolitikk betyr mye for rangeringen. De separat optimerte poengsettenes summer er diagnostikk, ikke én samtidig gjennomførbar ellever.

### 3. Kalibreringsfølsomhet for byttevalget

**Kontrollert og korrekt regnet:** `../claude/kalibreringsfolsomhet.py` matcher klassene og fortegnene i `../../kalibrering/oversikt.md`: codex MID <5 +0,63, MID 5–7,4 +0,44, MID 7,5–9,9 −0,93, FWD 5–7,4 +0,70; repo MID 7,5–9,9 −1,40. Barnes (6,0) og Gibbs-White (7,8) klassifiseres riktig. Grensene 5/7,5/10 og bruk av dagens pris stemmer. Eksportvektene inkluderer autobytter, kaptein og vise. Siden korreksjonen legges til **ubetinget xP**, skal man ikke gange med p_spiller én gang til; benkevektene inneholder allerede nødvendig behandling av sannsynligheten. Ingen klasse- eller vektfeil funnet.

Jeg har kjørt Claudes skript uendret (utdata `runde2_claude_bias.txt`) og regnet samme korreksjon på regenererte baner med **1, 2 og 3 FT**. FT1/FT3-totalene gjenskaper `../motor/ft_folsomhet.csv` innen 6e−14. Kilder: `runde2_ft_planer.json`, `runde2_ft_samsvar.csv`, `runde2_bias_klasser.csv`, `runde2_bias_bidrag.csv`, `runde2_bias_total.csv`.

| Følsomhetstest, differanse | Nominelt codex / repo / blanding | Etter additive klasseskjevheter |
|---|---|---|
| 2 FT: C − A | +2,86 / +4,00 / +3,43 | +3,54 / +4,47 / +4,01 |
| 2 FT: Selg_Odegaard − A | +2,55 / +4,19 / +3,37 | +1,89 / +3,26 / +2,58 |
| 2 FT: Gibbs-White − Barnes | −0,46 / +1,40 / +0,47 | −1,94 / +0,004 / −0,97 |
| **1 FT: Gibbs-White − Barnes** | **−0,22 / +0,31 / +0,045** | **−1,57 / −1,09 / −1,33** |

**Innvendingene er metodiske:** Dette er en følsomhetstest på låste eierbaner og lagvalg, ikke korrigerte prognoser eller en ny optimering. Bare fem runder, gjentatte spillere og foreløpige R12-data gir usikker overføring til enkeltspillere. Kalibreringsutvalget er filtrert til spillere med minst 1 xP i ett poengsett (`../../kalibrering/oppdater.py`), mens testen legger klasseverdien på alle eide spillerrader. Dagens klasse kan også avvike fra historisk klasse. Repo_hybrid er codex i R19, så en egen repo-korreksjon der er konseptuelt upresis; alle de fem kontrollerte planene har identiske R19-bidrag, så denne svakheten kansellerer i differansene her (`runde2_bias_bidrag.csv`). Man kan ikke gi en ute-spiller positive ubetingede poeng med en slik korreksjon og kalle det en prognose. Ingen slik ny prognose brukes her.

**Feilen i argumentasjonen i kritikk punkt 5:** FT2-banen er ikke direkte evidens for FT1-valget. Den riktige FT1-kontrollen støtter likevel Barnes enda tydeligere. Nominell FT1-bane selger Barnes igjen til Gibbs-White i R14; Gibbs-White-planen sparer da. Etter R13 er de faktiske poengrekkene like, men FT-beholdningen forskjellig. Den ekstra FT-verdien etter R19 er ikke priset av motoren. Derfor er 0,045-forskjellen ingen presis økonomisk verdivurdering, og Barnes → Gibbs-White neste uke skal ikke låses inn som anbefaling. **Også denne modellerte R14-handelen har null prisslingringsmonn**: Barnes 6,0 + bank 1,8 = Gibbs-White 7,8, og eksportert bank etter R14 er 0,0. Stiger Gibbs-White uten tilsvarende økning i faktisk salgsverdi/bank, er den senere FT1-banen ikke lenger gjennomførbar. Barnes-kjøpet nå tåler prisendringen; hele modellbanen gjør ikke nødvendigvis det. Dette er en ekstra innvending mot å bruke de nominelle FT1-totalene som prisrobuste langtidsløfter.

### 4. Valg ved 1, 2 og 3 FT, og prisrisiko

**1 FT:** Barnes alene anbefales som skjønn under modellusikkerhet. Nominelt: Barnes **426,78/479,77**, blanding **453,272**; Gibbs-White **426,56/480,08**, blanding **453,318**. Ingen trekk. Barnes gir bank **1,8**, Gibbs-White **0,0**. C med −4 gir bare **451,219** i blandingen. Kilde: `../motor/ft_folsomhet.csv`. Kalibreringsfølsomheten på riktig FT1-bane favoriserer Barnes i begge poengsett. Men den låste troppen i punkt 2 favoriserer Gibbs-White; Barnes er ikke påvist som universelt beste langtidskjøp.

**Prisopplysningene er brukeroppgitte, ikke hentet/verifisert lokalt:** 30. november 12:12 UTC ingen nye flagg; netto Gibbs-White +137 000, Mbeumo −131 000, Barnes +108 000, Silva +4 800; én prisjustering før fristen, 1. desember 00:00 UTC. Nominelt har Gibbs-White-kjøpet null slingringsmonn: 7,7 + 0,1 = 7,8. En ugunstig endring i kjøps- eller faktisk salgspris stenger det; gunstige eller oppveiende endringer gjør ikke nødvendigvis det. Netto overganger er ikke en sikker prisprognose. Barnes og pakken har rom for normale nattlige prisendringer, men banken må regnes på nytt etter prisjusteringen. **Prisrisiko støtter fleksibiliteten ved Barnes, ikke et krav om tidlig kjøp før tirsdagsnyheter.**

**2 FT:** C = Bogle/Mbeumo → Silva/Barnes, bank 1,5, ingen trekk, ett FT til R14. C slår A nominelt og i begge skadestress, og Ødegaard-salg passerer ikke terskelen mot C.

**3 FT, eksisterende tabell:** C samme total 428,85/481,59 og to FT til R14. D3 (Ødegaard også ut) gir 429,41/482,48, bare +0,56/+0,89 mot C, under Ødegaard-terskelen. Jeg kartla også **580 lovlige utvidelsesvarianter av C** som beholder Ødegaard, pluss A og C (582 tropper; enkelte varianter kan ta Mbeumo inn igjen og dermed endre det opprinnelige salget). Motorens siling i fire vinduer og tre poengsett ga 64 baner og 31 finalister med uttømmende elleversøk. Ingen slår C. Beste testede ekstra bytte er Justin → Elvedi: **428,23/480,73**, blanding **454,48**, altså **−0,62/−0,86** mot C. Dermed anbefales C og **to FT til R14**. Dette er et utvidet heuristisk søk, ikke et bevis for alle mulige trebyttepakker. Kilder: `../motor/ft_folsomhet.csv`, `runde2_tre_ft_oppsett.json`, `runde2_tre_ft_siling.csv`, `runde2_tre_ft_alle.csv`, `runde2_tre_ft_finale.csv`, `runde2_tre_ft_planer.json`.

### 5. Mbeumo uten overstyring

`../claude/sens_mbeumo_frisk/kontroll.json` er OK, uten skadesim. Den eneste endringen i minuttabellen er Mbeumo i R13–R15: grunnmodell **p_start 0,7822 / 74,73 minutter** mot overstyring 0,60/55 i R13 og 0,80/70 i R14–R15. Kilde: `runde2_mbeumo_minuttavvik.csv`, originalene i de to kjøringenes `minutter.csv`; oppsett og skript i `../claude/`.

Barnes/Silva må her leses som **Codex_Barnes_Silva**, ikke søkets C, som har byttet betydning til Ødegaard/Bogle → Barnes/Silva. Barnes/Silva−A er **+2,4247/+3,6449** over horisonten og **+1,4262/+1,4058** i R13. Søkets nye C er bare **+0,0861/−0,0044** (blanding +0,0408) bedre enn Barnes/Silva. Kilde: `../claude/sens_mbeumo_frisk/alternativer_felles.csv`. Claudes tall og konklusjon for denne ene testen stemmer.

**For sterk formulering:** «uavhengig av om Mbeumo er frisk» går lenger enn testen. Den viser robusthet mot å fjerne overstyringen, ikke mot alle plausible minutter/former for en helt frisk Mbeumo. Grunnmodellen bruker også de siste lave minuttene og gir ikke 90 minutter eller sikker start. Senere byttepolitikk kan dessuten selge Mbeumo raskt i A, som begrenser følsomheten over horisonten. Ingen ny skadesimulering, sterkere frisk-scenario eller nyhetsverifikasjon er gjort i denne testen. Dette velter ikke pakken, men begrenser hva som er bevist.

### 6. Anbefalt R13-lag fra ny felles C

**Verifisert eksport, `../motor/planer.json`, `felles.planer.C.rows[0]`:**

- **Ellever (3–4–3):** Tzolakis; Gabriel, Van Hecke, Silva; Tavernier, Groß, Rudoni, Barnes; Barry, Isak, Haaland.
- **Kaptein:** Haaland. **Vise:** Tavernier.
- **Benk:** Trafford (keeper); **1 Ødegaard, 2 De Cuyper, 3 Justin**.
- Bank **1,5**, R13 **59,829/66,615** forventede poeng. FT2 gir ett FT videre; FT3 gir to, med identisk R13-lag. FT3-bekreftelse i `runde2_ft_planer.json`.

**Med 1 FT, Barnes alene:** Tzolakis; Gabriel, Van Hecke, **De Cuyper**; Tavernier, Groß, Rudoni, Barnes; Barry, Isak, Haaland. Samme kaptein/vise. Benk Trafford; **1 Ødegaard, 2 Justin, 3 Bogle** (utestengt). Bank **1,8**, ingen trekk, ett FT til R14. Kilde: `runde2_ft_planer.json`, nøkkel `1/Codex_Barnes`, første rad; matcher R13-lagvalget i `../motor/planer.json`.

### 7. Reserve ved Barnes eller Silva ute før byttene

**Beregning pågår.** `runde2.py search` bruker motorens egne funksjoner og skriver `runde2_*_ute_*` i denne mappen. Alle lovlige enkeltbytter og forsvar/midtbane-par med salg begrenset til Bogle og Mbeumo kartlegges, deretter siling i flere vinduer/poengsett og eksakt elleverberegning for finalistene. Ingen skadesim; ingen motorfil endres. Endelig resultat, begrensninger og reservevalg føres inn når kjøringen er ferdig.

### 8. Andre feil, begrensninger og beslutningsgrunnlag

- De tidligere avvikene består: lagstyrkevinduet R1–R11 mot spillerdata til R12, repo-fallback i R19, kjøpsfilterets unntak for tvilsomme spillere og manglende håndheving av Ødegaard-terskelen i senere politikk. Ingen grunn til å endre motoren midt i kontrollen.
- C og Codex_Barnes_Silva er samme handling, ikke uavhengig støtte. FH18 er planleggingsdato. C/FH18 mot A med sin egen beste FH14 er bare **+1,75/+2,15**, ikke +2,86/+4,00. Kilde: `../motor/chiprutenett.csv`. FH14 må vurderes før R14; dette er ikke en helsesongsoptimering.
- «Silva kan bare kjøpes sammen med Mbeumo-salget» er for generelt: Bogle → Silva alene er umulig med bank 0,1, men andre finansierende salg kan gjøre det mulig. Under **dette oppdragets salgsbegrensning** må Silva-kjøpet finansieres av Mbeumo-salget. Bankregnestykket 0,1 + 4,8 − 5,1 = −0,2 stemmer med de frosne prisene.
- Faktisk FT-antall er fortsatt **antatt**, ikke verifisert. Nyheter og faktiske kjøps-/salgspriser må kontrolleres før handling. Frist fra frosset bootstrap: **1. desember 18:30 UTC = 19:30 norsk tid**. Brukerens ferskere flagg- og overgangstall er holdt atskilt fra lokalt verifiserte data.
- **Foreløpig endelig retning:** 1 FT Barnes alene; 2 FT Barnes/Silva; 3 FT Barnes/Silva med to FT videre, etter separat kontroll av lovlige trebytteutvidelser. Ødegaard beholdes nå; Haaland kaptein og Tavernier vise. Siste reservekontroll gjenstår før status settes ferdig.
