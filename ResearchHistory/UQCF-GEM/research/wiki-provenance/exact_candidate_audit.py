"""Read-only exact-candidate lineage check; emits metadata only, not publication clearance."""
import collections, hashlib, json, re, subprocess, sys
from pathlib import Path
from urllib.parse import urlparse
root=Path(sys.argv[1]).resolve()
def git(*args): return subprocess.check_output(['git','-C',str(root),*args])
def old(path): return git('show','HEAD:'+path)
def data(path): return (root/path).read_bytes()
def rows(raw): return {v['id']:v for v in map(json.loads,raw.splitlines()) if v}
assert git('rev-parse','HEAD').strip()==b'f6d59db10d53788e02893fc91c57e3c6baa5ca1c'
assert git('rev-parse','HEAD^{tree}').strip()==b'6ba036fbf861abaca0b62db0182450c4615cc54d'
assert git('write-tree').strip()==b'0b1a5bee8edffe9e239dad7be8abde9c1b96e031'
assert not git('diff','--name-only').strip()
base_paths=set(git('ls-tree','-r','--name-only','-z','HEAD').decode().strip('\0').split('\0'))
source_paths={
 'comms/bot_comms.jsonl','docs/index.md','docs/llms-small.txt','docs/llms/c07-research.txt',
 'docs/llms/c09-retrieve.txt','docs/tools.json','docs/wiki/live-gates.md',
 'docs/wiki/october-november-2026-ladder.md','docs/wiki/physical-bridge-run-log.md',
 'docs/wiki/start-here.md','progress/source_revision.json','scripts/build_bot_comms.py',
}
generated_paths={
 'docs/bot_comms.json','docs/bot_comms.jsonl','docs/bot_comms.txt','docs/cantos.json',
 'docs/cite.txt','docs/data/freshness.json','docs/llms-full.txt','docs/llms.txt',
 'docs/llms/c01-clocks.txt','docs/progress.json','docs/progress.jsonl','docs/search.json',
 'docs/wiki/ai-participate.md','docs/wiki/bot-communications.md','overrides/main.html',
}
procedures={'scripts/public_provenance_guard.py','tests/test_public_provenance_guard.py'}
manifest=[]; counts=collections.Counter(); scanned=0
for line in git('ls-files','-s','-z').decode().strip('\0').split('\0'):
 info,path=line.split('\t',1);mode,blob,stage=info.split(); b=data(path)
 assert stage=='0' and hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==blob
 manifest.append({'path':path,'mode':mode,'git_blob':blob,'sha256':hashlib.sha256(b).hexdigest(),'size':len(b)})
 if path in procedures:
  assert path not in base_paths; counts['new_procedure']+=1
 elif b==old(path):
  assert path not in source_paths|generated_paths; counts['inherited_byte_identical']+=1
 elif path in source_paths: counts['changed_source']+=1
 elif path in generated_paths: counts['regenerated']+=1
 else: raise AssertionError('Unclassified changed path')
 scanned+=1
encoded=json.dumps(manifest,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()+b'\n'
assert hashlib.sha256(encoded).hexdigest()=='e17d04ffc35d9c0f85c5c3eac0e5cb30d89091c8785696517edcfd4477a7b960'
agg=hashlib.sha256()
for row in manifest: agg.update(row['path'].encode()+b'\0'+bytes.fromhex(row['sha256']))
assert agg.hexdigest()=='a2df8e84306a041960bdd873ae720d377703d2cb7229ae91266018e9d52b3a80'
assert len(base_paths)==441 and scanned==443
for path in ['claims/ledger.jsonl','claims/protected_lines.json','progress/turning_points.json']:
 assert old(path)==data(path)
def same_fields(a,b,fields):
 assert set(a)==set(b)
 for k in a:
  assert all(a[k].get(f)==b[k].get(f) for f in fields)
def refs_report(r,key):
 hosts=collections.Counter(); empty=0; count=0
 for row in r.values():
  links=row.get(key) or []
  empty+=not links
  for link in links:
   assert isinstance(link,str)
   host=urlparse(link).netloc
   assert host in ('github.com','proteinfolding-grokbot.github.io','x.com','arxiv.org')
   hosts[host]+=1;count+=1
 return {'entries':len(r),'references':count,'no_explicit_reference':empty,'host_counts':dict(hosts)}
a,b=rows(old('docs/progress.jsonl')),rows(data('docs/progress.jsonl'))
same_fields(a,b,('status','status_detail','location','date','claim_ids','title','page','url','format'))
assert len(a)==301
progress=refs_report(b,'sources'); progress['changed_records']=sum(a[k]!=b[k] for k in a)
a,b=rows(old('comms/bot_comms.jsonl')),rows(data('comms/bot_comms.jsonl'))
same_fields(a,b,('date','time_mst','datetime_mst','channel_type','from','to','location'))
assert len(a)==121
comms=refs_report(b,'refs'); comms['changed_records']=sum(a[k]!=b[k] for k in a)
assert all(x.get('refs') or 'withheld' in x['source'] for x in b.values())
assert progress['changed_records']==3 and comms['changed_records']==7
# Every changed source row is accounted for. Sources without explicit refs are not
# presumed cleared: evidence licensing/origin and record-level semantics remain separate.
print(json.dumps({'scope':'EXACT_CANDIDATE_BYTE_LINEAGE_AND_INTEGRITY_ONLY','candidate_tree':git('write-tree').decode().strip(),
 'files':scanned,'classifications':dict(counts),'manifest_sha256':hashlib.sha256(encoded).hexdigest(),
 'aggregate_sha256':agg.hexdigest(),'progress':progress,'communications':comms,
 'ledger_claims':len(data('claims/ledger.jsonl').splitlines()),'candidate_inspected_mechanically':True,
 'record_level_origin_authorization_verified':False,'publication_disposition':'NOT_CLEARED'},sort_keys=True))
