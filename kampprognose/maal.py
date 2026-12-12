"""
Målene som avgjør om modellen er god, og om den slår oddsen.

Treffprosent er det enkleste å forstå, men det sier lite: favoritten vinner
uansett ofte, og uavgjort er nesten aldri det mest sannsynlige utfallet. Derfor
måles også hvor gode sannsynlighetene er:

    logloss   −log P(det som skjedde). Lavere er bedre. Straffer selvsikre bom hardt.
    RPS       rangert sannsynlighetsscore for H/U/B. Lavere er bedre. Standardmålet
              for fotball, fordi det vet at U ligger mellom H og B.
    Brier     kvadrert avvik over de tre utfallene. Lavere er bedre.

Utfall kodes 0 = H (hjemmeseier), 1 = U (uavgjort), 2 = B (borteseier).
"""

from __future__ import annotations

import numpy as np

TEGN = np.array(["H", "U", "B"])


def utfall(maal_h, maal_b) -> np.ndarray:
    mh, mb = np.asarray(maal_h), np.asarray(maal_b)
    return np.where(mh > mb, 0, np.where(mh == mb, 1, 2))


def logloss(p: np.ndarray, o: np.ndarray) -> np.ndarray:
    p = np.asarray(p, float)
    return -np.log(np.clip(p[np.arange(len(o)), o], 1e-12, 1.0))


def rps(p: np.ndarray, o: np.ndarray) -> np.ndarray:
    p = np.asarray(p, float)
    fasit = np.eye(3)[o]
    cp, cf = np.cumsum(p, 1), np.cumsum(fasit, 1)
    return 0.5 * ((cp[:, 0] - cf[:, 0]) ** 2 + (cp[:, 1] - cf[:, 1]) ** 2)


def brier(p: np.ndarray, o: np.ndarray) -> np.ndarray:
    return np.sum((np.asarray(p, float) - np.eye(3)[o]) ** 2, 1)


def treff(p: np.ndarray, o: np.ndarray) -> np.ndarray:
    return (np.argmax(np.asarray(p, float), 1) == o).astype(float)


def oppsummer(p: np.ndarray, o: np.ndarray) -> dict:
    return {"n": int(len(o)),
            "treff_hub": float(treff(p, o).mean()),
            "logloss": float(logloss(p, o).mean()),
            "rps": float(rps(p, o).mean()),
            "brier": float(brier(p, o).mean()),
            "andel_u_tipset": float((np.argmax(p, 1) == 1).mean()),
            "snitt_p_u": float(np.mean(np.asarray(p)[:, 1]))}
