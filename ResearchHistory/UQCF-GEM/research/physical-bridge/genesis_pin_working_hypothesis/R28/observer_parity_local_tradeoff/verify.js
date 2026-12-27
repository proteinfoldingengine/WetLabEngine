function verify(){
 const A=(n,f)=>Array.from({length:n},(_,i)=>f(i)), assert=(x)=>{checks++;if(!x)throw Error("assert "+checks)}, sum=a=>a.reduce((x,y)=>x+y,0);let checks=0;
 const specs=[];for(let a=0;a<=12;a++)for(let b=0;b<=a;b++)for(let c=0;c<=b;c++){let d=12-a-b-c;if(d>=0&&d<=c)specs.push([a,b,c,d]);}
 const alt=new Set();for(let a=0;a<=12;a++)for(let b=0;b<=12-a;b++)for(let c=0;c<=12-a-b;c++)alt.add([a,b,c,12-a-b-c].sort((x,y)=>y-x).join(","));
 assert(alt.size===specs.length&&specs.every(s=>alt.has(s.join(","))));
 const perm=[];for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let c=0;c<4;c++)for(let d=0;d<4;d++)if(new Set([a,b,c,d]).size===4)perm.push([a,b,c,d]);
 const planes=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)planes.push([i,j]);
 const angles=[[5,0],[3,4],[3,-4],[0,5]], B=[[1,1,0,0],[0,0,1,1],[0,0,1,-1],[1,-1,0,0]],den=600;
 const records=[];let zero=0,nonzeroSilent=0,positiveGap=0,minSlack=Infinity;
 for(const s of specs)for(const p of perm)for(const [i,j] of planes)for(let k=0;k<angles.length;k++){
  let [c,h]=angles[k];const V=B.map(row=>row.map(x=>5*x));for(let u=0;u<4;u++){V[i][u]=c*B[i][u]-h*B[j][u];V[j][u]=h*B[i][u]+c*B[j][u];}
  for(let u=0;u<4;u++)for(let v=0;v<4;v++)assert(sum(A(4,q=>V[q][u]*V[q][v]))===(u===v?50:0));
  const M=A(4,u=>A(4,v=>sum(A(4,q=>V[u][q]*s[p[q]]*V[v][q]))));
  assert(sum(A(4,u=>M[u][u]))===den);
  for(let u=0;u<4;u++)for(let q=0;q<4;q++)assert(sum(A(4,v=>M[u][v]*V[v][q]))===50*s[p[q]]*V[u][q]);
  const t=2*(M[1][2]-M[0][3]),rx=2*(M[0][2]+M[1][3]),rz=M[0][0]+M[1][1]-M[2][2]-M[3][3],sx=2*(M[0][1]+M[2][3]),sz=M[0][0]+M[2][2]-M[1][1]-M[3][3],m2=Math.max(rx*rx+rz*rz,sx*sx+sz*sz);
  const delta=50*Math.abs(s[0]+s[3]-s[1]-s[2]),gap=Math.max(0,delta-Math.abs(t));assert(m2>=gap*gap);assert(m2<=den*den);assert(Math.abs(t)<=den);
  if(t===0)zero++;if(m2===0&&t!==0)nonzeroSilent++;if(gap>0)positiveGap++;minSlack=Math.min(minSlack,m2-gap*gap);
  records.push([s.join(","),p.join(","),i,j,k].join("|"));
 }
 const expected=new Set();const perm2=[];function walk(a){if(a.length===4){perm2.push(a.join(","));return;}for(let j=0;j<4;j++)if(!a.includes(j))walk([...a,j]);}walk([]);
 for(const s of alt)for(const p of perm2)for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)for(let k=0;k<4;k++)expected.add([s,p,i,j,k].join("|"));
 const valid=a=>a.length===expected.size&&new Set(a).size===expected.size&&a.every(x=>expected.has(x));assert(valid(records));assert(!valid(records.slice(1)));assert(!valid([records[1],...records.slice(1)]));assert(!valid(["invalid",...records.slice(1)]));
 // Exact endpoint controls: spectrum (a,b,b,b), diagonal pure direction versus real Bell pure direction.
 for(let b=0;b<=3;b++){let a=12-3*b,delta=50*(a-b);const diag=[50*a,50*b,50*b,50*b];assert(diag[0]+diag[1]-diag[2]-diag[3]===delta);assert(diag[0]+diag[2]-diag[1]-diag[3]===delta);const bellT=50*(a-b);assert(bellT===delta);}
 return {spectra:specs.length,cases:records.length,zeroParity:zero,nonzeroParityZeroLocal:nonzeroSilent,positiveRequiredLocalBound:positiveGap,minSlack,checks};
}
console.log(JSON.stringify(verify()));
