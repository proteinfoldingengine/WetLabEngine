function verify(){
const I=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))),T=A=>A[0].map((_,j)=>A.map(r=>r[j])),mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((v,x,k)=>v+x*B[k][j],0))),add=(A,B,a=1,b=1)=>A.map((r,i)=>r.map((x,j)=>a*x+b*B[i][j])),kron=(A,B)=>A.flatMap(r=>B.map(t=>r.flatMap(x=>t.map(y=>x*y)))),outer=v=>v.map(x=>v.map(y=>x*y)),flat=A=>A.flat(),comm=(A,B)=>add(mul(A,B),mul(B,A),1,-1),conj=(U,A)=>mul(U,mul(A,T(U)));
let count=0,max=0;function eq(a,b){const d=Math.abs(a-b);if(d>1e-8)throw Error(`${a} != ${b}`);max=Math.max(max,d);count++}function mat(A,B){flat(A).forEach((v,i)=>eq(v,flat(B)[i]))}
function rank(A){A=A.map(r=>r.slice());let k=0;for(let j=0;j<A[0].length&&k<A.length;j++){let p=k;for(let i=k+1;i<A.length;i++)if(Math.abs(A[i][j])>Math.abs(A[p][j]))p=i;if(Math.abs(A[p][j])<1e-8)continue;[A[k],A[p]]=[A[p],A[k]];for(let i=k+1;i<A.length;i++){let q=A[i][j]/A[k][j];if(Math.abs(q)<1e-12)continue;for(let l=j;l<A[0].length;l++)A[i][l]-=q*A[k][l];}k++;}return k;}
const n=16,J=I(n),pi=[1,0,3,2],Pi=I(4).map((r,i)=>r.map((_,j)=>+(j===pi[i]))),WM=kron(Pi,I(4)),WS=kron(I(4),Pi),Z=J.map(r=>r.map(()=>0));
const basis=Array.from({length:n*n},(_,k)=>J.map((r,i)=>r.map((_,j)=>+(i*n+j===k))));
function commRank(As){return rank(T(basis.map(E=>As.flatMap(A=>flat(comm(A,E))))));}
function spRank(As){return rank(As.map(flat));}
for(const s of [-1/3,-.2,0,.2,.5,.9,1]){
 const l=(1-s)/4,L=(1+3*s)/4,S=I(4).map(r=>r.map(x=>2*Math.sqrt(l)*x+(Math.sqrt(Math.max(0,L))-Math.sqrt(l))/2)),R=[0,1,2,3].map(j=>outer(S.map(r=>r[j])));
 const blocks=bs=>J.map((r,i)=>r.map((_,j)=>Math.floor(i/4)===Math.floor(j/4)?bs[Math.floor(i/4)][i%4][j%4]:0));
 const P=blocks(R),Q=blocks(pi.map(j=>R[j])),A=add(P,Q),B=add(P,Q,1,-1),K=comm(P,Q);
 mat(mul(P,P),P);mat(mul(Q,Q),Q);mat(conj(WM,P),Q);mat(conj(WS,P),Q);mat(conj(WM,Q),P);mat(conj(WS,Q),P);
 const dim=s===1?160:s===0?96:80;eq(n*n-commRank([P,Q]),dim);
 eq(spRank([J,A,mul(A,A)]),s===0||s===1?2:3);eq(spRank([B,K]),s===1?0:s===0?1:2);
 for(const V of [WM,WS]){mat(conj(V,A),A);mat(conj(V,B),add(Z,B,0,-1));mat(conj(V,K),add(Z,K,0,-1));}
 for(const M of [B,K])for(let i=0;i<4;i++)for(let j=0;j<4;j++){eq([0,1,2,3].reduce((v,k)=>v+M[4*k+i][4*k+j],0),0);eq([0,1,2,3].reduce((v,k)=>v+M[4*i+k][4*j+k],0),0);}
 for(const theta of [0,.2,.5,Math.PI/4,1,Math.PI/2]){
 const c=Math.cos(theta),d=Math.sin(theta);const real=add(Z,WM,0,c),imag=add(Z,WS,0,d);
 mat(add(mul(real,T(real)),mul(imag,T(imag))),J);mat(add(mul(imag,T(real)),mul(real,T(imag)),1,-1),Z);
 for(const [M,N] of [[P,Q],[Q,P],[A,A],[B,add(Z,B,0,-1)],[K,add(Z,K,0,-1)]]){
 mat(add(conj(real,M),conj(imag,M)),N);mat(add(mul(imag,mul(M,T(real))),mul(real,mul(M,T(imag))),1,-1),Z);}
 for(let i=0;i<n;i++){let m=0,r=0;for(let j=0;j<n;j++){let p=real[j][i]**2+imag[j][i]**2;if(Math.floor(i/4)!==Math.floor(j/4))m+=p;if(i%4!==j%4)r+=p;}eq(m,c*c);eq(r,d*d);}
 }
 const E=add(P,Q,.25,.75),F=add(P,Q,.75,.25);if(s<1){eq(n*n-commRank([E]),96);eq(spRank([J,E,mul(E,E),F,mul(F,F)]),s===0?3:4);}
 const rel=I(4).map((r,i)=>r.map((_,j)=>+(j===(i+1)%4))),V=kron(rel,rel);mat(comm(conj(V,P),conj(V,Q)),conj(V,K));
 }
 return `${count} checks passed; maximum equality residual ${max.toExponential(3)}\n`;
}
process.stdout.write(verify());
