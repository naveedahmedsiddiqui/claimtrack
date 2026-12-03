"""Validate the staged patch in a clean checkout before publishing a branch."""
import re, subprocess, sys
from pathlib import PurePosixPath
stage, change = sys.argv[1:]
paths = subprocess.check_output(['git','diff','--cached','--name-only','--no-renames','-z']).decode().strip('\0').split('\0')
if not all(paths): sys.exit('No proposed change.')
if stage!='build':
    doc = 'spec' if stage=='design' else 'plan'
    if paths != [f'intent/{change}/{doc}.md']: sys.exit('Unexpected document patch.')
else:
    prefixes=('apps/claimtrack-web/','services/claims_api/','packages/claims_contract/','tests/')
    for p in paths:
        if not p.startswith(prefixes) or any(i.startswith('.') for i in PurePosixPath(p).parts) or not re.fullmatch(r'[a-zA-Z0-9_./-]+',p) or p.endswith('__init__.py'):
            sys.exit('Out-of-scope path: '+p)
for item in subprocess.check_output(['git','diff','--cached','--raw','--no-renames','-z']).split(b'\0')[::2]:
    if item and any(m not in (b'100644',b'000000') for m in item[1:].split()[:2]):
        sys.exit('Unexpected file mode.')
