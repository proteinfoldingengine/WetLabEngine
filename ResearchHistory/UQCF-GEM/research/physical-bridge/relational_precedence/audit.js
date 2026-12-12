#!/usr/bin/env node
'use strict';
// Independent exact audit of the declared mixed admission contract.
function audit(){
const P=[-1,0,0,0,1,1],K=14,V=[];
const need=(x,m)=>{if(!x)throw Error(m)};
for(let m=1;m<64;m+=2)if(P.every((p,i)=>i===0||!(m&(1<<i))||m&(1<<p)))V.push(m);
const U=z=>z.reduce((a,b)=>a|b,0),pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
const fact=[1];for(let n=1;n<=8;n++)fact[n]=n*fact[n-1];
const qc=new Map();
function profile(z){
 const key=z.join(",");if(qc.has(key))return qc.get(key);
 let out=[];
 for(let p=0;p<6;p++){
  let k=0;for(let v=1;v<6;v++)if(P[v]===p&&(U(z)&(1<<v)))k|=1<<v;
  if(!k){out.push(0);continue}
  let best=4;for(let m=1;m<8;m++){let u=0;for(let j=0;j<3;j++)if(m&(1<<j))u|=z[j];if((u&k)===k)best=Math.min(best,pop(m))}
  out.push(best)
 }
 qc.set(key,out);return out
}
function equal(a,b){return a.length===b.length&&a.every((x,i)=>x===b[i])}
function legalLoss(z,s,v){return !!(z[s]&(1<<v))&&!P.some((p,i)=>p===v&&(z[s]&(1<<i)))&&z.some((x,j)=>j!==s&&(x&(1<<v)))}
function applyLoss(z,s,v){let a=z.slice();a[s]&=~(1<<v);return a}
function validGain(z,j,v){if(z[j]&(1<<v))return false;let a=z.slice();a[j]|=1<<v;return equal(profile(z),profile(a))}
const counts={},witnesses={},deficitHist={};
const inc=(k,n=1)=>counts[k]=(counts[k]||0)+n;
const record=(k,o)=>{if(!witnesses[k])witnesses[k]=o}
for(let a of V)for(let b of V)for(let c of V){
 let pre=[a,b,c];if(U(pre)!==63)continue;let t=profile(pre)[0];
 for(let s=0;s<3;s++)for(let v=1;v<=3;v++){
  if(!legalLoss(pre,s,v))continue;
  let post=applyLoss(pre,s,v),u=profile(post)[0];
  if(t===2&&u===3){inc("excluded_2to3_events");continue}
  if(t===3){inc("excluded_start3_events");continue}
  let kind=t===1&&u===2?"active":t===1?"quiet1":"quiet2";inc(kind+"_events");
  let js=[0,1,2].filter(j=>j!==s),all=[];
  for(let j of js)for(let w=1;w<=3;w++)if(!(pre[j]&(1<<w)))all.push([j,w]);
  for(let plan=0;plan<(1<<all.length);plan++){
   const gains=all.filter((_,i)=>plan&(1<<i)),n=gains.length+1,L=1<<gains.length,full=(1<<n)-1;
   const masks=js.map(j=>{let x=0;for(let i=0;i<gains.length;i++)if(gains[i][0]===j)x|=1<<i;return x});
   const complete=js.map((j,i)=>{let x=pre[j];for(let [k,w] of gains)if(k===j)x|=1<<w;return (x&K)===K&&(pre[j]&K)!==K});
   const hasCompletedInitially=js.some(j=>(pre[j]&K)===K);
   const d=complete.map((x,i)=>x?pop(masks[i]):0);
   const final=pre.slice();for(let [j,w] of gains)final[j]|=1<<w;final[s]&=~(1<<v);
   let memo=new Map(),states=new Map();
   function state(m){if(states.has(m))return states.get(m);let z=pre.slice();for(let i=0;i<gains.length;i++)if(m&(1<<i)){let [j,w]=gains[i];z[j]|=1<<w}if(m&L)z[s]&=~(1<<v);states.set(m,z);return z}
   function ways(m){if(m===full)return 1;if(memo.has(m))return memo.get(m);let z=state(m),ans=0;
    for(let i=0;i<n;i++)if(!(m&(1<<i))){if(i===gains.length?legalLoss(z,s,v):validGain(z,...gains[i]))ans+=ways(m|(1<<i))}
    memo.set(m,ans);return ans
   }
   let actual=ways(0),expected;
   if(kind==="active"){
    let ds=d.filter(x=>x>0);
    if(!ds.length)expected=fact[n];
    else{expected=ds.reduce((acc,x)=>acc+fact[n]/(x+1),0);if(ds.length===2)expected-=fact[n]/(ds[0]+ds[1]+1)}
   }else if(kind==="quiet1"){expected=fact[n]}
   else{expected=complete.some(Boolean)||hasCompletedInitially?0:fact[n]}
   need(actual===expected,JSON.stringify({pre,s,v,post,kind,gains,d,actual,expected}));
   inc(kind+"_plans");inc(kind+"_all_orderings",fact[n]);inc(kind+"_legal_orderings",actual);
   if(actual===0)inc(kind+"_impossible_plans");else if(actual===fact[n])inc(kind+"_all_orders_legal_plans");else inc(kind+"_order_sensitive_plans");
   if(kind==="active"&&d[0]&&d[1]){
    inc("disjunctive_plans");inc("disjunctive_legal_orderings",actual);inc("disjunctive_all_orderings",fact[n]);
    let h=[...d].sort((a,b)=>a-b).join(",");deficitHist[h]=(deficitHist[h]||0)+1;
    record("disjunctive",{pre,post,s,v,gains,d,actual,all:fact[n],final});
    if(d[0]===1&&d[1]===1){
     // Independently enumerate the six permutations of the three proposed edits.
     const seqs=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(j!==i){let seq=[i,j,3-i-j],z=pre.slice(),ok=true;
      for(let k of seq){if(k===2){if(!legalLoss(z,s,v)){ok=false;break}z=applyLoss(z,s,v)}else{if(!validGain(z,...gains[k])){ok=false;break}z[gains[k][0]]|=1<<gains[k][1]}}
      if(ok)seqs.push(seq.map(k=>k===2?"L":"G"+k))
     }
     need(seqs.length===4,"two-gain disjunction");
     record("minimal_disjunction",{pre,post,s,v,gains,legal_orders:seqs,final});
    }
   }
   if(kind==="active"&&d.filter(x=>x>0).length===1){inc("single_completion_plans");record("single_completion",{pre,post,s,v,gains,d,actual,all:fact[n],final})}
  }
 }
}
const fixed=[{pre:[1,23,47],s:2,v:2},{pre:[5,23,43],s:0,v:2}].map(({pre,s,v})=>{
 const post=applyLoss(pre,s,v),j=1,w=3,b=pre.slice();b[j]|=1<<w;const final=applyLoss(b,s,v);
 return{pre,post,s,v,j,w,loss_first_gain_legal:validGain(post,j,w),gain_first_gain_legal:validGain(pre,j,w),gain_first_loss_legal:legalLoss(b,s,v),gain_first_final:final,q_pre:profile(pre),q_raw_after:profile(post),q_gain_first_intermediate:profile(b),q_gain_first_final:profile(final)}
});
need(counts.active_events===2721&&counts.disjunctive_plans===2721&&counts.active_order_sensitive_plans===12123,"known census");
return {source_pins:{archive:"0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8",v1626:"c10ac57f988a439144e21898bd2b33ece0838a9b",v1634:"2de7a5016f93ca8b664921e1a7f44486396e18a5"},counts,deficitHist,witnesses,fixed,scope:"all covered ordered three-view states on fixed tree; root-child source loss and subsets of missing root-child gains at nonsource views; gain steps preserve instantaneous full q; source deletion uses bare inherited admission; exclude 2->3",execution:"independent exact source-formula JavaScript audit; original Python modules not executed",native_bridge_status:"NOT_DERIVED",gemini_called:false};
}
console.log(JSON.stringify(audit(),null,2));
