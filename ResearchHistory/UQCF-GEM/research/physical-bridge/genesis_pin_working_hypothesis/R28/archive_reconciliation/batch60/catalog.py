from pathlib import Path
import csv,sys
root=Path(sys.argv[1])/'Tmp/TOE'
with (root/'round10b_downloads/rotation_curve_corpus_v7_flat.csv').open() as f:
    data=list(csv.DictReader(f))
memo=(root/'round13/Round13Closeout/CHALLENGE13_SUPPORTING_EVIDENCE.md').read_text()
rows=[s.split('|') for s in memo.split('## 4.')[0].splitlines() if s.startswith('| WALLABY')]
hits=equal=0
for r in rows:
    name,n=r[1].strip(),int(r[2])
    matches=[int(float(x['n_points'])) for x in data if x['galaxy'].replace('WALLABY_','WALLABY ')==name]
    assert len(matches)<=1
    print(name,n,matches[0] if matches else 'unmatched')
    hits+=bool(matches)
    equal+=matches==[n]
print('listed, matching IDs, equal counts',len(rows),hits,equal)
