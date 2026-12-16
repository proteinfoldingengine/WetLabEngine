// Node.js, no dependencies. Outer relation and preservation controls.
const n=8, ix=(a,b,c)=>4*a+2*b+c, dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const vec=(terms)=>Array.from({length:n},(_,i)=>(terms[i]??0)/Math.sqrt(6));
const w=[vec({0:2,3:1,6:1}),vec({7:2,1:1,4:1})];
const bell=(pair,x)=>{let z=0;for(let k=0;k<2;k++){const a=pair==="AB"?ix(0,0,k):ix(k,0,0),b=pair==="AB"?ix(1,1,k):ix(k,1,1);z+=(x[a]+x[b])**2/2}return z};
const reduced=(x,keep)=>{const keepSet=new Set(keep),drop=[0,1,2].filter(k=>!keepSet.has(k)),m=1<<keep.length,y=Array.from({length:m},()=>Array(m).fill(0));for(let a=0;a<n;a++)for(let b=0;b<n;b++){let bitsA=[a>>2&1,a>>1&1,a&1],bitsB=[b>>2&1,b>>1&1,b&1];if(drop.every(k=>bitsA[k]===bitsB[k])){let i=keep.reduce((t,k)=>2*t+bitsA[k],0),j=keep.reduce((t,k)=>2*t+bitsB[k],0);y[i][j]+=x[a]*x[b]}}return y};
const mix=(pa,x,y)=>x.map((r,i)=>r.map((v,j)=>pa*v+(1-pa)*y[i][j]));
const maxdiff=(a,b)=>Math.max(...a.flatMap((r,i)=>r.map((v,j)=>Math.abs(v-b[i][j]))));
const swap=x=>Array.from({length:n},(_,i)=>x[ix(i&1,i>>1&1,i>>2&1)]);
const mul=(a,b)=>a.map(row=>b[0].map((_,j)=>row.reduce((sum,v,k)=>sum+v*b[k][j],0)));
let worst=0, maxErr=0,samples=[];
for(let j=0;j<=100;j++){
 const p=j/100;
 const f=x=>x.map((z,i)=>j===50?-z:((i>>2&1)===(j>50?0:1)&&(i&1)===(j>50?0:1)?-z:z));
 const ww=w.map(f), ac0=mix(p,reduced(w[0],[0,2]),reduced(w[1],[0,2])),
 ac1=mix(p,reduced(ww[0],[0,2]),reduced(ww[1],[0,2]));
 const b0=mix(p,reduced(w[0],[1]),reduced(w[1],[1])),b1=mix(p,reduced(ww[0],[1]),reduced(ww[1],[1]));
 const fid=["AB","BC"].map(pair=>p*bell(pair,ww[0])+(1-p)*bell(pair,ww[1]));
 const expected=j===50?.75:.75-2/3*Math.max(p,1-p);
 const ac=[[2*p/3,0,0,0],[0,1/6,1/6,0],[0,1/6,1/6,0],[0,0,0,2*(1-p)/3]];
 const err=Math.max(maxdiff(ac0,ac),maxdiff(ac0,ac1),maxdiff(b0,b1),Math.abs(dot(ww[0],ww[1])),Math.abs(dot(ww[0],ww[0])-1),Math.abs(dot(ww[1],ww[1])-1),...fid.map(v=>Math.abs(v-expected)),...ww.map(x=>Math.max(...swap(x).map((v,i)=>Math.abs(v-x[i])))));
 worst=Math.max(worst,err);
 const ri=(i)=>2*(i>>2&1)+(i&1);
 const H=Array.from({length:8},(_,i)=>Array.from({length:8},(_,k)=>(i>>1&1)===(k>>1&1)?ac[ri(i)][ri(k)]:0));
 const rho=Array.from({length:8},(_,i)=>Array.from({length:8},(_,k)=>p*w[0][i]*w[0][k]+(1-p)*w[1][i]*w[1][k]));
 const hr=mul(H,rho),rh=mul(rho,H);
 const fro=Math.sqrt(hr.flatMap((r,i)=>r.map((v,k)=>(v-rh[i][k])**2)).reduce((a,b)=>a+b,0));
 const expectedFro=2*Math.abs(2*p-1)/9*Math.sqrt(p*p+(1-p)*(1-p));
 maxErr=Math.max(maxErr,Math.abs(fro-expectedFro));
 if([0,25,49,50,51,75,100].includes(j))samples.push({p,fid,expected,acUnchanged:maxdiff(ac0,ac1),bUnchanged:maxdiff(b0,b1),fro,expectedFro});
}
const p=.51,q=.49;
const inputTraceDistance=Math.abs(p-q),outputTraceDistance=Math.sqrt(1-4*p*q/9);
console.log(JSON.stringify({worst,maxErr,samples,inputTraceDistance,outputTraceDistance},null,2));
if(Math.max(worst,maxErr)>1e-12||outputTraceDistance<=inputTraceDistance)throw new Error('control failed');
