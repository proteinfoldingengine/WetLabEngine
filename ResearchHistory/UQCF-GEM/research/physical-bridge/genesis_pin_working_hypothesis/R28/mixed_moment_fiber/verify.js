function verify(){
 const z=[[0,0],[1,1],[1,-1],[0,2]],w=[[0,0],[2,0],[-1,1],[1,1]], switches=[0,13,0,7],pq=[[1,0],[0,1],[1,1],[2,1],[3,4],[-2,1]];
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], sc=(a,k)=>[a[0]*k,a[1]*k], bar=a=>[a[0],-a[1]], eq=(a,b)=>a[0]===b[0]&&a[1]===b[1], ck=(v)=>{if(!v)throw Error("assertion")};
 const dot=(a,b)=>a.map((x,i)=>mul(x,bar(b[i]))).reduce(add,[0,0]);
 const rows=(pt,sw)=>{const a=[[1,0],pt],b=[[-pt[0],pt[1]],[1,0]];return sw?[b,a]:[a,b]};
 const rotate=(r,p,q)=>[add(sc(r[0],p),sc(r[1],q)),add(sc(r[0],-q),sc(r[1],p))];
 const MM=(A,B)=>A.map(r=>B[0].map((_,j)=>r.map((x,k)=>mul(x,B[k][j])).reduce(add,[0,0])));
 const adj=A=>A[0].map((_,i)=>A.map(r=>bar(r[i])));
 const sub=(A,B)=>A.map((r,i)=>r.map((x,j)=>add(x,sc(B[i][j],-1))));
 const tr=A=>A.map((r,i)=>r[i]).reduce(add,[0,0]);
 const op=(x,y,t)=>[[[t,0],[x,-y]],[[x,y],[-t,0]]];
 const Z=op(0,0,1), negZ=op(0,0,-1);
 let gramChecks=0, matrixChecks=0,signChecks=0, cases=[];
 for(let [p,q] of pq)for(let [r,s] of pq){
  let d=p*p+q*q,e=r*r+s*s, a=p*p-q*q,b=-(r*r-s*s);
  for(let k=0;k<4;k++)for(let h=0;h<2;h++){
   let data=h?w:z, pp=h?r:p,qq=h?s:q,D=h?e:d;
   let v=data.flatMap((pt,i)=>i===k?[]:rows(pt,h?(switches[k]>>i)&1:0));
   let u=v.map(t=>rotate(t,pp,qq));
   for(let i=0;i<v.length;i++)for(let j=0;j<v.length;j++){ck(eq(dot(u[i],u[j]),sc(dot(v[i],v[j]),D)));gramChecks++}
  }
  // F1 role 0 is Z,-Z and F2 role 0 is Z,Z. Right rotation of F2 rows.
  let B1=op(-2*p*q,0,a),B2=op(-2*r*s,0,-b);
  let K1=sub(MM(Z,B1),MM(B1,Z)),K2=sub(MM(negZ,B2),MM(B2,negZ));
  ck(eq(tr(MM(adj(K1),K1)),[8*(d*d-a*a),0]));ck(eq(tr(MM(adj(K2),K2)),[8*(e*e-b*b),0]));
  ck(eq(tr(MM(Z,B1)),[2*a,0]));ck(eq(tr(MM(negZ,B2)),[2*b,0]));
  // m1=(3ae+bd)/(4de), m2=(9ae+bd)/(32de).
  let m=3*a*e+b*d,n=9*a*e+b*d;
  ck(n-m===6*a*e);ck(3*m-n===2*b*d);
  let Cnum=4*d*d*e*e-3*a*a*e*e-b*b*d*d, Cden=d*d*e*e;
  ck(Cnum>=0&&Cnum<=4*Cden);
  ck(Cnum*Cden>=Cden*(Cden-a*a*b*b)); // C >= 1-J^2
  if(a*a*b*b*3>Cden)ck(Cnum<=3*(Cden-a*a*b*b));else ck((4*Cden-Cnum)**2>=12*a*a*b*b*Cden);
  matrixChecks+=9;
  for(let t of [-1,1])for(let u of [-1,1]){ck((t*u*a)*(t*u*b)===a*b);ck(3*(t*u*a)**2*e*e+(t*u*b)**2*d*d===3*a*a*e*e+b*b*d*d);signChecks+=2}
  if((p===1&&q===0||p===1&&q===1)&&(r===1&&s===0||r===0&&s===1||r===1&&s===1))cases.push({p,q,r,s,J:[a*b,d*e],C:[Cnum,Cden]});
 }
 return {rotationPairs:pq.length**2,gramChecks,matrixChecks,signChecks,cases,scope:"exact integer checks; full continuous range is analytical"};
}
console.log(JSON.stringify(verify(),null,2));
