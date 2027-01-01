"""R20-framskriving fra gw19-dataene: troppen etter R19-byttet Rudoni (183) -> Szoboszlai (368), 2 gratisbytter, bank 1,9."""
import json, shutil, sys
from pathlib import Path
W = Path('/Users/simenflogstad/Documents/GitHub/Fantasy-FPL/.claude/worktrees/agent-a771365e850923642')
S = Path('/private/tmp/claude-501/s/661032352232/scratchpad')
mal = S / 'proverun' / 'gw20_proj'
if mal.exists():
    shutil.rmtree(mal)
(mal / 'motor').mkdir(parents=True)
shutil.copytree(W / 'samarbeid/gw19/data', mal / 'data')
shutil.copytree(W / 'samarbeid/gw19/motor/input', mal / 'motor/input')
b = json.load(open(mal / 'data/bootstrap.json'))
E = {e['id']: e for e in b['elements']}
T = {t['id']: t['short_name'] for t in b['teams']}
K = {1: 'GKP', 2: 'DEF', 3: 'MID', 4: 'FWD'}
salg = json.load(open(mal / 'data/salgspriser.json'))
ut, inn = 183, 368
assert any(r['id'] == ut for r in salg) and not any(r['id'] == inn for r in salg)
ute = next(r for r in salg if r['id'] == ut)
e = E[inn]
ny = [r for r in salg if r['id'] != ut] + [dict(id=inn, navn=e['web_name'], lag=T[e['team']], pos=K[e['element_type']],
      kjopspris=e['now_cost'] / 10, napris=e['now_cost'] / 10, salgspris=e['now_cost'] / 10, status=e['status'],
      kilde_kjop='antatt R19-bytte Rudoni -> Szoboszlai (gw19/beslutning.md)')]
bank = round(3.9 + ute['salgspris'] - e['now_cost'] / 10, 1)
json.dump(ny, open(mal / 'data/salgspriser.json', 'w'), ensure_ascii=False, indent=1)
print('bank', bank, 'salgsverdi', round(sum(r['salgspris'] for r in ny), 1), [r['navn'] for r in ny])
oppsett = {"runde": 20, "horisont_til": 29, "gratisbytter": 2, "bank": bank, "vekt_codex": 0.5,
           "chips": {"BB": list(range(20, 30)), "FH": list(range(20, 30))}, "maks_bytter": 4, "alternativer": [],
           "ft_folsomhet": [1, 3], "skadesim": {"trekk": 0}, "behold": [15], "overstyringer": ""}
json.dump(oppsett, open(mal / 'motor/oppsett.json', 'w'), ensure_ascii=False, indent=1)
