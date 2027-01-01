function verify(){
 const I=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))),pi=[1,0,3,2],P=I(4).map((r,i)=>r.map((_,j)=>+(j===pi[i]))),T=A=>A[0].map((_,j)=>A.map(r=>r[j])),mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((v,x,k)=>v+x*B[k][j],0))),add=(A,B,a=1,b=1)=>A.map((r,i)=>r.map((x,j)=>a*x+b*B[i][j])),tr=A=>A.reduce((v,r,i)=>v+r[i],0),kron=(A,B)=>A.flatMap(r=>B.map(t=>r.flatMap(x=>t.map(y=>x*y)))),conj=(U,Y)=>mul(U,mul(Y,T(U))),outer=v=>v.map(x=>v.map(y=>x*y)),blocks=bs=>I(16).map((r,i)=>r.map((_,j)=>Math.floor(i/4)===Math.floor(j/4)?bs[Math.floor(i/4)][i%4][j%4]:0)),source=Y=>I(4).map((r,i)=>r.map((_,j)=>[0,1,2,3].reduce((v,k)=>v+Y[k*4+i][k*4+j],0))),memory=Y=>I(4).map((r,i)=>r.map((_,j)=>[0,1,2,3].reduce((v,k)=>v+Y[i*4+k][j*4+k],0)));
 let count=0,max=0;function eq(a,b){let e=Math.abs(a-b);if(e>2e-10)throw Error(`${a} != ${b}`);max=Math.max(max,e);count++}function mat(A,B){A.forEach((r,i)=>r.forEach((x,j)=>eq(x,B[i][j])))}function yes(x){if(!x)throw Error("rejecting control");count++}
 const WM=kron(P,I(4)),WS=kron(I(4),P),f=t=>add(I(4),P,1-t,t);
 for(const s of [-1/3,-.25,-.1,0,.2,.5,.9,.999,1]){
  let l=(1-s)/4,L=(1+3*s)/4,h=1-s*s,X=I(4).map(r=>r.map(x=>l*x+s/4)),S=I(4).map(r=>r.map(x=>Math.sqrt(l)*x+(Math.sqrt(Math.max(0,L))-Math.sqrt(l))/4));
  mat(mul(S,S),X);let V=S.map(r=>r.map(x=>2*x)),R=[0,1,2,3].map(j=>outer(V.map(r=>r[j]))),A=blocks(R.map(x=>x.map(r=>r.map(y=>y/4)))),B=blocks(pi.map(j=>R[j].map(r=>r.map(y=>y/4)))),Z=t=>add(A,B,1-t,t);
  mat(R.map(x=>R.map(y=>tr(mul(x,y)))),I(4).map(r=>r.map(x=>h*x+s*s)));mat(conj(WM,A),B);mat(conj(WS,A),B);mat(conj(WM,B),A);mat(conj(WS,B),A);
  for(let a of [0,.1,.25,.49,.5,.51,.75,.9,1]){
   let Y=Z(a);mat(memory(Y),I(4).map(r=>r.map(x=>x/4)));mat(source(Y),X);eq(tr(mul(Y,Y)),(1-2*a*(1-a)*h)/4);
   mat(conj(WM,Y),Z(1-a));mat(conj(WS,Y),Z(1-a));
   for(let q of [0,.1,.3,.5,.9,1]){
    let b=a+(1-2*a)*q,Q=Z(b),trans=f(q);
    mat(mul(trans,f(a)),f(b));mat(add(Y,conj(WM,Y),1-q,q),Q);
    eq(tr(mul(Q,Q)),(1-2*b*(1-b)*h)/4);
    if(s!==1&&a!==.5&&q>0&&q<1)yes(tr(mul(Y,Y))-tr(mul(Q,Q))>0);
    if(s!==1&&a!==.5){let inv=add(I(4),P,(1-a)/(1-2*a),-a/(1-2*a));mat(mul(f(b),inv),trans);}
    // Rephase each existing memory label by independent phases; each complex diagonal unitary leaves block-diagonal Y unchanged.
    const phases=[0,.7,1.4,2.9];for(let j=0;j<4;j++)for(let k=0;k<4;k++){let u=Math.cos(phases[j]-phases[k]),v=Math.sin(phases[j]-phases[k]);eq(u*u+v*v,1);if(j!==k)for(let x=0;x<4;x++)for(let y=0;y<4;y++){eq(Y[j*4+x][k*4+y]*u,0);eq(Y[j*4+x][k*4+y]*v,0)}}
   }
   // Original memory labels have different Heisenberg actions even when complete outputs match.
   let E=I(4).map((r,i)=>r.map((_,j)=>+(i===0&&j===0))),O=kron(E,I(4));mat(conj(WS,O),O);yes(tr(mul(conj(WM,O),O))===0);
   for(let k=0;k<4;k++){let rel=kron(I(4).map((r,i)=>r.map((_,j)=>+(j===(i+k)%4))),I(4));mat(conj(rel,conj(WM,Y)),conj(rel,conj(WS,Y)));}
  }
  if(s!==1){let a=.25,b=0,q=(b-a)/(1-2*a);yes(q<0);let a2=.25,b2=1,q2=(b2-a2)/(1-2*a2);yes(q2>1);if(s===-1/3)yes(h>0)}
  else mat(A,B);
 }
 // Distinct global channels: complete label dephasing followed by W_M matches every Z(t), but erases an original memory off-diagonal distinction.
 const v=[Math.SQRT1_2,Math.SQRT1_2,0,0],w=[Math.SQRT1_2,-Math.SQRT1_2,0,0],dephase=A=>A.map((r,i)=>r.map((x,j)=>i===j?x:0));mat(dephase(outer(v)),dephase(outer(w)));eq(tr(mul(outer(v),outer(w))),0);
 return `${count} checks passed; maximum equality residual ${max.toExponential(3)}\n`;
}
console.log(verify().trimEnd());
