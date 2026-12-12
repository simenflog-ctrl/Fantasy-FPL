"""
Tester for det som stille kan ødelegge målingen: feil lagkobling, feil
oddsomregning, en resultatmatrise som ikke summerer til 1, eller en evaluering
som bruker odds hentet etter avspark.
"""

import numpy as np
import pandas as pd
import pytest

import kamp
import maal
import modell
import nt
from lagnavn import kode


# ------------------------------------------------------------------ lag

@pytest.mark.parametrize("navn, forventet", [
    ("Spurs", "TOT"), ("Tottenham Hotspur", "TOT"), ("Tottenham", "TOT"),
    ("Man Utd", "MUN"), ("Manchester United", "MUN"), ("Man United", "MUN"),
    ("Nott'm Forest", "NFO"), ("Nottingham Forest", "NFO"),
    ("Brighton and Hove Albion", "BHA"), ("Brighton & Hove Albion", "BHA"),
    ("Coventry", "COV"), ("Coventry City", "COV"), ("Hull City", "HUL"),
    ("Ipswich Town", "IPS"), ("Leeds United", "LEE"), ("ARS", "ARS"),
])
def test_lagnavn_fra_alle_kilder(navn, forventet):
    assert kode(navn) == forventet


def test_ukjent_lag_gir_feil_ikke_stille_bortfall():
    with pytest.raises(KeyError):
        kode("Real Madrid")


# ------------------------------------------------------------------ Norsk Tipping

def _sel(had, up, down):
    return {"hadvalue": had, "currentpriceup": str(up), "currentpricedown": str(down)}


def _event(eid, hjemme, borte, start, hub=True):
    marked = [{"name": "HUB", "istradable": True,
               "selections": [_sel("H", 5, 2), _sel("D", 51, 20), _sel("A", 1, 1)]}] if hub else []
    return {"idfoevent": eid, "participantname_home": hjemme, "participantname_away": borte,
            "tsstart": start, "markets": marked}


def test_nt_brokodds_blir_desimalodds_og_utc():
    raa = {"data": {"events": [
        _event("1.1", "Ipswich Town", "Newcastle United", "2026-12-12T16:00:00.000+01:00"),
        _event("2.1", "Fulham", "Brentford", "2026-12-12T16:00:00.000+01:00", hub=False),
    ]}}
    df = nt.tolk(raa, "2026-12-12T10:00:00Z")
    assert len(df) == 1                       # kamp uten HUB-marked hoppes over
    r = df.iloc[0]
    assert (r.hjemme, r.borte) == ("IPS", "NEW")
    assert (r.odds_h, r.odds_u, r.odds_b) == (3.5, 3.55, 2.0)
    assert r.avspark == "2026-12-12T15:00:00Z"


def test_siste_odds_for_avspark_ikke_etter():
    odds = pd.DataFrame({
        "hentet": ["2026-12-11T08:00:00Z", "2026-12-12T12:00:00Z", "2026-12-12T15:30:00Z"],
        "avspark": ["2026-12-12T15:00:00Z"] * 3,
        "hjemme": ["IPS"] * 3, "borte": ["NEW"] * 3,
        "odds_h": [3.4, 3.5, 9.0], "odds_u": [3.5, 3.6, 4.0], "odds_b": [2.0, 1.97, 1.3],
    })
    siste = nt.siste_for_avspark(odds)
    assert len(siste) == 1 and siste.iloc[0].odds_h == 3.5


# ------------------------------------------------------------------ modell

def test_resultatmatrise_summerer_til_en():
    for rho in (0.0, -0.07):
        m = modell.resultatmatrise(1.6, 1.1, rho=rho)
        assert m.sum() == pytest.approx(1.0)
        assert modell.hub(m).sum() == pytest.approx(1.0)


def test_like_lag_gir_symmetri_og_negativ_rho_gir_flere_uavgjort():
    p0 = modell.hub(modell.resultatmatrise(1.3, 1.3))
    p1 = modell.hub(modell.resultatmatrise(1.3, 1.3, rho=-0.07))
    assert p0[0] == pytest.approx(p0[2])
    assert p1[1] > p0[1]


def test_favoritt_far_hoyest_vinnersjanse():
    p = modell.hub(modell.resultatmatrise(2.2, 0.8))
    assert p[0] > p[2] and p[0] > 0.6


def test_vektorisert_lik_enkeltvis():
    mm = modell.resultatmatriser([1.6, 0.9], [1.1, 1.4], rho=-0.05, skala=1.02)
    assert np.allclose(mm[1], modell.resultatmatrise(0.9, 1.4, rho=-0.05, skala=1.02))


def test_odds_til_sannsynlighet_fjerner_margin():
    p, margin = modell.fra_odds(3.5, 3.55, 2.0)
    assert p.sum() == pytest.approx(1.0)
    assert margin == pytest.approx(1 / 3.5 + 1 / 3.55 + 1 / 2.0 - 1)
    assert p[2] > p[0]


def test_implisitte_lambda_finner_tilbake():
    p = modell.hub(modell.resultatmatrise(1.7, 0.9, rho=-0.07))
    lh, lb = modell.implisitte_lambda(p, rho=-0.07)
    assert lh == pytest.approx(1.7, abs=0.02) and lb == pytest.approx(0.9, abs=0.02)


def test_kalibrering_finner_kjent_skala():
    rng = np.random.default_rng(1)
    lh, lb = rng.uniform(0.8, 2.2, 3000), rng.uniform(0.6, 1.8, 3000)
    k = 1.15
    kal = modell.kalibrer(lh, lb, rng.poisson(k * lh), rng.poisson(k * lb))
    assert kal["skala"] == pytest.approx(k, abs=0.04)
    assert abs(kal["rho"]) < 0.06


# ------------------------------------------------------------------ mål

def test_maal_perfekt_og_bom():
    o = np.array([0, 1, 2])
    perfekt = np.eye(3)
    assert maal.rps(perfekt, o) == pytest.approx([0, 0, 0])
    assert maal.treff(perfekt, o).mean() == 1.0
    # Bom med «nabo»-utfallet straffes mindre enn bom med motsatt utfall.
    feil_nabo = np.array([[0, 1, 0.0]])
    feil_motsatt = np.array([[0, 0, 1.0]])
    assert maal.rps(feil_nabo, np.array([0]))[0] < maal.rps(feil_motsatt, np.array([0]))[0]
    assert list(maal.utfall([2, 1, 0], [0, 1, 3])) == [0, 1, 2]


# ------------------------------------------------------------------ evaluering

def test_evaluering_treff_og_resultat():
    pr = pd.DataFrame({
        "gw": 15, "fixture": [1, 2], "avspark": ["2026-12-12T15:00:00Z"] * 2,
        "hjemme": ["LIV", "IPS"], "borte": ["LEE", "NEW"],
        "lam_h": [2.0, 1.0], "lam_b": [0.8, 1.5], "skala": 1.0, "rho": 0.0,
        "p_h": [0.6, 0.25], "p_u": [0.25, 0.25], "p_b": [0.15, 0.5],
        "tips_hub": ["H", "B"], "tips_resultat": ["2-0", "1-1"], "p_tips_resultat": [0.1, 0.1],
        "odds_h": [1.97, 3.5], "odds_u": [3.6, 3.6], "odds_b": [3.5, 1.97],
        "nt_p_h": [0.47, 0.27], "nt_p_u": [0.26, 0.26], "nt_p_b": [0.27, 0.47],
        "nt_lam_h": [1.6, 1.1], "nt_lam_b": [1.1, 1.6],
        "nt_tips_hub": ["H", "B"], "nt_tips_resultat": ["1-1", "1-1"], "nt_p_tips_resultat": [0.12, 0.12],
    })
    fasit = pd.DataFrame({"id": [1, 2], "maal_h": [2, 1], "maal_b": [0, 1]})
    e = kamp._evaluer_rader(pr, fasit).set_index("fixture")
    assert e.loc[1, "treff_hub"] == 1 and e.loc[1, "treff_resultat"] == 1
    assert e.loc[1, "nt_treff_resultat"] == 0
    assert e.loc[2, "utfall"] == "U" and e.loc[2, "treff_hub"] == 0
    assert e.loc[2, "treff_resultat"] == 1 and e.loc[2, "nt_treff_resultat"] == 1
    assert e.loc[2, "logloss"] == pytest.approx(-np.log(0.25))


# ------------------------------------------------------------------ korrekt resultat

def test_korrekt_resultat_sett_fra_hjemmelaget():
    kamp_ = {"markets": [{"name": "Korrekt resultat", "selections": [
        {"name": "Ipswich Town  2 - 1", "hadvalue": "H", "currentpriceup": "21", "currentpricedown": "2"},
        {"name": "Newcastle United  2 - 0", "hadvalue": "A", "currentpriceup": "10", "currentpricedown": "1"},
        {"name": "Newcastle United 3-2", "hadvalue": "A", "currentpriceup": "17", "currentpricedown": "1"},
        {"name": "Uavgjort 1 - 1", "hadvalue": "D", "currentpriceup": "13", "currentpricedown": "2"},
        {"name": "Annet resultat", "hadvalue": None, "currentpriceup": "19", "currentpricedown": "1"},
    ]}]}
    odds = nt.tolk_korrekt(kamp_)
    assert odds == {"2-1": 11.5, "0-2": 11.0, "2-3": 18.0, "1-1": 7.5, "annet": 20.0}
    assert nt.fra_tekst(nt.til_tekst(odds)) == odds
    p = nt.korrekt_sannsynligheter(odds)
    assert sum(p.values()) == pytest.approx(1.0)


def test_resultat_logloss_paa_nts_inndeling():
    """Et resultat NT ikke lister, måles som «annet» for både modell og NT."""
    pr = pd.DataFrame({
        "gw": 15, "fixture": [1, 2], "avspark": ["2026-12-12T15:00:00Z"] * 2,
        "hjemme": ["LIV", "IPS"], "borte": ["LEE", "NEW"],
        "lam_h": [1.5, 1.2], "lam_b": [1.0, 1.3], "skala": 1.0, "rho": 0.0,
        "p_h": [0.5, 0.35], "p_u": [0.25, 0.27], "p_b": [0.25, 0.38],
        "tips_hub": ["H", "B"], "tips_resultat": ["1-1", "1-1"], "p_tips_resultat": [0.11, 0.12],
        "odds_h": [1.97, 3.5], "odds_u": [3.6, 3.6], "odds_b": [3.5, 1.97],
        "nt_p_h": [0.47, 0.27], "nt_p_u": [0.26, 0.26], "nt_p_b": [0.27, 0.47],
        "nt_lam_h": [1.6, 1.1], "nt_lam_b": [1.1, 1.6],
        "nt_tips_hub": ["H", "B"], "nt_tips_resultat": ["1-0", "0-1"], "nt_p_tips_resultat": [0.12, 0.12],
        "nt_korrekt": ["1-0:5;1-1:5;annet:2.5", "0-1:4;annet:1.25"],
    })
    fasit = pd.DataFrame({"id": [1, 2], "maal_h": [1, 4], "maal_b": [0, 4]})
    e = kamp._evaluer_rader(pr, fasit).set_index("fixture")
    m1 = modell.resultatmatrise(1.5, 1.0)
    assert e.loc[1, "logloss_resultat"] == pytest.approx(-np.log(m1[1, 0]))
    assert e.loc[1, "nt_logloss_resultat"] == pytest.approx(-np.log(0.25))
    m2 = modell.resultatmatrise(1.2, 1.3)
    assert e.loc[2, "logloss_resultat"] == pytest.approx(-np.log(1 - m2[0, 1]))
    assert e.loc[2, "nt_logloss_resultat"] == pytest.approx(-np.log(0.8 / 1.05))   # marginen fjernet
    assert e.loc[1, "nt_treff_resultat"] == 1 and e.loc[2, "nt_treff_resultat"] == 0


# ------------------------------------------------------------------ ukerutinen

def _modellrader(fixtures_avspark, p_h=0.5):
    lh, lb = np.array([1.5] * len(fixtures_avspark)), np.array([1.0] * len(fixtures_avspark))
    return pd.DataFrame({
        "gw": 15, "fixture": list(fixtures_avspark), "avspark": list(fixtures_avspark.values()),
        "hjemme": ["LIV", "IPS"][:len(lh)], "borte": ["LEE", "NEW"][:len(lh)],
        "lam_h": lh, "lam_b": lb, "skala": 1.0, "rho": 0.0,
        "p_h": p_h, "p_u": 0.25, "p_b": 0.75 - p_h,
        "tips_hub": "H", "tips_resultat": "1-1", "p_tips_resultat": 0.11,
    })


@pytest.fixture
def isolert(tmp_path, monkeypatch):
    """kamp.py og nt.py peker til en tom mappe; ingen nettverk, ingen ekte data endres."""
    monkeypatch.setattr(kamp, "RUNDER", tmp_path / "runder")
    monkeypatch.setattr(kamp, "LOGG", tmp_path / "logg.csv")
    monkeypatch.setattr(nt, "ODDS_CSV", tmp_path / "odds.csv")
    monkeypatch.setattr(nt, "KORREKT_CSV", tmp_path / "korrekt.csv")
    monkeypatch.setattr(kamp, "_meta", lambda: {"next_event": 15, "fetched_at": "2026-12-07T19:00:00Z"})
    monkeypatch.setattr(kamp, "_fasit", lambda: pd.DataFrame(columns=["id", "maal_h", "maal_b"]))

    def ingen_nett(*a, **k):
        raise ConnectionError("ingen nettverk i testene")
    monkeypatch.setattr(nt, "hent_og_lagre", ingen_nett)
    return tmp_path


def test_prognose_lages_aldri_for_kamp_som_har_startet(isolert, monkeypatch):
    avspark = {1: "2026-12-12T15:00:00Z", 2: "2026-12-13T14:00:00Z"}
    monkeypatch.setattr(kamp, "_modellrader", lambda gw, kal: _modellrader(avspark, p_h=0.5))
    monkeypatch.setattr(kamp, "_naa", lambda: pd.Timestamp("2026-12-12T16:00:00Z"))
    r = kamp.prognose(15, hent=False, vis=False)
    assert list(r.fixture) == [2]                     # kamp 1 hadde startet: ingen prognose i ettertid

    # Etter avspark i kamp 2 er prognosen låst, selv om modellen har endret seg.
    monkeypatch.setattr(kamp, "_modellrader", lambda gw, kal: _modellrader(avspark, p_h=0.2))
    monkeypatch.setattr(kamp, "_naa", lambda: pd.Timestamp("2026-12-13T15:00:00Z"))
    r2 = kamp.prognose(15, hent=False, vis=False)
    assert list(r2.fixture) == [2] and r2.p_h.iloc[0] == pytest.approx(0.5)


def test_uke_feiler_aldri_hardt(isolert, monkeypatch, capsys):
    avspark = {1: "2026-12-12T15:00:00Z", 2: "2026-12-13T14:00:00Z"}
    monkeypatch.setattr(kamp, "_modellrader", lambda gw, kal: _modellrader(avspark))
    monkeypatch.setattr(kamp, "_naa", lambda: pd.Timestamp("2026-12-12T10:00:00Z"))
    assert kamp.uke() == 0
    ut = capsys.readouterr().out
    assert "KAMPPROGNOSE:" in ut and "prognose runde 15: 2 kamper, NT-odds for 0" in ut
    assert "ADVARSEL: henting fra Norsk Tipping feilet" in ut

    def ingen_projeksjoner(gw, kal):
        raise SystemExit("fixture_projections.csv har ingen kamper i runde 15")
    monkeypatch.setattr(kamp, "_modellrader", ingen_projeksjoner)
    assert kamp.uke() == 0
    assert "ADVARSEL: prognosen feilet" in capsys.readouterr().out


# ------------------------------------------------------------------ stilling som passer med tipset

def test_stilling_ligger_innenfor_tipset_utfall():
    m = modell.resultatmatrise(1.3, 1.25, rho=-0.07)
    assert modell.mest_sannsynlige(m)[:2] == (1, 1)          # ubetinget blir det 1-1
    for u in range(3):
        a, b, p = modell.mest_sannsynlige_innen(m, u)
        assert int(maal.utfall(a, b)) == u and p == pytest.approx(m[a, b])
    assert modell.mest_sannsynlige_innen(m, 0)[:2] in [(1, 0), (2, 1)]


def test_nt_stilling_fra_korrekt_resultat_og_reserve_fra_hub():
    r = pd.Series({"nt_tips_hub": "H", "nt_korrekt": "1-0:5;2-1:6;1-1:4.5;0-1:7;annet:3",
                   "nt_lam_h": 1.4, "nt_lam_b": 1.0, "rho": 0.0})
    assert kamp._nt_stilling(r)[0] == "1-0"                   # 1-1 er lavest, men ikke H
    r2 = r.copy()
    r2["nt_korrekt"] = np.nan                                 # uten resultatmarked: fra HUB-λ
    assert int(maal.utfall(*map(int, kamp._nt_stilling(r2)[0].split("-")))) == 0
    r3 = r.copy()
    r3["nt_tips_hub"] = np.nan                                # ingen NT-odds i det hele tatt
    assert kamp._nt_stilling(r3)[0] == ""


def test_evaluering_maaler_stilling_ogsaa_for_eldre_prognoser():
    pr = pd.DataFrame({
        "gw": 15, "fixture": [1], "avspark": ["2026-12-12T15:00:00Z"],
        "hjemme": ["LIV"], "borte": ["LEE"], "lam_h": [2.0], "lam_b": [0.8], "skala": 1.0, "rho": 0.0,
        "p_h": [0.6], "p_u": [0.25], "p_b": [0.15], "tips_hub": ["H"], "tips_resultat": ["1-1"],
        "p_tips_resultat": [0.1], "odds_h": [1.6], "odds_u": [4.0], "odds_b": [5.5],
        "nt_p_h": [0.6], "nt_p_u": [0.24], "nt_p_b": [0.16], "nt_lam_h": [1.9], "nt_lam_b": [0.9],
        "nt_tips_hub": ["H"], "nt_tips_resultat": ["1-1"], "nt_p_tips_resultat": [0.11],
    })                                                        # laget før stillingen ble lagret
    fasit = pd.DataFrame({"id": [1], "maal_h": [2], "maal_b": [0]})
    e = kamp._evaluer_rader(pr, fasit).iloc[0]
    forventet = "%d-%d" % modell.mest_sannsynlige_innen(modell.resultatmatrise(2.0, 0.8), 0)[:2]
    assert e.tips_stilling == forventet
    assert e.treff_stilling == float(forventet == "2-0")
    assert e.treff_resultat == 0 and e.nt_tips_stilling != ""
