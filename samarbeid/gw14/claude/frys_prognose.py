"""Fryser prognosen for R14 før fristen: anbefalt Free Hit-lag, rull og beste vanlige bytte (se `beslutning.md`).

Kopiert fra `gw13/claude/frys_prognose.py`. Endret: R14 er Free Hit-runden, så bare R14 regnes (laget går tilbake i R15).
Free Hit-laget gis som hel tropp (`tropp=`), ikke som bytter fra dagens tropp. Spillerpoengene er main-motorens
`motor/spillerpoeng.csv` (byte-lik grenens, `codex/main_mot_fh14_filer.csv`).
Elleveren og kapteinen er fastlåst; ingen automatiske innbytter er regnet med. Rull og alternativet får elleveren som maksimerer
blandingen (50/50) i R14 innen lovlige formasjoner; anbefalt plan bruker motorens ellever (`codex/fh_naa/planer.json`, A_FH14).
Skriver `prognose/prognose_R14.json` og `prognose/SHA256SUMS`. Kjør fra repoets rot.
Prognosen skal ikke endres etter fristen 2026-12-05 11:00 UTC.
"""
import hashlib
import itertools
import json
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

ROOT = Path("samarbeid/gw14")
SP = pd.read_csv(ROOT / "motor/spillerpoeng.csv")
BOOT = json.load(open(ROOT / "data/bootstrap.json"))
NAME = {e["id"]: e["web_name"] for e in BOOT["elements"]}
POS = {e["id"]: e["element_type"] for e in BOOT["elements"]}
RUNDER = [14]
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


def squad_after(inn, ut, tropp=None):
    s = list(tropp) if tropp else [e for e in TROPP if e not in ut] + inn
    assert len(s) == 15 and len(set(s)) == 15
    return s


def plan(beskr, inn, ut, bank, kaptein, vise, xi=None, benk=None, tropp=None, chip=None):
    s = squad_after(inn, ut, tropp)
    bx, bb = best_xi(s)
    if xi is None:
        xi, benk = bx, bb
    assert sorted(xi + benk) == sorted(s), "ellever + benk må være troppen etter byttene"
    return dict(beskrivelse=beskr, bytter_inn=inn, bytter_ut=ut, trekk=0, bank=bank, chip=chip,
                elleve=xi, benk=benk, kaptein=kaptein, visekaptein=vise,
                elleve_blanding_R14_maks=round(sum(BLEND.get(e, 0) for e in bx), 2),
                elleve_blanding_R14=round(sum(BLEND.get(e, 0) for e in xi), 2))


# Fra beslutning.md.
FH_XI = [385, 60, 334, 566, 68, 426, 453, 480, 166, 346, 411]
FH_BENK = [250, 449, 304, 289]
PLANS = {
    "anbefalt": plan("Free Hit i R14 (A_FH14, grenens motor); kaptein B.Fernandes, vise Haaland",
                     inn=[60, 166, 250, 289, 304, 334, 346, 426, 449, 480], ut=[4, 15, 112, 115, 124, 183, 249, 332, 379, 572],
                     bank=1.5, kaptein=426, vise=411, xi=FH_XI, benk=FH_BENK, tropp=FH_XI + FH_BENK, chip="FH"),
    "rull": plan("Rull: ingen bytter; kaptein Haaland, vise Tavernier", inn=[], ut=[], bank=1.5, kaptein=411, vise=68),
    "uten_fh": plan("Reserve uten Free Hit: Van Hecke -> Muharemović; kaptein Haaland, vise Tavernier",
                    inn=[334], ut=[112], bank=1.4, kaptein=411, vise=68),
}
SAMMENLIGN = [("anbefalt", "rull"), ("anbefalt", "uten_fh"), ("uten_fh", "rull")]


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
    "frist_utc": "2026-12-05T11:00:00Z",
    "data_hentet_utc": open(ROOT / "data/fetched_at.txt").read().strip(),
    "lag_id": 7089878,
    "merknad": "Faste ellever og kaptein. Ingen autobytter. Bare R14 (anbefalt er Free Hit; laget går tilbake i R15). "
               "Poengsett fra ukemotoren (motor/spillerpoeng.csv): 'codex' og 'repo_hybrid'. Free Hit nå er regnet med grenens motor "
               "(claude/xenodochial-swartz-6de304, ikke flettet), som gir byte-like spillerpoeng.",
    "planer": {},
}
for key, p in PLANS.items():
    e = dict(p)
    for f in ("bytter_inn", "bytter_ut", "elleve", "benk"):
        e[f] = [NAME[i] for i in p[f]]
    e["kaptein"], e["visekaptein"] = NAME[p["kaptein"]], NAME[p["visekaptein"]]
    for col in ("codex", "repo_hybrid"):
        r = lineup_points(p["elleve"], p["kaptein"], RUNDER, col)
        e[f"forventet_{col}"] = {"R14": round(r[14] - p["trekk"], 2)}
        e[f"spiller_xp_R14_{col}"] = {NAME[i]: round(float(R1[col].get(i, 0.0)), 2) for i in p["elleve"] + p["benk"]}
    out["planer"][key] = e
for a, b in SAMMENLIGN:
    A, B = out["planer"][a], out["planer"][b]
    out[f"forventet_gevinst_{a}_minus_{b}"] = {
        col: {k: round(A[f"forventet_{col}"][k] - B[f"forventet_{col}"][k], 2) for k in ("R14",)}
        for col in ("codex", "repo_hybrid")}

d = ROOT / "prognose"
d.mkdir(exist_ok=True)
path = d / "prognose_R14.json"
if path.exists():
    raise SystemExit(f"{path} finnes allerede. Prognosen er frosset og skal ikke overskrives.")
path.write_text(json.dumps(out, ensure_ascii=False, indent=1))
files = [path, ROOT / "motor/spillerpoeng.csv", ROOT / "codex/fh_naa/spillerpoeng.csv", ROOT / "motor/input/expected_points.csv",
         ROOT / "motor/input/player_matches.csv", ROOT / "data/bootstrap.json", ROOT / "data/fixtures.json"]
(d / "SHA256SUMS").write_text("".join(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(ROOT)}\n" for f in files))
print(json.dumps({k: v for k, v in out.items() if k.startswith("forventet_gevinst")}, indent=1, ensure_ascii=False))
for k, v in out["planer"].items():
    print(k, v["elleve"], v["benk"], v["forventet_codex"], v["forventet_repo_hybrid"],
          v["elleve_blanding_R14"], v["elleve_blanding_R14_maks"])
