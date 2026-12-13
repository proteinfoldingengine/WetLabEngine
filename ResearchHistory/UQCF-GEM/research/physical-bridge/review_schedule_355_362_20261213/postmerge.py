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
    assert not different,different
    for x in json.loads((here/'thread'/'manifest.json').read_bytes()):
        assert replay.sha((here/'thread'/x['file']).read_bytes())==x['sha256']
    for filename,expected in [
        ('review-355-362.zip','15ea8abd689c953de36eeade692a82e16a23bc29b63eea38ea5e3a80d189b40d'),
        ('replay-355-362.zip','8358dba48f1aa75a8b53bd9888277439d4890468051ab81710aca5b79b221ac9'),
        ('response.json','9ddb1e76677933a12569267b1e16b05b4e94d1d8f890f81b3fff16fff6b0f289')]:
        assert replay.sha((here/'actions'/filename).read_bytes())==expected
    receipt=dict(commits=checked,matched=sorted(found),scope='Unnumbered research and working manuscript only')
    (out/'postmerge.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
    print('All merge parents, trees, changed paths, program outputs and archived hashes agree.')

if __name__=='__main__':
    main()
