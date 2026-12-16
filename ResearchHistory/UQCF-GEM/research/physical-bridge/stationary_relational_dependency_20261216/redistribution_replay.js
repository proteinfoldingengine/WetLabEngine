// Node.js, no dependencies. Direct stationary redistribution checks.
const results=[];
for(let d=2;d<=8;d++){
 const N=d**3,ix=(a,b,c)=>(a*d+b)*d+c;
 const u=Array.from({length:d},(_,k)=>{const x=Array(N).fill(0);for(let i=0;i<d;i++)x[ix(i,i,k)]=1/Math.sqrt(d);return x});
 const v=Array.from({length:d},(_,k)=>{const x=Array(N).fill(0);for(let i=0;i<d;i++)x[ix(k,i,i)]=1/Math.sqrt(d);return x});
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 const norm=x=>Math.sqrt(dot(x,x));
 const add=(a,b,t=1)=>a.map((x,i)=>x+t*b[i]);
 const scale=(a,t)=>a.map(x=>t*x);
 const w=(sign)=>u.map((x,k)=>scale(add(x,v[k],sign),1/Math.sqrt(2+2*sign/d)));
 const wp=w(1),wm=w(-1),pr=(basis,x)=>basis.reduce((a,b)=>add(a,b,dot(b,x)),Array(N).fill(0));
 const P=x=>pr(u,x),Q=x=>pr(v,x),R=x=>scale(add(P(x),Q(x),-1),1/Math.sqrt(1-1/d**2));
 const SW=x=>Array.from({length:N},(_,n)=>{let a=Math.floor(n/d**2),b=Math.floor(n/d)%d,c=n%d;return x[ix(c,b,a)]});
 const red=(left,right,keep)=>{
 const out=Array.from({length:d},()=>Array(d).fill(0));
 for(let a=0;a<d;a++)for(let b=0;b<d;b++)for(let i=0;i<d;i++)for(let j=0;j<d;j++){
 const s=keep===0?[a,i,j]:keep===1?[i,a,j]:[i,j,a];
 const t=keep===0?[b,i,j]:keep===1?[i,b,j]:[i,j,b];
 out[a][b]+=left[ix(...s)]*right[ix(...t)];
 }return out};
 let flip=0, swap=0, channel=0, wordResidual=0;
 for(let k=0;k<d;k++){
 flip=Math.max(flip,norm(add(R(wp[k]),wm[k],-1)),norm(add(R(wm[k]),wp[k],-1)));
 swap=Math.max(swap,norm(add(SW(wp[k]),wp[k],-1)),norm(add(SW(wm[k]),wm[k],1)));
 }
 for(let k=0;k<d;k++)for(let l=0;l<d;l++)for(const sign of [1,-1]){
 const W=sign===1?wp:wm;
 for(let p=0;p<3;p++){const m=red(W[k],W[l],p);for(let a=0;a<d;a++)for(let b=0;b<d;b++){
 const tr=(k===l&&a===b)?1:0;
 const exact=p===1?(tr+sign*(a===l&&b===k?1:0))/(d+sign):(tr+(d+2*sign)*(a===k&&b===l?1:0))/(2*(d+sign));
 channel=Math.max(channel,Math.abs(m[a][b]-exact));
 }}}
 for(let length=0;length<=6;length++)for(let bits=0;bits<(1<<length);bits++){
 const x=wp.map(w=>{let z=w;for(let h=0;h<length;h++)z=(bits>>h&1?Q:P)(z);return z});
 const ap=dot(wp[0],x[0]),am=dot(wm[0],x[0]);
 for(let k=0;k<d;k++)wordResidual=Math.max(wordResidual,norm(add(x[k],add(scale(wp[k],ap),scale(wm[k],am)),-1)));
 }
 results.push({d,flip,swap,channel,wordResidual,plus:[(d+2)/(2*(d+1)),1/(d+1)],minus:[(d-2)/(2*(d-1)),1/(d-1)]});
 if(Math.max(flip,swap,channel,wordResidual)>1e-12) throw new Error('check failed');
}
console.log(JSON.stringify(results,null,2));
