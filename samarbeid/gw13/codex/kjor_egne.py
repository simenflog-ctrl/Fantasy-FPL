"""Egne scenarioer kjøres utelukkende gjennom uendret ukemotor."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'samarbeid/motor'))
import kjor

uke = ROOT / 'samarbeid/gw13'
oppsett = json.loads((uke / 'motor/oppsett.json').read_text())
oppsett['fh_start'] = 18
oppsett['felles_chip'] = {'FH': 18}
oppsett['skadesim']['trekk'] = 0
oppsett['alternativer'] += [
    {'navn': 'Codex_Barnes', 'ut': [427], 'inn': [453]},
    {'navn': 'Codex_Wirtz', 'ut': [427], 'inn': [366]},
    {'navn': 'Codex_DH', 'ut': [427], 'inn': [236]},
    {'navn': 'Codex_Barnes_Silva', 'ut': [427, 330], 'inn': [453, 566]},
    {'navn': 'Codex_Barnes_DH', 'ut': [427, 183], 'inn': [453, 236]},
    {'navn': 'Codex_Barnes_Jackson', 'ut': [427, 165], 'inn': [453, 166]},
    {'navn': 'Codex_Odegaard', 'ut': [15], 'inn': [453]},
    {'navn': 'Codex_Odegaard_Rogers', 'ut': [15, 427], 'inn': [453, 40]},
]
# Barry identifiseres entydig fra fryste data, slik at ingen annen spiller selges.
b = json.loads((uke / 'data/bootstrap.json').read_text())
barry = [e['id'] for e in b['elements'] if e['web_name'] == 'Barry']
assert len(barry) == 1
next(a for a in oppsett['alternativer'] if a['navn'] == 'Codex_Barnes_Jackson')['ut'] = [427, barry[0]]
ut = uke / 'codex/fh18_egne'
ut.mkdir(exist_ok=True)
(ut / 'oppsett.json').write_text(json.dumps(oppsett, ensure_ascii=False, indent=2))
kjor.kjor(uke, ut=ut, oppsett=oppsett)
