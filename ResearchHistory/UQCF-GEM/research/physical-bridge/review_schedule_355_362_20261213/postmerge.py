"""Check actual merge parents and complete trees and reexecute the merged files."""
import json,sys
from pathlib import Path
import replay

def main():
    assert __debug__
    here=replay.HERE
    merges=json.loads((here/'merges.json').read_text())
    pins=replay.PINS
    assert list(merges)==list(pins)
    targets={}
    checked={}
    previous=None
    for n,p in pins.items():
        commit=merges[n]['sha']
        base=p['base'] if n in ('355','357') else previous
        parents=replay.git('show','-s','--format=%P',commit).decode().split()
        assert parents==[base,p['head']],(n,parents)
        tree=replay.git('rev-parse',commit+'^{tree}').decode().strip()
        assert tree==replay.git('rev-parse',p['head']+'^{tree}').decode().strip()
        changes=set(replay.git('diff','--name-only',base,commit).decode().splitlines())
        assert changes=={str(replay.BASE/p['dir']/f) for f in p['files']}
        checked[n]=dict(merge=commit,parents=parents,tree=tree,files=len(changes))
        targets[p['head']]=commit
        if n!='357':
            previous=commit

    # Keep the original review pins intact, including the old proof commitment.
    # Route each file read to its actual merge commit after proving tree equality.
    original_git=replay.git
    def read_merged(*args):
        if args[0]=='show' and len(args)==2:
            source,sep,path=args[1].partition(':')
            assert source in targets and sep and path
            return original_git('show',targets[source]+':'+path)
        return original_git(*args)
    replay.git=read_merged
    replay.main()
    out=Path(sys.argv[1])
    local=here/'local'
    found=set(x.name for x in out.glob('*.json') if x.name!='postmerge.json')
    assert found==set(x.name for x in local.glob('*.json'))
    different=[name for name in sorted(found) if (local/name).read_bytes()!=(out/name).read_bytes()]
    # Cross-runner equality is a separate measurement from same-runner determinism.
    import zipfile, tempfile
    def compare(name,raw):
        other=(local/name).read_bytes()
        r=json.loads(raw)
        ref=json.loads(other)
        assert replay.same(r,ref),name
        def distances(x,y):
            if type(x) is dict:
                for k in x:
                    yield from distances(x[k],y[k])
            elif type(x) is list:
                for u,v in zip(x,y):
                    yield from distances(u,v)
            elif x!=y:
                yield abs(x-y)
        return dict(byte_equal=(raw==other),max_abs_delta=max(distances(r,ref),default=0))
    results={name:compare(name,(out/name).read_bytes()) for name in sorted(found) if name!='report.json'}
    report=json.loads((out/'report.json').read_bytes())
    before=json.loads((local/'report.json').read_bytes())
    assert report['source']==before['source'] and report['manuscript']==before['manuscript']
    previous=here/'actions/first-postmerge.zip'
    assert replay.sha(previous.read_bytes())=='e34e03ce79f3e62e5d265f512303346a083e44a47bcea2d335404356d99eaed5'
    with zipfile.ZipFile(previous) as z:
        assert len(z.namelist())==10
        failed_run={name:compare(name,z.read(name)) for name in z.namelist()}
    with tempfile.TemporaryDirectory() as repeat:
        sys.argv[1]=repeat
        replay.main()
        assert {x.name for x in Path(repeat).glob('*.json')}==found
        for name in found:
            assert (out/name).read_bytes()==(Path(repeat)/name).read_bytes(),name
        sys.argv[1]=str(out)
    for x in json.loads((here/'thread'/'manifest.json').read_bytes()):
        assert replay.sha((here/'thread'/x['file']).read_bytes())==x['sha256']
    for filename,expected in [
        ('review-355-362.zip','15ea8abd689c953de36eeade692a82e16a23bc29b63eea38ea5e3a80d189b40d'),
        ('replay-355-362.zip','8358dba48f1aa75a8b53bd9888277439d4890468051ab81710aca5b79b221ac9'),
        ('response.json','9ddb1e76677933a12569267b1e16b05b4e94d1d8f890f81b3fff16fff6b0f289')]:
        assert replay.sha((here/'actions'/filename).read_bytes())==expected
    receipt=dict(commits=checked,exact_repeat=sorted(found),premerge_differences=different,comparison=results,first_attempt=failed_run,scope='Unnumbered research and working manuscript only')
    (out/'postmerge.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
    print('All merge parents, trees, changed paths, program outputs and archived hashes agree.')

if __name__=='__main__':
    main()
