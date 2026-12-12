"""
Lagnavn fra fire kilder til én felles kode (FPLs tre bokstaver).

FPL, vaastavs historikk, football-data.co.uk og Norsk Tipping skriver lagnavnene
ulikt («Spurs», «Tottenham», «Tottenham Hotspur»). Alt kobles derfor på koden,
aldri på navnet eller på FPLs lag-ID, som endres hver sesong.

Et ukjent navn gir feil med vilje: et nytt opprykkslag skal legges inn her,
ikke stille falle ut av målingen.
"""

from __future__ import annotations

import re

ALIAS = {
    "ARS": ["arsenal"],
    "AVL": ["aston villa", "villa"],
    "BOU": ["bournemouth", "afc bournemouth"],
    "BRE": ["brentford"],
    "BHA": ["brighton", "brighton and hove albion", "brighton hove albion"],
    "BUR": ["burnley"],
    "CHE": ["chelsea"],
    "COV": ["coventry", "coventry city"],
    "CRY": ["crystal palace"],
    "EVE": ["everton"],
    "FUL": ["fulham"],
    "HUL": ["hull", "hull city"],
    "IPS": ["ipswich", "ipswich town"],
    "LEE": ["leeds", "leeds united"],
    "LEI": ["leicester", "leicester city"],
    "LIV": ["liverpool"],
    "LUT": ["luton", "luton town"],
    "MCI": ["man city", "manchester city"],
    "MUN": ["man utd", "man united", "manchester united", "manchester utd"],
    "NEW": ["newcastle", "newcastle united", "newcastle utd"],
    "NFO": ["nottm forest", "nottingham forest", "nottingham"],
    "SHU": ["sheffield utd", "sheffield united"],
    "SOU": ["southampton"],
    "SUN": ["sunderland"],
    "TOT": ["spurs", "tottenham", "tottenham hotspur"],
    "WHU": ["west ham", "west ham united"],
    "WOL": ["wolves", "wolverhampton", "wolverhampton wanderers"],
}

_OPPSLAG = {alias: kode for kode, navn in ALIAS.items() for alias in navn}


def _normaliser(navn: str) -> str:
    s = navn.lower().replace("&", " and ")
    s = re.sub(r"['’.]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def kode(navn: str) -> str:
    """Lagnavn fra hvilken som helst av kildene → FPL-kode, f.eks. «Spurs» → «TOT»."""
    n = _normaliser(navn)
    if n.upper() in ALIAS:          # allerede en kode
        return n.upper()
    if n not in _OPPSLAG:
        raise KeyError(f"ukjent lagnavn: {navn!r} — legg det inn i kampprognose/lagnavn.py")
    return _OPPSLAG[n]
