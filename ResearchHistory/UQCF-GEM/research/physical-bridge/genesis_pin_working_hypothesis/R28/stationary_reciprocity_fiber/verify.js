"use strict";
function verify(){
 const n=16,m=4;let checks=0,max=0;
 const z=(r=0,i=0)=>[r,i],add=(a,b)=>z(a[0]+b[0],a[1]+b[1]),sub=(a,b)=>z(a[0]-b[0],a[1]-b[1]),mul=(a,b)=>z(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]),con=a=>z(a[0],-a[1]),sc=(a,t)=>z(a[0]*t,a[1]*t),abs=a=>Math.hypot(...a),phase=t=>z(Math.cos(t),Math.sin(t));
 const mat=(d,f)=>Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>f(i,j))),eye=d=>mat(d,(i,j)=>z(+(i===j))),dag=a=>mat(a.length,(i,j)=>con(a[j][i])),mm=(a,b)=>mat(a.length,(i,j)=>a[i].reduce((v,x,k)=>add(v,mul(x,b[k][j])),z())),plus=(a,b)=>mat(a.length,(i,j)=>add(a[i][j],b[i][j])),minus=(a,b)=>mat(a.length,(i,j)=>sub(a[i][j],b[i][j])),scale=(a,t)=>mat(a.length,(i,j)=>sc(a[i][j],t)),norm=a=>Math.sqrt(a.flat().reduce((t,x)=>t+abs(x)**2,0)),conj=(u,a)=>mm(mm(u,a),dag(u));
 function eq(a,b){let e=typeof a==="number"?Math.abs(a-b):norm(minus(a,b));checks++;max=Math.max(max,e);if(e>1e-9)throw Error("equality "+e);}
 function ok(b){checks++;if(!b)throw Error("inequality");}
 const F=mat(m,(i,j)=>sc(phase(2*Math.PI*i*j/m),1/Math.sqrt(m)));
 for(const s of [-1/3,-.2,.1,.5,.9,.999]){
  const r=Math.abs(s),h=Math.sqrt(1-r*r),c=h/2;
  const P=mat(n,(i,j)=>z(i===j?(i<m?(1+r)/2:i<2*m?(1-r)/2:0):Math.abs(i-j)===m&&Math.max(i,j)<2*m?c:0));
  const Q=mat(n,(i,j)=>z(i===j?P[i][j][0]:-P[i][j][0]));
  const rho=scale(plus(P,Q),1/(2*m));eq(mm(P,P),P);eq(mm(Q,Q),Q);
  for(let k=0;k<34;k++){
   const ang=Array.from({length:m},(_,j)=>k===0?0:k===1?Math.PI:k===2?(j%2)*Math.PI:k===3?Math.PI/2:(k*(j+1)*.517+j*.41));
   const V=mm(mm(F,mat(m,(i,j)=>i===j?phase(ang[i]):z())),dag(F));
   const B=mat(m,(i,j)=>i===j?phase((k+1)*(i+1)*.21):z());
   const A=mm(V,B);
   const U=mat(n,(i,j)=>i<m&&j<m?A[i][j]:i>=m&&i<2*m&&j>=m&&j<2*m?B[i-m][j-m]:i===j&&i>=2*m?phase(i*.17):z());
   eq(mm(U,dag(U)),eye(n));eq(conj(U,rho),rho);
   const R=conj(U,P),S=conj(U,Q);
   eq(plus(R,S),plus(P,Q));eq(minus(R,Q),minus(P,S));eq(conj(dag(U),R),P);
   const W=mm(A,dag(B));eq(W,V);
   const block=mat(m,(i,j)=>R[i][j+m]);eq(block,scale(W,c));
   const d0=h*ang.reduce((a,x)=>a+Math.abs(Math.sin(x/2)),0)/m;
   const d1=h*ang.reduce((a,x)=>a+Math.abs(Math.cos(x/2)),0)/m;
   const L0=mm(mm(dag(F),minus(W,eye(m))),F),L1=mm(mm(dag(F),plus(W,eye(m))),F);
   eq(d0,c/m*L0.reduce((a,row,i)=>a+abs(row[i]),0));
   eq(d1,c/m*L1.reduce((a,row,i)=>a+abs(row[i]),0));
   ok(d0+d1>=h-1e-10);ok(d0*d0+d1*d1<=h*h+1e-10);
   if(k===0){eq(R,P);eq(d0,0);eq(d1,h);}
   if(k===1){eq(R,Q);eq(S,P);eq(d0,h);eq(d1,0);}
   if(k===2){eq(d0+d1,h);eq(d0,h/2);}
   if(k===3){eq(d0,d1);eq(d0*d0+d1*d1,h*h);ok(norm(minus(R,P))>1e-5&&norm(minus(R,Q))>1e-5);}
   // complex basis relabel, with fixed identities transported together
   const J=mat(n,(i,j)=>i===(j+3)%n?phase(j*.37):z());
   eq(conj(conj(J,U),conj(J,rho)),conj(J,rho));eq(conj(conj(J,U),conj(J,P)),conj(J,R));
  }
  // One-sided nonstationary comparison from #823
  const swap=mat(n,(i,j)=>i===j?z(i>=m&&i<2*m?-1:1):z());
  const V=mm(swap,minus(scale(P,2),eye(n)));
  eq(conj(V,P),Q);ok(norm(minus(conj(V,Q),P))>1e-6);ok(norm(minus(conj(V,rho),rho))>1e-6);
 }
 // endpoints: s=0 stationarity allows full active mixing; s=1 P=Q
 const P=mat(n,(i,j)=>i===j&&i<m?z(1):z()),Q=mat(n,(i,j)=>i===j&&i>=m&&i<2*m?z(1):z());
 const swap=mat(n,(i,j)=>i===(j<m?j+m:j<2*m?j-m:j)?z(1):z());
 eq(conj(swap,P),Q);eq(conj(swap,Q),P);eq(conj(swap,plus(P,Q)),plus(P,Q));
 eq(conj(eye(n),P),P);eq(conj(eye(n),plus(P,P)),plus(P,P));
 return JSON.stringify({checks,max_residual:max,domain:"6 generic s, 34 complex stationary comparisons each, endpoint and rejection controls"});
}
console.log(verify());
