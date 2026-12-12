#!/usr/bin/env node
'use strict';
// Exact independent source-formula audit of induced overlap response increments.
function audit(){
 const p=[-1,0,0,0,1,1], n=p.length, full=(1<<n)-1, views=[];
 const need=(ok,m)=>{if(!ok)throw Error(m)}, eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 function ids(m,p){return Array.from({length:p.length},(_,i)=>i).filter(i=>m&(1<<i))}
 function union(z){return z.reduce((a,b)=>a|b,0)}
 for(let m=1;m<=full;m+=2)if(ids(m,p).every(v=>v===0||(m&(1<<p[v]))))views.push(m);
 function push(p,A,B,x){need((A&B)===B,"nested");let y=Array(p.length).fill(0);for(const i of ids(A,p)){let j=i;while(!(B&(1<<j)))j=p[j];y[j]+=x[i]}return y}
 function cone(p,c){return p.map((_,v)=>{let i=v;while(i!==0&&i!==c)i=p[i];return i===c?1:0})}
 function lap(p,x){const y=Array(p.length).fill(0);for(let i=1;i<p.length;i++){let d=x[i]-x[p[i]];y[i]+=d;y[p[i]]-=d}return y}
 function solve(p,d){need(d.reduce((a,b)=>a+b,0)===0,"balanced");let sub=d.slice();for(let i=p.length-1;i>0;i--)sub[p[i]]+=sub[i];let y=Array(p.length).fill(0);for(let i=1;i<p.length;i++)y[i]=y[p[i]]+sub[i];need(eq(lap(p,y),d),"exact grounded solve");return y}
 function cover(p,z,k){if(!k)return 0;for(let r=1;r<=z.length;r++)for(let m=1;m<(1<<z.length);m++){let a=0,c=0;for(let i=0;i<z.length;i++)if(m&(1<<i)){a|=z[i];c++}if(c===r&&(a&k)===k)return r}throw Error("uncovered")}
 function profile(p,z){return p.map((_,v)=>cover(p,z,p.reduce((m,par,i)=>par===v?m|1<<i:m,0)))}
 let counts={events:0,receiver_comparisons:0,remote_relation_checks:0,positive_remote_increments:0,visible_remote_increments:0,hidden_nonzero_remote_increments:0,zero_remote_increments:0,root_lap_checks:0,trigger_receiver_comparisons:0,quiet_receiver_comparisons:0};
 function response(p,z,s,c,r,j,x){
   const full=(1<<p.length)-1,A=z[s]&z[j],B=A&~(1<<c),R=z[r],x0=push(p,full,A,x),x1=push(p,A,B,x0),d=x1.map((v,i)=>v-x0[i]),u=solve(p,d),cc=cone(p,c),h=cc.reduce((a,b,i)=>a+b*x[i],0);
   const shared=!!(A&(1<<c)),present=!!(R&(1<<c));
   need(eq(d,p.map((_,i)=>shared?h*(Number(i===p[c])-Number(i===c)):0)),"overlap contraction grade");
   need(eq(u,cc.map(v=>shared?-h*v:0)),"potential step");
   const restricted=ids(R,p).map(v=>u[v]);
   // Compute from the unchanged receiver's incident support star AND its own local grade.
   // If c is absent from R, its entire descendant cone is absent. If present, the
   // old R∩Y_j says whether j holds c and the receiver grade retains cone total.
   const rg=push(p,full,R,x),ownedMass=cc.reduce((a,b,i)=>a+b*rg[i],0);
   const starShared=!!((R&z[j])&(1<<c));
   const predicted=ids(R,p).map(v=>present&&starShared?-ownedMass*cc[v]:0);
   need(eq(restricted,predicted),"anchored reconstruction");
   return {shared,present,h,d,u,restricted,ownedMass};
 }
 // All legal source losses, including non-root ones; all receiver/rival identities.
 for(const a of views)for(const b of views)for(const e of views){
  let z=[a,b,e];if(union(z)!==full)continue;
  const q=profile(p,z);
  for(let s=0;s<3;s++)for(const c of ids(z[s],p)){
   if(!c||p.some((x,i)=>x===c&&(z[s]&(1<<i))))continue;
   let w=z.slice();w[s]&=~(1<<c);if(union(w)!==full)continue;
   counts.events++;
   const flag=profile(p,w)[p[c]]>q[p[c]];
   for(let r=0;r<3;r++)if(r!==s){
    counts.receiver_comparisons++;counts[flag?"trigger_receiver_comparisons":"quiet_receiver_comparisons"]++;
    // Restrict the remote (source,rival) overlap to the receiver; j differs from r and s.
    for(let j=0;j<3;j++)if(j!==s&&j!==r){
     for(const x of [Array(n).fill(1),...Array.from({length:n},(_,i)=>Array.from({length:n},(_,k)=>Number(i===k))),...Array.from({length:n},(_,i)=>Array.from({length:n},(_,k)=>-Number(i===k)))]){
      const a=response(p,z,s,c,r,j,x);counts.remote_relation_checks++;counts.root_lap_checks++;
      if(a.u.some(v=>v!==0)){counts.positive_remote_increments+=x.every(v=>v>=0)?1:0;if(a.restricted.some(v=>v!==0))counts.visible_remote_increments++;else counts.hidden_nonzero_remote_increments++}else counts.zero_remote_increments++;
     }
    }
   }
  }
 }
 const fixtures=[
 {name:"original_fixed_active",p,z:[1,23,47],s:2,c:2,r:1},
 {name:"original_fixed_quiet",p,z:[5,23,43],s:0,c:2,r:1},
 {name:"same_source_masked_active",p:[-1,0,0,0,0,0,2,5,5,5],z:[187,309,613,41],s:0,c:3,r:2},
 {name:"same_source_masked_quiet",p:[-1,0,0,0,0,0,2,5,5,5],z:[187,301,613,49],s:0,c:3,r:2}
 ].map(o=>{const {p,z,s,c,r}=o,w=z.slice();w[s]&=~(1<<c);
 const q=profile(p,z),qq=profile(p,w),rows=[];for(let j=0;j<z.length;j++)if(j!==s){const a=response(p,z,s,c,r,j,Array(p.length).fill(1));rows.push({j,overlap_before:z[s]&z[j],overlap_after:w[s]&w[j],...a})}
 return {...o,after:w,local:[q[p[c]],qq[p[c]]],height:[Math.max(...q),Math.max(...qq)],rows}
 });
 need(fixtures[2].rows.every(a=>a.restricted.every(v=>v===0))&&fixtures[3].rows.every(a=>a.restricted.every(v=>v===0)),"masked fixed control");
 return {counts,fixtures,scope:"Independent exact integer grounded Laplacian solution, inherited v16.23 P1 and v15.56 unweighted tree Laplacian/Green diagnostic. Common fine grade probes; all globally union-preserving source leaf deletions on ordered triples of fixed six-vertex views, all distinct receiver/remote-rival choices; no original Python import, no physical readout granted.",native_bridge_status:"NOT_DERIVED",gemini_called:false}
}
console.log(JSON.stringify(audit(),null,2));
