"""Reproduserbare scenarioer; originaldata og frosne poengfiler endres ikke."""
from pathlib import Path
import copy
import json
import shutil
import sys

sys.path.insert(0, 'samarbeid/motor')
import kjor

uke = Path('samarbeid/gw16')
rot = uke / 'codex'
oppsett = json.loads((uke / 'motor/oppsett.json').read_text())
oppsett['skadesim']['trekk'] = 0
(rot / 'van_hecke_ute.csv').write_text(
    'id,lag,gw_fra,gw_til,faktor,p_start,forventede_min,kilde\n'
    '112,,16,16,0,,,Codex scenario: ute bare R16\n'
)

for navn in ['pris_bank00', 'van_hecke_frisk', 'van_hecke_ute']:
    o = copy.deepcopy(oppsett)
    kilde = uke
    if navn == 'pris_bank00':
        o['bank'] = 0.0
    elif navn == 'van_hecke_ute':
        o['overstyringer'] = str((rot / 'van_hecke_ute.csv').resolve())
    else:
        kilde = rot / 'frisk_grunnlag'
        shutil.copytree(uke / 'data', kilde / 'data', dirs_exist_ok=True)
        (kilde / 'motor').mkdir(exist_ok=True)
        link = kilde / 'motor/input'
        if not link.exists():
            link.symlink_to((uke / 'motor/input').resolve(), target_is_directory=True)
        (kilde / 'claude').mkdir(exist_ok=True)
        shutil.copy2(uke / 'claude/minutter_overstyring.csv', kilde / 'claude/minutter_overstyring.csv')
        f = kilde / 'data/bootstrap.json'
        data = json.loads(f.read_text())
        for spiller in data['elements']:
            if spiller['id'] == 112:
                spiller.update(status='a', chance_of_playing_next_round=100,
                               chance_of_playing_this_round=100, news='')
        f.write_text(json.dumps(data, ensure_ascii=False))
    print('START', navn, flush=True)
    kjor.kjor(str(kilde), ut=str(rot / navn), oppsett=o)
    print('FERDIG', navn, flush=True)
