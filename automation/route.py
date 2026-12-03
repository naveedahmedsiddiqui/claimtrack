"""Emit one GitHub matrix row per newly accepted artifact on protected main."""
import json, os, re, subprocess, sys
from pathlib import Path
pattern = re.compile(r'intent/(CT-[0-9]+-[a-z0-9]+(?:-[a-z0-9]+)*)/(intent|spec|plan)\.md')
next_stage = {'intent': 'design', 'spec': 'plan', 'plan': 'build'}
before, after = sys.argv[1:]
if before == '0' * 40:
    paths = []  # bootstrap push; do not replay historical examples
else:
    paths = subprocess.check_output(['git','diff','--no-renames','--diff-filter=A','--name-only','-z',before,after,'--','intent/']).decode().split('\0')
rows = {}
for path in paths:
    m = pattern.fullmatch(path)
    if not m:
        continue
    change, artifact = m.groups()
    if change in rows:
        sys.exit('Merge intent, spec and plan in separate reviewed PRs: ' + change)
    folder = Path('intent',change)
    for required in ['intent','spec','plan'][:['intent','spec','plan'].index(artifact)+1]:
        if not (folder / (required+'.md')).is_file():
            sys.exit('Missing upstream document: '+str(folder / required))
    rows[change] = {'change': change, 'stage': next_stage[artifact]}
with open(os.environ['GITHUB_OUTPUT'],'a') as f:
    print('rows='+json.dumps(list(rows.values())),file=f)
