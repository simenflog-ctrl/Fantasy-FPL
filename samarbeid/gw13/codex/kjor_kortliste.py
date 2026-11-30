"""Paret skadestress for de aktuelle handlingene via ukemotoren."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT/'samarbeid/motor'))
import kjor

uke = ROOT/'samarbeid/gw13'
o = json.loads((uke/'motor/oppsett.json').read_text())
o.update(fh_start=18, felles_chip={'FH':18}, maks_bytter=0)
o['alternativer'] = [
    {'navn':'Behold_Odegaard','ut':[330,427],'inn':[453,566]},
    {'navn':'Enkel_GW','ut':[427],'inn':[480]},
    {'navn':'Selg_Odegaard','ut':[15,427],'inn':[453,480]},
]
ut=uke/'codex/kortliste_skadesim'
ut.mkdir(exist_ok=True)
(ut/'oppsett.json').write_text(json.dumps(o,ensure_ascii=False,indent=2))
kjor.kjor(uke,ut=ut,oppsett=o)
