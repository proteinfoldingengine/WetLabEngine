function verify(){
 const I=[[1n,0n,0n],[0n,1n,0n],[0n,0n,1n]], V=[[1n,0n,0n],[3n,4n,0n],[3n,-4n,0n],[0n,4n,3n],[0n,4n,-3n]];
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n), outer=(a,b)=>a.map(x=>b.map(y=>x*y)), mul=(a,b)=>a.map(row=>I.map((_,j)=>dot(row,b.map(r=>r[j])))), tr=a=>a.reduce((s,r,i)=>s+r[i],0n), eq=(a,b)=>a.flat().every((x,i)=>x===b.flat()[i]), add=(a,b)=>a.map((r,i)=>r.map((x,j)=>x+b[i][j])), scale=(a,t)=>a.map(r=>r.map(x=>x*t));
 const rank=rows=>{let a=rows.map(r=>r.slice()),k=0;for(let j=0;j<(a[0]?.length??0)&&k<a.length;j++){let p=a.findIndex((r,i)=>i>=k&&r[j]!==0n);if(p<0)continue;[a[p],a[k]]=[a[k],a[p]];for(let i=k+1;i<a.length;i++){const t=a[i][j],s=a[k][j];if(t!==0n)a[i]=a[i].map((x,m)=>s*x-t*a[k][m]);}k++;}return k;};
 const algebra=vs=>{const ps=vs.map(v=>outer(v,v));let bs=[I];let changed=true;while(changed){changed=false;for(const b of bs.slice())for(const p of ps){let c=mul(b,p);if(rank([...bs,c].map(x=>x.flat()))>bs.length){bs.push(c);changed=true;}}}return bs;};
 const components=vs=>{const seen=new Set(),out=[];for(let i=0;i<vs.length;i++){if(seen.has(i))continue;const q=[i];seen.add(i);for(let k=0;k<q.length;k++)for(let j=0;j<vs.length;j++)if(!seen.has(j)&&dot(vs[q[k]],vs[j])!==0n){q.push(j);seen.add(j);}out.push(q);}return out;};
 let n=0;const check=(x,msg)=>{if(!x)throw Error(msg);n++};const perms=a=>a.length===0?[[]]:a.flatMap((v,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[v,...p]));
 let R=V.map(v=>scale(outer(v,v),25n/dot(v,v))).reduce(add);check(eq(R,[[43n,0n,0n],[0n,64n,0n],[0n,0n,18n]]),"R");check(rank(V)===3,"span");check(components(V).length===1,"connected");check(algebra(V).length===9,"full");
 const E0=outer(I[0],I[0]),P=outer(I[1],I[1]),E2=outer(I[2],I[2]), X=add(outer(I[0],I[2]),outer(I[2],I[0])),plus=[1n,0n,1n],minus=[1n,0n,-1n],F=outer(plus,plus);
 check(rank([I,R,mul(R,R)].map(x=>x.flat()))===3,"spectral dimension");
 const bb=[E0,P,E2,outer(I[0],I[2]),outer(I[2],I[0])];check(rank(bb.map(x=>x.flat()))===5,"block dimension");for(let a of bb){check(eq(mul(a,P),mul(P,a)),"block");for(let b of bb)check(rank([...bb,mul(a,b)].map(x=>x.flat()))===5,"closure");}
 for(const e of [E0,P,E2])check(tr(mul(e,X))===0n,"blind");check(eq(add(outer(minus,minus),scale(X,2n)),outer(plus,plus)),"state contrast");check(eq(mul(F,F),scale(F,2n)),"effect projector");check(eq(mul(F,P),mul(P,F)),"effect admissible");check(tr(mul(F,X))===2n,"D=1");check(tr(mul(outer(plus,plus),outer(minus,minus)))===0n,"orthogonal");check(eq(mul(I,X),X),"identity");
 for(const p of perms(V)){check(algebra(p).length===9,"permutation dimension");check(components(p).length===1,"permutation graph");check(eq(p.map(v=>scale(outer(v,v),25n/dot(v,v))).reduce(add),R),"permutation R");}
 for(const p of perms(I)){const W=V.map(v=>p.map(row=>dot(row,v)));check(algebra(W).length===9,"conjugate rank");check(eq(W.map(v=>scale(outer(v,v),25n/dot(v,v))).reduce(add),mul(mul(p,R),I.map((_,j)=>p.map(r=>r[j])))),"conjugate R");}
 for(const vs of [[I[0],I[1],I[2]],[I[0],[1n,1n,0n],I[2]],V]){let cs=components(vs);let d=cs.reduce((s,c)=>s+rank(c.map(i=>vs[i]))**2,0);check(algebra(vs).length===d,"block formula");}
 const deg=I.map(v=>outer(v,v)).reduce(add);check(eq(deg,I),"degenerate R");check(algebra(I).length===3,"disconnected diagonal");check(algebra([I[0],[1n,1n,0n],I[2]]).length===5,"disconnected 2+1");
 return "Observer41 exact BigInt replay\nR*25=diag(43,64,18), occupied=3, connected algebra dimension=9\nproper spectral algebra dim=3 D=0; proper reference commutant dim=5 D=1; global D=1\ncomponent dimensions 1+1+1 => 3; 2+1 => 5\n120 ray orders; 6 coordinate permutations; stationary identity survives\n"+n+" assertions passed\n";
}
console.log(verify().trimEnd());
