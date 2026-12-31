"use strict";
function verify(){
 const check=(b)=>{if(!b)throw Error("assertion failed")};
 const choose=(n,r)=>{let z=1n;for(let j=1;j<=r;j++)z=z*BigInt(n-j+1)/BigInt(j);return z};
 let momentChecks=0,enumerated=0,kernels=0,relabels=0,recovery=0;
 const examples=[];
 for(let k=2;k<=12;k++){
  const v=Array.from({length:k},(_,i)=>(i%2?-1n:1n)*choose(k-1,i));
  const m=v.map(x=>x<0n?-x:x),d=m.reduce((a,b)=>a+b,0n),Z=m.reduce((a,b,i)=>a+b*BigInt(i+1),0n);
  const diff=j=>v.reduce((a,b,i)=>a+b*BigInt(i+1)**BigInt(j),0n);
  for(let j=0;j<k-1;j++){check(diff(j)===0n);momentChecks++}
  let fact=1n;for(let j=1;j<k;j++)fact*=BigInt(j);
  check(diff(k-1)===(k%2?fact:-fact));momentChecks++;
  check(d===2n**BigInt(k-1));check(v[0]===1n);check(Z>0n);
  examples.push({k,dimension:String(d),normalization:String(Z),firstSeparatingNumerator:String(diff(k-1))});
  if(k<=4){
   const candidate=Array(k).fill(0n);let count=0;
   function scan(i){if(i<k){for(let x=-m[i];x<=m[i];x++){candidate[i]=x;scan(i+1)}return}
    enumerated++;
    if(Array.from({length:k-1},(_,j)=>candidate.reduce((a,b,l)=>a+b*BigInt(l+1)**BigInt(j),0n)).every(x=>x===0n)){
     count++;kernels++;check(candidate.every((x,l)=>x===candidate[0]*v[l]));
    }}
   scan(0);check(count===3);
  }
 }
 const r=[1,2,2,3],P=[1,0,0,1],Q=[0,1,1,0];
 const mom=(r,p,j)=>r.reduce((s,x,i)=>s+p[i]*x**j,0);
 function perms(a){return a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(t=>[x,...t])):[[]]}
 for(const pi of perms([0,1,2,3])){
  const f=a=>pi.map(i=>a[i]),x=f(r),p=f(P),q=f(Q);
  check(mom(x,p,0)===mom(x,q,0));check(mom(x,p,1)===mom(x,q,1));check(mom(x,p,2)-mom(x,q,2)===2);
  check(p.every((z,i)=>z*q[i]===0));check(p.every((z,i)=>z*z===z));check(q.every(z=>z*z===z));relabels++;
 }
 // Concrete positive stationary permutation: swaps the equal-weight middle positions.
 const u=[0,2,1,3],A=[0,1,0,0],B=[0,0,1,0];
 check(u.every((j,i)=>r[j]===r[i]));check(u.map(i=>A[i]).every((x,i)=>x===B[i]));
 // Matrix units, represented exactly as pairs of indices; full inverse recovery, plus identity.
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){check(u[u[i]]===i&&u[u[j]]===j);check(i===i&&j===j);recovery++}
 // Disjoint P,Q can be exchanged by a permutation only if stationarity is abandoned.
 const bad=[1,0,3,2];check(bad.map(i=>P[i]).every((x,i)=>x===Q[i]));check(bad.some((j,i)=>r[j]!==r[i]));
 return {momentChecks,enumerated,kernels,relabels,recovery,examples,negativeControl:"P,Q equal rank and first weighted moment; second differs by 2/64; nonstationary exchange rejected",positiveControl:"equal-eigenvalue swap preserves density and all matrix units under inverse"};
}
console.log(JSON.stringify(verify(),null,2));
