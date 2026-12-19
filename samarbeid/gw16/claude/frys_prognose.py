"""Fryser prognosen for R16 før fristen: anbefalt plan, rull og Claudes forslag (se `beslutning.md`).

Kopiert fra `gw15/claude/frys_prognose.py`. Endret: R16–R19 med samme ellever (hele motorens horisont), ingen chips i horisonten.
Bruker motorens poengsett (`motor/spillerpoeng.csv`, kolonnene `codex` og `repo_hybrid`); spillerfilen står i `SHA256SUMS`
(prognoseevalueringen bygger på den).
Elleveren og kapteinen er fastlåst; ingen automatiske innbytter er regnet med. Rull og alternativene får elleveren som maksimerer
blandingen (50/50) i R16 innen lovlige formasjoner; anbefalt plan bruker motorens ellever (kontrolleres mot samme regel).
Skriver `prognose/prognose_R16.json` og `prognose/SHA256SUMS`. Kjør fra repoets rot.
Prognosen skal ikke endres etter fristen 2026-12-19 11:00 UTC.
"""
import hashlib
import itertools
import json
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

ROOT = Path("samarbeid/gw16")
SP = pd.read_csv(ROOT / "motor/spillerpoeng.csv")
BOOT = json.load(open(ROOT / "data/bootstrap.json"))
NAME = {e["id"]: e["web_name"] for e in BOOT["elements"]}
POS = {e["id"]: e["element_type"] for e in BOOT["elements"]}
RUNDER = [16, 17, 18, 19]
TROPP = [p["id"] for p in json.load(open(ROOT / "data/salgspriser.json"))]
R1 = SP[SP.gw == RUNDER[0]].set_index("id")
BLEND = (0.5 * R1["codex"] + 0.5 * R1["repo_hybrid"]).to_dict()


def best_xi(squad):
    best = None
    gk = sorted([e for e in squad if POS[e] == 1], key=lambda e: -BLEND.get(e, 0))
    out = [e for e in squad if POS[e] != 1]
    for combo in itertools.combinations(out, 10):
        n = {p: sum(POS[e] == p for e in combo) for p in (2, 3, 4)}
        if n[2] < 3 or n[3] < 2 or n[4] < 1:
            continue
        v = sum(BLEND.get(e, 0) for e in combo)
        if best is None or v > best[0]:
            best = (v, [gk[0]] + list(combo))
    xi = best[1]
    bench = [gk[1]] + sorted([e for e in out if e not in xi], key=lambda e: -BLEND.get(e, 0))
    return xi, bench


def squad_after(inn, ut):
    s = [e for e in TROPP if e not in ut] + inn
    assert len(s) == 15 and len(set(s)) == 15
    return s


def plan(beskr, inn, ut, bank, kaptein, vise, xi=None, benk=None):
    s = squad_after(inn, ut)
    bx, bb = best_xi(s)
    if xi is None:
        xi, benk = bx, bb
    assert sorted(xi + benk) == sorted(s), "ellever + benk må være troppen etter byttene"
    return dict(beskrivelse=beskr, bytter_inn=inn, bytter_ut=ut, trekk=0, bank=bank, chip=None,
                elleve=xi, benk=benk, kaptein=kaptein, visekaptein=vise,
                elleve_blanding_R16_maks=round(sum(BLEND.get(e, 0) for e in bx), 2),
                elleve_blanding_R16=round(sum(BLEND.get(e, 0) for e in xi), 2))


# Fra beslutning.md. ID: Van Hecke 112, O'Nien 539, Jacquet 362, Isak 379, N.Jackson 166, Haaland 411, De Cuyper 115.
# Ellever og benk er motorens R16-oppsett (`claude/onien_skadesim/planer.json`, felles.planer.<plan>.rows[0]; for A, B og Claude_P
# identisk med `motor/planer.json`).
PLANS = {
    "anbefalt": plan("Codex_ONien: Van Hecke → O'Nien (1 gratisbytte, bank 1,3); kaptein Haaland, vise De Cuyper",
                     [539], [112], 1.3, 411, 115,
                     xi=[385, 4, 115, 539, 566, 15, 124, 453, 480, 379, 411], benk=[572, 332, 249, 183]),
    "rull": plan("A: ingen bytter (rull); kaptein Haaland, vise De Cuyper", [], [], 0.1, 411, 115,
                 xi=[385, 4, 115, 332, 566, 15, 124, 453, 480, 379, 411], benk=[572, 249, 183, 112]),
    "jacquet": plan("Claude_P: Van Hecke → Jacquet (bank 0,0); kaptein Haaland, vise De Cuyper", [362], [112], 0.0, 411, 115,
                    xi=[385, 4, 115, 362, 566, 15, 124, 453, 480, 379, 411], benk=[572, 332, 249, 183]),
    "isak_salg": plan("B = X: Isak → N.Jackson (bank 2,2; valgt bort av beslutningsregelen); kaptein Haaland, vise De Cuyper",
                      [166], [379], 2.2, 411, 115,
                      xi=[385, 4, 115, 332, 566, 15, 124, 453, 480, 166, 411], benk=[572, 249, 183, 112]),
}
MERKNAD = ("Faste ellever og kaptein i alle fire runder R16-R19; motorens senere bytter (O'Nien-planen: Justin → Muharemović i R17, "
           "Rudoni, Silva → Gomez, Jacquet i R19) er ikke med. Ingen autobytter. Ingen chips i R16-R19. "
           "Poengsett fra ukemotoren (motor/spillerpoeng.csv): 'codex' og 'repo_hybrid'.")
SAMMENLIGN = [("anbefalt", "rull"), ("jacquet", "anbefalt"), ("isak_salg", "anbefalt")]


def lineup_points(xi, captain, gws, col):
    s = SP[SP.gw.isin(gws)].pivot_table(index="id", columns="gw", values=col, aggfunc="sum").fillna(0.0)
    return {g: round(sum(s.at[e, g] if e in s.index else 0.0 for e in xi) + (s.at[captain, g] if captain in s.index else 0.0), 2)
            for g in gws}


if not PLANS:
    raise SystemExit("PLANS er tom: fyll inn planene fra beslutning.md før frysing.")
assert {"codex", "repo_hybrid"} <= set(SP.columns) and set(RUNDER) <= set(SP.gw)
for p in PLANS.values():
    assert len(p["elleve"]) == 11 and len(p["benk"]) == 4 and len(set(p["elleve"] + p["benk"])) == 15
    assert p["kaptein"] in p["elleve"] and p["visekaptein"] in p["elleve"]

out = {
    "frosset_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    "frist_utc": "2026-12-19T11:00:00Z",
    "data_hentet_utc": open(ROOT / "data/fetched_at.txt").read().strip(),
    "lag_id": 7089878,
    "merknad": MERKNAD,
    "planer": {},
}
for key, p in PLANS.items():
    e = dict(p)
    for f in ("bytter_inn", "bytter_ut", "elleve", "benk"):
        e[f] = [NAME[i] for i in p[f]]
    e["kaptein"], e["visekaptein"] = NAME[p["kaptein"]], NAME[p["visekaptein"]]
    for col in ("codex", "repo_hybrid"):
        r = lineup_points(p["elleve"], p["kaptein"], RUNDER, col)
        e[f"forventet_{col}"] = {"R16": round(r[16] - p["trekk"], 2), "R16_R19": round(sum(r.values()) - p["trekk"], 2)}
        e[f"spiller_xp_R16_{col}"] = {NAME[i]: round(float(R1[col].get(i, 0.0)), 2) for i in p["elleve"] + p["benk"]}
    out["planer"][key] = e
for a, b in SAMMENLIGN:
    A, B = out["planer"][a], out["planer"][b]
    out[f"forventet_gevinst_{a}_minus_{b}"] = {
        col: {k: round(A[f"forventet_{col}"][k] - B[f"forventet_{col}"][k], 2) for k in ("R16", "R16_R19")}
        for col in ("codex", "repo_hybrid")}

d = ROOT / "prognose"
d.mkdir(exist_ok=True)
path = d / "prognose_R16.json"
if path.exists():
    raise SystemExit(f"{path} finnes allerede. Prognosen er frosset og skal ikke overskrives.")
path.write_text(json.dumps(out, ensure_ascii=False, indent=1))
files = [path, ROOT / "motor/spillerpoeng.csv", ROOT / "motor/input/expected_points.csv",
         ROOT / "motor/input/player_matches.csv", ROOT / "data/bootstrap.json", ROOT / "data/fixtures.json"]
(d / "SHA256SUMS").write_text("".join(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(ROOT)}\n" for f in files))
print(json.dumps({k: v for k, v in out.items() if k.startswith("forventet_gevinst")}, indent=1, ensure_ascii=False))
for k, v in out["planer"].items():
    print(k, v["elleve"], v["benk"], v["forventet_codex"], v["forventet_repo_hybrid"],
          v["elleve_blanding_R16"], v["elleve_blanding_R16_maks"])
