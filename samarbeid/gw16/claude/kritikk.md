# Claudes kontroll og kritikk runde 16

Skrevet 19. des ca. 08:13 UTC, etter motorkjøringen (07:57–08:01 UTC) og Codex' oppdrag 1 (ferdig 08:06 UTC). På grunn av tiden er
kontroll og kritikk slått sammen i én Codex-runde. Det er ikke sendt noe oppdrag 2: kritikkpunktene under er avgjort med Claudes og
Codex' egne motorkjøringer.

## Motorens tall (kontrollert)

- `motor/kontroll.json`: status OK, gjenregningsavvik 0,0, ingen doble eller blanke runder, kjøpsunivers 208, 200 parede skadetrekk ved 1 % og 2 %.
  Codex gjenregnet alle åtte hovedplanene fra `planer.json` og `spillerpoeng.csv` (største avvik 0,000002) og kontrollerte inndatahashene.
- Kjøpsuniverset er rent (Codex punkt 4). Jacquet (a, 100 %, 15 av 15 starter), N. Jackson og Evanilson (a), O'Nien (a, startet R8–R15).
- Toppspillernes nivå: repo_hybrid ligger over codex for Haaland, B.Fernandes og Gibbs-White, som før. Ingen aritmetisk feil (Codex punkt 3).
- Bankregningen i Claudes tillegg til `forslag.md` var feil for Isak-alternativene: N. Jackson gir bank 2,2 og Evanilson 2,5 (ikke 2,3 og 2,6).
  Motoren regnet riktig.

## Kritikkpunkter og hvordan de ble avgjort

1. **Er Van Hecke-salget bare drevet av gamle sykdomsminutter?** Nei. Motoren regner ham som frisk (p_start 0,79 fra vektet starthistorikk,
   uten API-faktor). Med p_start 0,95 som fast starter (Claudes kjøring `claude/vanhecke_fast/` og Codex' `codex/van_hecke_frisk/`) er
   Jacquet-salget fortsatt ikke dårligere enn rull: +0,12 / +0,63 (Claude) og +0,13 / +0,70 (Codex), og O'Nien +0,15 / +0,81.
2. **Har søket oversett et bedre ikke-dårligere bytte?** Ja, marginalt. Codex fant Van Hecke → O'Nien (539, SUN, 3,9; bank 1,3):
   243,19 / 279,85 mot Jacquet 243,18 / 279,74 (blanding +0,06). Den manglet paret skadetest, så Claude kjørte hele motoren med O'Nien som
   ekstra alternativ (`claude/onien_skadesim/`, samme inndata; spillerpoengene er byte-like med `motor/spillerpoeng.csv`; A, B og P gir
   samme tall som hovedkjøringen). Paret mot rull: O'Nien +0,21 / +0,80 (1 %) og +0,03 / +0,68 (2 %); Jacquet +0,26 / +0,57 og +0,18 / +0,37.
   O'Nien har høyest blanding blant planene som ikke er dårligere enn rull, i den deterministiske tabellen og ved begge skaderater.
3. **Isak → N. Jackson (søkets B, høyest blanding).** Poengsettene er uenige: −1,80 / +3,26 mot Jacquet, −1,81 / +3,15 mot O'Nien.
   Blandingsfordelen mot O'Nien er 0,67 (deterministisk), 0,58 (1 %) og 0,53 (2 %), under S = 1,0. Regelen velger R.
4. **Skjevhetene.** Codex' etterregning med de tydelige codex-skjevhetene (MID < 5,0 +0,47, MID 5,0–7,4 +0,36, FWD 5,0–7,4 +0,62) gjør
   B bedre enn Jacquet i begge sett (+0,85 / +3,26). Claude bruker ikke dette til å overstyre regelen: utslaget kommer av at N. Jackson får
   +0,62 per kamp mens Isak (FWD 7,5–9,9) står uten korreksjon, men Isaks klasse har skjevhet +0,04 med SE 1,01 (n = 16), så den relative
   skjevheten mellom de to klassene er ikke kjent. FWD 5,0–7,4 ble tydelig først denne uken. Det står som usikkerhet i `beslutning.md`.
5. **Kaptein og vise.** Haaland er klar kaptein (ekstrakopi 7,49 i blanding mot 6,23 for nest beste par). Vise: De Cuyper og Groß er
   nesten like (0,0008 i De Cuypers favør; Groß 0,009 foran med skjevheten for MID 5,0–7,4). Som i R15 følger vi den uendrede modellen: De Cuyper.
6. **Ødegaard-regelen.** Codex testet Ødegaard → Dewsbury-Hall, Gomez og Rayan: alle dårligere enn rull i begge sett. Ingen grunn til å selge.
7. **Elleveren.** Motoren velger ellever og benk med eksakte autobytter. I O'Nien-planen står O'Nien (p_start 0,79) i elleveren med
   Justin og Barry først på benken; en enkel blandingsmaksimering uten autobytter ville ha spilt Barry (prognosefilens `elleve_blanding_R16_maks`).
   Motorens oppsett gjelder.

## Hva endret seg fra Claudes forslag

Claudes forslag (Van Hecke → Jacquet, skrevet før motortallene) består som ikke dårligere enn rull, men O'Nien slår det med 0,06–0,09 i
blandingen og blir R etter regelen. Forskjellen er langt under søkestøyen, og O'Nien-planens fordel ligger i et senere bytte (Justin →
Muharemović i R17 med pengene som frigjøres). Med fast ellever uten senere bytter er Jacquet bedre (+4,44 / +2,63 over R16–R19 i
`prognose/prognose_R16.json`). Vi følger regelen, slik R15-kritikken ba om (Verbruggen-reserven), og oppgir Jacquet som likeverdig alternativ.
