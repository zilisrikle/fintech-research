"""Check repository references with Python 3.9+ (standard library only)."""
import csv
import datetime
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit, unquote

root = Path(__file__).resolve().parents[1]
errors = []


def check(ok, msg):
    if not ok:
        errors.append(msg)


def records(name):
    with (root / name).open(encoding='utf-8', newline='') as file:
        reader = csv.DictReader(file)
        rows = list(reader)
    check(bool(rows), f'{name}: empty')
    seen = set()
    for i, row in enumerate(rows, 2):
        if None in row or not all(v and v.strip() for v in row.values()):
            errors.append(f'{name}:{i}: malformed or missing value')
            continue
        check(row['id'] not in seen, f'{name}:{i}: duplicate {row["id"]}')
        seen.add(row['id'])
        yield row


sources = {}
for item in records('sources/registry.csv'):
    key = item['id']
    check(re.fullmatch(r'SRC-\d{3,}', key), f'invalid id {key}')
    check(item['kind'] in ('primary', 'secondary', 'dataset'), f'{key}: kind')
    url = urlsplit(item['url'])
    check(url.scheme == 'https' and url.hostname, f'{key}: URL')
    try:
        datetime.date.fromisoformat(item['accessed'])
    except ValueError:
        errors.append(f'{key}: date')
    sources[key] = item

watch = list(records('monitoring/watchlist.csv'))
for row in watch:
    for sid in row['sources'].split('|'):
        check(sid in sources, f'{row["id"]}: unknown source {sid}')

skills = list((root / 'skills').glob('*/SKILL.md'))
check(bool(skills), 'No workflows found')
agent_text = (root / 'AGENTS.md').read_text(encoding='utf-8')
for p in skills:
    content = p.read_text(encoding='utf-8')
    check(content.startswith('---\nname: ' + p.parent.name + '\ndescription: '),
          f'{p}: front matter mismatch')
    check(str(p.relative_to(root)) in agent_text, f'{p}: missing route')

for p in root.rglob('*.md'):
    if any(part.startswith('.') for part in p.relative_to(root).parts):
        continue
    txt = p.read_text(encoding='utf-8')
    for sid in set(re.findall(r'SRC-\d+', txt)):
        check(sid in sources, f'{p}: unknown source {sid}')
    for target in re.findall(r'\]\(([^)\s]+)\)', txt):
        url = urlsplit(target)
        if not url.scheme and url.path:
            check((p.parent / unquote(url.path)).exists(), f'{p}: broken {target}')

if errors:
    sys.exit('\n'.join(errors))
print(f'OK: {len(skills)} workflows, {len(sources)} sources, {len(watch)} watch items and local Markdown paths.')
