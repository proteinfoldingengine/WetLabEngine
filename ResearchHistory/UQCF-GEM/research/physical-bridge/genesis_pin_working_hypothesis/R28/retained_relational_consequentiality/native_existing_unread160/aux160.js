const P=[[[0n,0n,0n],[0n,6n,0n],[0n,0n,6n]],[[3n,-3n,0n],[-3n,3n,0n],[0n,0n,6n]],[[4n,-2n,-2n],[-2n,4n,-2n],[-2n,-2n,4n]]],I=[[1n,0n,0n],[0n,1n,0n],[0n,0n,1n]];
const N=P.map(p=>p.map((r,i)=>r.map((v,j)=>6n*I[i][j]-v))),mat=(a,b)=>a.map(r=>[0,1,2].map(j=>r.reduce((s,x,k)=>s+x*b[k][j],0n))), add=(a,b)=>a.map((r,i)=>r.map((v,j)=>v+b[i][j])),sub=(a,b)=>a.map((r,i)=>r.map((v,j)=>v-b[i][j])),tp=a=>a[0].map((_,j)=>a.map(r=>r[j])),tr=a=>a.reduce((s,r,i)=>s+r[i],0n),eq=(a,b)=>a.every((r,i)=>r.every((x,j)=>x===b[i][j])),abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}
function f(n,d=1n){if(!d)throw Error('zero denominator');let g=gcd(n,d);if(d<0n)g=-g;return String(n/g)+'/'+String(d/g)}
const rat=(m,d)=>m.map(r=>r.map(x=>f(x,d)));
const w=['01012102020','01202010120'];function amp(w){let x=I;for(let a of w)x=mat(P[+a],x);return x;}
const m=w.map(a=>amp(a.slice(0,9))),sel=m.map(x=>mat(P[2],x));if(!eq(...sel))throw Error('prefix equality');
const K=m.map(x=>mat(P[0],mat(N[2],x))),effects=K.map(x=>mat(tp(x),x)),H=sub(effects[1],effects[0]),den=6n**22n;
const outer=(v)=>v.map(x=>v.map(y=>x*y)),s=(a,p)=>mat(mat(p,a),p);
function run(w,x){for(let k=0;k<11;k++){let i=+w[k];x=k<9?s(x,P[i]):add(s(x,P[i]),s(x,N[i]));}return x;}
let data=[];for(let [name,x,d0] of [['e2',outer([0n,0n,1n]),1n],['mixed',I,3n]]){let a=w.map(v=>run(v,x)),d=d0*6n**22n;let reps=a.map(y=>({state:rat(y,d),weight:f(tr(y),d),conditional:P.map(p=>f(tr(mat(p,y)),6n*tr(y))),joint:P.map(p=>f(tr(mat(p,y)),6n*d))}));let c=P.map(p=>f(tr(mat(p,a[0]))*tr(a[1])-tr(mat(p,a[1]))*tr(a[0]),6n*tr(a[0])*tr(a[1]))),j=P.map(p=>f(tr(mat(p,sub(a[0],a[1]))),6n*d));data.push({name,reps,conditionalGap:c,jointGap:j});}
let rays=[];for(let v of [[0n,4n,3n],[0n,28n,3n],[0n,2n,1n],[0n,2n,-1n]]){let x=outer(v),n=tr(x);let weight=f(tr(mat(H,x)),den*n);
let end=K.map(k=>mat(mat(k,x),tp(k)));let d=sub(end[1],end[0]);if(weight==='0/1'&&!eq(d,I.map(r=>r.map(()=>0n))))throw Error('silent maps not equal');
rays.push({v:v.map(String),weight,fullComplementDiff:rat(d,den*n)});}
const comp=[0,1].map(i=>{let q=mat(mat(P[i],N[2]),P[i]);let t=tr(q);return {plane:i,compression:rat(q,216n),trace:f(t,216n),squareTrace:f(tr(mat(q,q)),216n**2n)}}); 
if(data[0].reps[0].conditional[2]!=='128/135'||data[0].reps[1].conditional[2]!=='596/729')throw Error('prior forecast');
console.log(JSON.stringify({data,selectedPrefixEqual:true,complementEffects:effects.map(x=>rat(x,den)),H:rat(H,den),det:f(H[1][1]*H[2][2]-H[1][2]*H[2][1],den**2n),rays,compression:comp},null,2));