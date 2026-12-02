#!/usr/bin/env python3
import json, pathlib, re, sys
root=pathlib.Path(__file__).resolve().parents[1]
vs=json.loads((root/'data/variants.json').read_text(encoding='utf-8'))
assert len(vs)==15 and len({v['variant'] for v in vs})==15
assert len([v for v in vs if not v.get("reserve",False)])==14
assert len({v['unit_code'] for v in vs})==15
for p in ['compose.yaml','.devcontainer/devcontainer.json','nginx/default.conf','app/server.mjs','database/001_schema.sql',
          'docs/README.md', 'docs/common/README.md',
          'docs/sprint-01/README.md',
          'scripts/preflight.sh', 'scripts/select_variant.py',
          'scripts/import_seed.sh', 'scripts/check_lab.py']:
 assert (root/p).is_file(),p
j=json.loads((root/'.devcontainer/devcontainer.json').read_text())
assert j['portsAttributes']['8080']['visibility']=='private'
compose=(root/'compose.yaml').read_text(); assert '127.0.0.1:8080:80' in compose
print('OK: 14 активных + 1 резервный вариант, файлы среды, приватный порт 8080')
