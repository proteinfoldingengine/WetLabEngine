"""Audit the exact archived Actions bytes and publication identities.

This preserves review/execution evidence. It is not a native-bridge certificate.
"""
from pathlib import Path
import hashlib
import io
import json
import zipfile

ROOT=Path(__file__).resolve().parent
SCIENCE=ROOT.parent.parent/'native_producer_boundary'
SHA='25a28ce095e9bc2fdb9e84a376517c623c74c9a0'
RUN=48670409801

def digest(b):return hashlib.sha256(b).hexdigest()
def identity(b):return {'bytes':len(b),'sha256':digest(b)}
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def read(name):return json.loads((ROOT/name).read_bytes())

def main():
    run=read('run.json');jobs=read('jobs.json')['jobs'];artifacts=read('artifacts.json')['artifacts']
    assert run['id']==RUN and run['head_sha']==SHA and run['run_attempt']==1
    assert run['status']=='completed' and run['conclusion']=='success'
    assert {j['name'] for j in jobs}=={'verification','inherited','review'}
    assert all(j['status']=='completed' and j['conclusion']=='success' and j['run_id']==RUN for j in jobs)
    expected={'native-producer-verification-1','native-producer-inherited-1','native-producer-review-1'}
    assert {a['name'] for a in artifacts}==expected
    archives={};receipts=[]
    for a in artifacts:
        path=ROOT/(a['name']+'.zip');raw=path.read_bytes()
        assert len(raw)==a['size_in_bytes'] and 'sha256:'+digest(raw)==a['digest']
        assert a['workflow_run']['id']==RUN and a['workflow_run']['head_sha']==SHA
        z=zipfile.ZipFile(io.BytesIO(raw));names=z.namelist()
        assert len(names)==len(set(names))
        assert all(not Path(n).is_absolute() and '..' not in Path(n).parts for n in names)
        archives[a['name']]={n:z.read(n) for n in names}
        receipts.append({'artifact_id':a['id'],'name':a['name'],'zip_bytes':len(raw),'zip_sha256':digest(raw),'zip_git_blob':blob(raw),'members':len(names)})
    v=archives['native-producer-verification-1'];i=archives['native-producer-inherited-1'];r=archives['native-producer-review-1']
    verification=json.loads(v['verification.json']);review=json.loads(r['manifest.json']);inherited=json.loads(i['run_results.json'])
    assert verification['status']=='PASS' and verification['source_unchanged']
    assert verification['all_six_outputs_byte_identical'] and len(verification['outputs'])==6
    assert verification['artifact_hashes']=={n:identity(b) for n,b in v.items() if n!='verification.json'}
    assert review['artifact_hashes']=={n:identity(b) for n,b in r.items() if n!='manifest.json'}
    assert review['status']=='ACCEPTED' and review['model_requested']==review['model_returned']=='gemini-3.1-pro-preview'
    assert review['run_identity']==verification['run_identity']
    execution=verification['run_identity']
    assert execution['source_sha']==execution['workflow_sha']==execution['checkout_sha']==SHA
    assert execution['run_id']==str(RUN) and execution['run_attempt']=='1'
    assert r['verification_receipt.json']==v['verification.json']
    assert r['science_manifest.json']==v['science_manifest.json']==(SCIENCE/'MANIFEST.json').read_bytes()
    assert inherited['status']=='PASS' and inherited['all_result_files_reproduced_exactly']
    assert inherited['suite_count']==4 and inherited['expected_output_files']==6
    inherited_identity=json.loads(i['run_identity.json'])
    assert inherited_identity['scientific_sha']==inherited_identity['workflow_sha']==SHA
    assert inherited_identity['run_id']==str(RUN) and inherited_identity['attempt']=='1'
    verdict=json.loads(r['verdict.json']);response=json.loads(r['response.json']);request=json.loads(r['request.json'])
    assert verdict['verdict']=='ACCEPTED' and all(verdict[x]==[] for x in ('findings','missing_assumptions','counterexamples'))
    assert verdict['native_bridge_status']=='NOT_DERIVED'
    candidate=response['candidates'][0];assert len(response['candidates'])==1 and candidate['finishReason']=='STOP'
    text='\n'.join(p['text'] for p in candidate['content']['parts'] if not p.get('thought',False) and isinstance(p.get('text'),str)).strip().encode()
    assert text==r['review.txt'] and json.loads(text)==verdict
    assert response['modelVersion']==review['model_returned']
    assert request['contents'][0]['parts'][0]['text'].encode()==r['prompt.txt']
    assert identity(r['prompt.txt'])==review['prompt']
    manifest=json.loads((SCIENCE/'MANIFEST.json').read_bytes())
    scientific={f['path']:f for f in manifest['files']}
    assert len(scientific)==65
    publication=read('science_publication_inventory.json');assert publication['source_sha']==SHA
    published={f['path']:f for f in publication['files']}
    assert set(published)==set(scientific)|{'MANIFEST.json'}
    for name,f in scientific.items():
        raw=(SCIENCE/name).read_bytes()
        assert identity(raw)=={k:f[k] for k in ('bytes','sha256')}
        assert blob(raw)==f['git_blob']==published[name]['sha']
        assert len(raw)==published[name]['bytes']
    manifest_raw=(SCIENCE/'MANIFEST.json').read_bytes()
    assert blob(manifest_raw)==published['MANIFEST.json']['sha']
    assert len(manifest_raw)==published['MANIFEST.json']['bytes']
    for output in verification['outputs']:
        name=output['path'];raw=v['reproduced_outputs/'+name]
        assert raw==(SCIENCE/name).read_bytes()
        assert identity(raw)=={k:output[k] for k in ('bytes','sha256')}
    workflow=publication['workflow']
    assert workflow['git_blob']==execution['workflow_file']['git_blob']
    assert workflow['bytes']==execution['workflow_file']['bytes']
    # User-readable extracted evidence must be exactly the artifact members.
    for local,archive in [('verification',v),('inherited',i),('review',r)]:
        for path in (ROOT/local).iterdir():
            assert path.read_bytes()==archive[path.name]
    result={'status':'PASS','source_sha':SHA,'run_id':RUN,'attempt':1,
        'all_three_jobs_succeeded':True,'new_outputs_byte_identical':6,'inherited_suites':4,'inherited_outputs_byte_identical':6,
        'published_science_files_verified':65,'manifest_and_workflow_verified':True,
        'model_requested':review['model_requested'],'model_returned':review['model_returned'],
        'verdict':'ACCEPTED','raw_response_sha256':digest(r['response.json']),
        'review_text_sha256':digest(r['review.txt']),'science_manifest_sha256':digest(manifest_raw),
        'artifacts':receipts,'native_bridge_status':'NOT_DERIVED',
        'scope':'Bounded source/proof acceptance and reproducibility; no full foundational-stack certification or merge closure'}
    (ROOT/'publication_audit.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=='__main__':main()
