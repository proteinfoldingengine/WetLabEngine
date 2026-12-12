/* Exact independent specialization of the original v16.53 four-leaf,
 * q=1/2 normalize_four branch. NOT an original-module execution.
 * Source archive 0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8
 * producer.py blob 0501a1b32c0a660646ff95ecbb8a37a8f2e04b80
 * feasibility.py blob 9e995e21c9a477034a2fd4be615e28a2551b0bf9
 * No external reviewer/model call. Run: node replay.js
 */
"use strict";
const assert = require("node:assert/strict");
const leaves=[1,2,3,4], K=30;
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function q(z){
  if(z.some(x=>(x&K)===K))return 1;
  for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)
    if(((z[i]|z[j])&K)===K)return 2;
  return 3;
}
function relabel(z,p){let out=[0,0,0];for(let i=0;i<3;i++)out[p[i]]=z[i];return out}
function target(r){
  // Independently reconstruct the width-one positional feasibility minimum.
  let best=null;
  for(let x=0;x<r;x++)for(let y=0;y<r;y++)
  for(let z=0;z<r;z++)for(let w=0;w<r;w++){
    let a=[x,y,z,w];if(new Set(a).size!==r)continue;
    const key=a.flatMap(j=>Array.from({length:r},(_,i)=>j===i?0:1)).join('');
    if(best===null||key<best.key)best={a,key};
  }
  let e=[1,1,1];best.a.forEach((j,i)=>e[j]|=1<<(i+1));return e;
}
const targets={1:target(1),2:target(2)};
assert.deepEqual(targets,{1:[31,1,1],2:[15,17,1]});
function run(z){
  let r=q(z);assert([1,2].includes(r));
  let a=z.slice(),path=[a.slice()],t=targets[r];
  for(const v of leaves)for(let j=0;j<3;j++)
    if(!(a[j]&(1<<v))){a[j]|=1<<v;path.push(a.slice())}
  for(const v of leaves)for(let j=0;j<3;j++)
    if((a[j]&(1<<v))&&!(t[j]&(1<<v))){a[j]&=~(1<<v);path.push(a.slice())}
  assert.deepEqual(a,t);
  for(let i=0;i<path.length;i++){
    assert.equal(path[i].reduce((x,y)=>x|y),31);
    assert(Math.abs(q(path[i])-r)<=1);
    assert(path[i].every(x=>x&1));
    if(i){let changed=path[i].map((v,j)=>v^path[i-1][j]).filter(Boolean);
      assert.equal(changed.length,1);assert((changed[0]&(changed[0]-1))===0);}
  }
  return {q:r,path,target:t};
}
function add(map,key,row){if(!map.has(key))map.set(key,[]);map.get(key).push(row)}
const rows=[], byPost=new Map, byRecord=new Map;
let states=0;
for(let a=1;a<=31;a+=2)for(let c=1;c<=31;c+=2){
  let pre=[a,1,c];if((a|c)!==31)continue;states++;
  for(const s of [0,2])for(const v of leaves){
    if(!(pre[s]&(1<<v))||!(pre[2-s]&(1<<v)))continue;
    let post=pre.slice();post[s]&=~(1<<v);
    assert.equal(post[0]|post[2],31);
    const row={before:pre,after:post,source:s,leaf:v,active:q(pre)===1&&q(post)===2};
    rows.push(row);add(byPost,post.join(','),row);
    if(s===2)add(byRecord,[post[2],v].join(','),row);
  }
}
const mixed=groups=>[...groups.values()].filter(g=>g.some(r=>r.active)&&g.some(r=>!r.active));
const collisions=mixed(byPost),recordCollisions=mixed(byRecord);
const witness=collisions.map(g=>({active:g.find(r=>r.active),quiet:g.find(r=>!r.active)}))
  .find(g=>g.active.source===2&&g.quiet.source===0);
for(const g of collisions)for(const p of perms){
  const paths=g.map(r=>run(relabel(r.after,p)).path);
  for(const path of paths)assert.deepEqual(path,paths[0]);
}
const S={covered_states:states,source_losses:0,rises:0,no_rises:0,quiet_path_violations:0,
  quiet_endpoint_violations:0,active_path_receiver_changed:0,active_endpoint_receiver_changed:0,
  relabeled_active_checks:0,relabeled_active_endpoint_contrast:0,relabeled_quiet_checks:0,
  relabeled_quiet_path_violations:0,relabeled_quiet_endpoint_violations:0};
for(const r of rows.filter(r=>r.source===2)){
  S.source_losses++;S[r.active?"rises":"no_rises"]++;
  for(const p of perms){
    let x=run(relabel(r.before,p)),y=run(relabel(r.after,p)),b=p[1];
    let moved=y.path.some(t=>t[b]!==1),end=y.target[b]!==1;
    let contrast=x.target[b]!==y.target[b];
    if(r.active){
      S.relabeled_active_checks++;S.relabeled_active_endpoint_contrast+=+contrast;
      if(p.join()==='0,1,2'){S.active_path_receiver_changed+=+moved;S.active_endpoint_receiver_changed+=+end}
    }else{
      S.relabeled_quiet_checks++;S.relabeled_quiet_path_violations+=+moved;
      S.relabeled_quiet_endpoint_violations+=+end;
      if(p.join()==='0,1,2'){S.quiet_path_violations+=+moved;S.quiet_endpoint_violations+=+end}
    }
  }
}
const out={scope:"four-leaf star, two covering actors and blank receiver; v16.53 q=1/2 specialization",
 source:"independent JavaScript replay of pinned original formulas; original module not imported",
 fixed_original_six_vertex_and_quantum_controls:"not replaced or passed",
 counts:{legal_source_loss_histories:rows.length,active:rows.filter(r=>r.active).length,
 quiet:rows.filter(r=>!r.active).length,adopted_tables:byPost.size,matched_active_quiet_tables:collisions.length,
 histories_in_matched_tables:collisions.reduce((n,g)=>n+g.length,0),
 matched_table_relabeling_path_checks:collisions.length*perms.length,
 source_grade_and_leaf_fibers:byRecord.size,source_grade_and_leaf_gate_collisions:recordCollisions.length},
 canonical:targets,fixed_source:S,matched_witness:witness,
 same_record_witnesses:recordCollisions.map(g=>({active:g.find(r=>r.active),quiet:g.find(r=>!r.active)})),
 native_bridge_status:"NOT_DERIVED",gemini_called:false};
assert.equal(rows.length,216);assert.equal(collisions.length,32);
assert.equal(recordCollisions.length,4);
assert.equal(S.relabeled_quiet_path_violations,480);
assert.equal(S.relabeled_active_endpoint_contrast,112);
console.log(JSON.stringify(out,null,2));
