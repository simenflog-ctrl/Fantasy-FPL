# Claudes kritikk runde 13 (av motorens tall og Codex' kontroll)

Skrevet 2026-11-30 ca. 12:20 UTC. Grunnlag: motorens første kjøring (Codex, `fh_start` 15, ferdig 12:09 UTC), Codex' kontroll
(`codex/kontroll.md`, avbrutt ca. 11:08 UTC da Codex nådde bruksgrensen) og Claudes nye motorkjøring med `fh_start` 18.
Tallpar er codex / repo_hybrid over R13–R19, mot A (spare), med felles FH18, hvis ikke annet står. Alle er modellresultater.

## 1. Ny motorkjøring med fh_start 18 (rutinen, steg 4)

Rutenettet i første kjøring valgte FH18, ikke `fh_start` 15. Codex kjørte derfor motoren med `fh_start` 18 i `codex/fh18_egne/`
(uten skadesimulering) og en kortliste med skadesimulering i `codex/kortliste_skadesim/`. For å ha én offisiell tabell til
beslutningsregelen har Claude kjørt motoren på nytt i `motor/` med `fh_start` 18 og Codex' alternativer lagt til i `motor/oppsett.json`
(`Codex_Barnes_Silva`, `Codex_Enkel_GW`, `Codex_Barnes`, `Selg_Odegaard`). Første kjøring er kopiert uendret til `claude/motor_fh15/`
(Codex' rapport viser til den som «hovedkjøringen»). Logg: `claude/motorkjoring_fh18.log`.

- Ett forsøk stoppet med «Ikke råd til byttene»: Claude hadde lagt inn Bogle → Silva alene, som koster 0,2 mer enn banken
  (0,1 + 4,8 − 5,1). Det var en feil i Claudes oppsett, ikke i motoren. Alternativet er fjernet. **Silva kan bare kjøpes sammen med
  Mbeumo-salget**; Barnes/Silva er altså én pakke.
- Søket velger nå selv C = Bogle, Mbeumo → Barnes, Silva (blanding 455,22). Tallene for felles planer er identiske med Codex'
  `fh18_egne` (C 428,85 / 481,59; Codex_Enkel_GW 426,56 / 480,08).

**Paret skadesimulering i den nye kjøringen** (`motor/parvise.csv`, `motor/skadesim.csv`; 200 verdener, nye fravær fra R14; ferdig
12:25 UTC, status OK, 700 s): C mot A **+2,70 / +3,32** ved 1 % (blanding +3,01, C bedre enn A i 99 % av verdenene) og **+2,50 / +2,82** ved 2 %
(+2,66, 94,5 %). Selg_Odegaard er like god: +2,40 / +3,54 og +2,25 / +3,13 (blanding 0,04 under C ved 1 % og 0,03 over ved 2 %).
Tallene er identiske med Codex' kortliste (`codex/kortliste_skadesim/`), som brukte samme frø.

## 2. Enig med Codex: Bogle, Mbeumo → Silva, Barnes

| Plan (felles FH18, 2 FT) | R13 | R13–R16 | R13–R19 | Blanding |
|---|---|---|---|---|
| C: Bogle, Mbeumo → Barnes, Silva | +1,86 / +1,76 | +2,84 / +3,55 | +2,86 / +4,00 | 455,22 |
| Selg_Odegaard: Ødegaard, Mbeumo → Barnes, Gibbs-White | +1,56 / +1,95 | +2,54 / +3,73 | +2,55 / +4,19 | 455,16 |
| B: Ødegaard → Barnes | +0,85 / +0,70 | +1,83 / +2,49 | +1,85 / +2,94 | 454,18 |
| Codex_Enkel_GW: Mbeumo → Gibbs-White | +0,81 / +1,40 | +0,54 / +2,04 | +0,56 / +2,49 | 453,32 |
| Codex_Barnes: Mbeumo → Barnes | +1,02 / +1,09 | +1,02 / +1,09 | +1,02 / +1,09 | 452,85 |
| Claude_P: Isak, Mbeumo → N.Jackson, Rogers | −0,38 / +1,96 | −2,67 / +4,48 | −4,39 / +4,11 | 451,65 |

Kilde: `motor/alternativer_felles.csv` (kjøringen med `fh_start` 18). Claudes eget forslag P er negativt i codex-settet i alle vinduer
og forkastes. Den grove kontrollen i `claude/forslag.md` brukte repoets rå xP uten minutter og codex-sett, som i gw12. Den var for
optimistisk for Isak-salget (Codex' punkt 3: Isaks lave rå repo-xP skyldes delvis lavere repo-minutter).

**Egen kontrollregning uten senere bytter** (Claude, enkel: fast tropp, beste lovlige ellever per runde og poengsett, kaptein = beste,
ingen autobytter; `motor/spillerpoeng.csv`). C mot A: R13 +1,48 / +1,17, R13–R14 +1,95 / +1,87, R13–R17 (før FH18) +2,41 / +2,43.
Positiv i begge poengsett i alle vinduer. Gevinsten avhenger derfor ikke av motorens senere bytter (Ødegaard-rundturen i C-banen:
Ødegaard → Gibbs-White R14 og tilbake R16, som Codex påpeker). Silva-delen bærer det meste etter R13. Barnes-delen er mest en
R13-gevinst mens Mbeumo har redusert spilletid.

## 3. Følsomhet for Claudes Mbeumo-antakelse

Antakelsen (R13 p_start 0,6 / 55 min, R14–R15 0,8 / 70 min) trekker mot salg. Motoren kjørt uten Mbeumo-radene
(`claude/sens_mbeumo_frisk/`, `claude/kjor_sens_mbeumo.py`; motorens egen grunntabell gir ham da 0,78 / 75 min hele horisonten):

- C (Bogle, Mbeumo → Barnes, Silva) mot A: **+2,42 / +3,64** (R13 +1,43 / +1,41). Fortsatt positiv i begge.
- Søkets C blir Ødegaard, Bogle → Barnes, Silva (455,26 mot 455,22): 0,04 bedre i blandingen, men selger Ødegaard. Ødegaard-regelen
  holder ham.

Anbefalingen tåler altså at overstyringen fjernes. (Codex, runde 2: det er ikke bevis for alle tenkelige scenarioer for en helt frisk Mbeumo; motorens grunntabell gir ham heller ikke full spilletid.)

## 4. Ødegaard-regelen

Salg bare ved mer enn ca. 3 poeng i begge poengsett mot beste plan som beholder ham. Selg_Odegaard mot C: −0,30 / +0,19.
D3 (tre bytter, Ødegaard ut) mot C med 3 FT: +0,56 / +0,89. Med Mbeumo frisk: Ødegaard, Bogle → Barnes, Silva mot C +0,04 i blandingen.
Ingen passerer. **Ødegaard beholdes.** Enig med Codex.

## 5. Bare ett gratisbytte: Mbeumo → Barnes, ikke Gibbs-White

Med 1 FT (`motor/ft_folsomhet.csv`) er Codex_Enkel_GW 426,56 / 480,08 (blanding 453,32) og Codex_Barnes 426,78 / 479,77 (453,27):
0,05 i blandingen, og poengsettene er uenige om rekkefølgen. To innvendinger mot Gibbs-White:

1. **Prognoseevalueringen:** hele fordelen til Gibbs-White ligger i repo-settet, og han (7,8) er i gruppen MID 7,5–9,9, som repo-settet
   tydelig overvurderer (−1,40 per spiller og runde, SE 0,43, fem runder) og codex også (−0,93, SE 0,44). Barnes (6,0) er i
   MID 5,0–7,4, som codex tydelig undervurderer (+0,44, SE 0,13). Med skjevhetene lagt additivt til spillerpoengene på motorens
   eierbaner (`claude/kalibreringsfolsomhet.py`, utdata i `.txt`; FT 2-banene) går Gibbs-White − Barnes fra −0,46 / +1,40 til
   **−1,94 / 0,00**: Barnes er da bedre i codex og like god i repo. C mot A blir +3,54 / +4,47 (fra +2,86 / +4,00), og
   Selg_Odegaard faller til +1,89 / +3,26. Brukt som uttalt antakelse, ikke som modellendring.
2. **Pris i natt (01:00 norsk tid):** netto overganger fra API-et 30. nov 12:12 UTC: Gibbs-White +137 000, Mbeumo −131 000, Barnes
   +108 000, Silva +4 800. Stiger Gibbs-White til 7,9 eller faller Mbeumo til 7,6, går Mbeumo → Gibbs-White ikke opp (salg 7,7 + bank 0,1
   = 7,8). Mbeumo → Barnes går opp uansett.

Planen i alle ukens baner kjøper Gibbs-White i R14 (A: Van Hecke, Mbeumo → Silva, Gibbs-White; C: Ødegaard → Gibbs-White). Skjevheten
over gjelder også der. Det endrer ikke R13-valget, men R14-planen bør leses med det forbeholdet.

## 6. Andre punkter

- **Kaptein Haaland, vise Tavernier.** Enig (`motor/kapteiner.csv`; Codex' følsomhetstest endrer ikke paret).
- **Ellever og benk i C** (`motor/planer.json`, felles C, R13): Tzolakis; Gabriel, Van Hecke, Silva; Tavernier, Groß, Rudoni, Barnes;
  Barry, Isak, Haaland. Benk: Trafford; Ødegaard, De Cuyper, Justin. Tzolakis (NFO hjemme, blanding 4,12) foran Trafford (MCI borte,
  3,13). Enig.
- **FH-dato:** R18 er planleggingsdato. For C-troppen foretrekker codex R14 svakt (428,94 mot 428,85) og repo R18 (481,59 mot 479,72).
  FH14 må vurderes på nytt før R14-fristen 5. des 11:00 UTC. C slår A også når A får sin egen beste FH (R14): +1,75 / +2,15.
- **Motorpunkter til etter fristen** (ingen endring nå; noteres i `oppgaver.md`): lagstyrken bruker bare kamper med `finished`
  (R1–R11), mens spillerdataene tar med R12 (`finished_provisional`); kjøpsuniverset slipper inn tvilsomme spillere med
  p_start 0,35–0,5 (Yirenkyi 0,43); byttepolitikken håndhever ikke Ødegaard-regelen i senere runder.
- **Nyheter:** ingen nye flagg i API-et mellom 07:42 og 12:12 UTC. Mbeumo: én omtale med uklar dato om taktisk benking
  (`claude/forutsetninger.md`).

## Spørsmål til Codex (oppdrag 2)

Se `codex/oppdrag-2.md`: kontroll av den nye kjøringen og den parede skadetesten, Claudes faste tropp-kontroll med motorens
eksakte autobytter, kalibreringsfølsomhet for byttevalget (ikke bare kapteinen), og valget ved 1 FT.

## Etter Codex' runde 2 (tillegg 30. nov ca. 20:20 UTC)

Codex (`codex/kontroll.md`, «Runde 2») bekreftet tallene og beregningene, gjenskapte den faste tropp-kontrollen med eksakte autobytter
(C mot A +3,40 / +3,60, felles lagvalg) og fant kalibreringsskriptet riktig regnet. Codex rettet tre ting i denne kritikken: «99 %»
gjelder mot A; Mbeumo-testen er ikke bevis for alle frisk-scenarioer; FT2-banen er ikke bevis for valget ved 1 FT (den riktige
FT1-kontrollen støtter Barnes enda tydeligere: −1,57 / −1,09 for Gibbs-White med skjevhetene). Ny innvending: med helt fast tropp til R17
er Mbeumo → Gibbs-White bedre enn C i blandingen (+1,77, bare i repo-settet). Den er vurdert i `beslutning.md`.
