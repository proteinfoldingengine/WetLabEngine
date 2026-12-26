function verify(){
 let n=0;const ck=(b)=>{if(!b)throw Error("check "+(n+1));n++};
 const det=A=>A.length===0?1:A[0].reduce((s,v,j)=>s+(-1)**j*v*det(A.slice(1).map(row=>row.filter((_,k)=>k!==j))),0);
 const sub=(A,ids)=>ids.map(i=>ids.map(j=>A[i][j]));
 const psd=A=>{for(let m=1;m<(1<<A.length);m++){const ids=A.map((_,i)=>i).filter(i=>m>>i&1);if(det(sub(A,ids))<0)return false;}return true};
 const rank=A=>{let r=0;for(let m=1;m<(1<<A.length);m++){const ids=A.map((_,i)=>i).filter(i=>m>>i&1);if(det(sub(A,ids))>0)r=Math.max(r,ids.length);}return r};
 const eq=(A,B)=>JSON.stringify(A)===JSON.stringify(B);
 // Every Gram below is scaled by two unless stated otherwise.
 const A=[[2,1,1],[1,2,-1],[1,-1,2]],B=[[2,1,1],[1,2,1],[1,1,2]];
 ck(psd(A));ck(psd(B));ck(rank(A)===2);ck(rank(B)===3);
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)ck(A[i][j]**2===B[i][j]**2);
 ck(A[0][1]*A[1][2]*A[2][0]===-1);ck(B[0][1]*B[1][2]*B[2][0]===1);
 // Required environment Grams (scale 2), forced by entrywise quotient.
 const E=A.map((row,i)=>row.map((v,j)=>2*v/B[i][j]));
 const Erev=B.map((row,i)=>row.map((v,j)=>2*v/A[i][j]));
 ck(det(E)===-32);ck(!psd(E));ck(!psd(Erev));
 for(const signs of [[1,1,1],[1,1,-1],[1,-1,1],[1,-1,-1]]){
   const R=A.map((row,i)=>row.map((v,j)=>v*signs[i]*signs[j]));
   const F=R.map((row,i)=>row.map((v,j)=>2*v/A[i][j]));
   ck(psd(R));ck(rank(R)===2);ck(psd(F));ck(rank(F)===1);
 }
 const J=[[2,2,2],[2,2,2],[2,2,2]];
 ck(psd(J));ck(rank(J)===1);ck(eq(A,A.map((row,i)=>row.map((v,j)=>v*J[i][j]/2))));
 // Disconnected graph: environment can retain a component record without changing carrier Gram.
 const C=[[2,1,0],[1,2,0],[0,0,2]],D=[[2,2,0],[2,2,0],[0,0,2]];
 ck(psd(C));ck(psd(D));ck(rank(D)===2);
 ck(eq(C,C.map((row,i)=>row.map((v,j)=>v*D[i][j]/2))));
 // Connected noncomplete graph: two saturated edges force third ancilla edge.
 for(const k of [-2,-1,0,1,2]){
   const F=[[2,2,k],[2,2,2],[k,2,2]];
   ck(psd(F)===(k===2));
 }
 return `${n} exact integer checks passed; opposite triangle phases and ranks 2/3; no PSD quotient in either direction; identity, gauge and disconnected-record controls passed.`;
}
console.log(verify());
