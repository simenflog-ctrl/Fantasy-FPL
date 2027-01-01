# Framdrift: Wildcard og Triple Captain i ukemotoren

Oppdatert fredag 1. januar 2027 kl. 18:10 norsk tid. Gren `wc-tc-r20`. **Ferdig bygget og testet; venter på Simens ja til fletting**, som
trengs før mandag 4. januar kl. 07:30. Ingenting er flettet til `main`.

| Hva | Resultat |
|---|---|
| Hele testsettet med `--langsom` | 151 av 151 (299 s) |
| Oppsett uten WC og TC mot motoren fra `main` | byte-likt i fire kjøringer |
| 16 bevisste feil | alle fanget |
| R20-prøvekjøring, ti alternativer, 2 x 200 skadeverdener | 894 s, status OK |
| Uavhengig regnskap av prøvekjøringen | ti planer og 18 chipdatoer, største avvik 0,00001 |
| Codex' wildcardtall fra R9 | gjenskapt |
| Codex-kontroll | **ikke gjort** (`gpt-6-astra` avvist 1. januar kl. 17:26) |

## Neste steg

1. Simens ja, deretter fletting i hovedmappen (kommandoene står nederst i `rapport.md`).
2. Send `samarbeid/modell/codex/oppdrag-wc-tc.md` til Codex når modellen virker igjen. Finner Codex feil før R20-fristen, gjelder regelen i
   `RUTINE.md`: motoren rettes ikke midt i en runde.
