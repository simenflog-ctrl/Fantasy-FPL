"""Følsomhetstest (Claude, 30. nov): Mbeumo uten minuttoverstyring (frisk, vanlig spilletid). Uendret motor.

Samme oppsett som motor/oppsett.json (fh_start 18), men overstyringsfilen har bare Bogle-raden, og skadesimuleringen er av.
Skriver bare i claude/sens_mbeumo_frisk/. Kjør fra repoets rot.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'samarbeid/motor'))
import kjor  # noqa: E402

uke = ROOT / 'samarbeid/gw13'
o = json.loads((uke / 'motor/oppsett.json').read_text())
o['overstyringer'] = 'claude/minutter_overstyring_mbeumo_frisk.csv'
o['felles_chip'] = {'FH': 18}
o['skadesim']['trekk'] = 0
ut = uke / 'claude/sens_mbeumo_frisk'
ut.mkdir(exist_ok=True)
(ut / 'oppsett.json').write_text(json.dumps(o, ensure_ascii=False, indent=2))
kjor.kjor(uke, ut=ut, oppsett=o)
