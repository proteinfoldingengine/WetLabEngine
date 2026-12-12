#!/usr/bin/env node
'use strict';
// Executed independent reconstruction; not original module execution.
function audit(){
 const need=(ok,label)=>{if(!ok)throw Error(label)};
 const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const P=[-1,0,0,0,1,1],V=[];
 for(let m=1;m<64;m+=2)if(P.every((p,i)=>i===0||!(m&(1<<i))||(m&(1<<p))))V.push(m);
 const U=z=>z.reduce((a,b)=>a|b,0), bits=m=>m.toString(2).replace(/0/g,"").length;
 const qc=new Map;
 function q(z){let key=z.join(",");if(qc.has(key))return qc.get(key);let a=[];for(let p=0;p<6;p++){let k=0;for(let v=1;v<6;v++)if(P[v]===p&&(U(z)&1<<v))k|=1<<v;if(!k){a.push(0);continue}let n=4;for(let m=1;m<8;m++){let u=0;for(let j=0;j<3;j++)if(m&1<<j)u|=z[j];if((u&k)===k)n=Math.min(n,bits(m));}a.push(n)}let r=a.join(",");qc.set(key,r);return r}
 const cache=new Map;
 function info(z,j){let key=z.join(",")+":"+j;if(cache.has(key))return cache.get(key);let base=q(z),seen=new Set([z[j]]),todo=[z[j]];while(todo.length){let a=todo.pop();for(let v=1;v<=3;v++){if(a&1<<v)continue;let b=a|1<<v,zz=z.slice();zz[j]=b;if(q(zz)!==base)continue;if(!seen.has(b)){seen.add(b);todo.push(b)}}}let rows=[...seen].sort((a,b)=>a-b);let closed=V.filter(w=>(w&z[j])===z[j]&&((w^z[j])&~14)===0&&q(z.map((x,i)=>i===j?w:x))===base);need(eq(rows,closed),"BFS/closed-form disagreement");let r={rows,complete:rows.some(x=>(x&14)===14)};cache.set(key,r);return r}
 const stats={},bump=(x,n=1)=>stats[x]=(stats[x]||0)+n;let comparisons=0,transports=0;
 const vpList=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],npList=[[0,1,2,3,4,5],[0,1,3,2,4,5],[0,1,2,3,5,4],[0,1,3,2,5,4]];
 function rm(m,p){let n=0;for(let i=0;i<6;i++)if(m&1<<i)n|=1<<p[i];return n}
 function rel(z,vp,np){let zz=[0,0,0];for(let j=0;j<3;j++)zz[vp[j]]=rm(z[j],np);return zz}
 for(let a of V)for(let b of V)for(let c of V){let before=[a,b,c];if(U(before)!==63)continue;let tb=+q(before)[0];for(let s=0;s<3;s++)for(let v=1;v<=3;v++){if(!(before[s]&1<<v)||P.some((p,i)=>p===v&&(before[s]&1<<i)))continue;let after=before.slice();after[s]&=~(1<<v);if(U(after)!==63)continue;let ta=+q(after)[0],type=tb===1&&ta===2?"active":tb===ta?"quiet":"other";bump(type+"_events");let changed=0;for(let j=0;j<3;j++)if(j!==s){comparisons++;let r=info(before,j),t=info(after,j);need(r.complete===(tb===1)&&t.complete===(ta===1),"completion criterion");let lost=r.rows.filter(x=>!t.rows.includes(x)),gained=t.rows.filter(x=>!r.rows.includes(x));if(lost.length||gained.length)changed++;if(r.complete&&!t.complete)bump(type+"_completion_lost");if(lost.length)bump(type+"_reachable_shrinks_some");if(gained.length)bump(type+"_reachable_grows_some");if(lost.length&&gained.length)bump(type+"_incomparable");if(!lost.length&&!gained.length)bump(type+"_unchanged");if(type==="active"){let d=3-bits(before[j]&14);bump("active_deficit_"+d);if(d===1)bump("active_immediate_completion_lost");need(lost.length===1&&(lost[0]&14)===14&&!gained.length,"active exact-one completion loss");}if(type==="quiet")need(!lost.length&&!gained.length,"fixed-domain quiet");for(const vp of vpList)for(const np of npList){let bb=rel(before,vp,np),aa=rel(after,vp,np);need(eq(info(bb,vp[j]).rows,r.rows.map(x=>rm(x,np)).sort((a,b)=>a-b))&&eq(info(aa,vp[j]).rows,t.rows.map(x=>rm(x,np)).sort((a,b)=>a-b)),"transport");transports++}}
 bump(type+"_events_any_graph_change",+!!changed)}}
 const fixed=[{before:[1,23,47],s:2},{before:[5,23,43],s:0}].map(({before,s})=>{let after=before.slice();after[s]&=~4;return {before,after,s,qbefore:q(before),qafter:q(after),receiver:1,before_gain_graph:info(before,1),after_gain_graph:info(after,1)}});
 function star(k){const K=(1<<k)-1,N=1<<k;const c=z=>z.some(x=>x===K)?1:((z[0]|z[1])===K||(z[0]|z[2])===K||(z[1]|z[2])===K)?2:3;
 function reach(z,j){let t=c(z),a=z[j],out=[];for(let w=0;w<N;w++)if((w&a)===a){let zz=z.slice();zz[j]=w;if(c(zz)===t)out.push(w)}return out;}
 let stats={},witness=null;const bump=(k,n=1)=>stats[k]=(stats[k]||0)+n;
 for(let a=0;a<N;a++)for(let b=0;b<N;b++)for(let d=0;d<N;d++){let z=[a,b,d];if((a|b|d)!==K)continue;let t=c(z);for(let s=0;s<3;s++)for(let l=0;l<k;l++){if(!(z[s]&(1<<l)))continue;let zz=z.slice();zz[s]&=~(1<<l);if((zz[0]|zz[1]|zz[2])!==K)continue;let u=c(zz),kind=t+"->"+u;bump(kind+"_events");for(let j=0;j<3;j++)if(j!==s){const old=reach(z,j),now=reach(zz,j);let lost=old.filter(x=>!now.includes(x)),gained=now.filter(x=>!old.includes(x));if(lost.length)bump(kind+"_lost");if(gained.length)bump(kind+"_gained");if(!lost.length&&!gained.length)bump(kind+"_same");if(t===u)need(!lost.length,"same-cover gain loss");if(t===1&&u===2)need(old.includes(K)&&!now.includes(K)&&lost.length===1&&!gained.length,"star 1->2");if(t===u&&gained.length&&!witness)witness={k,z,zz,s,l,j,t,old,now,gained};}}}return {k,stats,witness};}
 need(comparisons===23142&&transports===555408,"fixed comparison totals");
 return {source_pins:{archive:"0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8",v1626:"c10ac57f988a439144e21898bd2b33ece0838a9b",v1634:"2de7a5016f93ca8b664921e1a7f44486396e18a5"},source_execution:"independent exact JavaScript reconstruction; original Python inspected, not executed",scope:"root-child additions only, fixed exterior, full union and exact initial q profile; admissible root-child source losses",stats,comparisons,transports,fixed,star_controls:[star(3),star(4),star(5)],native_bridge_status:"NOT_DERIVED",gemini_called:false};
}
console.log(JSON.stringify(audit(),null,2));
