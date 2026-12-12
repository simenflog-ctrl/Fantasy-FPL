# Kampprognose: Premier League mot oddsen til Norsk Tipping

Predikerer utfall (H/U/B) og resultat i Premier League-kamper og måler
treffsikkerheten mot oddsen til Norsk Tipping, runde for runde.

Modulen har ingen egen lagstyrkemodell. Den leser de forventede målene FPL-motoren
allerede regner ut hver gang dataene oppdateres (`data/derived/fixture_projections.csv`,
M1 i `src/team_strength.py`), og legger bare på det siste steget. Den endrer ingen
FPL-filer.

## Slik kjøres det

```bash
python kampprognose/kamp.py uke           # ukerutinen: evaluer alt spilt + prognose for neste runde
python kampprognose/kamp.py prognose      # før runden: henter NT-odds og lager prognosen
python kampprognose/kamp.py evaluer       # etter runden: fasit mot modell og NT
python kampprognose/kamp.py backtest      # historisk test og ny kalibrering (ca. 20 s)
python -m pytest kampprognose/tester -q   # 35 tester
```

`prognose` bruker neste runde fra `data/meta.json`; `--gw N` velger en annen. Den
kan kjøres flere ganger: kamper som har startet beholder prognosen og oddsen fra før
avspark, så det er alltid den som måles. En kamp som har startet uten prognose tas
aldri med i ettertid. `evaluer` trenger oppdaterte FPL-data (GitHub Actions henter
mandag, torsdag og lørdag kl. 06 UTC).

### I ukerutinen

`uke` er steg 7 i `samarbeid/RUTINE.md`. Den kjøres helt til slutt i FPL-analysen, etter
at beslutningen er committet og pushet, og committes for seg («kampprognose: runde NN»).
Den kan derfor ikke påvirke FPL-laget:

- Den skriver bare i `kampprognose/` og leser FPL-dataene uten å endre dem.
- Den bruker ikke Codex.
- Den feiler aldri hardt. Problemer, for eksempel at Norsk Tipping ikke svarer, står som
  `ADVARSEL` i oppsummeringslinjen `KAMPPROGNOSE: …`, og modellprognosen lages likevel.

Resultatet havner i `runder/gwNN/prognose.md` og `evaluering.md`. Den samlede loggen
over alle kamper ligger i `logg.csv`.

## Metode

1. **Forventede mål** λ_h og λ_b fra FPL-motoren (xG-basert lagstyrke med krymping mot
   fjoråret).
2. **Resultatmatrise**: Poisson(k·λ_h) × Poisson(k·λ_b) med Dixon-Coles-korreksjon ρ for
   0-0, 1-0, 0-1 og 1-1. k = 1,013 og ρ = −0,071 er kalibrert på 1 140 kamper fra
   2023-24 til 2025-26 (`kalibrering.json`).
3. **Tips**: H/U/B med høyest sannsynlighet, og to resultattips:
   - **resultat**: det mest sannsynlige enkeltresultatet (oftest 1-1)
   - **stilling**: det mest sannsynlige resultatet innenfor tipset utfall, så det passer med
     H/U/B-tipset (for eksempel 2-1 når tipset er H)
4. **Norsk Tipping**: HUB-oddsen og markedet «Korrekt resultat» hentes fra den offentlige
   tjenesten som oddsen-siden bruker (`nt.py`). Marginen (ca. 7 % på HUB) fjernes
   proporsjonalt. NTs resultat er laveste odds i «Korrekt resultat», og NTs stilling er
   laveste odds innenfor NT-favoritten. Mangler markedet for en kamp, avledes begge fra
   HUB-oddsen (merket * i prognosen).
   «Logloss resultat» måles på NTs inndeling: resultatene NT lister, pluss «annet
   resultat». Da sammenlignes modell og NT på samme grunnlag.

### Målinger

| Mål | Hva det sier |
|---|---|
| Riktig H/U/B | Andel kamper der tipset utfall slo til |
| Riktig resultat | Andel kamper der det mest sannsynlige resultatet slo til |
| Riktig stilling | Andel kamper der stillingen som passer med tipset, slo til |
| Logloss, RPS | Hvor gode sannsynlighetene er. Lavere er bedre. RPS er standardmålet for fotball |

Treffprosent alene sier lite: favoritten vinner ofte uansett, og uavgjort er nesten
aldri det mest sannsynlige utfallet. Logloss og RPS avgjør om modellen faktisk er bedre
enn oddsen.

## Backtest (12.12.2026)

Walk-forward: hver runde er predikert med lagstyrke trent bare på tidligere runder.
Historiske odds fra Norsk Tipping finnes ikke, så snittoddsen fra football-data.co.uk
er brukt som marked bakover i tid. Fullstendig tabell: `backtest/resultat.md`.

| Utvalg | Kilde | Kamper | Riktig H/U/B | Logloss | RPS | Riktig resultat | Riktig stilling |
|---|---|---|---|---|---|---|---|
| 2023-24 til 2026-27 | Modell | 1 280 | 52,4 % | 0,988 | 0,2013 | 12,1 % | 9,7 % |
| | Marked før runden | 1 280 | 53,4 % | 0,974 | 0,1970 | 12,0 % | 9,2 % |
| 2026-27, GW1–14 (utenfor kalibreringen) | Modell | 140 | 45,7 % | 1,035 | 0,2039 | 11,4 % | 10,0 % |
| | Marked før runden | 140 | 46,4 % | 1,043 | 0,2091 | 15,0 % | 7,9 % |

For markedet er resultat og stilling bakover i tid avledet fra H/U/B-oddsen.

Over fire sesonger ligger modellen litt bak markedet. Det er ventet: den ser bare
xG-basert lagstyrke, mens oddsen også tar med skader, lagoppstillinger, rotasjon og
motivasjon. I år har modellen vært litt bedre på sannsynlighetene, men 140 kamper er
for lite til å si at den slår markedet. Det avgjøres av loggen mot Norsk Tipping over
mange runder.

### To resultattips: resultat og stilling

I jevne kamper med normal målforventning er 1-1 den enkeltcellen i resultatmatrisen
som har høyest sannsynlighet. Det gjelder også når ett av lagene er favoritt til å
vinne. Derfor blir **resultat** ofte 1-1, og det gir flest treff: 12,1 % i backtesten.
**Stilling** passer med H/U/B-tipset, for eksempel 2-1 når tipset er H. Den er lettere å
lese, men traff sjeldnere: 9,7 %. Begge lagres og måles hver runde, for både modellen
og NT.

## Begrensninger og neste steg

- Bakover i tid finnes ingen resultatodds. Backtestens «Marked før runden» for riktig
  resultat er derfor avledet fra HUB-oddsen. Fra runde 15 i 2026-27 brukes NTs eget
  marked for riktig resultat.
- Modellen vet ikke om skader eller lagoppstillinger. Det er her markedet har størst
  forsprang.
- Dette er en måling av modellen, ikke spilleråd. Modulen plasserer ingen spill og
  logger ikke inn noe sted.

## Filer

```
kamp.py              kommandoene prognose, evaluer, odds og backtest
modell.py            resultatmatrise, H/U/B, implisitte λ fra odds, kalibrering
maal.py              treff, logloss, RPS, Brier
nt.py                henting og tolkning av oddsen til Norsk Tipping
kamphistorikk.py     historiske kamper (vaastav), walk-forward, markedsodds (football-data)
lagnavn.py           lagnavn fra alle kildene til FPL-kode
kalibrering.json     k og ρ fra siste backtest
data/nt/             odds-uttrekk fra NT: odds.csv (HUB), korrekt_resultat.csv og rå svar (raa/)
data/marked/         markedsodds fra football-data.co.uk, én fil per sesong
backtest/            resultat.md, oppsummering.csv, backtest.csv.gz (per kamp)
runder/gwNN/         prognose.csv/.md og evaluering.md per runde
logg.csv             alle evaluerte kamper, modell og NT side om side
```
