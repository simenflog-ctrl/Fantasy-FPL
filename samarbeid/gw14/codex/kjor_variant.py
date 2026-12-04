"""Kjør uendret ukemotor med et lagret alternativt oppsett; ingen egen modell."""
import sys, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
name = sys.argv[1]
branch = '--gren' in sys.argv
motorpath = ROOT / ('.claude/worktrees/xenodochial-swartz-6de304/samarbeid/motor' if branch else 'samarbeid/motor')
sys.path.insert(0, str(motorpath))
import kjor
out = ROOT / 'samarbeid/gw14/codex' / name
oppsett = json.loads((out / 'oppsett.json').read_text())
print('Motor:', kjor.__file__, flush=True)
uke = Path(oppsett.pop('_uke_mappe', ROOT / 'samarbeid/gw14'))
print('Ukegrunnlag:', uke, flush=True)
kjor.kjor(uke, ut=out, oppsett=oppsett)
