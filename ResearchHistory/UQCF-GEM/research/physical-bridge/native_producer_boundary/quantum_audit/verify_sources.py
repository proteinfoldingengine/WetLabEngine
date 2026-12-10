import pathlib,hashlib,json
root=pathlib.Path('/workspace/scratch/d925917d5780/quantum_audit/source')
manifest=[{"path":"atomic_actualization.py","sha":"3861dcad6b21d5f29a2888603fa94bb32e6d3c2c"},{"path":"branch_order.py","sha":"6f089b7ff2e64a78abed41bf78af42c6307a8f82"},{"path":"branch_weight_access.py","sha":"d1b46ee89d6319690190a765bac222d4d7f02bda"},{"path":"carrier_succession.py","sha":"cb16883e459987cd47a10f3f36f1d896e5f70883"},{"path":"center_emergence.py","sha":"e0e13b924e36f48e8834373837ed890bf70314c0"},{"path":"closed_process_selection.py","sha":"f2228278b43e7d174322e82135d899fe49fdd315"},{"path":"closure_descent.py","sha":"b9d4f093c7bf84e2c6f94d9694972adeca1fa070"},{"path":"defect_handoff.py","sha":"c29f3de8ad63371c5e7f3616d2cfabc00993a9ad"},{"path":"event_commutant_handoff.py","sha":"69d7dda4c9807cb82458e47257eb152f951479e3"},{"path":"event_geometry.py","sha":"c1dd465dcf8e7cb9f4dacc4c3e7a798ae870185f"},{"path":"history_algebra.py","sha":"44dfe458bfb620ca219c2351f4d4c5fc1d133613"},{"path":"internal_access_state.py","sha":"c550f9e8c5bf28d6ea201c3eb6450d6bef9d26a3"},{"path":"julia_recurrence.py","sha":"77aad0be9d03cfa8e6284a7ded3904852e60922d"},{"path":"phase_sync_resource.py","sha":"4e131351eec248d34eacc06775b7a7dd5cb8c64c"},{"path":"predictive_consumer.py","sha":"9ecbd92ccde7c8e60b245d5939551ed02e384ae0"},{"path":"predictive_sufficiency.py","sha":"7a37e1185b7a29445724cf9a6cdec3d9d83b0903"},{"path":"primitive_systemhood.py","sha":"3c1fc14d8843cb5c24110291b47203098a880f0d"},{"path":"process_phase.py","sha":"7d5ec2f3a12d03fe5aeb62230a20fb1a2d6bcdcd"},{"path":"rank_selection.py","sha":"be41266a7001e078ce34abbecc0c8b65c65440be"},{"path":"record_dilation.py","sha":"2b722dc944b0c36361265fcdc6e37bc2d841067b"},{"path":"record_tradeoff.py","sha":"b345ad3cb13aa97dbb885077fc5634fc8fbd2013"},{"path":"relative_commutant.py","sha":"f5854faba4e3405e93fed928995ecdb2806d20bc"},{"path":"shift_history.py","sha":"f18caabac70571a0b8d410c96c0daccccd78b5ae"},{"path":"soft_descent.py","sha":"cd7dd91c5fb2d74c7b5485df190874757ac6d1c5"},{"path":"subspace_holonomy.py","sha":"b98ed71c7faa01a501c6de62b269d4b5ff2645c5"},{"path":"weak_ray.py","sha":"1fb8d150a2e1373a094346dcceb8886e7b37ae65"},{"path":"writer_gauge.py","sha":"1c1e00c499c292e7aff38e2e41c748c9d9daeb7f"}]
out=[]
for entry in manifest:
 p=root/entry['path']
 b=p.read_bytes()
 def blob(x): return hashlib.sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
 if blob(b)!=entry['sha'] and b.endswith(b'\n') and blob(b[:-1])==entry['sha']:
  p.write_bytes(b[:-1]);b=b[:-1]
 assert blob(b)==entry['sha'],(p,blob(b),entry['sha'])
 out.append({'path':entry['path'],'blob':blob(b),'bytes':len(b)})
(root.parent/'SOURCE_MANIFEST.json').write_text(json.dumps({'commit':'33710b92f7d89e6bdc73c31d49f0fe50c6010c38','modules':out},indent=2)+'\n')
print('Verified original blobs',len(out))

