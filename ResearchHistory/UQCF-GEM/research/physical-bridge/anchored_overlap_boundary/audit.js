#!/usr/bin/env node
'use strict';
// Executed independent exact source-formula audit.
function audit(){
 const p=[-1,0,0,0,1,1],N=p.length,F=(1<<N)-1,vs=[];
 const need=(ok,m)=>{if(!ok)throw Error(m)},eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 for(let m=1;m<=F;m+=2)if(p.every((q,i)=>!i||!(m&(1<<i))||(m&(1<<q))))vs.push(m);
 const U=a=>a.reduce((x,y)=>x|y,0);
 function min(z,K){if(!K)return [];let out=[],best=z.length+1;for(let S=1;S<(1<<z.length);S++){let c=0,u=0;for(let j=0;j<z.length;j++)if(S&(1<<j)){c++;u|=z[j]}if((u&K)!==K)continue;if(c<best){best=c;out=[]}if(c===best)out.push(S)}return out}
 function profile(z,p){return p.map((_,i)=>{let k=0;for(let j=1;j<p.length;j++)if(p[j]===i&&(U(z)&(1<<j)))k|=1<<j;let a=min(z,k);return a.length?a[0].toString(2).replace(/0/g,'').length:0})}
 function star(z,r){return [z[r],...z.map((x,j)=>j===r?null:x&z[r])]}
 function push(p,A,B,x){need((A&B)===B,"nested");let y=Array(p.length).fill(0);for(let i=0;i<p.length;i++)if(A&(1<<i)){let j=i;while(!(B&(1<<j)))j=p[j];y[j]+=x[i]}return y}
 function grade(p,m){return push(p,(1<<p.length)-1,m,Array(p.length).fill(1))}
 function testClosure(p,z,w,r,s,c){
  const old=star(z,r),now=star(w,r),pred=old.slice();pred[1+s]&=~(1<<c);
  need(eq(pred,now),"star update");
  // Every intersection containing r is computed from the star, including singleton r.
  for(let S=1;S<(1<<z.length);S++)if(S&(1<<r)){
   let a=z[r],b=w[r],aa=old[0],bb=now[0];
   for(let j=0;j<z.length;j++)if(j!==r&&(S&(1<<j))){a&=z[j];b&=w[j];aa&=old[j+1];bb&=now[j+1]}
   need(a===aa&&b===bb,"star closure");
   need(b===(S&(1<<s)?a&~(1<<c):a),"intersection update");
   need(eq(push(p,a,b,grade(p,a)),grade(p,b)),"common-grade handoff");
  }
 }
 const maps=[new Map(),new Map(),new Map()];let count={events:0,observations:0,trigger_observations:0,quiet_observations:0,intersection_checks:0};
 function add(map,k,o){let x=map.get(k);if(!x){x={n:0,a:null,b:null};map.set(k,x)}x.n++;if(o.tr)x.a??=o;else x.b??=o}
 for(let a of vs)for(let b of vs)for(let c of vs){let z=[a,b,c];if(U(z)!==F)continue;let q=profile(z,p);for(let s=0;s<3;s++)for(let v=1;v<=3;v++){if(!(z[s]&(1<<v))||p.some((x,i)=>x===v&&(z[s]&(1<<i))))continue;let w=z.slice();w[s]&=~(1<<v);if(U(w)!==F)continue;let qq=profile(w,p),tr=qq[0]>q[0];count.events++;for(let r=0;r<3;r++)if(r!==s){count.observations++;count[tr?"trigger_observations":"quiet_observations"]++;let old=star(z,r),now=star(w,r);testClosure(p,z,w,r,s,v);count.intersection_checks+=4;const o={z,w,s,v,r,tr,old,now,q,qq};
 add(maps[0],JSON.stringify([r,s,v,old]),o);
 add(maps[1],JSON.stringify([r,s,v,old,z[s]]),o);
 add(maps[2],JSON.stringify([r,s,v,old,z[s],q,Math.max(1,...qq)]),o);
 }}}
 let variants=maps.map((m,i)=>{let mixed=0,instances=0,witness=null;for(const x of m.values())if(x.a&&x.b){mixed++;instances+=x.n;need(eq(x.a.now,x.b.now),"post match");witness??={active:x.a,quiet:x.b}}return{variant:i,groups:m.size,mixed,instances,witness}});
 const controls=[
 {name:"original_fixed",p,A:[1,23,47],Q:[5,23,43],sa:2,sq:0,c:2,r:1},
 {name:"same_source_quiet",p,A:[1,23,47],Q:[15,23,47],sa:2,sq:2,c:2,r:1},
 {name:"same_named_source_masked",p:[-1,0,0,0,0,0,2,5,5,5],A:[187,309,613,41],Q:[187,301,613,49],sa:0,sq:0,c:3,r:2}
 ].map(o=>{const {p,A,Q,sa,sq,c,r}=o,a=A.slice(),b=Q.slice();a[sa]&=~(1<<c);b[sq]&=~(1<<c);need(U(A)===U(a)&&U(Q)===U(b),"fixed union");testClosure(p,A,a,r,sa,c);testClosure(p,Q,b,r,sq,c);
 const qA=profile(A,p),qa=profile(a,p),qQ=profile(Q,p),qb=profile(b,p),parent=p[c];need(qa[parent]>qA[parent]&&qb[parent]===qQ[parent],"matched flags");
 return {...o,afterA:a,afterQ:b,oldA:star(A,r),oldQ:star(Q,r),newA:star(a,r),newQ:star(b,r),local:[qA[parent],qa[parent],qQ[parent],qb[parent]],global:[Math.max(...qA),Math.max(...qa),Math.max(...qQ),Math.max(...qb)],initialStarEqual:eq(star(A,r),star(Q,r)),finalStarEqual:eq(star(a,r),star(b,r))}});
 need(controls[2].initialStarEqual&&controls[2].finalStarEqual,"strong matched control");
 return {counts:count,variants,controls,scope:"Independent reconstruction of v16.26 named deletion, v16.23 nearest-ancestor push. Complete fixed receiver star and every anchored intersection; common unit fine grade diagnostic. Original modules not imported. No native access or event occurrence derived.",native_bridge_status:"NOT_DERIVED",gemini_called:false}
}
console.log(JSON.stringify(audit(),null,2));
