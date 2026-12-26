function verify(){
const N=5, V=Array.from({length:11},(_,i)=>i-5);let checks=0;
function ok(x){checks++;if(!x)throw Error("assertion "+checks)}
const records=[];
for(const a of V)for(const b of V)for(const c of V){
 const det=N**3+2*a*b*c-N*(a*a+b*b+c*c);
 if(det>=0)records.push([a,b,c].join(","));
}
const independent=[];
for(const c of V)for(const b of V)for(const a of V){
 if((N*c-a*b)**2<=(N*N-a*a)*(N*N-b*b))independent.push([a,b,c].join(","));
}
function same(x,y){return x.length===y.length&&new Set(x).size===x.length&&new Set(y).size===y.length&&[...x].sort().join(";")===[...y].sort().join(";")}
ok(same(records,independent));ok(!same(records.slice(1),independent));ok(!same([...records.slice(1),records[1]],independent));ok(!same([...records.slice(1),"5,5,-5"],independent));
const s=new Set(records);
for(const a of V)for(const b of V){
 ok(s.has([a,b,0].join(","))===(a*a+b*b<=N*N));
 // At c=ab exactly (with a finer denominator N^2), Schur complement determinant nonnegative.
 ok((N*N-a*a)*(N*N-b*b)>=0);
 for(const c of V){
  const valid=s.has([a,b,c].join(","));
  ok(valid===s.has([b,a,c].join(",")));
  ok(valid===s.has([-a,b,-c].join(",")));
  ok(valid===s.has([a,-b,-c].join(",")));
  if(valid&&a*a+b*b>N*N)ok(c*a*b>0);
  if(valid&&(Math.abs(a)===N||Math.abs(b)===N))ok(N*c===a*b);
 }
}
// scaled denominator 25, complex Hermitian example with real a=b=20/25, outer c=(16±5i)/25.
const D=25,A=20,B=20,C=16,Y=5;
const det=(y)=>D**3-D*(A*A+B*B+C*C+y*y)+2*A*B*C;
ok(det(Y)===1400);ok(det(-Y)===1400);ok(D*D-C*C-Y*Y>=0);
ok(2*Y===10); // conjugate off-diagonal difference; trace distance 2Y/(3D)=2/15
// a=b=4/5 has endpoints 7/25 and 1; both rank two; below endpoint fails.
const detReal=c=>D**3+2*A*B*c-D*(A*A+B*B+c*c);
ok(detReal(7)===0);ok(detReal(25)===0);ok(detReal(6)<0);ok(detReal(16)>0);
// one saturated edge with b=3/5±4i/5 and c=b; Gram rank one, both hidden alternatives.
const det1=(y)=>5**3-5*(25+9+y*y+9+y*y)+2*5*(9+y*y);
ok(det1(4)===0&&det1(-4)===0);ok(9+16===25);
// both real edges saturated: all valid grid completions c=ab/5.
for(const a of [-5,5])for(const b of [-5,5])ok(V.filter(c=>s.has([a,b,c].join(","))).length===1);
return {checks,grid:V.length**3,accepted:records.length,rejected:V.length**3-records.length,zeroFeasiblePairs:V.flatMap(a=>V.map(b=>a*a+b*b<=25)).filter(Boolean).length,records};
}
const {records,...summary}=verify(); console.log(JSON.stringify(summary));
