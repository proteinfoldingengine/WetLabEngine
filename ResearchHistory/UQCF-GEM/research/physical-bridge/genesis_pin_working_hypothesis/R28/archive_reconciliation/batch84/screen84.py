"""Recheck the 500 archived UTF-8 files from a local cache named ROW.md.
Run python3 screen84.py /path/to/cache next to screen.json. No network calls.
Cache each row's original bytes using the linked frozen root plus its path.
"""
from pathlib import Path
from collections import Counter
import sys, re, json, hashlib
rules={
    'revision':r'withdraw|supersed|corrigendum|errat(?:um|a)\b|retract|correction to|overclaim|is false|incorrectly|invalidat|must be corrected',
    'obstruction':r'counterexample|obstruction|no.go\b|cannot|not sufficient|impossib|fails? (?:to|on|for|if)|not forced',
    'dependency':r'supplied|stipulat|postulat|additional (?:assumption|input)|externally|conditional on|fixed in advance|by construction',
    'scope':r'prospective|scope only|not a proof|verification contract|preregister|reviewer response|run the included',
    'review':r'unreviewed|review pending|pending review|not (?:Gemini |independently )?reviewed|not independently',
    'access':r'readout|receiver|decod|accessible|observab|distinguish|trace distance',
    'geometry':r'geometr|spacetime|dimension|metric\b|curvature',
    'launch':r'launch|scheduler|invocation|activation|first (?:move|gain|change|step|event)|initiat|idle|no.op\b|do nothing',
    'capacity':r'saturat|entropy|capacity|boundedness|finite depth|finite degree|mutual information',
    'resolution':r'minimum (?:nonzero|positive|gap|dist|resolution)|positive (?:lower bound|gap|floor|separation)|arbitrarily (?:small|close)|disagreement|infimum|uniform (?:gap|bound|separation)|no (?:minimum|positive)|approach(?:es)? zero|bounded away from zero',
    'status':r'placeholder|failed export|unable to export|incomplete|missing (?:source|evidence|data)|damaged|truncat|corrupt',
}
patterns={k:re.compile(v,re.I) for k,v in rules.items()}


def screen(raw,sha,n):
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==sha
    assert len(raw)==n
    text=raw.decode('utf-8')
    assert text.strip() and '\x00' not in text and 'Placeholder content.' not in text
    lines=text.split('\n')
    hits=[]
    for k,r in patterns.items():
        positions=[i for i,line in enumerate(lines,1) if r.search(line)]
        if positions:
            hits.append([k,positions[0],len(positions)])
    return [len(lines),hits]


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    root=Path(sys.argv[1])
    ledger=json.loads(Path(__file__).with_name('screen.json').read_bytes())
    assert ledger['rules']==rules
    seen=set()
    loc=set()
    counts=Counter()
    for row,b,collection,path,n,aliases,lines,hits in ledger['rows']:
        assert b not in seen and row in aliases and not loc.intersection(aliases)
        assert screen((root/f'{row}.md').read_bytes(),b,n)==[lines,hits]
        seen.add(b)
        loc.update(aliases)
        counts.update(tag for tag,_,_ in hits)
    assert len(seen)==500 and len(loc)==604
    print('Distinct texts',len(seen),'file locations',len(loc))
    print('Documents with at least one cue per category',dict(sorted(counts.items())))
