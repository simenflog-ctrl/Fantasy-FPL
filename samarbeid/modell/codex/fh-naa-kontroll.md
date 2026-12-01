# Uavhengig kontroll: Free Hit nå

klar til bruk fra R14

**Avgrenset til Simens oppsett:** BB er brukt, analysen gjøres fra troppen ved starten av R14 før R14-byttene, og motorens eksisterende FT-antakelse beholdes. Kjerneberegningen og de oppgitte prøvekjøringene består kontrollen. Det er ikke funnet en feil som blokkerer dette bruksområdet. Dommen er ikke en anbefaling om å spille FH14, en bekreftelse av gjeldende FPL-regler eller en godkjenning av alle chipkombinasjoner. Funn F1–F3 nedenfor beskriver reelle begrensninger/randfeil; særlig F1/F2 må hensyntas med ferske R14-inndata.

Kontrollert 1. desember 2026 på `claude/xenodochial-swartz-6de304`, HEAD `3c7da05`, med diff `5b517af..HEAD`, inkludert `1f9ce9b`. Punktene 1–4 er fullført. Rapporten ble skrevet underveis etter kodegjennomgang, regelvurdering og standardtester/artefaktkontroll, og er nå erstattet av denne sluttversjonen. Ingen motorfiler er endret, ingen commit er gjort, og ingen nettverkstilgang eller kontohandlinger er brukt.

## Funn og rettingsforslag

### F1 – middels: positiv FT sikrer ikke korrekt returtilstand etter allerede utførte bytter

`bane` tilbakefører til `Uke.ORIG`, `SALES` og bank fra inndata. `Uke` leser troppen fra `salgspriser.json`; den har ingen separat tilstand fra rundestart. Avvisningen av FT=0 i `kjor.py:95–100` og `motor.py:404–408` oppdager ikke for eksempel ett allerede utført bytte fra 3 til 2 gjenværende FT. Hvis inndata da beskriver den endrede troppen, blir det denne troppen og banken som beholdes etter FH. Etter regelpremisset i oppdraget skulle byttet vært midlertidig og den tidligere troppen gjenopprettet. `uten_bytter(initial)` sammenligner bare med den innleste troppen og oppdager heller ikke dette.

**Forslag:** gjør rundestart til en eksplisitt inngangskontrakt for FH nå; avvis kjøring med allerede utførte bytter inntil motoren kan lese separat returtilstand og opprinnelig FT. Ikke bruk «FT ≥ 1» som bevis på at ingen bytter er gjort. En regresjonstest bør ha tre FT ved rundestart, ett utført bytte og to igjen. Ved støtte for dette senere må også salgsverdier, bank og tidligere trekk håndteres riktig.

**Betydning for R14:** ingen påvist feil i prøven: Bogle → Silva og Mbeumo → Barnes er fra **R13** og skal være permanente i R14. Dommen gjelder analyse før eventuelle **R14**-bytter. Dette er et hull i inngangsvalideringen, ikke en feil i selve tilbakeføringsgrenen med korrekt rundestart som input.

### F2 – middels: FH nå kan utelukke gode spillere på grunn av neste runde

`poeng.py:331–333` bygger ett kjøpsunivers fra startmuligheten i neste runde. Både `heltallsforslag`/`MALER_NAA` og `ny_tropp` bruker dette universet. En ikke-eid spiller som spiller nå, men har lav startmulighet neste runde, kan derfor aldri komme inn i FH-laget nå. Dette er en kjent, dokumentert begrensning, men den gjelder en runde som ikke burde påvirke FH-valget.

**Reproduksjon:** syntetisk spiller 8 får startmulighet 1,0 i R6 og 0,0 i R7, og 100 syntetiske poeng i R6 i begge sett. Han utelukkes. Når bare kjøpsuniverset i et separat objekt utvides med spilleren, velges han: R6-poengene øker fra 49,56 / 63,76 til 239,34 / 253,97. De store poengene gjør filterfeilen entydig; dette er ikke et anslag på feilens størrelse i virkelige data. Motorens kildekode er urørt.

**Forslag:** gi FH nå et eget kjøpsunivers basert på inneværende runde, og bruk det både i de tre frøene, reparasjon og nabosøk. Behold det gamle universet for andre planer slik at invariansen kan testes. Legg til testen «tilgjengelig nå, ute neste runde».

**Betydning for R14:** i prøvens `spillerpoeng.csv` er det ingen spillere med `p_start ≥ 0,5` i R14 og `< 0,5` i R15, En separat kontroll med statusavhengig grense (0,35 for tvilsomme spillere, ellers 0,5) finner også null tilfeller. Denne konkrete forskjellen rammer ikke prøveoppsettet. Med nye minuttoverstyringer 3./4. desember må dette kontrolleres på nytt; en aktuell spiller som filtreres bort må håndteres før FH-tallet brukes som grunnlag. Søket er uansett en heuristikk, ikke et bevis på globalt beste FH-lag.

### F3 – middels, ikke R14-blokkerende: rutenettet mister FH nå når eneste BB-dato er nå

Med `BB=[6]`, `FH=[6]` tillates oppsettet. `chipdatoer` og F-raden regner korrekt FH6 uten BB. Men `standardanalyse` (`motor.py:577–590`) og `rutenett_for` (`:700–705`) går bare over `[6]` som BB-dato og hopper over kollisjonen. De legger ikke inn `(FH6, BB=None)`. Dermed er FH nå helt borte fra rutenettene og `fh_beste` kan gi et misvisende bilde av beste tilgjengelige plan.

**Reproduksjon:** i syntetisk blank R6, maks 0 bytter, har FH6 uten BB blanding **240,568227**, men eneste rutenettcelle har ingen FH, BB6 og **229,082551**. `fh_beste=None`. F-raden og `chipdatoer` har samtidig den bedre FH6-planen. Med `BB=[]`, `FH=[6]` fungerer rutenettet og velger FH6.

**Forslag:** velg lovlige BB-datoer per FH-bane, og bruk `[None]` når ingen gjenstår, i begge rutenettfunksjonene. Test at rutenett, F-rad og `fh_beste` er konsistente. Den generelle kollisjonsbegrensningen fantes også for senere FH; utvidelsen gjør den relevant for det nye FH-nå-alternativet.

**Betydning for R14:** ingen, siden Simens BB-liste er tom. Felles BB nå med en annen lovlig BB-runde fungerer og er dekket av standardtestene, også gjennom FT-følsomhet og skadesimulering.

### F4 – lav: «likt på alle desimaler» er sterkere enn artefaktene støtter

Claudes `fh-naa/rapport.md` sier at CSV/JSON-gjenregningen er lik på alle desimaler. `spillerpoeng.csv` lagrer seks desimaler, mens `planer.json` bruker full presisjon. Uavhengig gjenregning av A_FH14 gir avvik på −0,000003674 / −0,000006560 over horisonten. Det er forventet avrunding, ikke en poengfeil.

**Forslag:** skriv «likt innenfor avrundingen i spillerpoeng.csv» og oppgi toleransen. Tilsvarende gjelder «byte for byte»: hele filer med nye rader er naturligvis forskjellige; eksisterende CSV-felt og planinnhold er eksakt like. Ingen betydning for R14-valget.

## 1. Kodegjennomgang

Alle de sju oppgitte diffene er lest, samt funksjonene de bygger på.

| Område | Kontroll og resultat |
|---|---|
| `bane`, `fh == g0` | Kjører `ny_tropp` uten `transact`, uten ordinære startbytter og uten trekk. Bare aktiv tropp endres. Permanent tropp, salgsverdier, bank og FT står. Bekreftet også med egne syntetiske salgspriser 0,3 under nåpris og inspeksjon av tilstanden inn i neste `rullering`. |
| `fh_valg` / `uten_bytter` | Nå-runden er bare med når troppen er lik `ORIG`. Endret permanent tropp får bare senere datoer. Er FH bare tilgjengelig nå, får rull også `None`, og bytteplaner får bare `None`. Dette gir et sammenlignbart alternativ uten chip når den ellers må utløpe. F1 gjelder proveniensen til `ORIG`. |
| `lag_maler` / `MALER_NAA` | Tre ekstra frø for nå-runden, ett per poengsett/blanding. Senere maler er uendret. Nå-frøene tas bare med ved `g == g0`. De konkurrerer i samme heuristiske siling som øvrige frø; det er ikke garantert at den beste eksakte malen alltid overlever silingen. F2 gjelder universet. |
| Budsjett i `ny_tropp` | Likviditet er `cash + sv[s].sum()`. Egne spillere koster `sv`, andre nåpris. Heltallsfrø, reparerte frø og nabobytter budsjettsjekkes. Tilstand med ulike salgs-/nåpriser er kontrollert særskilt. |
| `standardanalyse` | Kandidatene lages på senere `fh_start`. Felles `fh` velges blant rutenettcellene som ikke bruker FH nå; `fh_beste` inkluderer nå når cellen finnes. `valg` gjelder fortsatt A–D4, så brukeren må sammenligne FH nå som eget alternativ. F3 er unntaket i rutenettet. |
| F-rader og kollisjon | F_FH nå bruker `ORIG`, andre F-rader den valgte faste bytteplanen. Reserverunden ved BB-kollisjon utelukker nå, slik at faste bytter ikke kombineres med FH nå. Det er konsistent. F-radene er derfor ikke alltid identiske handlinger bortsett fra chipdato; bruk 0-bytte-raden i rutenettet for å isolere FH-dato for rull. |
| `chipdatoer` | FH nå får sin egen FH-dato. Felles BB nå flyttes til beste andre lovlige BB-runde, eller `None` dersom ingen finnes. Dette er riktig; F3 ligger i rutenettene. |
| `faste_planer` / `ft_folsomhet` | Slår opp både BB og FH per alternativ. FT-følsomhet beholder de tildelte datoene, slik en følsomhet ved faste chipdatoer skal gjøre. |
| `skadesim.simuler` | FH slås opp per alternativ før banen regnes, BB-kolonnen per alternativ før summering. Alle får de samme verdenene. Nye fravær starter i runde to; FH nå slipper fremtidige skader i selve FH-runden, men returplanen påvirkes. Ingen feil funnet i dette. |
| `kjor.kontroller_oppsett` og utdata | FH nå godtas i `chips.FH`, men avvises som `fh_start` og felles FH. FT=0 avvises både i grunnoppsett og følsomhet når FH nå er tilgjengelig. Nye alternativrader, kapteintabell og chipdato-metadata kobles riktig. F1 beskriver hva denne valideringen ikke beviser. |

Påstanden om at øvrige planer er uendret har både en logisk begrunnelse (samme kandidatgrunnlag, senere frø og chipdatoer) og empirisk dekning i syntetisk test og hele R13-prøven nedenfor. Det er ikke et universelt bevis for alle oppsett eller for tidsbegrenset heltallsoptimering.

## 2. FPL-regler og FT-usikkerhet

**Ekstern regelverifisering er ikke utført.** Oppdraget forbyr nettverk; lokale rapporter, kode og gamle FT-følsomheter er ikke uavhengig dokumentasjon av sesongens offisielle regler. Datoen 5. desember 11:00 UTC og chiputløpet etter R19 er brukt som oppgitte premisser, ikke kontrollert på nett.

Mot regelpremisset i oppdraget er modellen riktig når input er fra rundestart: FH-laget er midlertidig, rundens FH-bytter har ingen varig effekt eller trekk, og neste runde begynner fra den opprinnelige troppen. F1 forklarer hvorfor «dagens tropp» ikke alltid er det samme som «troppen ved rundestart».

Budsjettet salgsverdi + bank er korrekt under premisset om uendrede priser. At egne beholdte spillere prises til salgspris er også riktig: man trenger ikke kjøpe dem tilbake til nåpris. Prisutvikling mens FH er aktiv, og eventuell handel innenfor FH-uken, er ikke modellert eller verifisert her.

**FT uten +1 er bekreftet kodeoppførsel, men fortsatt en uverifisert FPL-regelantakelse. Den er ikke endret.** Samme regel for alle FH-runder betyr ikke at usikkerheten kansellerer i FH-nå-versus-senere:

- Hvis riktig regel skulle gi et ekstra FT, kan et ekstra FT etter FH14 påvirke R15–R19. Et ekstra etter FH19 har ingen verdi innenfor denne horisonten.
- FT-taket på fem, tidspunktet for bytter og søkets terskler gjør effekten avhengig av banen. For en fast byttesekvens kan ett ekstra FT spare ett trekk på fire poeng; motorens omsøkte baner har ingen tilsvarende enkel grense, fordi spillerne og tidspunktet kan endres.
- I den lagrede R14-følsomheten gir start-FT 1 → 2: A **+0,272525 / +0,272525**, B **0 / 0**, A_FH14 **−0,024540 / −0,112788**. Fallet viser den kjente søkestøyen. For A_FH14 kommer det ekstra FT videre fra R15 siden FH ikke bruker det, men for A/B er dette ikke samme eksperiment som +1 etter deres FH18. Dette er derfor ingen full test av en alternativ FT-regel.

R14-prøvens marginer er bare 1–2 poeng. FT-antakelsen kan dermed være beslutningsrelevant, selv om den ikke er en ny implementasjonsfeil. Gjeldende regel bør bekreftes separat når nettverk/kontokontroll er tillatt; denne kontrollen gir ikke grunnlag for å endre den eller for å erklære marginene robuste.

## 3. Standardtester og testkritikk

Kjørt med oppgitt Anaconda-PATH, `PYTHONDONTWRITEBYTECODE=1` og:

```sh
cd samarbeid/motor
python -m pytest tester -q -p no:cacheprovider
```

`TMPDIR` og `PYTEST_ADDOPTS=--basetemp=...` ble satt slik at også midlertidige filer havnet under `samarbeid/modell/codex/motorkontroll-data/fh-naa/`. **79 bestått, 2 hoppet over på 94,63 sekunder.** De to er de eksplisitte langsomme testene; gw10-rådataene var tilgjengelige. Se [pytest.log](motorkontroll-data/fh-naa/pytest.log). `--langsom` er ikke kjørt i denne kontrollen. Ingen stor motorkjøring med skadesimulering er gjentatt.

De nye testene tester i hovedsak det de sier: lovlig FH-tropp, permanent tropp bevart, ingen trekk, FT bevart ved 1/2/5, samme senere bane som rull fra FT−1, skadeverdener, blank/dobbel runde, ekstra frø, invarians, BB-kollisjon med alternativ dato, datoer per alternativ og eksportfilene.

Begrensninger i bevisstyrken:

- Rull-sammenligningen bruker en annen første-runde-gren, men samme kode videre. Den er en god regresjonstest for tilstanden, ikke en uavhengig FPL-fasit.
- `kontroller_bane` bruker motorens egne poeng/vekter. Den eksterne CSV/JSON-gjenregningen nedenfor er mer uavhengig, men etterprøver fortsatt lagrede vekter, ikke hele autobyttealgoritmen på nytt.
- Syntetisk grunnlag har salgspris lik nåpris. Jeg supplerte med ulike priser og inspeksjon av hele salgsverdimatrisen inn i neste runde; den er bevart.
- Det manglet tester for F1, F2 og F3, og en faktisk beregning med bare FH nå tilgjengelig. Kontrollskriptet reproduserer F2/F3 og bekrefter at bare FH nå med BB brukt fungerer. F1 er påvist i inngangskontrakten; positiv FT aksepteres uten provenienskontroll.
- Invarians-testen har maks ett bytte; R13-artefaktene dekker A–D4 og sju egne alternativer. Frøtesten garanterer kvalitet i sitt konkrete eksempel, ikke global optimalitet.

De supplerende syntetiske kontrollene kjørte etter standardtestene, ikke samtidig med dem. Skript: [fh_naa_randtilfeller.py](fh_naa_randtilfeller.py); resultater: [randtilfeller.json](motorkontroll-data/fh-naa/randtilfeller.json).

## 4. Uavhengig kontroll av prøvekjøringene

### A: offisiell R13 mot R13 med FH13

[fh_naa_artifakter.py](fh_naa_artifakter.py) importerer ingen motorfunksjoner. Alle eksisterende CSV-rader er sammenlignet med eksakte feltverdier og samme radrekkefølge. Resultatet er:

| Fil | Uendrede gamle rader | Nye FH-nå-rader |
|---|---:|---:|
| spillerpoeng.csv | 4725 | 0 |
| minutter.csv | 4725 | 0 |
| lagstyrke.csv | 20 | 0 |
| byttesok.csv | 43 | 0 |
| chiprutenett.csv | 30 | 1 |
| chiprutenett_egne.csv | 42 | 0 |
| alternativer.csv | 15 | 1 |
| alternativer_felles.csv | 12 | 1 |
| ft_folsomhet.csv | 24 | 2 |
| kapteiner.csv | 4 | 0 |
| skadesim.csv | 72 | 6 |
| parvise.csv | 72 | 6 |
| skadetrekk.csv | 4800 | 400 |

Alle gamle `hoved`, `felles.planer` og `FH_planer` i `planer.json`, samt `kollisjon`, er eksakt like, inkludert NaN-kolonnene for ulovlig BB. Nytt planinnhold er bare FH13/A_FH13; i tillegg kommer dokumenterte metadata. Alle sammenlignbare kontrollfelt er like. Unntakene er nye FH-felt, alternativlisten, overstyringsfilens plassering og kjøretid. Oppsettet skiller seg bare ved at FH13 er lagt til.

`kapteiner_fh_naa.csv` er en ny fil for FH-lagets kapteinsvalg; den erstatter ikke den uendrede `kapteiner.csv`.

**Kildebegrensning og håndtering:** `spillerpoeng.csv`, `minutter.csv`, `lagstyrke.csv` og `skadetrekk.csv` mangler i den innsjekkede `a-gw13-fh13/`. De ble lest fra den opprinnelige lokale kjøremappen som `kontroll.json` peker til. Alle ni felles resultat-CSV-er og `planer.json` som finnes både der og i prøvemappen, ble kontrollert like. De fire tilleggsfilene er bevart under [r13-tilleggsfiler](motorkontroll-data/fh-naa/r13-tilleggsfiler), og absolutte kildestier og SHA256 står i [manifest.json](motorkontroll-data/fh-naa/manifest.json). Dermed er råverdenene faktisk sammenlignet, ikke bare Claudes sammenligningslogg lest.

### B: R14-framskrivingen

Alle seks fellesplaner A, B, C, D3, D4 og A_FH14 er gjenregnet direkte fra `planer.json` og `spillerpoeng.csv`:

`runde_poeng = sum(vekt_i × spillerpoeng_i) − trekk`.

Begge poengsett er kontrollert per runde, for de første fire rundene og for hele horisonten. Toleransen per runde er `0,5 × 10⁻⁶ × sum(abs(vektene))` pluss flyttallsmargin, fordi CSV-en runder til seks desimaler. Alle kontroller består. Største avvik i en enkelt runde over alle seks planer er **0,000002996**.

For A_FH14:

| Runde | codex, fra CSV × vekter | repo_hybrid, fra CSV × vekter |
|---|---:|---:|
| 14 | 61.217577 | 71.836783 |
| 15 | 60.953653 | 68.470924 |
| 16 | 64.041641 | 73.344683 |
| 17 | 58.624175 | 66.684883 |
| 18 | 59.176866 | 67.297271 |
| 19 | 64.144829 | 64.144829 |
| **Sum** | **368,158742** | **411,779373** |

Lagret sum er 368,158746 / 411,779379. Avvikene er bare avrunding (F4). Ingen trekk i A_FH14-banen.

**Lovlighet og økonomi:** 15 unike spillere, posisjoner 2/5/5/3, maks tre per klubb, alle med status `a` i oppgitt bootstrap. Kostnad **98,4**, budsjett **99,9 = 98,4 i salgsverdi + 1,5 bank**. Kostnaden bruker salgspris for egne og nåpris for andre. Den komplette spillerlisten med priser og eierskap står i [artefakter.json](motorkontroll-data/fh-naa/artefakter.json). Kaptein er B.Fernandes, vise Haaland.

Den permanente starttroppen har de oppgitte R13-byttene Bogle (330) → Silva (566), Mbeumo (427) → Barnes (453). Salgsinntekter og kjøpskostnader avstemmer banken fra 0,1 til 1,5. R14-FH endrer ikke den permanente troppen eller banken, og FT går 1 → 1. **R15 starter fra denne troppen med bank 1,5 og FT 1.** Deretter selger politikken Ødegaard og kjøper Gibbs-White; R15-raden viser derfor banken **etter** byttet, 0,4. Den permanente bytteloggen, salgsverdiene, banken, trekk og FT er avstemt uavhengig gjennom R19. Dette er ikke en attestasjon av at de antatte R13-byttene faktisk ble utført på kontoen.

**Rimelighet og FH-datoer:** rull/0-bytte-planen i rutenettet gir:

| FH-runde | codex R14–R19 | repo_hybrid R14–R19 | Blanding |
|---|---:|---:|---:|
| 14 | 368.159 | 411.779 | 389.969 |
| 15 | 366.216 | 411.023 | 388.620 |
| 16 | 365.612 | 408.340 | 386.976 |
| 17 | 364.803 | 410.461 | 387.632 |
| 18 | 366.121 | 409.937 | 388.029 |
| 19 | 366.348 | 406.246 | 386.297 |

FH14 er best for rull i begge poengsett. Sammenlignet med A på FH18 gir FH14 **+1,362919 / +4,689283 i R14**, men bare **+2,037903 / +1,842251 over horisonten**, fordi FH18 ofres og de senere byttebanene blir forskjellige. Det er en rimelig virkning, ikke tegn på at FH-runden eller kapteinen er telt dobbelt.

B (Ødegaard → Gibbs-White nå, FH18) har 368,102961 / 413,700621, blanding 390,901791. B minus A_FH14 er **−0,055785 / +1,921242**, blanding **+0,932728**. Derfor er `FH_rutenett_beste=18` og `valg=B` konsistent selv om FH14 er beste dato for rull. Disse tallene gir ingen klar, robust FH-anbefaling. Ødegaard-regelen og vurderingen av Gibbs-White hører til den faktiske R14-analysen.

De allerede lagrede 2 %-skadesammendragene gir A_FH14 minus A **+1,404032 / +1,610315**, og B minus A **+1,536341 / +2,976422**. De er lest, ikke simulert på nytt. Den nye koblingen av datoer er kontrollert med små syntetiske skadeverdener i standardtestene. R14-prøven bygger på R13-data og er en demonstrasjon; ferske data 3./4. desember er fortsatt nødvendige.

## Leveranser og sporbarhet

- [fh_naa_artifakter.py](fh_naa_artifakter.py): eksakt R13-sammenligning, separat R14-gjenregning, lovlighet, budsjett, permanent bytteloggbok og kontroll av filtergrensene.
- [fh_naa_randtilfeller.py](fh_naa_randtilfeller.py): syntetisk reproduksjon av F2/F3, bare FH nå uten BB, og bevart salgsrabatt inn i neste runde.
- [artefakter.json](motorkontroll-data/fh-naa/artefakter.json), [gjenregning.csv](motorkontroll-data/fh-naa/gjenregning.csv), [manifest.json](motorkontroll-data/fh-naa/manifest.json), [randtilfeller.json](motorkontroll-data/fh-naa/randtilfeller.json) og logger i samme datamappe.

Skriptene kan kjøres fra arbeidskopien med oppgitt Anaconda-PATH og `PYTHONDONTWRITEBYTECODE=1`. De skriver bare i kontrollens datamappe. R13-tilleggsfilene er arkivert der, slik at artefaktkontrollen også kan gjentas etter at Claudes midlertidige mappe er borte. Ingen kode er rettet. Ingen opplysning om bruksgrensens nullstilling er mottatt; kontrollen er fullført uten å måtte avbrytes.
