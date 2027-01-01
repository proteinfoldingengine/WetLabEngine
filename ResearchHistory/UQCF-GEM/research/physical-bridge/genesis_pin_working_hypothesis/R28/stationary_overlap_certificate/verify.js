function verify(){
 let n=0,max=0,seed=20270101;
 const rand=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};
 function check(ok){n++;if(!ok)throw Error("failed check "+n)}
 function eq(a,b){max=Math.max(max,Math.abs(a-b));check(Math.abs(a-b)<1e-10)}
 function L(m,x){let y=m*x; if(Math.abs(y-Math.round(y))<1e-12)y=Math.round(y);let k=Math.floor(y);return (k+Math.sqrt(y-k))/m}
 function test(m,r,angles){
  let h=Math.sqrt(1-r*r),c=h/2,a=(1+r)/2,b=(1-r)/2;
  let g=0,d0=0,d1=0;for(let t of angles){let z=[Math.cos(t),Math.sin(t)];g+=a*a+b*b+2*c*c*z[0];d0+=Math.hypot(c*(z[0]-1),c*z[1]);d1+=Math.hypot(c*(z[0]+1),c*z[1]);eq(z[0]**2+z[1]**2,1)}
  g/=m;d0/=m;d1/=m;let x=angles.reduce((s,t)=>s+Math.sin(t/2)**2,0)/m;
  eq(g,1-h*h*x);eq(x,(1-g)/(h*h));
  check(d0>=h*L(m,x)-1e-8&&d0<=h*Math.sqrt(x)+1e-8);check(d1>=h*L(m,1-x)-1e-8&&d1<=h*Math.sqrt(1-x)+1e-8);
  let g2=angles.slice().reverse().reduce((s,t)=>s+a*a+b*b+2*c*c*Math.cos(-t),0)/m;eq(g,g2);
  eq(d0,angles.reduce((s,t)=>s+h*Math.abs(Math.sin(t/2)),0)/m);eq(d1,angles.reduce((s,t)=>s+h*Math.abs(Math.cos(t/2)),0)/m);
  return {g,d0,d1,x}
 }
 for(let m=1;m<=8;m++)for(let r of [0.1,0.5,0.6,0.9]) {
  for(let j=0;j<200;j++)test(m,r,Array.from({length:m},()=>2*Math.PI*rand()));
  for(let j=0;j<=40;j++){
    let x=j/40,h=Math.sqrt(1-r*r),k=Math.floor(m*x),f=m*x-k;
    let A=Array.from({length:m},(_,i)=>i<k?Math.PI:i===k?2*Math.asin(Math.sqrt(f)):0),B=Array(m).fill(2*Math.asin(Math.sqrt(x)));
    let p=test(m,r,A),q=test(m,r,B);eq(p.g,q.g);eq(p.d0,h*L(m,x));eq(q.d0,h*Math.sqrt(x));
    let C=Array.from({length:m},(_,i)=>Math.PI-A[i]);let v=test(m,r,C);eq(v.d1,h*L(m,x));eq(v.g,1-h*h*(1-x));
  }
  let id=test(m,r,Array(m).fill(0)),sw=test(m,r,Array(m).fill(Math.PI));eq(id.g,1);eq(id.d0,0);eq(sw.g,r*r);eq(sw.d1,0)
 }
 let a=test(4,0.6,[Math.PI,0,0,0]),b=test(4,0.6,Array(4).fill(Math.PI/3));eq(a.g,b.g);eq(a.d0,.2);eq(b.d0,.4);check(a.d1!==b.d1);
 return {checks:n,maxResidual:max,example:{concentrated:a,uniform:b}};
}
console.log(JSON.stringify(verify()));
