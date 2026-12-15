"""Compare one complete rerun against Run 4, ignoring only identical restart rows."""
import sys,json
from pathlib import Path
def index(file):
    rows={}
    for n,line in enumerate(Path(file).read_text().splitlines(),1):
        i=json.loads(line)['index']
        if rows.setdefault(i,line)!=line:raise ValueError('Conflicting index '+str(i))
    if sorted(rows)!=list(range(2380)):raise ValueError('Coverage incomplete')
    print('lines',n,'unique',len(rows),'duplicates',n-len(rows))
    return rows
if index(sys.argv[1])!=index(sys.argv[2]):raise ValueError('Output differs')
print('All 2380 class lines identical by index')
