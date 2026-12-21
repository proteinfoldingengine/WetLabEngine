from reconcile import reconcile
s="2026-12-21"
key="WLE1 genesis-"+"f"*32
r=key+" "+s+"T00:00:00Z=start "+s+"T00:00:01Z=clone "+s+"T00:00:02Z=fetch "+s+"T00:00:03Z=reuse "+s+"T00:00:04Z=clone-failed 2026-12-22T00:00:00Z=clone"
a=dict(job=2,ordinal=1,utc=s+'T01:02:03Z',kind="fresh")
v=reconcile(s,10,[r,r],[a,a])
assert v["fresh_candidates"]==2 and v["unmatched_scenario"]==8 and not v["gaps"]
assert v["operations"]["reuse"]==1 and v["operations"]["clone-failed"]==1
assert reconcile(s,1,[r],[a])["excess_candidates"]==1
assert reconcile(s,1,[r,r+" extra"],[a])["gaps"]
assert reconcile(s,1,[r.replace("genesis-","test-")],[])["fresh_candidates"]==0
try: reconcile(s,None,[],[])
except ValueError: pass
else: raise AssertionError("Missing counts cannot be zeroed")
print('Reconciliation checks passed')
