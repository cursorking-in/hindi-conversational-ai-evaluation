import csv, json
from pathlib import Path
from collections import Counter

base = Path(__file__).parent
rows = [json.loads(line) for line in (base/'conversation.jsonl').read_text(encoding='utf8').splitlines()]
with (base/'conversation.csv').open(encoding='utf-8-sig', newline='') as file:
    if list(csv.DictReader(file)) != [{k:str(v) for k,v in row.items()} for row in rows]:
        raise ValueError('CSV and JSONL differ')
if [r['turn_id'] for r in rows] != [f'T{i:03}' for i in range(1,74)]:
    raise ValueError('Missing or unordered turns')
if Counter(r['decision'] for r in rows) != dict(Context=54, Keep=6, Revise=9, Verify=3, Escalate=1):
    raise ValueError('Unexpected review counts')
for r in rows:
    for field in ['note','candidate_hi','rationale','acceptance_check']:
        if bool(r[field]) != (r['decision'] != 'Context'):
            raise ValueError((r['turn_id'],field))
print('73 ordered turns and 19 reviews verified')
