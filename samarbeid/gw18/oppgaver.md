# Oppgaver og logg runde 18

- [x] Steg 0–2: data, grunnlag, evaluering av R17, kalibrering
- [x] Steg 3: forutsetninger, forslag, oppsett og motorkjøring, men **etter fristen**
- [ ] Steg 3–4: Codex fikk ikke oppdrag (fristen var ute)
- [ ] Steg 5: ingen beslutning og ingen frosset prognose (fristen var ute)
- [ ] Steg 7: kampprognosen er ikke kjørt; tre R18-kamper var alt i gang eller spilt
- [ ] Wildcard og Triple Captain i motoren før R20 (frist 5. jan 18:00 UTC), egen økt

## Logg (UTC)

- 28. des 09:14 start. 11:53 første datahenting. Agenten stoppet da maskinen gikk i dvale.
- 29. des 01:48 data hentet på nytt; botens filer (`8e79533`) komplette.
- 29. des 18:00 **fristen passerte mens maskinen sov**. 19:11 motoren startet. Hovedkjøringen tok 7 513 s på klokken.
- 29. des 22:39 oppdaget at fristen var ute.

## Lærdom

- Claude sjekket ikke klokken ofte nok og stolte på antatt tid. Klokken bør sjekkes ved hvert steg.
- Dvale på batteri stanser arbeidet; `caffeinate` holdt ikke maskinen våken. Maskinen må stå på strøm med lokket oppe i analysevinduet.
- Forslag til rutinen: lever en foreløpig anbefaling tidlig, før Codex og skadetest, så det alltid finnes noe før fristen.
