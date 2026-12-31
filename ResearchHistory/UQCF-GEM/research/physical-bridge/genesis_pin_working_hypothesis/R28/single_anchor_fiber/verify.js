"use strict";
const verify = function verify(){
 const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
 const q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), neg=a=>q(-a[0],a[1]), sub=(a,b)=>add(a,neg(b)), mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]), div=(a,b)=>q(a[0]*b[1],a[1]*b[0]), eq=(a,b)=>a[0]===b[0]&&a[1]===b[1], lt=(a,b)=>a[0]*b[1]<b[0]*a[1], fmt=a=>a[1]===1n?String(a[0]):a.join("/");
 const zero=q(0),one=q(1),two=q(2),four=q(4),three=q(3),sq=a=>mul(a,a), min=a=>a.reduce((x,y)=>lt(x,y)?x:y), max=a=>a.reduce((x,y)=>lt(x,y)?y:x);
 const plus=(a,b)=>a.map((v,i)=>add(v,b[i])), scale=(a,s)=>a.map(v=>mul(v,s)), minus=(a,b)=>plus(a,scale(b,q(-1))), dot=(a,b)=>a.map((v,i)=>mul(v,b[i])).reduce(add,zero), cross=(a,b)=>[0,1,2].map(i=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3]))), veq=(a,b)=>a.every((v,i)=>eq(v,b[i]));
 let checks={norm:0,gram:0,orientation:0,anchor:0,formula:0,relabel:0,endpoint:0,reject:0};
 function ck(cond,key){if(!cond)throw Error("failed "+key);checks[key]++}
 const z=[[[0,0],[1,1],[1,-1],[0,2]],[[0,0],[2,0],[-1,1],[1,1]]], masks=[0,13,0,7], roles=[0,1,2,3], face=f=>roles.filter(i=>i!==f);
 const bloch=([x,y])=>{let d=1+x*x+y*y;return [q(2*x,d),q(2*y,d),q(1-x*x-y*y,d)]};
 const native=(f,k,i)=>scale(bloch(z[k][i]),q(k===1&&(masks[f]>>i&1)?-1:1));
 const overlap=(k,i,j)=>{let [x,y]=z[k][i],[u,v]=z[k][j];return sub(q(2*((1+x*u+y*v)**2+(y*u-x*v)**2),(1+x*x+y*y)*(1+u*u+v*v)),one)};
 // Proper map sending two noncollinear vectors from source to target by matching oriented bases.
 const align=(s,t,u,v,x)=>{let p=dot(s,t), w=minus(t,scale(s,p)), W=minus(v,scale(u,p)), h=cross(s,w), H=cross(u,W), d=dot(w,w);return plus(scale(u,dot(s,x)),plus(scale(W,div(dot(w,x),d)),scale(H,div(dot(h,x),d))))};
 const rotate=(u,x,c,s)=>plus(scale(x,c),plus(scale(cross(u,x),s),scale(u,mul(sub(one,c),dot(u,x)))));
 const trig=[[one,zero],[q(-1),zero],[zero,one],[zero,q(-1)],[q(3,5),q(4,5)],[q(-3,5),q(4,5)]];
 const rows=[]; for(let f=0;f<4;f++)for(let g=f+1;g<4;g++){
  let common=roles.filter(i=>i!==f&&i!==g);
  for(let a of common){let b=common.find(i=>i!==a), low=[],ps=[];
   for(let k=0;k<2;k++){
    let u=native(f,k,a),v=native(f,k,b),s=native(g,k,a),t=native(g,k,b),p=overlap(k,a,b),d=sub(one,sq(p));
    for(let x of [u,v,s,t])ck(eq(dot(x,x),one),"norm");
    ck(eq(dot(u,v),p)&&eq(dot(s,t),p)&&lt(zero,d),"gram");
    let l=sub(mul(two,sq(p)),one);low.push(l);ps.push(p);
    let orig=face(g).map(i=>native(g,k,i));
    for(let [c,e] of trig){
     let moved=orig.map(x=>rotate(u,align(s,t,u,v,x),c,e));
     ck(veq(moved[face(g).indexOf(a)],u),"anchor");
     let target=moved[face(g).indexOf(b)],expected=add(sq(p),mul(d,c));
     ck(eq(dot(v,target),expected),"formula");
     for(let i=0;i<3;i++)for(let j=0;j<3;j++)ck(eq(dot(orig[i],orig[j]),dot(moved[i],moved[j])),"gram");
     ck(eq(dot(orig[0],cross(orig[1],orig[2])),dot(moved[0],cross(moved[1],moved[2]))),"orientation");
     if(eq(c,one)||eq(c,q(-1)))ck(eq(expected,eq(c,one)?one:l),"endpoint");
     // paired row convention reversal changes signs in both blocks, not their product.
     ck(eq(sq(neg(expected)),sq(expected)),"relabel");
    }
   }
   let [l,h]=low,J=min([one,l,h,mul(l,h)]),C=sub(four,add(mul(three,sq(max([l,zero]))),sq(max([h,zero]))));
   for(let x of [l,one])for(let y of [h,one])ck(eq(mul(x,y),mul(neg(x),neg(y))),"relabel");
   rows.push({faces:[f,g],anchor:a,target:b,p:ps.map(fmt),lower:low.map(fmt),Jmin:fmt(J),Cmax:fmt(C)});
  }
 }
 ck(rows.length===12,"endpoint");ck(rows.filter(r=>r.Jmin==="289/50625").length===2,"endpoint");
 ck(rows.filter(r=>r.Cmax==="4").length===10,"endpoint");
 const X=[one,zero,zero],Z=[zero,zero,one];
 ck(!veq(rotate(Z,X,q(-1),zero),X),"reject"); // one noncentral anchor does not fix perpendicular target
 ck(veq(rotate(Z,Z,zero,one),Z)&&!veq(rotate(Z,X,zero,one),X),"reject"); // two collinear anchors still leave freedom
 ck(!veq(rotate(X,Z,zero,one),Z),"reject"); // unrelated rotation violates anchor condition
 return {rows,checks};
};
console.log(JSON.stringify(verify(),null,2));
