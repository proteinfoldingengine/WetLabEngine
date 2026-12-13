#!/usr/bin/env node
'use strict';
// Independent exact reconstruction of v16.26 leaf deletion admission.
// Original Python module not imported. Source: archive 0c77bf0,
// v16.26-consistency-increment-law/engine.py blob c10ac57f988a439144e21898bd2b33ece0838a9b.
const assert=require('node:assert/strict');
const P=[-1,0,0,0,1,1],V=[];
for(let m=1;m<64;m+=2)if(P.every((p,i)=>i===0||!(m&(1<<i))||(m&(1<<p))))V.push(m);
const U=z=>z.reduce((a,b)=>a|b,0), ext=(z,j)=>U(z.filter((_,i)=>i!==j));
function cover(z){for(let k=1;k<=3;k++)for(let m=1;m<8;m++){if(m.toString(2).replace(/0/g,'').length!==k)continue;let u=0;for(let j=0;j<3;j++)if(m&(1<<j))u|=z[j];if((u&14)===14)return k;}throw Error("uncovered")}
function menu(z,j){const x=z[j],e=ext(z,j);return [1,2,3,4,5].filter(v=>(x&(1<<v))&&(e&(1<<v))&&!P.some((p,i)=>p===v&&(x&(1<<i))))}
function reachable(z,j){let E=ext(z,j),seen=new Set([z[j]]),queue=[z[j]];while(queue.length){const a=queue.pop();for(let v=1;v<6;v++){if(!(a&(1<<v))||!(E&(1<<v))||P.some((p,i)=>p===v&&(a&(1<<i))))continue;let b=a&~(1<<v);if(!seen.has(b)){seen.add(b);queue.push(b)}}}return [...seen].sort((a,b)=>a-b);}
const C={},D={},sample={};let checks=0,relchecks=0;
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],nodeperms=[[0,1,2,3,4,5],[0,1,3,2,4,5],[0,1,2,3,5,4],[0,1,3,2,5,4]];
const bump=(key)=>C[key]=(C[key]||0)+1;
function rel(z,vp,np){let zz=[0,0,0];for(let j=0;j<3;j++)for(let i=0;i<6;i++)if(z[j]&(1<<i))zz[vp[j]]|=1<<np[i];return zz}
for(let a of V)for(let b of V)for(let c of V){const pre=[a,b,c];if(U(pre)!==63)continue;for(let s=0;s<3;s++)for(let v of [1,2,3]){if(!menu(pre,s).includes(v))continue;let post=pre.slice();post[s]&=~(1<<v);const tb=cover(pre),ta=cover(post),type=tb===1&&ta===2?"active":tb===ta?"quiet":"rise2to3";bump(type+"_events");let affected=0;
for(let j=0;j<3;j++)if(j!==s){const old=reachable(pre,j),now=reachable(post,j);const closed=V.filter(x=>(x&pre[j])===x&&(x|ext(pre,j))===63);const closedAfter=V.filter(x=>(x&post[j])===x&&(x|ext(post,j))===63);
assert.deepEqual(old,closed);assert.deepEqual(now,closedAfter);
const diff=old.filter(x=>!now.includes(x));const lost=menu(pre,j).filter(v=>!menu(post,j).includes(v));const predicts=pre.filter(x=>x&(1<<v)).length===2&&!!(pre[j]&(1<<v))&&!P.includes(v);
assert.equal(predicts,!!diff.length);assert.equal(predicts,!!lost.length);assert(now.every(x=>old.includes(x)));assert(diff.every(x=>!(x&(1<<v))));
checks++;if(diff.length){affected++;bump(type+"_receiver_graph_changes");C[type+"_lost_reachable_rows"]=(C[type+"_lost_reachable_rows"]||0)+diff.length;D[diff.length]=(D[diff.length]||0)+1;if(!sample[type])sample[type]={pre,post,s,v,j,menu_before:menu(pre,j),menu_after:menu(post,j),old,now};}}
if(affected)bump(type+"_event_graph_changes");else bump(type+"_event_no_graph_changes");
for(const vp of perms)for(const np of nodeperms){const x=rel(pre,vp,np),y=rel(post,vp,np);for(let j=0;j<3;j++)if(j!==s){let before=menu(x,vp[j]),after=menu(y,vp[j]);let orig=menu(pre,j).filter(w=>!menu(post,j).includes(w)).map(w=>np[w]).sort((a,b)=>a-b);assert.deepEqual(before.filter(w=>!after.includes(w)),orig);relchecks++}}
}}
const fixed=[{pre:[1,23,47],s:2},{pre:[5,23,43],s:0}].map(({pre,s})=>{let post=pre.slice();post[s]&=~4;return{pre,post,s,receiver:1,menu_before:menu(pre,1),menu_after:menu(post,1),reach_before:reachable(pre,1),reach_after:reachable(post,1)}});
assert.equal(checks,23142);assert.equal(relchecks,555408);
assert.equal(C.active_event_graph_changes+C.quiet_event_graph_changes+C.rise2to3_event_graph_changes,6636);
assert.deepEqual(fixed[0].menu_before,fixed[1].menu_before);assert.deepEqual(fixed[0].menu_after,fixed[1].menu_after);
console.log(JSON.stringify({counts:C,receiver_pair_checks:checks,transport_checks:relchecks,lost_rows_hist:D,witnesses:sample,fixed,native_bridge_status:'NOT_DERIVED'},null,2));
