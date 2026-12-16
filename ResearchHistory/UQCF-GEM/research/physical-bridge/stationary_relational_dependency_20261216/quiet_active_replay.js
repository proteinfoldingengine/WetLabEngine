// Node.js, no dependencies. Exact quiet/active relationship controls.
const checks=[];
for(let d=2;d<=10;d++){
 const N=d**3,idx=(a,b,c)=>(a*d+b)*d+c;
 const V=Array.from({length:d},(_,k)=>{let u=Array(N).fill(0),v=Array(N).fill(0);for(let i=0;i<d;i++){u[idx(i,i,k)]=1/Math.sqrt(d);v[idx(k,i,i)]=1/Math.sqrt(d)}return [u,v]});
 const dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0),add=(x,y,t=1)=>x.map((v,i)=>v+t*y[i]),scale=(x,t)=>x.map(v=>v*t),norm=x=>Math.sqrt(dot(x,x));
 const plus=V.map(([u,v])=>scale(add(u,v),1/Math.sqrt(2+2/d))),minus=V.map(([u,v])=>scale(add(u,v,-1),1/Math.sqrt(2-2/d)));
 const proj=(B,x)=>B.reduce((y,b)=>add(y,b,dot(b,x)),Array(N).fill(0));
 const U=x=>add(x,proj(minus,x),-2);
 const s=x=>Array.from({length:N},(_,z)=>{let a=Math.floor(z/d**2),b=Math.floor(z/d)%d,c=z%d;return x[idx(c,b,a)]});
 const P=x=>proj(V.map(z=>z[0]),x),Q=x=>proj(V.map(z=>z[1]),x);
 let err=0;for(let k=0;k<d;k++){
 const [u,v]=V[k];err=Math.max(err,norm(add(U(u),v,-1)),norm(add(U(v),u,-1)),norm(add(U(plus[k]),plus[k],-1)),norm(add(U(minus[k]),minus[k],1)),norm(add(s(U(u)),U(s(u)),-1)),Math.abs(dot(U(u),P(U(u)))-1/d**2),Math.abs(dot(U(u),Q(U(u)))-1),Math.abs(dot(plus[k],P(plus[k]))-(1+1/d)/2),Math.abs(dot(plus[k],Q(plus[k]))-(1+1/d)/2))
 }
 for(let j=0;j<N;j++){const x=Array(N).fill(0);x[j]=1;err=Math.max(err,norm(add(U(U(x)),x,-1)),norm(add(s(U(x)),U(s(x)),-1)))}
 const marginal=(B,keep)=>{let m=Array.from({length:d},()=>Array(d).fill(0));for(let b of B)for(let a=0;a<d;a++)for(let c=0;c<d;c++)for(let i=0;i<d;i++)for(let j=0;j<d;j++){let x=keep===0?[a,i,j]:keep===1?[i,a,j]:[i,j,a],y=keep===0?[c,i,j]:keep===1?[i,c,j]:[i,j,c];m[a][c]+=b[idx(...x)]*b[idx(...y)]/d;}return m}
 for(let B of [V.map(x=>x[0]),V.map(x=>x[1]),plus])for(let k=0;k<3;k++){let m=marginal(B,k);for(let i=0;i<d;i++)for(let j=0;j<d;j++)err=Math.max(err,Math.abs(m[i][j]-(i===j?1/d:0)))}
 checks.push({d,maxResidual:err,quiet:[(1+1/d)/2,(1+1/d)/2],activeInput:[1,1/d**2],activeOutput:[1/d**2,1],activeMutualTraceDist:Math.sqrt(1-1/d**2)});
 if(err>1e-12)throw new Error('quiet/active replay failed');
}
console.log(JSON.stringify(checks,null,2));
