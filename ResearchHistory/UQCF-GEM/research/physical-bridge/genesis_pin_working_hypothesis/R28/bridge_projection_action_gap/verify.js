console.log(JSON.stringify((function verify(){
 const N=24, half=N/2; let phaseCases=0, arcChecks=0, relabelChecks=0, matrixChecks=0, units=0, identityChecks=0;
 function ok(b){if(!b)throw Error("assertion failed")}
 function mod(x){return (x%N+N)%N}
 function gap(xs){let a=[...new Set(xs.map(mod))].sort((a,b)=>a-b);return N-Math.max(...a.map((x,i)=>(i+1<a.length?a[i+1]:a[0]+N)-x))}
 function brute(xs){for(let w=0;w<N;w++)for(let s=0;s<N;s++)if(xs.every(x=>mod(x-s)<=w))return w;throw Error("arc")}
 function visit(a,m,k){if(a.length===m){let b=gap(a);for(let alpha=3;alpha<=6;alpha++){let u=a.flatMap(x=>[mod(x-alpha),mod(x+alpha)]);let w=gap(u), target=Math.min(half,b+2*alpha);ok(Math.min(half,w)===target);ok(Math.min(half,brute(u))===target);arcChecks++;phaseCases++;let r=u.map(x=>mod(7-x)).reverse();ok(gap(r)===w);relabelChecks++}return}for(let j=k;j<N;j++)visit([...a,j],m,j)}
 for(let m=1;m<=3;m++)visit([],m,0);
 // Gaussian-integer matrices: M/sqrt(2) is unitary. No numerical tolerances.
 const z=(r=0,i=0)=>[r,i], add=(a,b)=>z(a[0]+b[0],a[1]+b[1]), mul=(a,b)=>z(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]), conj=a=>z(a[0],-a[1]), sc=(a,n)=>z(a[0]*n,a[1]*n);
 const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b), mat=(n,f)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(i,j))), adj=A=>mat(A.length,(i,j)=>conj(A[j][i])), mm=(A,B)=>mat(A.length,(i,j)=>A[i].reduce((s,v,k)=>add(s,mul(v,B[k][j])),z())), scale=(A,n)=>A.map(r=>r.map(v=>sc(v,n))), eye=n=>mat(n,(i,j)=>z(+(i===j))), kron=(A,B)=>mat(A.length*B.length,(i,j)=>mul(A[Math.floor(i/B.length)][Math.floor(j/B.length)],B[i%B.length][j%B.length]));
 const R=[[z(1),z(-1)],[z(1),z(1)]], X=[[z(),z(1)],[z(1),z()]], W=[[z(1),z()],[z(),z(2)]], Om=kron(eye(2),W);
 function inner(v,M){let y=M.map(r=>r.reduce((s,a,j)=>add(s,mul(a,v[j])),z()));return v.reduce((s,a,j)=>add(s,mul(conj(a),y[j])),z())}
 function mag(a){return a[0]*a[0]+a[1]*a[1]}
 const variants=[{A:R,p:z(1),v:[z(1),z(),z(),z()],num:1,den:2},{A:R,p:z(0,1),v:[z(1),z(1),z(0,1),z(0,-1)],num:0,den:1},{A:mm(X,R),p:z(1),v:[z(1),z(),z(0,1),z()],num:0,den:1}];
 for(const {A,p,v,num,den} of variants){let V=[[z(1),z()],[z(),p]],M=kron(A,V),D=adj(M),n=v.reduce((s,a)=>s+mag(a),0);ok(eq(mm(D,M),scale(eye(4),2)));ok(eq(mm(mm(M,Om),D),scale(Om,2)));ok(den*mag(inner(v,M))===num*2*n*n);matrixChecks+=3;for(let i=0;i<4;i++)for(let j=0;j<4;j++){let E=mat(4,(a,b)=>z(+(a===i&&b===j)));ok(eq(mm(mm(D,mm(mm(M,E),D)),M),scale(E,4)));units++;ok(eq(mm(mm(eye(4),E),eye(4)),E));identityChecks++}const S=mat(4,(i,j)=>z(+(i+j===3)));let mv=mm(mm(S,M),S),vv=[...v].reverse();ok(eq(inner(vv,mv),inner(v,M)));matrixChecks++;ok(eq(mm(mm(scale(M,-1),Om),adj(scale(M,-1))),scale(Om,2)));matrixChecks++}
 return {phaseCases,arcChecks,relabelChecks,matrixChecks,matrixUnitRecovery:units,identityChecks,status:"PASS"};
})()));
