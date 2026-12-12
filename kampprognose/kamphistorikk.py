"""
Historiske kamper og odds til backtesten.

Lagstyrken regnes ut med FPL-motorens egen estimator (`_fit` i
`src/team_strength.py`) og de samme innstillingene som i produksjon: xG som
data, krymping mot fjorårets rating (fjorårets mål, svak regularisering),
halveringstid 10 runder og hjemmefordel låst til fjorårets verdi. Da måler
backtesten den λ-en som `fixture_projections.csv` faktisk leverer hver uke.

WALK-FORWARD: kampene i runde t predikeres med en modell trent KUN på runde
1 til t−1. Ingen framtidsinformasjon lekker inn.

KILDER
    vaastav (GitHub)          xG per spiller per kamp, 2022-23 til 2025-26
    data/derived + data/raw   inneværende sesong, fra FPL-motorens egne filer
    football-data.co.uk       markedsodds (snitt av bookmakere, før runden og
                              ved avspark). Historiske odds fra Norsk Tipping
                              finnes ikke, så snittmarkedet er stedfortreder
                              bakover i tid; Norsk Tipping logges fra nå av.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import requests

from lagnavn import kode

HER = Path(__file__).resolve().parent
ROT = HER.parent
sys.path.insert(0, str(ROT / "src"))
from team_strength import _fit, HALF_LIFE_MATCHES, PRIOR_WEIGHT_MATCHES  # noqa: E402

CACHE = ROT / "data" / "cache" / "vaastav"
VAASTAV = ("https://raw.githubusercontent.com/vaastav/Fantasy-Premier-League/"
           "master/data/{sesong}/gws/merged_gw.csv")
MARKED_DIR = HER / "data" / "marked"
FOOTBALL_DATA = "https://www.football-data.co.uk/mmz4281/{kort}/E0.csv"

INNEVAERENDE = "2026-27"


def _kort(sesong: str) -> str:
    """'2023-24' → '2324'."""
    return sesong[2:4] + sesong[5:7]


def sesongkamper(sesong: str) -> pd.DataFrame:
    """
    Én rad per kamp fra vaastavs merged_gw.csv.

    Lagnavnet til en spiller som byttet klubb midt i sesongen kan være feil i
    eldre filer, så siden (hjemme/borte) avgjøres av flertallet av spillerne,
    og xG summeres per side, ikke per lagnavn.
    """
    fil = CACHE / sesong / "gws" / "merged_gw.csv"
    if not fil.exists():
        fil.parent.mkdir(parents=True, exist_ok=True)
        print(f"  laster ned vaastav {sesong}")
        r = requests.get(VAASTAV.format(sesong=sesong), timeout=120)
        r.raise_for_status()
        fil.write_bytes(r.content)
    d = pd.read_csv(fil, usecols=["team", "fixture", "GW", "was_home", "expected_goals",
                                  "team_h_score", "team_a_score", "kickoff_time"])
    side = (d.groupby(["fixture", "was_home"])
              .agg(lag=("team", lambda s: s.mode().iat[0]),
                   xg=("expected_goals", "sum"), gw=("GW", "min"),
                   avspark=("kickoff_time", "first"),
                   maal_h=("team_h_score", "first"), maal_b=("team_a_score", "first"))
              .reset_index())
    h = side[side.was_home]
    b = side[~side.was_home][["fixture", "lag", "xg"]]
    k = h.merge(b, on="fixture", suffixes=("_h", "_b"))
    return pd.DataFrame({
        "sesong": sesong, "fixture": k.fixture, "gw": k.gw.astype(int), "avspark": k.avspark,
        "hjemme": k.lag_h.map(kode), "borte": k.lag_b.map(kode),
        "xg_h": k.xg_h, "xg_b": k.xg_b,
        "maal_h": k.maal_h.astype(int), "maal_b": k.maal_b.astype(int),
    }).sort_values(["gw", "avspark"]).reset_index(drop=True)


def innevaerende_kamper() -> pd.DataFrame:
    """Ferdigspilte kamper denne sesongen, fra FPL-motorens egne filer."""
    tm = pd.read_csv(ROT / "data" / "derived" / "team_matches.csv")
    fx = pd.DataFrame(json.loads((ROT / "data" / "raw" / "fixtures.json").read_text()))
    bs = json.loads((ROT / "data" / "raw" / "bootstrap.json").read_text())
    kort = {t["id"]: t["short_name"] for t in bs["teams"]}
    fx = fx[(fx.finished == True) & fx.team_h_score.notna()]  # noqa: E712
    h = tm[tm.was_home][["fixture", "xg_for"]].rename(columns={"xg_for": "xg_h"})
    b = tm[~tm.was_home][["fixture", "xg_for"]].rename(columns={"xg_for": "xg_b"})
    k = fx.merge(h, left_on="id", right_on="fixture").merge(b, on="fixture")
    return pd.DataFrame({
        "sesong": INNEVAERENDE, "fixture": k.id, "gw": k.event.astype(int),
        "avspark": k.kickoff_time,
        "hjemme": k.team_h.map(kort).map(kode), "borte": k.team_a.map(kort).map(kode),
        "xg_h": k.xg_h, "xg_b": k.xg_b,
        "maal_h": k.team_h_score.astype(int), "maal_b": k.team_a_score.astype(int),
    }).sort_values(["gw", "avspark"]).reset_index(drop=True)


def prior_fra(forrige: pd.DataFrame, lag_naa: list) -> tuple:
    """
    Fjorårets rating på faktiske mål (380 kamper, svak regularisering), som i
    produksjonens `build_priors`. Opprykkslag får snittet av fjorårets tre
    svakeste lag.
    """
    lag = sorted(set(forrige.hjemme) | set(forrige.borte))
    idx = {t: i for i, t in enumerate(lag)}
    n = len(lag)
    att, dfn, home_adv, mu, _ = _fit(
        forrige.hjemme.map(idx).to_numpy(), forrige.borte.map(idx).to_numpy(),
        forrige.maal_h.to_numpy(float), forrige.maal_b.to_numpy(float),
        n, np.ones(len(forrige)), np.zeros(n), np.zeros(n), penalty=0.5)
    a, d = dict(zip(lag, att)), dict(zip(lag, dfn))
    svake = sorted(lag, key=lambda t: a[t] - d[t])[:3]
    fa, fd = np.mean([a[t] for t in svake]), np.mean([d[t] for t in svake])
    pa = {t: a.get(t, fa) for t in lag_naa}
    pd_ = {t: d.get(t, fd) for t in lag_naa}
    return pa, pd_, float(home_adv), float(mu)


def walk_forward(kamper: pd.DataFrame, prior: tuple) -> pd.DataFrame:
    """Legger til lam_h og lam_b: forventede mål fra en modell trent kun på tidligere runder."""
    pa_d, pd_d, home_adv, mu_prior = prior
    lag = sorted(set(kamper.hjemme) | set(kamper.borte))
    idx = {t: i for i, t in enumerate(lag)}
    n = len(lag)
    pa = np.array([pa_d[t] for t in lag])
    pdf = np.array([pd_d[t] for t in lag])
    ut = []
    for gw in sorted(kamper.gw.unique()):
        test = kamper[kamper.gw == gw].copy()
        trening = kamper[kamper.gw < gw]
        if trening.empty:
            att, dfn, mu = pa - pa.mean(), pdf - pdf.mean(), mu_prior
        else:
            alder = (trening.gw.max() - trening.gw).to_numpy(float)
            att, dfn, _, mu, _ = _fit(
                trening.hjemme.map(idx).to_numpy(), trening.borte.map(idx).to_numpy(),
                trening.xg_h.to_numpy(float), trening.xg_b.to_numpy(float),
                n, 0.5 ** (alder / HALF_LIFE_MATCHES), pa, pdf,
                penalty=PRIOR_WEIGHT_MATCHES / 2.0, fixed_home_adv=home_adv)
        h, b = test.hjemme.map(idx).to_numpy(), test.borte.map(idx).to_numpy()
        test["lam_h"] = np.exp(mu + att[h] - dfn[b] + home_adv)
        test["lam_b"] = np.exp(mu + att[b] - dfn[h])
        ut.append(test)
    return pd.concat(ut, ignore_index=True)


def markedsodds(sesong: str, oppdater: bool = False) -> pd.DataFrame:
    """
    Snittodds fra football-data.co.uk. Avg* er hentet før runden (fredag for
    helgekamper), AvgC* ved avspark. Begge brukes: «før runden» er det som
    ligner på når vi henter oddsen fra Norsk Tipping, «ved avspark» er det
    skarpeste markedet som finnes.
    """
    fil = MARKED_DIR / f"E0_{_kort(sesong)}.csv"
    if oppdater or not fil.exists():
        MARKED_DIR.mkdir(parents=True, exist_ok=True)
        r = requests.get(FOOTBALL_DATA.format(kort=_kort(sesong)), timeout=60)
        r.raise_for_status()
        fil.write_bytes(r.content)
    d = pd.read_csv(fil, encoding="utf-8-sig")
    d = d[d.HomeTeam.notna()]
    return pd.DataFrame({
        "sesong": sesong, "hjemme": d.HomeTeam.map(kode), "borte": d.AwayTeam.map(kode),
        "fd_maal_h": d.FTHG, "fd_maal_b": d.FTAG,
        "avg_h": d.AvgH, "avg_u": d.AvgD, "avg_b": d.AvgA,
        "avgc_h": d.AvgCH, "avgc_u": d.AvgCD, "avgc_b": d.AvgCA,
    })
