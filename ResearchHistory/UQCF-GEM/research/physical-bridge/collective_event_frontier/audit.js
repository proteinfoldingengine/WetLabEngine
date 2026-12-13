#!/usr/bin/env node
'use strict';
// Independently reconstructs v16.26 atomic admission and v16.30 current_events/square, v16.31 subset profile. Original Python not executed.
function audit(){
const P=[-1,0,0,0,1,1],K=14,V=[];for(let m=1;m<64;m+=2)if(P.every((p,i)=>i===0||!(m&(1<<i))||(m&(1<<p))))V.push(m);
const U=z=>z.reduce((a,b)=>a|b,0),pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
function tau(z){let t=4;for(let a=1;a<8;a++){let u=0;for(let j=0;j<3;j++)if(a&(1<<j))u|=z[j];if((u&K)===K)t=Math.min(t,pop(a))}return t}
function events(z){let e=[];for(let j=0;j<3;j++)for(let v=1;v<=3;v++)if((z[j]&(1<<v))&&!P.some((p,i)=>p===v&&(z[j]&(1<<i)))&&z.some((x,k)=>k!==j&&(x&(1<<v))))e.push([j,v]);return e}
function drop(z,[j,v]){let y=z.slice();y[j]&=~(1<<v);return y}
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const C={},ex={},hyper={},maxExamples={};const inc=(k,n=1)=>C[k]=(C[k]||0)+n;
for(let a of V)for(let b of V)for(let c of V){let z=[a,b,c];if(U(z)!==63)continue;inc("states");let t=tau(z),E=events(z);inc("enabled_events",E.length);
for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++){let e=E[i],f=E[j],x=drop(z,e),y=drop(z,f),w=drop(x,f);inc("pairs");const eAfter=events(y).some(g=>eq(g,e)),fAfter=events(x).some(g=>eq(g,f));if(eAfter!==fAfter)throw Error("asym exclusion");if(!eAfter){inc("mutual_exclusion");if(e[1]!==f[1]||e[0]===f[0]||z.filter(m=>m&(1<<e[1])).length!==2)throw Error("exclusion");continue}if(U(w)!==63)throw Error("union");inc("compatible_pairs");let u=tau(x),v=tau(y),r=tau(w),d=r-u-v+t;if(![-1,0,1].includes(d))throw Error("mixed");inc("mixed_"+d);inc("mixed_"+d+"_same_view",+(e[0]===f[0]));if(d&&!ex[d])ex[d]={z,e,f,x,y,w,values:[t,u,v,r]};if(d===1&&(u!==t||v!==t||r!==t+1))throw Error("positive");if(d===-1&&(u!==t+1||v!==t+1||r!==t+1))throw Error("negative");}
let n=1<<E.length,values=Array(n).fill(-1),adopted=Array(n),oldCovers=[];
for(let S=1;S<8;S++)if(pop(S)===t){let u=0;for(let j=0;j<3;j++)if(S&(1<<j))u|=z[j];if((u&K)===K)oldCovers.push(S)}
for(let m=0;m<n;m++){let w=z.slice();for(let i=0;i<E.length;i++)if(m&(1<<i))w=drop(w,E[i]);if(U(w)!==63){inc("inadmissible_subsets");continue}adopted[m]=w;let h=tau(w);values[m]=h;inc("admissible_subsets");let allOldGone=oldCovers.every(S=>{let u=0;for(let j=0;j<3;j++)if(S&(1<<j))u|=w[j];return(u&K)!==K});if(allOldGone!==(h>t))throw Error("cover theorem");
if(h>t){inc("raising_subsets");let minimal=true;for(let i=0;i<E.length;i++)if((m&(1<<i))&&values[m^(1<<i)]>t)minimal=false;if(minimal){inc("minimal_raising_subsets");let size=pop(m),k=t+":"+size;hyper[k]=(hyper[k]||0)+1;if(!maxExamples[k])maxExamples[k]={before:z,events:E.filter((_,i)=>m&(1<<i)),after:w,initial:t,final:h};for(let i=0;i<E.length;i++)if(m&(1<<i)){if(values[m^(1<<i)]!==t)throw Error("minimal");inc("last_event_trigger_checks");}if(t===1){let full=z.filter(x=>(x&K)===K).length;if(size!==full)throw Error("rank");let touched=new Set(E.filter((_,i)=>m&(1<<i)).map(e=>e[0]));if(touched.size!==full)throw Error("distinct full cover owners")}}}
}}
function effects(z,e){let y=drop(z,e),t=tau(z),u=tau(y),out=[];for(let f of events(z)){if(f[0]===e[0])continue;let old=tau(drop(z,f))-t;if(!events(y).some(g=>eq(g,f))){out.push({f,old,new:"blocked"});continue}let n=tau(drop(y,f))-u;if(n!==old)out.push({f,old,new:n});}return out}
const fixed=[{name:"active",before:[1,23,47],e:[2,2]},{name:"quiet",before:[5,23,43],e:[0,2]}].map(o=>({...o,after:drop(o.before,o.e),effects:effects(o.before,o.e),before_events:events(o.before),after_events:events(drop(o.before,o.e))}));
return {counts:C,hyper,witnesses:ex,minimal_witnesses:maxExamples,fixed,scope:"fixed six-vertex covered ordered triples; all currently enabled root-child deletion subsets; no endpoint plan; independent source-formula reconstruction",native_bridge_status:"NOT_DERIVED",gemini_called:false};
}
console.log(JSON.stringify(audit(),null,2));
