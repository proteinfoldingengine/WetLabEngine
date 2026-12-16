// Node.js, no dependencies. Internal phase-reference replay.
const data=[];
for(const d of [3,5,7,9]){
 const m=d-1,N=d**3,ix=(a,b,c)=>(a*d+b)*d+c,perm=i=>i%2===1?i+1:i-1;
 const active=Array(N).fill(0),nullv=Array(N).fill(0);
 const f=1/Math.sqrt(2*m);
 for(let i=1;i<d;i++){active[ix(i,i,0)]+=f;active[ix(0,i,i)]-=f;nullv[ix(i,perm(i),0)]+=f;nullv[ix(0,perm(i),i)]-=f}
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 const swap=i=>ix(i%d,Math.floor(i/d)%d,Math.floor(i/d**2));
 const pairScore=(x,y,AB)=>{let z=0;for(let k=0;k<d;k++){let ar=0,ai=0;for(let j=0;j<d;j++){let i=AB?ix(j,j,k):ix(k,j,j);ar+=x[i]/Math.sqrt(d);ai+=y[i]/Math.sqrt(d)}z+=ar*ar+ai*ai}return z};
 let err=Math.max(Math.abs(dot(active,active)-1),Math.abs(dot(nullv,nullv)-1),Math.abs(dot(active,nullv)),pairScore(nullv,Array(N).fill(0),true),pairScore(nullv,Array(N).fill(0),false)), samples=[];
 for(let k=0;k<=32;k++){
  const phi=k*2*Math.PI/32,x=active.map((v,i)=>(Math.cos(phi)*v+nullv[i])/Math.sqrt(2)),y=active.map(v=>Math.sin(phi)*v/Math.sqrt(2));
  let read=0;for(let i=1;i<d;i+=2)for(let b=0;b<d;b++){
   const indices=[ix(i,b,0),ix(0,b,i),ix(i+1,b,0),ix(0,b,i+1)];
   let re=(x[indices[0]]-x[indices[1]]+x[indices[2]]-x[indices[3]])/2;
   let im=(y[indices[0]]-y[indices[1]]+y[indices[2]]-y[indices[3]])/2;read+=re*re+im*im;
  }
  const scoreP=pairScore(x,y,true),scoreQ=pairScore(x,y,false);
  const want=(1+Math.cos(phi))/2, fpair=(1-1/d)/4;
  let e=Math.max(Math.abs(dot(x,x)+dot(y,y)-1),Math.abs(read-want),Math.abs(scoreP-fpair),Math.abs(scoreQ-fpair),...x.map((v,i)=>Math.abs(v+x[swap(i)])),...y.map((v,i)=>Math.abs(v+y[swap(i)])));
  err=Math.max(err,e);
  if([0,8,16,24,32].includes(k))samples.push({phase:phi,referenceProbability:read,pairScores:[scoreP,scoreQ]});
 }
 data.push({d,err,samples});
 if(err>1e-12)throw new Error('reference check failed');
}
console.log(JSON.stringify(data,null,2));