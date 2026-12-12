#!/usr/bin/env node
'use strict';
// Independent exact reconstruction of v16.23 push/glue formulas; no original Python import.
function audit(){
 const p=[-1,0,0,0,1,1],X=63;
 const need=(x,m)=>{if(!x)throw Error(m)};
 const same=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]);
 const ids=m=>Array.from({length:p.length},(_,i)=>i).filter(i=>m&(1<<i));
 const views=[];for(let m=1;m<=X;m+=2)if(ids(m).every(v=>v===0||m&(1<<p[v])))views.push(m);
 const cache=new Map;
 function comp(n,t){const k=n+":"+t;if(cache.has(k))return cache.get(k);let r=[];if(n===1)r=[[t]];else for(let i=0;i<=t;i++)for(const rest of comp(n-1,t-i))r.push([i,...rest]);cache.set(k,r);return r}
 function push(A,B,x){need((A&B)===B,"nest");const out=Array(p.length).fill(0);for(let i=0;i<p.length;i++)if(A&(1<<i)){let v=i;while(!(B&(1<<v)))v=p[v];out[v]+=x[i]}return out}
 const embed=(m,x)=>{const out=Array(p.length).fill(0);ids(m).forEach((v,i)=>out[v]=x[i]);return out};
 function glue(A,B,x,y){const J=A&B, a=push(A,J,x),b=push(B,J,y);if(!same(a,b))return null;return x.map((v,i)=>v+y[i]-a[i])}
 function tau(z,k){let t=4;for(let S=1;S<(1<<z.length);S++){let U=0,c=0;for(let i=0;i<z.length;i++)if(S&(1<<i)){U|=z[i];c++}if((U&k)===k)t=Math.min(t,c)}return t}
 const C={},cases={},byType={};const inc=(k,n=1)=>C[k]=(C[k]||0)+n;
 for(const A of views)for(const B of views)for(const c of ids(A).filter(v=>v>0&&!p.some((q,i)=>q===v&&(A&(1<<i))))){
  const A1=A&~(1<<c),J=A&B,J1=A1&B,U=A|B,U1=A1|B,shared=!!(B&(1<<c));
  inc("pair_arrows");inc(shared?"shared_arrows":"unshared_arrows");
  for(let t=0;t<=2;t++)for(const a of comp(ids(A).length,t))for(const b of comp(ids(B).length,t)){
   const x=embed(A,a),y=embed(B,b),x1=push(A,A1,x);
   const D=push(A,J,x).map((v,i)=>v-push(B,J,y)[i]),D1=push(A1,J1,x1).map((v,i)=>v-push(B,J1,y)[i]);
   need(same(D1,push(J,J1,D)),"discrepancy composition");inc("grade_pair_checks");
   const g=glue(A,B,x,y),g1=glue(A1,B,x1,y);
   const opens=!!g1&&!g;
   const predicted=shared&&D[c]!==0&&D.every((v,i)=>v===(i===c?D[c]:i===p[c]?-D[c]:0));
   need(opens===predicted,"opening iff one collapsed direction");
   if(g){inc("initially_compatible");need(g1!==null,"compatibility loss");
     need(same(push(U,A,g),x)&&same(push(U,B,g),y),"original sections");
     need(same(g1,push(U,U1,g)),"glue naturality");
     need(same(push(U1,A1,g1),x1)&&same(push(U1,B,g1),y),"post sections");
     if(shared){need(same(g1,g),"shared union identity");inc("compatible_shared_unchanged_glue")}
     if(g.every(x=>x>=0)){need(g1.every(x=>x>=0),"positivity loss");inc("initial_positive_preserved")}
     if(!g.every(x=>x>=0)&&g1.every(x=>x>=0))inc("compatible_signed_becomes_positive");
   }else if(g1){
     inc("newly_compatible");if(g1.every(x=>x>=0))inc("newly_positive");else inc("newly_compatible_signed_only");
     const k=g1.every(x=>x>=0)?"new_positive":"new_signed";
     cases[k]??={A,B,A1,c,x,y,D,D1,g1};
   }else inc("incompatible_both");
  }
 }
 // Nonzero signed inputs: complete basis of each compatible-pair family is induced by a global basis.
 for(const A of views)for(const B of views)for(const c of ids(A).filter(v=>v>0&&!p.some((q,i)=>q===v&&(A&(1<<i))))){
  const A1=A&~(1<<c),U=A|B,U1=A1|B;
  for(const v of ids(U))for(const sign of [-1,1]){
   const x=Array(6).fill(0);x[v]=sign;const a=push(U,A,x),b=push(U,B,x);
   const g=glue(A1,B,push(A,A1,a),b);need(same(g,push(U,U1,x)),"signed basis naturality");inc("signed_basis_checks");
  }
 }
 const fixed=[];
 for(const {name,z,s,r} of [{name:"active",z:[1,23,47],s:2,r:1},{name:"quiet",z:[5,23,43],s:0,r:1},{name:"same_source_quiet",z:[15,23,47],s:2,r:1}]){
  const c=2,A=z[s],B=z[r],A1=A&~4,z1=z.map((m,i)=>i===s?A1:m);
  const one=Array(6).fill(1),x=push(X,A,one),y=push(X,B,one),g=glue(A,B,x,y),g1=glue(A1,B,push(A,A1,x),y);
  need(g&&g1&&same(g,g1),"fixed shared positive glue");
  fixed.push({name,z,z1,s,r,root_cover:[tau(z,14),tau(z1,14)],A,B,A1,overlap_before:A&B,overlap_after:A1&B,glued_grade_before:g,glued_grade_after:g1,receiver_grade:y});
 }
 need(fixed[0].A===fixed[2].A&&fixed[0].A1===fixed[2].A1&&fixed[0].B===fixed[2].B,"same-source collision");
 return {counts:C,witnesses:cases,fixed,scope:"all ordered prefix-view pairs on fixed six-vertex tree, each source-local leaf deletion; independent local nonnegative integer grade pairs with equal total 0,1,2; signed common-grade basis controls; exact reconstruction of v16.23 push/glue formulas; pair-only diagnostic, no physical receiver or source-module execution",native_bridge_status:"NOT_DERIVED",gemini_called:false};
}
console.log(JSON.stringify(audit(),null,2));
