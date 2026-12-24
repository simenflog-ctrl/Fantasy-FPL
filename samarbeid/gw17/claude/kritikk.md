# Claudes kontroll og kritikk runde 17

Skrevet 24. des ca. 07:30 UTC, etter hovedkjøringen, tilleggskjøringene og Codex' oppdrag 1 (kontroll og kritikk samlet).

1. **Motoren:** `motor/kontroll.json` status OK, gjenregningsavvik 0,0. Codex leste filen mens hovedkjøringen pågikk og så derfor
   «OK (bare poeng)» i punkt 1; det er ikke et avvik. Codex gjenregnet A og X (største avvik 0,000002) og hashene.
2. **Søket:** tabellen manglet flere trygge bytter. Claude la til tre, og Codex prøvde 689 enkeltbytter: ingen bedre trygg plan enn
   Justin → Branthwaite (deterministisk) og O'Nien → Thomas (skadetest).
3. **Hvor kommer gevinsten fra?** Spissbyttet alene gir −0,43 / +1,80 (blanding +0,69). Resten av +1,67 kommer av pengene: Gibbs-White →
   B.Fernandes i R18 og tilbake i R19. Den delen er usikker og må vurderes på nytt i R18.
4. **Regelen er splittet** med Claudes hvileantakelse: X−R er 1,15 deterministisk (X), 1,04 ved 1 % (X) og 0,97 ved 2 % (R = Thomas), mot
   S = 1,0. Uten Haaland-hvile 0,62 / 0,59 / 0,59 (R). Codex' intervaller ved 1 % og 2 % krysser terskelen.
5. **Uenighet:** Codex anbefaler Thomas av robusthet. Claude velger X:
   - hvileantakelsen ble skrevet før motortallene, og med den gir to av tre mål X; den endres ikke etterpå for å snu valget
   - X har høyest blanding i alle fire hvilescenarioene og ved begge skaderater, så valget av Thomas koster forventning uansett
   - Thomas ville stått på benken, og verdien (+0,5, eller +0,1–0,3 med skadetest) er støy; O'Nien-plassen kan rettes med Wildcard fra R20
   - de kjente codex-skjevhetene trekker mot X (Codex' etterregning: +1,2 / +1,2 mot rull). Uttalt følsomhet, ikke avgjørende
   Motargument: codex-settet sier −0,6 til −0,9 mot rull, og horisonten er bare tre runder.
6. **Kaptein:** Haaland med 12 % fravær (modell) leder Gibbs-White med 0,92 / 1,58. Et kort innhopp er den dårligste utgangen og er ikke
   modellert særskilt.
