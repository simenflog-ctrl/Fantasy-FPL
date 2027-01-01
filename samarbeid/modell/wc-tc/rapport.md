# Wildcard og Triple Captain i ukemotoren (1. januar 2027)

Bygget av Claude (Opus 5.6) i en egen økt, på grenen `wc-tc-r20` (eget arbeidstre). **Ikke flettet til `main`**: venter på Simens ja,
som trengs før ukeanalysen for R20 starter mandag 4. januar ca. kl. 07:40. Alle tall under er modellresultater, ikke observasjoner.
**Codex har ikke kontrollert dette** (se «Kontroll»).

## Hva er bygget

- **Triple Captain:** kapteinen teller tre ganger, og visen arver hvis han ikke spiller. Chipen endrer ikke byttene, så én bane gir
  gevinsten for alle rundene, også nå (`trippel_kaptein.csv`).
- **Wildcard nå:** planen `A_WC<runde>` ved siden av rull, bytter og Free Hit nå. Varig ny tropp for salgsverdi + bank, uten trekk,
  deretter motorens vanlige byttepolitikk. 6–12 tropper rangeres på hele banen.
- **Wildcard senere:** troppen bygges i banen av det som er kjent da. Byttene før runden ser bare fram til den.
- **Kalender for alle fire chipsene** (`chips.py`): høyst én per runde. Alle alternativer står på de samme datoene; kolliderer en dato med
  Wildcard nå eller Free Hit nå, flyttes den for det alternativet.
- **«Ikke brukt i horisonten»** er eget alternativ for hver chip i `chipvalg.csv`, og beste plan uten Wildcard (`<A–D4>_uten_WC`) står i
  hovedtabellen og skadesimuleringen.
- **Ulovlige oppsett stoppes** med grunnen: to chips i samme runde, runde utenfor horisonten, 0 gratisbytter med Wildcard nå, en chip som
  `entry_history.json` viser er brukt i R20–R38, og en egen tropp med feil posisjoner, klubb eller pris.
- **Antakelser:** gratisbyttene står uendret gjennom en Wildcard- eller Free Hit-runde (sjekket empirisk 8. des). Prisene står stille.

## Wildcard-byggeren

| Spørsmål | Målt | Valg |
|---|---|---|
| Holder den gamle wildcard-grenen fra gw09/gw10 (`ny_tropp(fh=False)`)? | 3,1 poeng svakere tropp enn heltallsforslagene for WC i R20 (1,4 for R27, 0,4 for R23), regnet som fast tropp ut R29 | Erstattet av `wc_tropp`: heltallsmaler per WC-runde, tilpasset fravær og budsjett, så ett og to bytter |
| Skal alle rundene fram telle likt? | 0,8 per runde ga 0,56 poeng (SE 0,24) bedre baner i snitt enn like vekter: to datasett, fire prognosevarianter, fem WC-runder, med og uten Free Hit. Bedre for alle fem WC-rundene | `WC_VEKT = 0,8` |
| Er «nå» og «senere» like godt optimert? | «Nå» får velge mellom 6–12 tropper på hele banen. Verdt 0,5 poeng i R20-prognosen, 0,85 i snitt over seks varianter | Beholdt (bytteplanene får det samme), men står i README |

## Uendrede tall for planer uten WC og TC

Fire kjøringer med motoren fra `main` (fa8168b) og med grenen: gw10, gw19 og R20 fra gw19-dataene med og uten BB/FH, med skadesimulering,
FT-følsomhet og egne alternativer. **Alle filene er byte-like** (`byte-sammenligning.log`; `kontroll.json` utenom kjøretid). Nabosøket er samtidig gjort raskere med
samme resultat: R20 uten WC og TC gikk fra 85 til 60 sekunder.

## Tester

- `python -m pytest tester -q -p no:cacheprovider --langsom`: **151 av 151 bestått** (299 s, `pytest-langsom.log`). Før: 88 av 88. gw10-fasiten
  (`test_gw10.py`) er uendret og består. Standardkjøringen gir 147 bestått og 4 hoppet over (185 s). 63 nye: `test_tc.py` (9), `test_wc.py` (16), `test_chips.py` (31) og `test_gw09_wc.py` (8), minus
  ett gammelt tilfelle i `test_oppsett.py` (to som krevde at WC og TC ble avvist, er byttet med ett for en ukjent chip).

- **Uavhengig fasit:** `tester/fasit_bane.py` spiller en plan runde for runde etter FPL-reglene uten felles kode med motoren: lovlig tropp,
  priser, bank, gratisbytter, trekk, chips og poeng med alle utfall av hvem som spiller. Brukt på WC nå og senere sammen med FH, BB og TC.
- **Kalenderen** er kontrollert mot alle 350 lovlige kombinasjoner i den syntetiske ligaen, for alle krav på én og to chips.
- **Mutasjonstester** (`skript/mutasjoner.py`): 16 bevisste feil, alle fanget (`mutasjoner.log`).
- **Kanttilfeller** (`skript/kant.py`): siste runde i vinduet, to runder igjen, bare WC nå, to chips med samme eneste runde,
  `felles_chip` med null, egne chipdatoer. Alle stemmer med regnskapet.

## Kontroll

- **Codex:** oppdraget ligger i `samarbeid/modell/codex/oppdrag-wc-tc.md`. Sendt 1. januar kl. 17:26; `gpt-6-astra` ble avvist («not supported
  when using Codex with a ChatGPT account», logg `oppdrag-wc-tc.utdata.txt`). Modellen er ikke byttet. Oppdraget er siden
  oppdatert til sluttkjøringen og kan sendes som det står når modellen virker.
- **Codex' egne wildcardtall fra R9** (oktober, andre skript): tre av banene deres (WC i R9, R10 og R11) spilt på nytt gir samme total i begge
  poengsett (685,39 / 733,81, 680,15 / 732,58 og 672,89 / 726,30), samme bank og samme gratisbytter. Motorens egen bane fra Codex' tropp
  ligger innen to poeng. Med like rundevekter valgte motoren de samme 15 spillerne som Codex. Fast test: `test_gw09_wc.py`.
- **R20-prøvekjøringen** er spilt på nytt bare fra filene, uten å importere motoren (`skript/kontroll_filer.py`): alle ti
  planer og 18 flyttede BB- og TC-datoer stemmer, største avvik 0,00001 poeng (avrunding i `spillerpoeng.csv`; `kontroll_filer.log`).

## Prøvekjøring: R20 på gw19-dataene (`r20-fra-gw19/`)

Troppen etter R19-byttet Rudoni → Szoboszlai, 2 gratisbytter, bank 1,9, alle fire chipsene i R20–R29, `fh_start` 21 (beste Free Hit-runde i
en første kjøring med 25), `behold` 15, 200 skadeverdener ved 1 og 2 %. Dataene er fra 31. desember (R19 er ikke spilt), uten
minuttoverstyringer. **Dette er en demonstrasjon av motoren, ikke et beslutningsgrunnlag for R20.**

**Kjøretid: 894 s** med ti alternativer: 212 s uten skadesimuleringen (76 s før WC og TC regnes), og ca. 70 s per alternativ i den.

| Plan (R20–R29, codex / repo_hybrid) | WC | R20 | Horisont | Blanding | Paret mot rull, 2 % nye fravær (blanding) |
|---|---|---|---|---|---|
| A: rull | 25 | 57,34 / 65,85 | 628,03 / 676,29 | 652,16 | – |
| C: Gabriel, Szoboszlai → Van Hecke, B.Fernandes | 25 | 59,09 / 70,20 | 631,50 / 686,18 | **658,84** | +5,20 |
| **A_WC20: Wildcard nå** (fem bytter) | 20 | 58,49 / 70,64 | 628,54 / 685,47 | 657,01 | +3,95 |
| C_uten_WC: Wildcard spart til etter R29 | – | 59,09 / 70,20 | 629,43 / 684,11 | 656,77 | +2,81 |
| A_FH20: Free Hit nå | 25 | 58,45 / 71,87 | 627,07 / 678,87 | 652,97 | +0,58 |

Alle står på Free Hit i R21 (A_FH20 i R20), Bench Boost i R22 og Triple Captain i R24.

| Chip | Nå (R20) mot «ikke brukt» | Beste senere runde mot «ikke brukt» |
|---|---|---|
| Wildcard | +0,2 | R25: +2,1 |
| Free Hit | −2,1 | R21: +3,8 |
| Bench Boost | +11,1 | R22: +12,6 |
| Triple Captain | +7,5 (B.Fernandes, vise Haaland, i plan C) | R24: +7,6 (Haaland) |

- **Wildcard er lite verdt her** fordi troppen alt ligger nær det modellen mener er best: den bytter bare fire til seks spillere, og koster det
  ekstra gratisbyttet. I skadeverdenene er WC i R25 2,3–2,4 poeng bedre enn å spare den (SE 0,1), og WC nå 1,3–1,5 dårligere enn R25.
  WC i R21–R24 kommer ut 0,4–1,9 under «ikke brukt»; bane for bane er det under ca. ett poeng per runde, altså støy.
- **Triple Captain og Bench Boost** gir nesten det samme i alle rundene. Uten doble runder er det lite å tape på å vente.
- **Horisont til R38** (`r20-til-r38/`, ni WC-runder, fire FH-runder, uten skadesimulering, 310 s): WC nå −0,8 til −1,0 mot «ikke brukt»,
  beste runde R26 med +3,6 til +4,7. Bildet henger altså ikke på at horisonten er kort.

## Kjente begrensninger

1. **En spart chip har ingen verdi i tallene.** `gevinst_*` i `chipvalg.csv` er det chipen må være verdt etter horisonten. Motoren gjør ikke
   det skjønnet, og doble runder er ikke annonsert.
2. **Sene Wildcards får kreditt for færre runder.** Kjøringen til R38 over viser hvordan det kan sjekkes.
3. **Støy på ca. to poeng** i Wildcard-sammenligninger, fra byggeren og byttepolitikken. En Wildcard kan derfor komme ut litt under null.
4. Wildcard-troppen bygges uten hensyn til Bench Boost og Triple Captain. En tropp for Bench Boost uken etter må prøves som eget alternativ.
5. Chipdatoene er låst i skadesimuleringen.
6. Repoets poeng dekker seks runder (R19–R24 her). Etter det er begge poengsett `codex`, så de er ikke uavhengige der.

## Bruk i R20-analysen

`motor/oppsett.json` som i `RUTINE.md` steg 3: alle fire chipsene i R20–R29. Inndataene må være troppen og banken ved R19-fristen
(`data/picks_gw19.json`), ellers stopper motoren. Etter første kjøring: er `felles_FH` en annen enn `fh_start`, kjøres den på nytt med
`fh_start` lik den. Les så `alternativer_felles.csv`, `chipvalg.csv` og `trippel_kaptein.csv`.

## Fletting (bare etter Simens ja)

I hovedmappen på `main`, før mandag kl. 07:30 og når ingen ukeanalyse pågår:

```bash
git status --short                # skal være tomt
git merge --no-ff wc-tc-r20 -m "motor: Wildcard og Triple Captain"
export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1
(cd samarbeid/motor && python -m pytest tester -q -p no:cacheprovider)      # skal gi 147 bestått, 4 hoppet over (ca. 3 min)
git push origin main
```
