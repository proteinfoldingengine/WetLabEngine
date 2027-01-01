function verify(){
 const I=[[1,0],[0,1]], X=[[0,1],[1,0]], Z=[[1,0],[0,-1]];
 const kron=(a,b)=>a.flatMap(r=>b.map(s=>r.flatMap(x=>s.map(y=>x*y))));
 const pauli=(a,b,c)=>kron(kron(a,b),c);
 const E=pauli(I,I,I), A=pauli(X,X,X), B=pauli(Z,X,Z), C=pauli(X,Z,Z);
 const sum=(a,b)=>a.map((r,i)=>r.map((x,j)=>x+b[i][j]));
 const mul=(a,b)=>a.map(r=>b[0].map((_,j)=>r.reduce((s,x,k)=>s+x*b[k][j],0)));
 const scale=(a,k)=>a.map(r=>r.map(x=>k*x));
 const tr=a=>a.reduce((s,r,i)=>s+r[i],0);
 let checks=0, marginals=0, spectral=0, inverse=0, relabel=0, ranks=0;
 const check=(x,msg)=>{checks++;if(!x)throw Error(msg)};
 const eq=(a,b)=>a.every((r,i)=>r.every((x,j)=>x===b[i][j]));
 const swap=i=>(i&4)|((i&2)>>1)|((i&1)<<1);
 const conj=(a,f)=>a.map((r,i)=>r.map((_,j)=>a[f(i)][f(j)]));
 const marginal=(a,keep)=>{const n=1<<keep.length,o=Array.from({length:n},()=>Array(n).fill(0));const omitted=[0,1,2].filter(x=>!keep.includes(x));const key=(i,axes)=>axes.reduce((k,x)=>2*k+((i>>(2-x))&1),0);for(let i=0;i<8;i++)for(let j=0;j<8;j++)if(key(i,omitted)===key(j,omitted))o[key(i,keep)][key(j,keep)]+=a[i][j];return o};
 const rank=a=>{let m=a.map(r=>r.slice()),r=0;for(let c=0;c<m[0].length&&r<m.length;c++){let p=m.findIndex((x,i)=>i>=r&&x[c]!==0);if(p<0)continue;[m[p],m[r]]=[m[r],m[p]];let v=m[r][c];for(let i=r+1;i<m.length;i++){let w=m[i][c];if(w)m[i]=m[i].map((x,j)=>v*x-w*m[r][j]);}r++;}return r};
 const flatten=(terms,axis)=>{const o=Array.from({length:3},()=>Array(9).fill(0));for(const [a,b,c,v] of terms){let t=[a,b,c],rest=t.filter((_,i)=>i!==axis);o[t[axis]][3*rest[0]+rest[1]]+=v}return o};
 const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
 const rotations=[];for(const p of perms){let parity=1;for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)if(p[i]>p[j])parity*=-1;for(const s of [-1,1])for(const t of [-1,1])rotations.push([p,[s,t,parity*s*t]])}
 const terms=[[0,0,0,1],[2,0,2,1]], sym=[[0,0,0,1],[0,2,2,1]];
 for(const [num,den] of [[0,1],[1,8],[1,4],[1,3],[1,2]]){
  const R=sum(scale(E,den),scale(sum(A,B),num)), S=sum(scale(E,den),scale(sum(A,C),num));
  for(const T of [R,S]){check(tr(T)===8*den,"trace");for(const axes of [[0],[1],[2],[0,1],[0,2],[1,2]]){const Q=marginal(T,axes);check(Q.every((r,i)=>r.every((v,j)=>v===(i===j?den*(8/Q.length):0))),"proper marginal");marginals++}}
  for(const D of [B,C]){check(eq(mul(A,A),E)&&eq(mul(D,D),E)&&eq(mul(A,D),mul(D,A)),"commuting involutions");for(const s of [-1,1])for(const t of [-1,1]){const Q=mul(sum(E,scale(A,s)),sum(E,scale(D,t)));check(eq(mul(Q,Q),scale(Q,4))&&tr(Q)===8,"joint projection rank 2");check(den+num*(s+t)>=0,"positive");const T=D===B?R:S;check(eq(mul(T,Q),scale(Q,den+num*(s+t))),"spectral action");spectral++}}
  check(eq(conj(S,swap),S),"symmetric control");
  const delta=sum(R,scale(conj(R,swap),-1));check(eq(delta,scale(sum(B,scale(conj(B,swap),-1)),num)),"exact swap difference");
  check(tr(mul(delta,delta))===16*num*num,"swap HS numerator");
  check(eq(mul(mul(delta,delta),delta),scale(delta,4*num*num)),"swap difference cubic");
  const scaled=terms.map(t=>[...t.slice(0,3),t[3]*num]);
  check(rank(flatten(scaled,1))===(num?1:0)&&rank(flatten(scaled,2))===(num?2:0),"asymmetric ranks");ranks+=2;
  check(rank(flatten(sym.map(t=>[...t.slice(0,3),t[3]*num]),1))===(num?2:0),"symmetric rank");ranks++;
  for(const [p,s] of rotations)for(const [q,t] of rotations){const transformed=scaled.map(([a,b,c,v])=>[a,p[b],q[c],v*s[b]*t[c]]);check(rank(flatten(transformed,1))===(num?1:0)&&rank(flatten(transformed,2))===(num?2:0),"independent label rotations");relabel++;}
 }
 for(let i=0;i<8;i++)for(let j=0;j<8;j++){const M=E.map((r,a)=>r.map((_,b)=>+(a===i&&b===j)));check(eq(conj(conj(M,swap),swap),M),"inverse matrix unit");inverse++}
 return {checks,marginals,spectral,ranks,relabel,inverse};
}
console.log(JSON.stringify(verify()));
