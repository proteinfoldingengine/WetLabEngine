function verify(){
 const g=(r=0n,i=0n)=>[BigInt(r),BigInt(i)], ga=(a,b)=>g(a[0]+b[0],a[1]+b[1]), gn=a=>g(-a[0],-a[1]), gm=(a,b)=>g(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]), gc=a=>g(a[0],-a[1]), gs=(a,b)=>g(a[0]*b,a[1]*b);
 const M=(v,d=1n)=>({v:v.map(x=>Array.isArray(x)?x:g(x)),d:BigInt(d)}), I=M([1,0,0,1]), X=M([0,1,1,0]);
 const mul=(a,b)=>M([ga(gm(a.v[0],b.v[0]),gm(a.v[1],b.v[2])),ga(gm(a.v[0],b.v[1]),gm(a.v[1],b.v[3])),ga(gm(a.v[2],b.v[0]),gm(a.v[3],b.v[2])),ga(gm(a.v[2],b.v[1]),gm(a.v[3],b.v[3]))],a.d*b.d);
 const sub=(a,b)=>M(a.v.map((x,j)=>ga(gs(x,b.d),gn(gs(b.v[j],a.d)))),a.d*b.d), dag=a=>M([gc(a.v[0]),gc(a.v[2]),gc(a.v[1]),gc(a.v[3])],a.d);
 const eq=(a,b)=>a.v.every((x,j)=>x.every((y,k)=>y*b.d===b.v[j][k]*a.d)), tr=a=>({n:ga(a.v[0],a.v[3]),d:a.d});
 const real=a=>{const t=tr(a);if(t.n[1]!==0n)throw Error("not real");return [t.n[0],t.d]}, rat=(a,b=1n)=>[BigInt(a),BigInt(b)], re=(a,b)=>a[0]*b[1]===b[0]*a[1], le=(a,b)=>a[0]*b[1]<=b[0]*a[1], rm=(a,b)=>[a[0]*b[0],a[1]*b[1]], rs=(a,b)=>[a[0]*b[1]-b[0]*a[1],a[1]*b[1]];
 const conj=(u,a)=>mul(mul(u,a),dag(u)), normalize=a=>{const t=real(a);return M(a.v.map(x=>gs(x,t[1])),a.d*t[0])};
 let counts={grid:0,saturation:0,stationarity:0,mixed_words:0,relabel:0,recovery:0,reject:0,zero_weight:0};const check=(b,k)=>{if(!b)throw Error(k+" at "+JSON.stringify(counts));counts[k]++};
 const points=[[-3n,-4n,5n],[0n,-1n,1n],[3n,-4n,5n],[1n,0n,1n],[3n,4n,5n],[0n,1n,1n],[-3n,4n,5n],[-1n,0n,1n],[-7n,24n,25n]];
 const roots=[[1n,1n],[3n,4n],[1n,0n],[0n,1n]], scales=[[0n,1n],[1n,2n],[1n,1n]];
 const unit=(c,s,d)=>M([g(c,s),0,0,d],d);
 const record=(x,z,d)=>M([d+z,x,x,d-z],2n*d);
 const effect=(a,b,d,n,k)=>M([d*k,g(a*n,b*n),g(a*n,-b*n),d*k],2n*d*k);
 const prod=(xs)=>xs.reduce(mul,I);
 const anchors=[M([1,0,0,0]),M([1,0,0,2],2n)];
 for(const [c,s,d] of points){
  const u=unit(c,s,d);
  for(let j=0;j<4;j++){const e=M([0,0,0,0].map((_,k)=>k===j?1:0));check(eq(conj(dag(u),conj(u,e)),e),"recovery")}
  for(const [r0,r1] of roots){
   const R=M([r0,0,0,r1]), rho=normalize(mul(R,R));check(eq(conj(u,rho),rho),"stationarity");
   for(const [x,z,pd] of points){
    const P=record(x,z,pd), Q=conj(u,P), K0=mul(mul(R,P),R), L0=mul(mul(R,Q),R), den=r0*r0*(pd+z)+r1*r1*(pd-z);
    if(den===0n){check(real(K0)[0]===0n,"zero_weight");continue}
    const K=normalize(K0), L=normalize(L0), delta=sub(L,K), wx=rat(2n*r0*r1*x,den), dsq=rs(rat(1),real(mul(K,L)));
    check(re(dsq,rm(rm(wx,wx),rat(d-c,2n*d))),"grid");
    for(const [a,b,ad] of points)for(const [n,k] of scales){
     const A=effect(a,b,ad,n,k), drift=sub(conj(dag(u),A),A), hs=rm(real(mul(drift,drift)),rat(1,2)), signal=real(mul(A,delta));
     const formula=rm(wx,rat(n*((c-d)*a+s*b),2n*k*d*ad));
     check(re(signal,formula),"grid");check(re(hs,rat(n*n*(d-c),2n*k*k*d)),"grid");check(le(rm(signal,signal),hs)&&le(rm(signal,signal),dsq),"grid");
     check(re(signal,real(mul(conj(X,A),conj(X,delta)))),"relabel");
    }
    // Enumerate all length-three words over both fixed anchors, rho and P.
    const before=[...anchors,rho,P], after=[...anchors,rho,Q];
    for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++){
     const a=tr(mul(rho,prod([before[i],before[j],before[k]]))), b=tr(mul(rho,prod([after[i],after[j],after[k]])));
     check(a.n.every((v,t)=>v*b.d===b.n[t]*a.d),"mixed_words");
    }
    check(eq(conj(I,P),P)&&eq(conj(I,rho),rho),"recovery");
   }
  }
 }
 // Exact saturation: cos(relative phase)=-7/25, sin=24/25;
 // direction (-4/5,3/5), half-angle sine=4/5.
 const u=unit(-7n,24n,25n);
 for(const [x,z,pd] of points)for(const [n,k] of scales){
  const K=record(x,z,pd), L=conj(u,K), A=effect(-4n,3n,5n,n,k), drift=sub(conj(dag(u),A),A), hs=rm(real(mul(drift,drift)),rat(1,2)), signal=real(mul(A,sub(L,K)));
  check(re(rm(signal,signal),rm(hs,rat(x*x,pd*pd))),"saturation");
 }
 check(!eq(conj(X,M([9,0,0,16],25n)),M([9,0,0,16],25n)),"reject");
 // Saturated signal is not an occurrence: keep original P, Q, A and rho fixed.
 const P=record(1n,0n,1n), Q=conj(u,P), A=effect(-4n,3n,5n,1n,1n), rho=M([1,0,0,1],2n);
 check(re(real(mul(A,sub(Q,P))),rat(4,5)),"saturation");
 check([P,Q,A,rho].every(v=>eq(conj(I,v),v)),"recovery");
 return counts;
}
console.log(JSON.stringify(verify()));
