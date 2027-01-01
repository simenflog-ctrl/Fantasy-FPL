# Beslutning runde 19 (2026/27)

Lag 7089878. Frist **fredag 1. jan 2027 18:30 UTC (19:30 norsk tid)**. Skrevet av Claude 2027-01-01 09:54 UTC. Startet automatisk; Simen har ikke gitt opplysninger.
Tallpar er codex / repo_hybrid, blanding 50/50. **Codex deltok ikke:** `gpt-6-astra` ble avvist to ganger («model is not supported»). Tallene er
bare kontrollert av Claude.

## Handling nå

**Rudoni → Szoboszlai.** Ett gratisbytte, ingen poengtrekk. Spar det andre.

| | |
|---|---|
| Ut | Rudoni (COV), salgspris 4,9 |
| Inn | Szoboszlai (LIV, id 368), 6,9, status a |
| Gratisbytter | 2 nå (beregnet), 2 i R20 |
| Bank | 3,9 + 4,9 − 6,9 = **1,9** |
| Ellever (3–5–2) | **Trafford**; Gabriel, De Cuyper, Silva; Ødegaard, Groß, Szoboszlai, Barnes, Gibbs-White; Calvert-Lewin, Haaland |
| Kaptein / vise | **Haaland** / Gibbs-White |
| Benk | Tzolakis (keeper); 1 Justin, 2 O'Nien, 3 Barry |

**Når:** når som helst før fristen. Ingen prisjustering før den.

## Hvorfor

| Plan mot rull | R19 | Blanding R19 | Fast tropp, repo-xP R20–R21 | R20–R24 |
|---|---|---|---|---|
| **Rudoni → Szoboszlai (valgt, 1 bytte)** | +0,80 / +1,31 | **+1,05** | +3,0 | +5,4 |
| Barry, Barnes → Thiago, Szoboszlai (X, 2 bytter) | +1,18 / +1,86 | +1,52 | +0,3 | +1,9 |
| Barry → Isak | +1,64 / +0,92 | +1,28 | +0,9 | +1,6 |
| Barry, Rudoni → N. Jackson, Szoboszlai (2 bytter) | +0,82 / +1,51 | +1,17 | +4,6 | +11,5 |
| Barry → Thiago (Claudes forslag før motoren) | +0,88 / +0,84 | +0,86 | – | – |

Kilder: `claude/utvidet/alternativer_felles.csv` (R19) og `claude/kontroll_sok.csv` (R20–R24).

- **Avvik fra beslutningsregelen.** Regelen gir X (høyest blanding; begge poengsett er enige). Claude velger den bort. Motoren ser bare R19 og
  gir ingen verdi til det sparte gratisbyttet eller til spillerne etterpå. X bruker begge byttene og selger Barnes. **Forventningstap i R19: 0,47.**
- **Fordelen til X ligger i benken.** Med fast ellever og uten autobytter er den valgte planen bedre enn X i begge poengsett i R19
  (+0,28 / +0,09, `prognose/prognose_R19.json`).
- **Hvorfor ikke N. Jackson nå:** han gir bare +0,12 i R19. Byttet Barry → N. Jackson kan tas i R20 (1,9 + 5,6 = 7,5 mot pris 7,0), når det er
  klart om Wildcard skal brukes og hvordan det står til med Barry.
- **Kaptein:** Haaland 5,55 / 7,48 mot Gibbs-White 5,49 / 7,38. Nesten likt i modellen. Repo_hybrid har overvurdert midtbanespillere til
  7,5–9,9 med 1,03 per kamp (ti runder), og det taler for Haaland.
- **Ødegaard** beholdes (regelen). **Wildcard** er ikke tilgjengelig før R20.

## Plan videre (foreløpig)

| Runde (frist UTC) | Handling | Kaptein |
|---|---|---|
| R19 (1. jan 18:30) | Rudoni → Szoboszlai | Haaland |
| R20 (5. jan 18:00) | Barry → N. Jackson er første kandidat. Nytt chipsett: WC, FH, BB, TC må regnes | Haaland |
| R21–R26 | Ikke regnet. Avhenger av Wildcard | – |

## Forventning
R19: **63,10 / 73,34** (rull 62,30 / 72,04) **[modell, med autobytter]**. Ett poengs fordel er på nivå med støyen i modellen.

## Usikkerheter
- **R20–R24 bygger på bare ett poengsett** og på fast tropp uten bytter. Brukes Wildcard i R20, faller fordelen etter R19 bort for alle planene.
- **Szoboszlai** er ventet som høyreback, og Liverpool spilte 30. des **[nyhet]**. Han tar straffer og har 10 og 11 poeng i de to siste **[API]**.
- **Haaland** har fått faktor 0,95 for hvilerisiko **[antakelse]**.
- **Thiago er trolig undervurdert:** han var ute R11–R13. Med full spilletid er X +1,90 i R19, 0,85 over den valgte planen.
- Ingen skadesimulering: den rammer først fra runde to, og horisonten er én runde.

## Før fristen
1. Sjekk at appen viser 2 gratisbytter. Viser den 1, er handlingen den samme.
2. **Szoboszlai skadet eller meldt hvilt:** bruk Rudoni → Wirtz (366, 8,1; bank 0,7), +0,81 i R19.
3. **Haaland meldt ute:** Gibbs-White kaptein, Groß vise, Haaland på benken, Justin inn.

## Hvem gjorde hva
Claude gjorde alt: data, nyheter, motorkjøringer, søk i 47 892 enkeltbytter og par, og beslutning. Codex var utilgjengelig.
