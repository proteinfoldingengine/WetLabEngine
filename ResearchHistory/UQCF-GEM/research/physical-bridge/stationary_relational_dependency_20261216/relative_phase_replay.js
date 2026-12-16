// Node.js, no dependencies. Direct relative-phase and exchange twirl checks.
const report=[];
for(let d=2;d<=8;d++){
 const n=d**3,ix=(a,b,c)=>(a*d+b)*d+c, c=1/d;
 const uv=Array.from({length:d},(_,k)=>{const u=Array(n).fill(0),v=Array(n).fill(0);for(let j=0;j<d;j++){u[ix(j,j,k)]=c**.5;v[ix(k,j,j)]=c**.5}return [u,v]});
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 const plus=uv[0][0].map((x,i)=>(x+uv[0][1][i])/Math.sqrt(2+2*c));
 const minus=uv[0][0].map((x,i)=>(x-uv[0][1][i])/Math.sqrt(2-2*c));
 const a=Math.sqrt((1+c)/2),b=Math.sqrt((1-c)/2);
 const swapIndex=i=>ix(i%d,Math.floor(i/d)%d,Math.floor(i/d**2));
 let maxPair=0,maxTwirl=0,maxOverlap=0,maxNorm=0,maxOdd=0;
 const phases=Array.from({length:33},(_,k)=>k*2*Math.PI/32);
 for(const phi of phases){
 const x=plus.map((p,i)=>a*p+b*Math.cos(phi)*minus[i]),y=minus.map(m=>b*Math.sin(phi)*m);
 const z=plus.map((p,i)=>a*p-b*Math.cos(phi)*minus[i]),t=minus.map(m=>-b*Math.sin(phi)*m);
 const scores=[0,1].map(k=>uv.reduce((s,pair)=>s+dot(pair[k],x)**2+dot(pair[k],y)**2,0));
 const expected=[(1+c*c)/2+(1-c*c)/2*Math.cos(phi),(1+c*c)/2-(1-c*c)/2*Math.cos(phi)];
 maxPair=Math.max(maxPair,...scores.map((v,i)=>Math.abs(v-expected[i])));
 maxOverlap=Math.max(maxOverlap,Math.abs(dot(x,z)+dot(y,t)-c),Math.abs(dot(x,t)-dot(y,z)));
 maxNorm=Math.max(maxNorm,Math.abs(dot(x,x)+dot(y,y)-1));
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){
 const si=swapIndex(i),sj=swapIndex(j);
 const real=(x[i]*x[j]+y[i]*y[j]+x[si]*x[sj]+y[si]*y[sj])/2;
 const imag=(y[i]*x[j]-x[i]*y[j]+y[si]*x[sj]-x[si]*y[sj])/2;
 const want=a*a*plus[i]*plus[j]+b*b*minus[i]*minus[j];
 maxTwirl=Math.max(maxTwirl,Math.abs(real-want),Math.abs(imag));
 }
 maxOdd=Math.max(maxOdd,Math.abs(scores[0]-scores[1]-(1-c*c)*Math.cos(phi)));
 }
 report.push({d,phases:phases.length,maxPair,maxTwirl,maxOverlap,maxNorm,maxOdd});
 if(Math.max(maxPair,maxTwirl,maxOverlap,maxNorm,maxOdd)>1e-12)throw new Error('phase check failed');
}
console.log(JSON.stringify(report,null,2));
