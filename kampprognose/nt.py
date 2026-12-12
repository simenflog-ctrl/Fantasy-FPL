"""
Odds fra Norsk Tipping (Oddsen), Premier League, markedet HUB (hjemme/uavgjort/borte).

Kilden er den samme offentlige tjenesten som oddsen.no-siden selv bruker. Ingen
innlogging, ingen konto, ingen spill: vi leser bare oddsen som er publisert.

Prisene kommer som brøkodds (`currentpriceup` / `currentpricedown`). Desimalodds
er 1 + up/down, slik Norsk Tipping viser dem: 5/2 → 3,50.

Hvert uttrekk lagres to ganger:
    data/nt/raa/<tidspunkt>.json.gz   hele svaret, til etterkontroll
    data/nt/odds.csv                  én rad per kamp per uttrekk
Evalueringen bruker siste uttrekk før avspark for hver kamp.

Markedet «Korrekt resultat» ligger ikke i kampkupongen, bare på hver enkelt kamp.
Det hentes kamp for kamp og lagres som én rad per kamp i
data/nt/korrekt_resultat.csv, med oddsen som tekst («1-0:12.5;0-0:14.5;…;annet:20»),
alltid sett fra hjemmelaget.
"""

from __future__ import annotations

import gzip
import json
import re
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

from lagnavn import kode

HER = Path(__file__).resolve().parent
NT_DIR = HER / "data" / "nt"
ODDS_CSV = NT_DIR / "odds.csv"

URL = "https://www.norsk-tipping.no/sport/oddsen/sportsbook/services/content/get"
# «Main - England Premier League»: kampkupongen for Premier League.
PREMIER_LEAGUE = "89304.1"


def hent_raa(gruppe: str = PREMIER_LEAGUE) -> dict:
    body = {"contentId": {"type": "eventGroup", "id": gruppe},
            "clientContext": {"language": "NO"}}
    r = requests.post(URL, json=body, timeout=30,
                      headers={"User-Agent": "kampprognose (privat analyse)"})
    r.raise_for_status()
    return r.json()


def _desimal(sel: dict) -> float:
    return round(1.0 + int(sel["currentpriceup"]) / int(sel["currentpricedown"]), 4)


def tolk(raa: dict, hentet: str) -> pd.DataFrame:
    """Rått svar → én rad per kamp med HUB-odds. Kamper uten åpent HUB-marked hoppes over."""
    rader = []
    for ev in raa.get("data", {}).get("events", []):
        hub = [m for m in ev.get("markets", []) if m.get("name") == "HUB"]
        if not hub:
            continue
        sel = {s.get("hadvalue"): s for s in hub[0].get("selections", [])}
        if not {"H", "D", "A"} <= set(sel):
            continue
        avspark = pd.Timestamp(ev["tsstart"]).tz_convert("UTC")
        rader.append({
            "hentet": hentet,
            "nt_event": ev["idfoevent"],
            "avspark": avspark.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "hjemme": kode(ev["participantname_home"]),
            "borte": kode(ev["participantname_away"]),
            "hjemme_navn": ev["participantname_home"],
            "borte_navn": ev["participantname_away"],
            "odds_h": _desimal(sel["H"]),
            "odds_u": _desimal(sel["D"]),
            "odds_b": _desimal(sel["A"]),
            "aapent": bool(hub[0].get("istradable", True)),
        })
    return pd.DataFrame(rader)


def hent_og_lagre() -> pd.DataFrame:
    hentet = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    raa = hent_raa()
    (NT_DIR / "raa").mkdir(parents=True, exist_ok=True)
    fil = NT_DIR / "raa" / (hentet.replace(":", "").replace("-", "") + ".json.gz")
    with gzip.open(fil, "wt", encoding="utf-8") as f:
        json.dump(raa, f, ensure_ascii=False)

    rader = tolk(raa, hentet)
    if not rader.empty:
        ny = not ODDS_CSV.exists()
        rader.to_csv(ODDS_CSV, mode="a", header=ny, index=False)
    print(f"  Norsk Tipping: {len(rader)} PL-kamper med HUB-odds, lagret {fil.name}")
    return rader


def siste_for_avspark(odds: pd.DataFrame) -> pd.DataFrame:
    """Per kamp: siste uttrekk som ble hentet før avspark (det som gjaldt da kampen startet)."""
    if odds.empty:
        return odds
    o = odds[odds.hentet < odds.avspark]
    return (o.sort_values("hentet")
             .groupby(["hjemme", "borte"], as_index=False).tail(1)
             .reset_index(drop=True))


KORREKT_CSV = NT_DIR / "korrekt_resultat.csv"
_RESULTAT = re.compile(r"(\d+)\s*-\s*(\d+)\s*$")


def hent_kamp(nt_event: str) -> dict:
    body = {"contentId": {"type": "event", "id": nt_event},
            "clientContext": {"language": "NO"}}
    r = requests.post(URL, json=body, timeout=30,
                      headers={"User-Agent": "kampprognose (privat analyse)"})
    r.raise_for_status()
    return r.json().get("data", {})


def tolk_korrekt(kamp: dict) -> dict:
    """
    «Korrekt resultat» → {"2-1": odds, …, "annet": odds}, sett fra hjemmelaget.

    Valgene heter «Newcastle United 2 - 0»: vinnerens mål først, og `hadvalue`
    sier hvem som vinner (H/D/A). «Annet resultat» samler alt som ikke er listet.
    """
    marked = [m for m in kamp.get("markets", []) if m.get("name") == "Korrekt resultat"]
    if not marked:
        return {}
    ut = {}
    for s in marked[0].get("selections", []):
        odds = _desimal(s)
        treff = _RESULTAT.search(s.get("name", ""))
        had = s.get("hadvalue")
        if not treff or had not in ("H", "D", "A"):
            ut["annet"] = odds
            continue
        a, b = int(treff.group(1)), int(treff.group(2))
        hoy, lav = max(a, b), min(a, b)
        h, bo = (hoy, lav) if had == "H" else ((lav, hoy) if had == "A" else (a, b))
        ut[f"{h}-{bo}"] = odds
    return ut


def til_tekst(odds: dict) -> str:
    return ";".join(f"{k}:{v:g}" for k, v in odds.items())


def fra_tekst(tekst) -> dict:
    if not isinstance(tekst, str) or not tekst:
        return {}
    return {k: float(v) for k, v in (del_.split(":") for del_ in tekst.split(";"))}


def korrekt_sannsynligheter(odds: dict) -> dict:
    """Odds → sannsynligheter med marginen fjernet proporsjonalt (summerer til 1)."""
    inv = {k: 1.0 / v for k, v in odds.items()}
    s = sum(inv.values())
    return {k: v / s for k, v in inv.items()}


def hent_korrekt_og_lagre(kamper: pd.DataFrame) -> pd.DataFrame:
    """kamper: nt_event, avspark, hjemme, borte. Henter «Korrekt resultat» for hver."""
    hentet = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    rader, raa = [], {}
    for _, k in kamper.iterrows():
        kamp = hent_kamp(k.nt_event)
        marked = [m for m in kamp.get("markets", []) if m.get("name") == "Korrekt resultat"]
        odds = tolk_korrekt(kamp)
        if not odds:
            continue
        raa[k.nt_event] = marked[0]
        rader.append({"hentet": hentet, "nt_event": k.nt_event, "avspark": k.avspark,
                      "hjemme": k.hjemme, "borte": k.borte, "odds": til_tekst(odds)})
    df = pd.DataFrame(rader)
    if not df.empty:
        (NT_DIR / "raa").mkdir(parents=True, exist_ok=True)
        fil = NT_DIR / "raa" / (hentet.replace(":", "").replace("-", "") + "_korrekt.json.gz")
        with gzip.open(fil, "wt", encoding="utf-8") as f:
            json.dump(raa, f, ensure_ascii=False)
        df.to_csv(KORREKT_CSV, mode="a", header=not KORREKT_CSV.exists(), index=False)
    print(f"  Norsk Tipping: «Korrekt resultat» for {len(df)} av {len(kamper)} kamper")
    return df


def les_korrekt() -> pd.DataFrame:
    if not KORREKT_CSV.exists():
        return pd.DataFrame(columns=["hentet", "nt_event", "avspark", "hjemme", "borte", "odds"])
    return pd.read_csv(KORREKT_CSV)


def les_odds() -> pd.DataFrame:
    if not ODDS_CSV.exists():
        return pd.DataFrame(columns=["hentet", "nt_event", "avspark", "hjemme", "borte",
                                     "odds_h", "odds_u", "odds_b"])
    return pd.read_csv(ODDS_CSV)


if __name__ == "__main__":
    print(hent_og_lagre().to_string(index=False))
