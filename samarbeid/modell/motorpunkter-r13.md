# Motorpunktene fra R13 (`samarbeid/gw13/oppgaver.md`), 1. desember 2026

Tre punkter Codex fant i R13-analysen, til retting etter fristen på egen gren. Skrevet av Claude i økten som bygget Free Hit nå
(grenen `claude/xenodochial-swartz-6de304`). Regelen er at tall for gyldige planer ikke endres uten forhåndsregistrering her.

## 1. Lagstyrken bruker bare `finished`-kamper: ikke endret

`poeng.lagstyrke` hopper over kamper som bare er `finished_provisional`, mens spillerdataene (`bootstrap.json` og repoets
`player_matches.csv`) tar dem med. I R13 gjaldt det alle ti R12-kampene; i gw10 og gw11 ingen.

Men repoets egen kjede gjør det samme: `src/team_strength.py`, `src/expected_points.py` og `src/minutes.py` bruker bare
`finished`. Å ta med foreløpige kamper i motoren gjør `codex`-settet internt konsistent, men skiller det fra `repo_hybrid`, og
endrer tallene i uker som R13 (én kamp av 12–13 per lag, krympet med 7 kamper). Det er et modellvalg, ikke en åpenbar feil.

**Forslag (Simen velger):** (a) en regel i rutinen om å vente på at forrige runde er `finished` når det går (i R13 kom det
18:57 UTC), eller (b) en forhåndsregistrert endring i `lagstyrke` (også `finished_provisional`), med gw10 og gw11 som uendret
fasit og effekten på gw13 rapportert. R14-analysen torsdag/fredag kan treffe foreløpige R13-kamper (midtukerunde).

## 2. Kjøpsuniversets grense for tvilsomme spillere: ikke endret

Kjøpsuniverset krever `p_start ≥ 0,35` for status `d` og ellers 0,5 (gw10-regelen). Rutinens kontroll i steg 4 sier p_start ≥ 0,5
for benkespillere, og Yirenkyi (0,43, `d`) var med i R13. Å heve grensen endrer kandidatene og byttepolitikken, altså tallene for
gyldige planer, og trolig gw10-fasiten (README: da må fasiten byttes til en ny frossen uke).

**Forslag:** behold kontrollen i rutinen (Claude og Codex sjekker spillerne som faktisk kjøpes), eller forhåndsregistrer 0,5 for
alle med en måling på gw09–gw13 før det tas i bruk.

## 3. Ødegaard-regelen i senere bytter: valgfri `behold` i oppsettet

Regelen (fra 19. november, `gw11/beslutning.md`): Ødegaard selges bare når beste plan som selger ham, er mer enn ca. 3 poeng bedre
i begge poengsett enn beste plan som beholder ham. Byttepolitikken i motoren kjente ikke regelen, så en plan som beholder ham nå,
kunne selge ham senere (C-banen i R13 i R14; Free Hit nå-banen i R14-framskrivingen i R15). Da blir planene som «beholder» ham,
for gode.

**Løst med valgfri `behold`** i `oppsett.json`, f.eks. `"behold": [15]`: byttepolitikken selger ikke disse spillerne i senere
runder så lenge de er tilgjengelige. Søket og Claudes egne alternativer kan fortsatt selge dem nå, så regelen kan prøves som før:
beste plan som selger ham nå, mot beste plan som beholder ham (nå og senere). Free Hit-lag kan stå over ham (det er midlertidig),
og i en skadeverden kan han selges når han er ute. Uten `behold` er alle tall som før (gw10-fasiten består); fire tester i
`samarbeid/motor/tester/test_behold.py` (to av dem feiler når vernet fjernes, én når unntaket for skader fjernes).

Demonstrasjon på R14-framskrivingen (`fh-naa/c-r14-behold-odegaard/`): med `"behold": [15]` faller Free Hit nå fra
368,16 / 411,78 til 366,19 / 409,09 og rull fra 366,12 / 409,94 til 365,78 / 408,98, fordi begge banene ellers solgte Ødegaard i
R15. Om `behold` skal brukes i ukeanalysen, er et valg for R14-analysen; det står ikke i `RUTINE.md`.
