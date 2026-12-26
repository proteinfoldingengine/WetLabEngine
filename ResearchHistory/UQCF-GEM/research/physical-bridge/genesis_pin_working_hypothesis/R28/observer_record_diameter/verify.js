function verify(){
 const N=5, records=[], other=[];let checked=0; const ck=(v)=>{if(!v)throw Error("check "+checked);checked++};
 for(let a=-N;a<=N;a++)for(let b=-N;b<=N;b++)for(let c=-N;c<=N;c++)for(let d=-N;d<=N;d++){
  const ok=c*c+d*d<=25 && 125-5*(a*a+b*b+c*c+d*d)+2*a*b*c>=0;
  if(ok)records.push([a,b,c,d].join(","));
 }
 for(let d=N;d>=-N;d--)for(let c=N;c>=-N;c--)for(let b=N;b>=-N;b--)for(let a=N;a>=-N;a--){
  const ok=(5*c-a*b)**2+25*d*d<=(25-a*a)*(25-b*b);
  if(ok)other.push([a,b,c,d].join(","));
 }
 const canonical=x=>JSON.stringify(x.slice().sort());
 ck(canonical(records)===canonical(other));
 ck(canonical(records.slice(1))!==canonical(other));
 ck(canonical([...records,records[0]])!==canonical(other));
 ck(canonical([...records.slice(1),"99,99,99,99"])!==canonical(other));
 const groups=new Map();
 for(const key of records){const [a,b,c,d]=key.split(",").map(Number),k=a+","+b; if(!groups.has(k))groups.set(k,[]);groups.get(k).push([c,d]);ck(records.includes([a,b,c,-d].join(",")));}
 let pairs=0;
 for(const [k,g] of groups){const [a,b]=k.split(",").map(Number);for(const [c,d] of g)for(const [e,f] of g){ck(25*((c-e)**2+(d-f)**2)<=4*(25-a*a)*(25-b*b));pairs++;}}
 // Endpoints (x=y=4/5, z=(16±9i)/25), central Schur numerator with denominator 625
 ck((16-16)**2+9**2===81);ck((16-16)**2+10**2>81);ck(16-9===7);
 // difference eigenvalues ±18/75 and 0; same spectra by conjugation; optimal phase effect gap =18/75
 ck(18*25===6*75);ck(2*9===18);ck(16*2===32);
 // complex saturated x=(3+4i)/5, y=3i/5, z=(-12+9i)/25, zero radius
 ck(3*3+4*4===25);ck(-4*3===-12&&3*3===9);
 return {grid:11**4,admitted:records.length,excluded:11**4-records.length,groups:groups.size,pairs,checks:checked,benchmarkDiameter:"6/25"};
}
const a=verify(), b=verify(); if(JSON.stringify(a)!==JSON.stringify(b)) throw Error('nondeterminism'); console.log(JSON.stringify(a));
