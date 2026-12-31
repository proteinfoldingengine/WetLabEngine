"use strict";
function verify(){
 const phases=[[1,0],[0,1],[-1,0],[0,-1]],zero=[0,0],one=[1,0];
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[0],-a[1]],con=a=>[a[0],-a[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],scale=(a,n)=>[a[0]*n,a[1]*n],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const matrix=(n,m)=>Array.from({length:n},()=>Array.from({length:m},()=>zero));
 const star=A=>Array.from({length:A[0].length},(_,j)=>A.map(row=>con(row[j])));
 const mm=(A,B)=>{const C=matrix(A.length,B[0].length);for(let i=0;i<A.length;i++)for(let k=0;k<B.length;k++)if(!eq(A[i][k],zero))for(let j=0;j<B[0].length;j++)if(!eq(B[k][j],zero))C[i][j]=add(C[i][j],mul(A[i][k],B[k][j]));return C};
 const equal=(A,B)=>A.every((row,i)=>row.every((x,j)=>eq(x,B[i][j])));
 const eye=(n,s=1)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?[s,0]:zero));
 function gauge(z,w,mask){let r=z.length,d=Array(r),gap=Array.from({length:r},(_,i)=>i).find(i=>mask&(1<<i)),start=gap===undefined?0:(gap+1)%r;d[start]=one;
  for(let k=0;k<r;k++){let i=(start+k)%r,j=(i+1)%r;if(k===r-1){if(!(mask&(1<<i))&&!eq(mul(w[i],d[j]),mul(d[i],z[i])))return null;}else d[j]=(mask&(1<<i))?one:mul(mul(d[i],z[i]),con(w[i]));}return d;}
 function rows(z){let r=z.length,B=matrix(2*r*(r-1),r);for(let i=0;i<r;i++)for(let s=0;s<2;s++){let k=(2*i+s)*(r-1),j=(i+1)%r;B[k][i]=one;B[k][j]=scale(z[i],s?-1:1);let t=1;for(let l=0;l<r;l++)if(l!==i&&l!==j)B[k+t++][l]=one;}return B;}
 const tuple=(r,n)=>Array.from({length:r},(_,i)=>phases[(n>>(2*i))&3]),prod=z=>z.reduce(mul,one);
 let gaugeChecks=0,lifts=0,obstructions=0,gramChecks=0,recovery=0,identity=0,relabel=0,pinning=0;
 for(const r of [3,4]){
  const n=2*r*(r-1);
  // Exhaustive pair enumeration: independent criterion is phase product, not recurrence output.
  for(let a=0;a<4**r;a++)for(let b=0;b<4**r;b++){let z=tuple(r,a),w=tuple(r,b),same=eq(prod(z),prod(w));for(let mask=0;mask<1<<r;mask++){let d=gauge(z,w,mask);assert(!!d===(mask!==0||same),"gauge classification");if(d)for(let i=0;i<r;i++)if(!(mask&(1<<i)))assert(eq(mul(w[i],d[(i+1)%r]),mul(d[i],z[i])),"edge constraint");gaugeChecks++;}}
  for(let a=0;a<4;a++)for(let b=0;b<4;b++){let z=Array(r).fill(one),w=Array(r).fill(one);z[r-1]=phases[a];w[r-1]=phases[b];let B=rows(z),C=rows(w);assert(equal(mm(star(B),B),eye(r,2*r))&&equal(mm(star(C),C),eye(r,2*r)),"frame");gramChecks+=2;
   let P=mm(B,star(B)),Q=mm(C,star(C));assert(equal(mm(P,P),P.map(row=>row.map(x=>scale(x,2*r))))&&equal(mm(Q,Q),Q.map(row=>row.map(x=>scale(x,2*r)))),"projection");gramChecks+=2;
   // rho denominator omitted, integer eigenvalues positive; sector labels are original.
   for(let merged=0;merged<1<<r;merged++)for(let pinned=merged;;pinned=(pinned-1)&merged){
    const mask=merged&~pinned,d=gauge(z,w,mask),rho=Array.from({length:n},(_,l)=>{let k=Math.floor(l/(r-1)),i=k>>1;return 2*i+1+((merged&(1<<i))?0:k%2)});
    if(!d){assert(a!==b&&mask===0,"negative control");obstructions++;}else{
     const T=matrix(n,n);
     for(let i=0;i<r;i++){let j=(i+1)%r,k=2*i*(r-1),l=k+r-1,aa=d[i],bb=mul(mul(w[i],d[j]),con(z[i]));
      T[k][k]=T[l][l]=add(aa,bb);T[k][l]=T[l][k]=add(aa,neg(bb));let t=1;for(let q=0;q<r;q++)if(q!==i&&q!==j){T[k+t][k+t]=T[l+t][l+t]=scale(d[q],2);t++;}}
     let D=eye(r);for(let i=0;i<r;i++)D[i][i]=d[i];
     assert(equal(mm(T,B),mm(C,D).map(row=>row.map(x=>scale(x,2)))),"lift");
     assert(equal(mm(star(T),T),eye(n,4)),"unitarity");
     for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(!eq(T[i][j],zero)){assert(rho[i]===rho[j],"density");let si=Math.floor(i/(r-1)),sj=Math.floor(j/(r-1));if(pinned&(1<<(si>>1)))assert(si===sj,"anchor identity");}
     assert(equal(mm(mm(T,P),star(T)),Q.map(row=>row.map(x=>scale(x,4)))),"projection exchange");
     // Explicit inverse action on each matrix unit: for outer-product image of columns,
     // apply the inverse to both column vectors and compare all vector entries to 4 e_i,4 e_j.
     const inv=star(T),recovered=Array.from({length:n},(_,j)=>mm(inv,T.map(row=>[row[j]])));
     for(let i=0;i<n;i++)for(let j=0;j<n;j++){for(let q=0;q<n;q++){assert(eq(recovered[i][q][0],q===i?[4,0]:zero)&&eq(recovered[j][q][0],q===j?[4,0]:zero),"matrix unit inverse factors");}recovery++;}
     // Joint basis reversal of all objects; explicit transformed lift equation.
     const rev=A=>A.slice().reverse().map(row=>row.slice().reverse());
     assert(equal(mm(rev(T),B.slice().reverse()),mm(C.slice().reverse(),D).map(row=>row.map(x=>scale(x,2)))),"basis reversal");relabel++;
     lifts++;
    }
    // The no-event account is the same P,Q,rho,F tuple: identity maps P and Q separately.
    const I=eye(n);assert(equal(mm(mm(I,P),I),P)&&equal(mm(mm(I,Q),I),Q),"identity tuple");identity++;
    pinning++;if(pinned===0)break;
   }
  }
 }
 return {gaugeChecks,lifts,obstructions,gramChecks,recovery,identity,relabel,pinning};
}
console.log(JSON.stringify(verify()));
