"""
Kampprognose for Premier League, målt mot oddsen til Norsk Tipping.

    python kampprognose/kamp.py uke                 steget i FPL-rutinen: evaluer + prognose, én linje
    python kampprognose/kamp.py prognose [--gw N]   før runden: henter NT-odds, lager prognosen
    python kampprognose/kamp.py evaluer  [--gw N]   etter runden: fasit mot modell og NT
    python kampprognose/kamp.py odds                bare et nytt odds-uttrekk fra NT
    python kampprognose/kamp.py backtest            historisk test og kalibrering (k, ρ)

Prognosen bruker de forventede målene FPL-motoren allerede har regnet ut
(`data/derived/fixture_projections.csv`). Det kjøres ingen egen lagstyrke-
modell her: modulen legger bare resultatmatrisen oppå, og måler.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

HER = Path(__file__).resolve().parent
ROT = HER.parent
sys.path.insert(0, str(HER))

import maal  # noqa: E402
import modell  # noqa: E402
import nt  # noqa: E402
from lagnavn import kode  # noqa: E402

RUNDER = HER / "runder"
LOGG = HER / "logg.csv"
BACKTEST = HER / "backtest"


# ---------------------------------------------------------------- hjelpere

def _naa() -> pd.Timestamp:
    return pd.Timestamp(datetime.now(timezone.utc))


def _norsk_tid(utc: str) -> str:
    t = pd.Timestamp(utc)
    t = t.tz_localize("UTC") if t.tzinfo is None else t.tz_convert("UTC")
    dager = ["man", "tir", "ons", "tor", "fre", "lør", "søn"]
    lokal = t.tz_convert("Europe/Oslo")
    return f"{dager[lokal.dayofweek]} {lokal:%d.%m %H:%M}"


def _pst(p: float) -> str:
    return f"{100 * p:.0f}"


def _fixtures() -> pd.DataFrame:
    return pd.DataFrame(json.loads((ROT / "data" / "raw" / "fixtures.json").read_text()))


def _meta() -> dict:
    return json.loads((ROT / "data" / "meta.json").read_text())


def _resultat_tegn(x, y) -> str:
    return f"{int(x)}-{int(y)}"


# ---------------------------------------------------------------- prognose

def _modellrader(gw: int, kal: dict) -> pd.DataFrame:
    proj = pd.read_csv(ROT / "data" / "derived" / "fixture_projections.csv")
    hj = proj[(proj.gw == gw) & (proj.home == True)].copy()  # noqa: E712
    if hj.empty:
        raise SystemExit(f"fixture_projections.csv har ingen kamper i runde {gw}. "
                         "Er dataene oppdatert (GitHub Actions «Hent FPL-data»)?")
    fx = _fixtures().set_index("id")
    hj["avspark"] = hj.fixture.map(fx.kickoff_time)
    hj["hjemme"] = hj.team.map(kode)
    hj["borte"] = hj.opponent.map(kode)
    lh, lb = hj.xg_for.to_numpy(float), hj.xg_against.to_numpy(float)
    m = modell.resultatmatriser(lh, lb, rho=kal["rho"], skala=kal["skala"])
    p = modell.hub(m)
    tips = [modell.mest_sannsynlige(mi) for mi in m]
    return pd.DataFrame({
        "gw": gw, "fixture": hj.fixture.to_numpy(), "avspark": hj.avspark.to_numpy(),
        "hjemme": hj.hjemme.to_numpy(), "borte": hj.borte.to_numpy(),
        "lam_h": lh, "lam_b": lb, "skala": kal["skala"], "rho": kal["rho"],
        "p_h": p[:, 0], "p_u": p[:, 1], "p_b": p[:, 2],
        "tips_hub": maal.TEGN[np.argmax(p, 1)],
        "tips_resultat": [_resultat_tegn(x, y) for x, y, _ in tips],
        "p_tips_resultat": [q for _, _, q in tips],
    })


def _legg_til_nt(rader: pd.DataFrame, rho: float) -> pd.DataFrame:
    odds = nt.siste_for_avspark(nt.les_odds())
    ut = rader.merge(odds[["hjemme", "borte", "hentet", "odds_h", "odds_u", "odds_b"]]
                     .rename(columns={"hentet": "nt_hentet"}),
                     on=["hjemme", "borte"], how="left")
    for c in ["nt_margin", "nt_p_h", "nt_p_u", "nt_p_b", "nt_lam_h", "nt_lam_b"]:
        ut[c] = np.nan
    ut["nt_tips_hub"], ut["nt_tips_resultat"], ut["nt_p_tips_resultat"] = "", "", np.nan
    for i, r in ut.iterrows():
        if pd.isna(r.odds_h):
            continue
        p, margin = modell.fra_odds(r.odds_h, r.odds_u, r.odds_b)
        lh, lb = modell.implisitte_lambda(p, rho=rho)
        x, y, q = modell.mest_sannsynlige(modell.resultatmatrise(lh, lb, rho=rho))
        ut.loc[i, ["nt_margin", "nt_p_h", "nt_p_u", "nt_p_b", "nt_lam_h", "nt_lam_b"]] = \
            [margin, p[0], p[1], p[2], lh, lb]
        ut.loc[i, "nt_tips_hub"] = maal.TEGN[int(np.argmax(p))]
        ut.loc[i, "nt_tips_resultat"] = _resultat_tegn(x, y)
        ut.loc[i, "nt_p_tips_resultat"] = q

    # NTs eget resultatmarked overstyrer resultatet avledet fra HUB der det finnes.
    korrekt = nt.siste_for_avspark(nt.les_korrekt())
    ut = ut.merge(korrekt[["hjemme", "borte", "odds"]].rename(columns={"odds": "nt_korrekt"}),
                  on=["hjemme", "borte"], how="left")
    ut["nt_resultat_kilde"] = np.where(ut.odds_h.isna(), "", "avledet fra HUB")
    for i, r in ut.iterrows():
        odds = nt.fra_tekst(r.nt_korrekt)
        if not odds:
            continue
        p = nt.korrekt_sannsynligheter(odds)
        listet = {k: v for k, v in p.items() if k != "annet"}
        beste = max(listet, key=listet.get)
        ut.loc[i, "nt_tips_resultat"] = beste
        ut.loc[i, "nt_p_tips_resultat"] = listet[beste]
        ut.loc[i, "nt_resultat_kilde"] = "korrekt resultat"
    return ut


_UTFALL = {"H": 0, "U": 1, "B": 2}
STILLING = ["tips_stilling", "p_tips_stilling", "nt_tips_stilling", "nt_p_tips_stilling"]


def _nt_stilling(r: pd.Series):
    """NTs mest sannsynlige resultat innenfor NT-favoritten: fra «Korrekt resultat», ellers fra HUB."""
    tegn = r.get("nt_tips_hub")
    if not isinstance(tegn, str) or tegn not in _UTFALL:
        return "", np.nan
    p = nt.korrekt_sannsynligheter(nt.fra_tekst(r.get("nt_korrekt"))) if nt.fra_tekst(r.get("nt_korrekt")) else {}
    kandidater = [(v, k) for k, v in p.items()
                  if k != "annet" and maal.utfall(*map(int, k.split("-"))) == _UTFALL[tegn]]
    if kandidater:
        v, k = max(kandidater)
        return k, v
    if pd.isna(r.get("nt_lam_h")):
        return "", np.nan
    x, y, q = modell.mest_sannsynlige_innen(
        modell.resultatmatrise(r.nt_lam_h, r.nt_lam_b, rho=r.rho), _UTFALL[tegn])
    return _resultat_tegn(x, y), q


def _legg_til_stilling(df: pd.DataFrame) -> pd.DataFrame:
    """
    «Stillingen som passer med tipset»: det mest sannsynlige resultatet innenfor det
    tipsede utfallet, for modellen og for NT. Regnes bare ut fra det som allerede står
    i prognosen (λ, ρ, k, tipsene og NTs odds), så den kan gjenskapes for eldre filer.
    """
    df = df.copy()
    rader = []
    for _, r in df.iterrows():
        x, y, q = modell.mest_sannsynlige_innen(
            modell.resultatmatrise(r.lam_h, r.lam_b, rho=r.rho, skala=r.skala), _UTFALL[r.tips_hub])
        rader.append((_resultat_tegn(x, y), q) + _nt_stilling(r))
    for i, kol in enumerate(STILLING):
        df[kol] = [rad[i] for rad in rader]
    return df


ADVARSLER: list = []   # samles opp av `uke`, så en feil blir synlig i ukesvaret


def _advar(tekst: str) -> None:
    ADVARSLER.append(tekst)
    print(f"  ADVARSEL: {tekst}")


def prognose(gw: int | None, hent: bool, vis: bool = True) -> pd.DataFrame:
    """
    Lager eller oppdaterer prognosen for runden. Kan kjøres flere ganger:
    kamper som har startet beholder prognosen fra før avspark, og en kamp som
    har startet uten prognose tas aldri med i ettertid.
    """
    meta = _meta()
    gw = int(gw or meta["next_event"])
    kal = modell.les_kalibrering()
    print(f"Runde {gw} | FPL-data hentet {meta['fetched_at'][:16]} | k={kal['skala']} ρ={kal['rho']}")
    modellrader = _modellrader(gw, kal)
    if hent:
        try:
            nt.hent_og_lagre()
            odds = nt.siste_for_avspark(nt.les_odds())
            kamper = modellrader[["hjemme", "borte"]].merge(
                odds[["hjemme", "borte", "nt_event", "avspark"]], on=["hjemme", "borte"])
            nt.hent_korrekt_og_lagre(kamper[pd.to_datetime(kamper.avspark, utc=True) > _naa()])
        except Exception as feil:  # noqa: BLE001 — oddsen skal aldri stoppe modellprognosen
            _advar(f"henting fra Norsk Tipping feilet ({type(feil).__name__}: {feil}); "
                   "prognosen bruker odds som allerede er lagret")
    rader = _legg_til_stilling(_legg_til_nt(modellrader, kal["rho"]))
    rader["data_hentet"] = meta["fetched_at"]
    naa = _naa()
    rader["laget"] = naa.strftime("%Y-%m-%dT%H:%M:%SZ")

    mappe = RUNDER / f"gw{gw:02d}"
    fil = mappe / "prognose.csv"
    laast = pd.DataFrame(columns=rader.columns)
    if fil.exists():
        # Kamper som har startet er låst: prognosen som gjaldt ved avspark er den som måles.
        gammel = pd.read_csv(fil)
        laast = gammel[pd.to_datetime(gammel.avspark, utc=True) <= naa]
        if len(laast):
            print(f"  {len(laast)} kamper har startet og beholder prognosen fra før avspark")
    nye = rader[~rader.fixture.isin(laast.fixture)]
    sent = (pd.to_datetime(nye.avspark, utc=True) <= naa).to_numpy()
    if sent.any():
        print(f"  {int(sent.sum())} kamper har startet uten prognose fra før avspark og tas ikke med")
    rader = (pd.concat([laast, nye[~sent]], ignore_index=True)
               .sort_values(["avspark", "fixture"]).reset_index(drop=True))
    if rader.empty:
        print(f"  Ingen kamper i runde {gw} å lage prognose for.")
        return rader
    mappe.mkdir(parents=True, exist_ok=True)
    rader.to_csv(fil, index=False)
    (mappe / "prognose.md").write_text(_prognose_md(gw, rader, meta, kal))
    if vis:
        print((mappe / "prognose.md").read_text())
    return rader


def _prognose_md(gw: int, r: pd.DataFrame, meta: dict, kal: dict) -> str:
    linjer = [
        f"# Kampprognose runde {gw}",
        "",
        f"Laget {_norsk_tid(r.laget.max())} · FPL-data fra {_norsk_tid(meta['fetched_at'])} · "
        f"kalibrering k = {kal['skala']}, ρ = {kal['rho']}",
        "",
        "Modell = FPL-motorens forventede mål → resultatmatrise. NT = oddsen til Norsk Tipping "
        "med marginen fjernet. H/U/B i prosent.",
        "",
        "- **Resultat** er det mest sannsynlige enkeltresultatet. Det gir flest treff over tid, men "
        "blir ofte 1-1.",
        "- **Stilling** er det mest sannsynlige resultatet innenfor tipset utfall, så den passer med "
        "tipset (2-1 når tipset er H).",
        "- NTs resultat og stilling kommer fra markedet «Korrekt resultat». Merket * der markedet "
        "manglet og tallene er avledet fra HUB-oddsen.",
        "",
        "| Kamp | Avspark | Modell H/U/B | NT H/U/B | Tips modell / NT | Resultat modell / NT "
        "| Stilling modell / NT | NT-odds |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for _, x in r.iterrows():
        har_nt = not pd.isna(x.nt_p_h)
        nt_hub = f"{_pst(x.nt_p_h)}/{_pst(x.nt_p_u)}/{_pst(x.nt_p_b)}" if har_nt else "–"
        odds = f"{x.odds_h:.2f} / {x.odds_u:.2f} / {x.odds_b:.2f}" if har_nt else "–"
        stjerne = "" if x.get("nt_resultat_kilde") == "korrekt resultat" else "*"
        nt_res = f"{x.nt_tips_resultat}{stjerne}" if har_nt else "–"
        nt_still = f"{x.nt_tips_stilling}{stjerne}" if har_nt else "–"
        linjer.append(
            f"| {x.hjemme}–{x.borte} | {_norsk_tid(x.avspark)} | "
            f"{_pst(x.p_h)}/{_pst(x.p_u)}/{_pst(x.p_b)} | {nt_hub} | "
            f"{x.tips_hub} / {x.nt_tips_hub if har_nt else '–'} | {x.tips_resultat} / {nt_res} | "
            f"{x.tips_stilling} / {nt_still} | {odds} |")
    med = r[~r.nt_p_h.isna()]
    if len(med):
        avvik = (med[["p_h", "p_u", "p_b"]].to_numpy() - med[["nt_p_h", "nt_p_u", "nt_p_b"]].to_numpy())
        storst = np.abs(avvik).max(1)
        rekke = np.argsort(-storst)[:3]
        linjer += ["", "## Der modellen og NT er mest uenige", ""]
        for i in rekke:
            x, a = med.iloc[i], avvik[i]
            j = int(np.argmax(np.abs(a)))
            linjer.append(f"- {x.hjemme}–{x.borte}: modellen gir {maal.TEGN[j]} "
                          f"{_pst([x.p_h, x.p_u, x.p_b][j])} %, NT {_pst([x.nt_p_h, x.nt_p_u, x.nt_p_b][j])} % "
                          f"({'+' if a[j] > 0 else ''}{100 * a[j]:.0f} prosentpoeng)")
        linjer += ["", f"NT-margin i snitt: {100 * med.nt_margin.mean():.1f} %."]
    linjer += ["", "Dette er en måling av modellen, ikke spilleråd."]
    return "\n".join(linjer) + "\n"


# ---------------------------------------------------------------- evaluering

def _evaluer_rader(pr: pd.DataFrame, fasit: pd.DataFrame) -> pd.DataFrame:
    e = pr.merge(fasit, left_on="fixture", right_on="id")
    if e.empty:
        return e
    o = maal.utfall(e.maal_h, e.maal_b)
    pm = e[["p_h", "p_u", "p_b"]].to_numpy(float)
    x = np.minimum(e.maal_h.to_numpy(int), modell.MAKS_MAAL)
    y = np.minimum(e.maal_b.to_numpy(int), modell.MAKS_MAAL)
    mm = modell.resultatmatriser(e.lam_h, e.lam_b, rho=float(e.rho.iloc[0]), skala=float(e.skala.iloc[0]))
    idx = np.arange(len(e))
    e["resultat"] = [_resultat_tegn(a, b) for a, b in zip(e.maal_h, e.maal_b)]
    e["utfall"] = maal.TEGN[o]
    e["treff_hub"] = maal.treff(pm, o)
    e["treff_resultat"] = (e.tips_resultat == e.resultat).astype(float)
    # Prognoser laget før stillingen ble lagret, får den regnet ut av det som står i dem.
    if any(k not in e.columns for k in STILLING) or e["tips_stilling"].isna().any():
        ny = _legg_til_stilling(e)
        for k in STILLING:
            e[k] = ny[k] if k not in e.columns else e[k].where(e[k].notna(), ny[k])
    e["treff_stilling"] = (e.tips_stilling == e.resultat).astype(float)
    e["logloss"] = maal.logloss(pm, o)
    e["rps"] = maal.rps(pm, o)
    e["logloss_resultat"] = -np.log(mm[idx, x, y])
    har = ~e.nt_p_h.isna()
    for c in ["nt_treff_hub", "nt_treff_resultat", "nt_treff_stilling", "nt_logloss", "nt_rps",
              "nt_logloss_resultat"]:
        e[c] = np.nan
    if har.any():
        en = e[har]
        on = maal.utfall(en.maal_h, en.maal_b)
        pn = en[["nt_p_h", "nt_p_u", "nt_p_b"]].to_numpy(float)
        mn = modell.resultatmatriser(en.nt_lam_h, en.nt_lam_b, rho=float(en.rho.iloc[0]))
        i2 = np.arange(len(en))
        e.loc[har, "nt_treff_hub"] = maal.treff(pn, on)
        e.loc[har, "nt_treff_resultat"] = (en.nt_tips_resultat == en.resultat).astype(float).to_numpy()
        e.loc[har, "nt_treff_stilling"] = (en.nt_tips_stilling == en.resultat).astype(float).to_numpy()
        e.loc[har, "nt_logloss"] = maal.logloss(pn, on)
        e.loc[har, "nt_rps"] = maal.rps(pn, on)
        e.loc[har, "nt_logloss_resultat"] = -np.log(mn[i2, x[har.to_numpy()], y[har.to_numpy()]])

    # Der NTs resultatmarked finnes, måles begge på NTs inndeling: de listede
    # resultatene pluss «annet resultat». Da sammenlignes like størrelser.
    if "nt_korrekt" in e.columns:
        for i in range(len(e)):
            odds = nt.fra_tekst(e.nt_korrekt.iloc[i])
            if not odds:
                continue
            p = nt.korrekt_sannsynligheter(odds)
            res = e.resultat.iloc[i]
            if res in p:
                p_modell, p_nt = mm[i, x[i], y[i]], p[res]
            else:
                celler = [tuple(int(v) for v in k.split("-")) for k in p if k != "annet"]
                inne = sum(mm[i, a, b] for a, b in celler if max(a, b) <= modell.MAKS_MAAL)
                p_modell, p_nt = 1.0 - inne, p.get("annet", 1e-12)
            e.loc[e.index[i], "logloss_resultat"] = -np.log(max(p_modell, 1e-12))
            e.loc[e.index[i], "nt_logloss_resultat"] = -np.log(max(p_nt, 1e-12))
    return e


def _sammenligning(e: pd.DataFrame) -> list:
    """Modell mot NT på de kampene der begge har prognose."""
    f = e[~e.nt_p_h.isna()]
    if f.empty:
        return ["Ingen kamper med NT-odds å sammenligne med."]
    n = len(f)

    def rad(navn, m, t, fmt, lavere_bedre):
        bedre = "modell" if (m < t if lavere_bedre else m > t) else ("NT" if m != t else "likt")
        return f"| {navn} | {fmt(m)} | {fmt(t)} | {bedre} |"

    def tall(v):
        return f"{v:.3f}"

    def prosent(v):
        return f"{100 * v:.0f} % ({int(round(v * n))}/{n})"

    return [
        f"| Mål ({n} kamper) | Modell | NT | Best |",
        "|---|---|---|---|",
        rad("Riktig H/U/B", f.treff_hub.mean(), f.nt_treff_hub.mean(), prosent, False),
        rad("Riktig resultat", f.treff_resultat.mean(), f.nt_treff_resultat.mean(), prosent, False),
        rad("Riktig stilling", f.treff_stilling.mean(), f.nt_treff_stilling.mean(), prosent, False),
        rad("Logloss H/U/B", f.logloss.mean(), f.nt_logloss.mean(), tall, True),
        rad("RPS H/U/B", f.rps.mean(), f.nt_rps.mean(), tall, True),
        rad("Logloss resultat", f.logloss_resultat.mean(), f.nt_logloss_resultat.mean(), tall, True),
    ]


def _fasit() -> pd.DataFrame:
    fx = _fixtures()
    return fx[(fx.finished == True) & fx.team_h_score.notna()][  # noqa: E712
        ["id", "team_h_score", "team_a_score"]].rename(
        columns={"team_h_score": "maal_h", "team_a_score": "maal_b"})


def _runder_med_spilte_kamper(fasit: pd.DataFrame) -> list:
    kandidater = sorted(int(p.name[2:]) for p in RUNDER.glob("gw*") if (p / "prognose.csv").exists())
    return [g for g in kandidater
            if set(pd.read_csv(RUNDER / f"gw{g:02d}" / "prognose.csv").fixture) & set(fasit.id)]


def evaluer(gw: int | None) -> None:
    fasit = _fasit()
    if gw is None:
        ferdige = _runder_med_spilte_kamper(fasit)
        if not ferdige:
            raise SystemExit("Ingen runde med både prognose og ferdigspilte kamper ennå.")
        gw = ferdige[-1]
    if _evaluer_runde(gw, fasit, vis=True) is None:
        raise SystemExit(f"Ingen ferdigspilte kamper i runde {gw} ennå (data fra {_meta()['fetched_at'][:16]}).")


def evaluer_alle() -> list:
    """Evaluerer på nytt alle runder med prognose og minst én ferdigspilt kamp. Trygt å gjenta."""
    fasit = _fasit()
    return [g for g in _runder_med_spilte_kamper(fasit) if _evaluer_runde(g, fasit, vis=False) is not None]


def _evaluer_runde(gw: int, fasit: pd.DataFrame, vis: bool):
    mappe = RUNDER / f"gw{gw:02d}"
    pr = pd.read_csv(mappe / "prognose.csv")
    e = _evaluer_rader(pr, fasit)
    if e.empty:
        return None

    kol = ["gw", "fixture", "avspark", "hjemme", "borte", "resultat", "utfall",
           "p_h", "p_u", "p_b", "tips_hub", "tips_resultat", "tips_stilling",
           "treff_hub", "treff_resultat", "treff_stilling", "logloss", "rps", "logloss_resultat",
           "odds_h", "odds_u", "odds_b", "nt_p_h", "nt_p_u", "nt_p_b",
           "nt_tips_hub", "nt_tips_resultat", "nt_tips_stilling",
           "nt_treff_hub", "nt_treff_resultat", "nt_treff_stilling", "nt_logloss", "nt_rps",
           "nt_logloss_resultat", "nt_resultat_kilde"]
    logg = pd.read_csv(LOGG) if LOGG.exists() else pd.DataFrame(columns=kol)
    logg = pd.concat([logg[logg.gw != gw], e.reindex(columns=kol)],
                     ignore_index=True).sort_values(["gw", "avspark"])
    logg.to_csv(LOGG, index=False)

    def tekst(v):
        return "–" if (v is None or (isinstance(v, float) and np.isnan(v)) or v == "") else str(v)

    def merk(ok):
        return "✓" if ok == 1 else ("✗" if ok == 0 else "–")

    linjer = [f"# Evaluering runde {gw}", "",
              f"{len(e)} av {len(pr)} kamper ferdigspilt (FPL-data fra {_norsk_tid(_meta()['fetched_at'])}).", "",
              "| Kamp | Fasit | Tips modell / NT | Resultat modell / NT | Stilling modell / NT |",
              "|---|---|---|---|---|"]
    for _, x in e.sort_values("avspark").iterrows():
        linjer.append(
            f"| {x.hjemme}–{x.borte} | {x.resultat} ({x.utfall}) | "
            f"{x.tips_hub} {merk(x.treff_hub)} / {tekst(x.nt_tips_hub)} {merk(x.nt_treff_hub)} | "
            f"{x.tips_resultat} {merk(x.treff_resultat)} / {tekst(x.nt_tips_resultat)} {merk(x.nt_treff_resultat)} | "
            f"{x.tips_stilling} {merk(x.treff_stilling)} / {tekst(x.nt_tips_stilling)} {merk(x.nt_treff_stilling)} |")
    linjer += ["", "## Denne runden", ""] + _sammenligning(e)
    linjer += ["", f"## Hittil ({logg.gw.nunique()} runder)", ""] + _sammenligning(logg)
    linjer += ["", "Resultat = mest sannsynlige enkeltresultat; stilling = mest sannsynlige resultat "
               "innenfor tipset utfall. Logloss og RPS: lavere er bedre. «Logloss resultat» måles på NTs "
               "inndeling (resultatene NT lister, pluss «annet resultat») der NTs resultatmarked finnes. "
               "Én runde er for lite til å konkludere; se samlet tall etter 5–10 runder."]
    (mappe / "evaluering.md").write_text("\n".join(linjer) + "\n")
    if vis:
        print((mappe / "evaluering.md").read_text())
    return e


# ---------------------------------------------------------------- ukerutinen

def _hittil_tekst() -> str:
    if not LOGG.exists():
        return "ingen evaluerte kamper ennå"
    f = pd.read_csv(LOGG)
    f = f[f.nt_p_h.notna()]
    if f.empty:
        return "ingen evaluerte kamper med NT-odds ennå"
    n = len(f)

    def antall(kol):
        return int(round(f[kol].sum()))

    return (f"hittil {n} kamper: riktig H/U/B modell {antall('treff_hub')}, NT {antall('nt_treff_hub')}; "
            f"riktig resultat modell {antall('treff_resultat')}, NT {antall('nt_treff_resultat')}; "
            f"riktig stilling modell {antall('treff_stilling')}, NT {antall('nt_treff_stilling')}; "
            f"RPS modell {f.rps.mean():.3f}, NT {f.nt_rps.mean():.3f} (lavere er bedre)")


def uke() -> int:
    """
    Ett steg for den ukentlige FPL-rutinen, kjørt helt til slutt: evaluerer alle
    spilte runder og lager prognose for neste runde. Feiler aldri hardt: en feil
    blir en ADVARSEL i oppsummeringslinjen, og FPL-arbeidet påvirkes ikke.
    Skriver bare i kampprognose/.
    """
    ADVARSLER.clear()
    deler = []
    try:
        evaluert = evaluer_alle()
        deler.append(f"evaluert runde {', '.join(map(str, evaluert))}" if evaluert
                     else "ingen spilte runder å evaluere ennå")
    except (Exception, SystemExit) as feil:  # noqa: BLE001
        _advar(f"evalueringen feilet ({type(feil).__name__}: {feil})")
    try:
        r = prognose(None, hent=True, vis=False)
        if len(r):
            deler.append(f"prognose runde {int(r.gw.iloc[0])}: {len(r)} kamper, NT-odds for "
                         f"{int(r.nt_p_h.notna().sum())}, NT-resultatmarked for "
                         f"{int((r.get('nt_resultat_kilde') == 'korrekt resultat').sum())}")
    except (Exception, SystemExit) as feil:  # noqa: BLE001
        _advar(f"prognosen feilet ({type(feil).__name__}: {feil})")
    try:
        deler.append(_hittil_tekst())
    except Exception as feil:  # noqa: BLE001
        _advar(f"oppsummeringen feilet ({type(feil).__name__}: {feil})")
    deler += [f"ADVARSEL: {a}" for a in ADVARSLER]
    print("\nKAMPPROGNOSE: " + " | ".join(deler))
    return 0


# ---------------------------------------------------------------- backtest

def backtest(oppdater_marked: bool) -> None:
    import kamphistorikk as h

    BACKTEST.mkdir(exist_ok=True)
    sesonger = ["2022-23", "2023-24", "2024-25", "2025-26"]
    kamper = {s: h.sesongkamper(s) for s in sesonger}
    deler = []
    for forrige, s in zip(sesonger[:-1], sesonger[1:]):
        lag = sorted(set(kamper[s].hjemme) | set(kamper[s].borte))
        deler.append(h.walk_forward(kamper[s], h.prior_fra(kamper[forrige], lag)))
        print(f"  {s}: {len(deler[-1])} kamper predikert walk-forward")
    naa = h.innevaerende_kamper()
    lag = sorted(set(naa.hjemme) | set(naa.borte))
    deler.append(h.walk_forward(naa, h.prior_fra(kamper["2025-26"], lag)))
    print(f"  {h.INNEVAERENDE}: {len(deler[-1])} kamper predikert walk-forward")
    bt = pd.concat(deler, ignore_index=True)

    marked = pd.concat([h.markedsodds(s, oppdater=(oppdater_marked and s == h.INNEVAERENDE))
                        for s in sesonger[1:] + [h.INNEVAERENDE]], ignore_index=True)
    bt = bt.merge(marked, on=["sesong", "hjemme", "borte"], how="left")
    avvik = bt[(bt.fd_maal_h.notna()) & ((bt.fd_maal_h != bt.maal_h) | (bt.fd_maal_b != bt.maal_b))]
    if len(avvik):
        print(f"  ADVARSEL: {len(avvik)} kamper har ulikt resultat i FPL og football-data")
    bt = bt[bt.avg_h.notna() & bt.avgc_h.notna()].reset_index(drop=True)

    # Kalibrering på de tre fullførte sesongene; inneværende sesong er utenfor utvalget.
    tren = bt[bt.sesong != h.INNEVAERENDE]
    kal = modell.kalibrer(tren.lam_h, tren.lam_b, tren.maal_h, tren.maal_b)
    kal.update({"kalibrert_paa": "2023-24 til 2025-26, walk-forward",
                "dato": _naa().strftime("%Y-%m-%d")})
    modell.KALIBRERING.write_text(json.dumps(kal, indent=2, ensure_ascii=False) + "\n")
    print(f"  kalibrering: k = {kal['skala']}, ρ = {kal['rho']} "
          f"(logloss resultat {kal['nll_per_kamp_ukalibrert']} → {kal['nll_per_kamp']})")

    o = maal.utfall(bt.maal_h, bt.maal_b)
    x = np.minimum(bt.maal_h.to_numpy(int), modell.MAKS_MAAL)
    y = np.minimum(bt.maal_b.to_numpy(int), modell.MAKS_MAAL)
    idx = np.arange(len(bt))
    m0 = modell.resultatmatriser(bt.lam_h, bt.lam_b)
    m1 = modell.resultatmatriser(bt.lam_h, bt.lam_b, rho=kal["rho"], skala=kal["skala"])
    p0, p1 = modell.hub(m0), modell.hub(m1)
    pa = np.array([modell.fra_odds(*r)[0] for r in bt[["avg_h", "avg_u", "avg_b"]].to_numpy()])
    pc = np.array([modell.fra_odds(*r)[0] for r in bt[["avgc_h", "avgc_u", "avgc_b"]].to_numpy()])
    print("  regner ut markedets implisitte resultatmatriser …")
    lam_m = np.array([modell.implisitte_lambda(p, rho=kal["rho"]) for p in pa])
    mm = modell.resultatmatriser(lam_m[:, 0], lam_m[:, 1], rho=kal["rho"])

    def tips_treff(m):
        flat = m.reshape(len(m), -1).argmax(1)
        return ((flat // (modell.MAKS_MAAL + 1) == x) & (flat % (modell.MAKS_MAAL + 1) == y)).astype(float)

    for navn, p in [("p0", p0), ("p", p1), ("pa", pa), ("pc", pc)]:
        bt[f"{navn}_h"], bt[f"{navn}_u"], bt[f"{navn}_b"] = p[:, 0], p[:, 1], p[:, 2]
    bt["ll_res_modell"] = -np.log(m1[idx, x, y])
    bt["ll_res_marked"] = -np.log(mm[idx, x, y])
    bt["treff_res_modell"] = tips_treff(m1)
    bt["treff_res_marked"] = tips_treff(mm)
    bt["tips_res_modell"] = [f"{a}-{b}" for a, b in zip(*np.unravel_index(m1.reshape(len(bt), -1).argmax(1), (11, 11)))]

    def stilling_treff(m, p):
        """Treff for mest sannsynlige resultat innenfor tipset utfall (argmax av p)."""
        tips = np.argmax(p, 1)
        celler = [modell.mest_sannsynlige_innen(m[i], tips[i])[:2] for i in range(len(m))]
        return np.array([(a == x[i]) and (b == y[i]) for i, (a, b) in enumerate(celler)], float)

    bt["treff_stilling_modell"] = stilling_treff(m1, p1)
    bt["treff_stilling_marked"] = stilling_treff(mm, pa)
    bt.round(5).to_csv(BACKTEST / "backtest.csv.gz", index=False)

    rader = []
    for s in sorted(bt.sesong.unique()) + ["alle"]:
        v = np.ones(len(bt), bool) if s == "alle" else (bt.sesong == s).to_numpy()
        for navn, p in [("Modell ukalibrert", p0), ("Modell", p1),
                        ("Marked før runden", pa), ("Marked ved avspark", pc)]:
            r = maal.oppsummer(p[v], o[v])
            if navn == "Modell":
                r["treff_res"], r["ll_res"] = bt.treff_res_modell[v].mean(), bt.ll_res_modell[v].mean()
                r["treff_still"] = bt.treff_stilling_modell[v].mean()
            elif navn == "Marked før runden":
                r["treff_res"], r["ll_res"] = bt.treff_res_marked[v].mean(), bt.ll_res_marked[v].mean()
                r["treff_still"] = bt.treff_stilling_marked[v].mean()
            rader.append({"sesong": s, "kilde": navn, **r})
    tab = pd.DataFrame(rader)
    tab.round(4).to_csv(BACKTEST / "oppsummering.csv", index=False)
    (BACKTEST / "resultat.md").write_text(_backtest_md(tab, kal, bt, o))
    print((BACKTEST / "resultat.md").read_text())


def _backtest_md(tab: pd.DataFrame, kal: dict, bt: pd.DataFrame, o: np.ndarray) -> str:
    def f(v, d=3):
        return "–" if pd.isna(v) else f"{v:.{d}f}"

    linjer = ["# Backtest: kampmodellen mot markedet", "",
              f"Kjørt {_naa():%d.%m.%Y}. Walk-forward: hver runde predikeres med lagstyrke trent kun på "
              "tidligere runder, med FPL-motorens estimator og innstillinger.", "",
              "Markedet er snittoddsen fra football-data.co.uk (marginen fjernet). Historiske odds fra "
              "Norsk Tipping finnes ikke; NT måles fra runde 15 i 2026-27.", "",
              f"Kalibrering på 2023-24 til 2025-26: k = {kal['skala']}, ρ = {kal['rho']}. "
              f"{bt.sesong.max()} er utenfor kalibreringsutvalget.", "",
              "Riktig resultat = mest sannsynlige enkeltresultat. Riktig stilling = mest sannsynlige "
              "resultat innenfor tipset utfall. For markedet er begge avledet fra H/U/B-oddsen.", "",
              "| Sesong | Kilde | Kamper | Riktig H/U/B | Logloss | RPS | Riktig resultat | Riktig stilling "
              "| Logloss resultat | Snitt P(U) |",
              "|---|---|---|---|---|---|---|---|---|---|"]

    def pst(v):
        return "–" if pd.isna(v) else f"{100 * v:.1f} %"

    for _, r in tab.iterrows():
        linjer.append(f"| {r.sesong} | {r.kilde} | {r.n} | {100 * r.treff_hub:.1f} % | {f(r.logloss)} | "
                      f"{f(r.rps, 4)} | {pst(r.get('treff_res'))} | {pst(r.get('treff_still'))} | "
                      f"{f(r.get('ll_res'))} | {100 * r.snitt_p_u:.1f} % |")
    linjer += ["", f"Faktisk andel uavgjort: " + ", ".join(
        f"{s} {100 * np.mean(o[(bt.sesong == s).to_numpy()] == 1):.1f} %" for s in sorted(bt.sesong.unique())) + "."]
    return "\n".join(linjer) + "\n"


# ---------------------------------------------------------------- CLI

def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="kommando", required=True)
    p = sub.add_parser("prognose")
    p.add_argument("--gw", type=int)
    p.add_argument("--uten-henting", action="store_true", help="bruk siste lagrede NT-odds")
    e = sub.add_parser("evaluer")
    e.add_argument("--gw", type=int)
    sub.add_parser("odds")
    sub.add_parser("uke", help="steget i FPL-rutinen: evaluer alt spilt, lag prognose for neste runde")
    b = sub.add_parser("backtest")
    b.add_argument("--oppdater-marked", action="store_true",
                   help="hent inneværende sesongs markedsodds på nytt fra football-data.co.uk")
    a = ap.parse_args()
    if a.kommando == "uke":
        sys.exit(uke())
    elif a.kommando == "prognose":
        prognose(a.gw, hent=not a.uten_henting)
    elif a.kommando == "evaluer":
        evaluer(a.gw)
    elif a.kommando == "odds":
        print(nt.hent_og_lagre().to_string(index=False))
    elif a.kommando == "backtest":
        backtest(a.oppdater_marked)


if __name__ == "__main__":
    main()
