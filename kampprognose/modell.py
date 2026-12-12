"""
Fra forventede mål til kampsannsynligheter.

Forventede mål (λ) per lag per kamp kommer ferdig fra FPL-motorens lagstyrke-
modell (M1, `src/team_strength.py` → `data/derived/fixture_projections.csv`):

    log λ_hjemme = μ + att_h − def_b + h        log λ_borte = μ + att_b − def_h

Denne modulen legger bare på det siste steget, resultatmatrisen:

    P(x, y) = Poisson(x; k·λ_h) · Poisson(y; k·λ_b) · τ(x, y; ρ)

k skalerer fra xG-skala til målskala, og τ er Dixon-Coles-korreksjonen for
0-0, 1-0, 0-1 og 1-1 (ρ < 0 gir flere uavgjorte). Begge kalibreres på
historiske kamper (`kamp.py backtest`) og lagres i `kalibrering.json`.

Fra matrisen faller alt ut: H/U/B er summen under, på og over diagonalen,
og «tipset resultat» er cellen med høyest sannsynlighet.

Oddsen gjøres om til sannsynligheter med samme maskineri baklengs: marginen
fjernes proporsjonalt, og så finnes de λ-ene som gir akkurat de H/U/B-
sannsynlighetene. Da får markedet også en resultatmatrise, og modell og
odds kan sammenlignes på eksakt resultat, ikke bare på H/U/B.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

HER = Path(__file__).resolve().parent
KALIBRERING = HER / "kalibrering.json"

MAKS_MAAL = 10
_G = np.arange(MAKS_MAAL + 1)
_FAK = np.array([math.factorial(int(g)) for g in _G], dtype=float)


def les_kalibrering() -> dict:
    if KALIBRERING.exists():
        return json.loads(KALIBRERING.read_text())
    return {"skala": 1.0, "rho": 0.0}


def _poisson(lam: np.ndarray) -> np.ndarray:
    """(n,) → (n, MAKS_MAAL+1)."""
    lam = np.asarray(lam, dtype=float)[:, None]
    return np.exp(-lam) * lam ** _G / _FAK


def resultatmatriser(lh, lb, rho: float = 0.0, skala: float = 1.0) -> np.ndarray:
    """Vektorisert: λ-er for n kamper → (n, 11, 11), rad = hjemmemål, kolonne = bortemål."""
    lh = np.atleast_1d(np.asarray(lh, dtype=float)) * skala
    lb = np.atleast_1d(np.asarray(lb, dtype=float)) * skala
    m = _poisson(lh)[:, :, None] * _poisson(lb)[:, None, :]
    if rho:
        m[:, 0, 0] *= 1 - lh * lb * rho
        m[:, 0, 1] *= 1 + lh * rho
        m[:, 1, 0] *= 1 + lb * rho
        m[:, 1, 1] *= 1 - rho
    m = np.clip(m, 1e-15, None)
    return m / m.sum(axis=(1, 2), keepdims=True)


def resultatmatrise(lh: float, lb: float, rho: float = 0.0, skala: float = 1.0) -> np.ndarray:
    return resultatmatriser([lh], [lb], rho, skala)[0]


_UNDER = np.tril(np.ones((MAKS_MAAL + 1,) * 2), -1).astype(bool)
_OVER = _UNDER.T
_DIAG = np.eye(MAKS_MAAL + 1, dtype=bool)


def hub(m: np.ndarray) -> np.ndarray:
    """Resultatmatrise(r) → [P(H), P(U), P(B)]. Tåler både (11,11) og (n,11,11)."""
    return np.stack([m[..., _UNDER].sum(-1), m[..., _DIAG].sum(-1), m[..., _OVER].sum(-1)], -1)


def mest_sannsynlige(m: np.ndarray) -> tuple:
    """(hjemmemål, bortemål, sannsynlighet) for den mest sannsynlige cellen."""
    x, y = np.unravel_index(int(np.argmax(m)), m.shape)
    return int(x), int(y), float(m[x, y])


def mest_sannsynlige_innen(m: np.ndarray, utfall: int) -> tuple:
    """
    Den mest sannsynlige cellen innenfor et utfall (0 = H, 1 = U, 2 = B): «stillingen
    som passer med tipset». Gir færre treff enn `mest_sannsynlige` over tid, men den
    henger sammen med H/U/B-tipset.
    """
    maske = (_UNDER, _DIAG, _OVER)[int(utfall)]
    x, y = np.unravel_index(int(np.argmax(np.where(maske, m, -1.0))), m.shape)
    return int(x), int(y), float(m[x, y])


def fra_odds(odds_h: float, odds_u: float, odds_b: float) -> tuple:
    """Desimalodds → (sannsynligheter uten margin, margin). Marginen fjernes proporsjonalt."""
    inv = np.array([1 / odds_h, 1 / odds_u, 1 / odds_b], dtype=float)
    return inv / inv.sum(), float(inv.sum() - 1)


def implisitte_lambda(p: np.ndarray, rho: float = 0.0) -> tuple:
    """De forventede målene som gir akkurat disse H/U/B-sannsynlighetene."""
    p = np.asarray(p, dtype=float)

    def feil(z):
        return float(np.sum((hub(resultatmatrise(math.exp(z[0]), math.exp(z[1]), rho)) - p) ** 2))

    # Start fra et rimelig gjett: favoritten får flest mål.
    z0 = np.log([1.35 * (1 + p[0] - p[2]), 1.35 * (1 + p[2] - p[0])])
    res = minimize(feil, z0, method="Nelder-Mead",
                   options={"xatol": 1e-6, "fatol": 1e-12, "maxiter": 2000})
    return float(math.exp(res.x[0])), float(math.exp(res.x[1]))


def kalibrer(lh, lb, maal_h, maal_b) -> dict:
    """
    Finn skala k og Dixon-Coles ρ som gir de faktiske resultatene høyest
    sannsynlighet. To parametre over hundrevis av kamper: lite rom for
    overtilpasning, men de måles likevel utenfor utvalget (inneværende sesong).
    """
    lh, lb = np.asarray(lh, float), np.asarray(lb, float)
    x = np.minimum(np.asarray(maal_h, int), MAKS_MAAL)
    y = np.minimum(np.asarray(maal_b, int), MAKS_MAAL)
    idx = np.arange(len(lh))

    def nll(par):
        k, rho = par
        m = resultatmatriser(lh, lb, rho=rho, skala=k)
        return -float(np.sum(np.log(m[idx, x, y])))

    res = minimize(nll, [1.0, 0.0], method="L-BFGS-B",
                   bounds=[(0.6, 1.5), (-0.3, 0.3)])
    return {"skala": round(float(res.x[0]), 4), "rho": round(float(res.x[1]), 4),
            "nll_per_kamp": round(res.fun / len(lh), 4),
            "nll_per_kamp_ukalibrert": round(nll([1.0, 0.0]) / len(lh), 4),
            "n_kamper": int(len(lh))}
