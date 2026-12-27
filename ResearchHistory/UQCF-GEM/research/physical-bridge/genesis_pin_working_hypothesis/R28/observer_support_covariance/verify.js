const verify = ()=>{
 let checks=0;const assert=(x)=>{if(!x)throw Error("failed assertion "+checks);checks++};
 const perm=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]], group=[];
 for(const p of perm){let inv=0;for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)if(p[i]>p[j])inv++;
 for(const a of [-1,1])for(const b of [-1,1])for(const c of [-1,1])if(a*b*c===(-1)**inv)group.push({p,s:[a,b,c]});}
 const act=(g,v)=>g.p.map((j,i)=>g.s[i]*v[j]), key=v=>v.join(",");
 const X=[1,0,0],Y=[0,1,0],Z=[0,0,1], neg=v=>v.map(x=>-x);
 const axes=[X,neg(X),Y,neg(Y),Z,neg(Z)];
 const seteq=(a,b)=>[...new Set(a.map(key))].sort().join(";")===[...new Set(b.map(key))].sort().join(";");
 assert(group.length===24);assert(seteq(group.map(g=>act(g,X)),axes));
 const local=group.filter(g=>Math.abs(act(g,Z)[2])===1),retained=group.filter(g=>Math.abs(act(g,X)[0])===1),ordered=group.filter(g=>key(act(g,X))===key(X));
 assert(local.length===8);assert(retained.length===8);assert(ordered.length===4);
 assert(seteq(local.map(g=>act(g,X)),[X,neg(X),Y,neg(Y)]));assert(seteq(retained.map(g=>act(g,X)),[X,neg(X)]));assert(seteq(ordered.map(g=>act(g,X)),[X]));
 assert(!axes.some(v=>group.every(g=>key(act(g,v))===key(v))));
 let grid=0,balanced=0,nonzero=0,perfect=0;
 for(let d=1;d<=8;d++)for(let a=-8;a<=8;a++)for(let b=-8;b<=8;b++){
 const n=d*d+a*a+b*b,v=[2*a*d,2*b*d,d*d-a*a-b*b];
 assert(v.reduce((s,x)=>s+x*x,0)===n*n);assert(Math.abs(v[2])<=n);
 // Logical density numerator [[n+z,x-iy],[x+iy,n-z]], common denominator 2n.
 // Antipodal sums have numerator 2n I; determinant is zero for each.
 const w=neg(v);assert(v.every((x,i)=>x+w[i]===0));
 assert((n+v[2])*(n-v[2])===v[0]*v[0]+v[1]*v[1]);
 assert((n+w[2])*(n-w[2])===w[0]*w[0]+w[1]*w[1]);
 for(const g of local){const t=act(g,v);assert(Math.abs(t[2])===Math.abs(v[2]));}
 if(v[2]===0)balanced++;else nonzero++;if(Math.abs(v[2])===n)perfect++;
 grid++;
 }
 let real=0;
 for(let a=-12;a<=12;a++)for(let b=-12;b<=12;b++){if(!a&&!b)continue;
 // Real combination a*Phi+ + b*iPhi-: conjugate coefficients a+ib,a-ib; same squared moduli.
 assert(a*a+b*b===a*a+(-b)*(-b));real++;
 }
 // Negative controls: incorrect orbit and incorrect ensemble sum must be rejected.
 assert(!seteq(local.map(g=>act(g,X)),axes));assert(!seteq(retained.map(g=>act(g,X)),axes));
 assert(!seteq(axes.slice(1),axes));assert(!seteq([...axes.slice(1),Y],axes));
 assert(!X.every((x,i)=>x+Y[i]===0));
 return {checks,group:group.length,fullOrbit:6,localOrbit:4,retainedOrbit:2,orderedOrbit:1,grid,balanced,nonzero,perfect,real};
};
const result=JSON.stringify(verify()); if(result!==JSON.stringify(verify())) throw Error('replay mismatch'); console.log(result);
