function verify(){
let checks=0,res=0;
const eps=1e-9;
const eq=(a,b)=>{checks++;let d=Math.abs(a-b);res=Math.max(res,d);if(d>eps)throw Error(`check ${checks}: ${a} != ${b}`)};
const ok=(x)=>{checks++;if(!x)throw Error(`check ${checks}`)};
const z=(a=0,b=0)=>[a,b], add=(a,b)=>z(a[0]+b[0],a[1]+b[1]), mul=(a,b)=>z(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]), conj=a=>z(a[0],-a[1]), abs2=a=>a[0]*a[0]+a[1]*a[1], phase=t=>z(Math.cos(t),Math.sin(t)), sc=(a,t)=>z(a[0]*t,a[1]*t);
const mat=(n,f)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(i,j))), eye=n=>mat(n,(i,j)=>z(+(i===j))), adj=A=>mat(A.length,(i,j)=>conj(A[j][i])), prod=(A,B)=>mat(A.length,(i,j)=>A[i].reduce((s,v,k)=>add(s,mul(v,B[k][j])),z())), sum=(A,B)=>mat(A.length,(i,j)=>add(A[i][j],B[i][j])), scale=(A,t)=>mat(A.length,(i,j)=>sc(A[i][j],t)), tr=A=>A.reduce((s,r,i)=>add(s,r[i]),z()), diag=d=>mat(d.length,(i,j)=>i===j?d[i]:z()), norm=(A,B)=>Math.sqrt(A.reduce((s,r,i)=>s+r.reduce((t,v,j)=>t+abs2(add(v,sc(B[i][j],-1))),0),0)), block=(A,B,C,D)=>{let m=A.length;return mat(2*m,(i,j)=>(i<m?(j<m?A:B):(j<m?C:D))[i%m][j%m])}, zero=n=>mat(n,()=>z()), act=(U,X)=>prod(prod(U,X),adj(U));
function* perms(a){if(a.length===0){yield [];return}for(let i=0;i<a.length;i++)for(const p of perms(a.filter((_,j)=>i!==j)))yield[a[i],...p]}
let cases=0, controls=0;
for(let m=1;m<=6;m++){
const I=eye(m), O=zero(m), list=[Array(m).fill(0),Array.from({length:m},(_,i)=>i*Math.PI*2/m),Array.from({length:m},(_,i)=>i*.37),Array.from({length:m},(_,i)=>i%2*Math.PI),Array.from({length:m},(_,i)=>i===0?Math.PI:0),Array.from({length:m},(_,i)=>i%3*.81)];
for(let k=0;k<=m;k++)list.push(Array.from({length:m},(_,i)=>i<k?Math.PI:0));
const F=mat(m,(i,j)=>sc(phase(2*Math.PI*i*j/m),1/Math.sqrt(m)));
for(let phases of list){
const V=diag(phases.map(phase)), vd=adj(V), weights=phases.map((a)=>phases.map(b=>Math.cos(a-b)));
let min=Infinity,max=-Infinity, arg;
for(let p of perms(Array.from({length:m},(_,i)=>i))){let w=p.reduce((s,j,i)=>s+weights[i][j],0)/m;if(w<min){min=w;arg=p}max=Math.max(max,w);ok(w>=-1-eps&&w<=1+eps)}
eq(max,1);const Bmin=mat(m,(i,j)=>z(+(j===arg[i]))), npi=phases.filter(t=>Math.abs(t-Math.PI)<eps).length;
if(phases.every(t=>Math.abs(t)<eps||Math.abs(t-Math.PI)<eps)){eq((1-min)/2,2*Math.min(npi,m-npi)/m);controls++}
const antipodal=phases.every(t=>phases.filter(u=>Math.abs(Math.cos(t-u)-1)<eps).length===phases.filter(u=>Math.abs(Math.cos(t-u)+1)<eps).length);
ok((Math.abs(min+1)<eps)===antipodal);
const Bs=[I,Bmin,F,prod(F,diag(phases.map(t=>phase(2*t+.2))))];
for(let t=0;t<=6;t++){let D=diag(Array.from({length:m},(_,i)=>phase(t*.19*(i+1)**2)));Bs.push(prod(prod(F,D),adj(F)))}
for(let r of [.2,.6,.9]){let h=Math.sqrt(1-r*r),a=(1+r)/2,b=(1-r)/2,c=h/2;
const P=block(scale(I,a),scale(I,c),scale(I,c),scale(I,b)),Q=block(scale(I,a),scale(I,-c),scale(I,-c),scale(I,b)), C=block(scale(I,a),scale(V,c),scale(vd,c),scale(I,b)),rho=scale(sum(P,Q),1/(2*m));
for(let B of Bs){const A=prod(prod(V,B),vd),U=block(A,O,O,B),W=prod(A,adj(B)),R=act(U,P),g=tr(prod(P,R))[0]/m;let weighted=0;for(let i=0;i<m;i++)for(let j=0;j<m;j++)weighted+=weights[i][j]*abs2(B[i][j])/m;
eq(norm(prod(adj(U),U),eye(2*m)),0);eq(norm(act(U,rho),rho),0);eq(norm(act(U,C),C),0);eq(norm(prod(C,C),C),0);eq(norm(act(adj(U),R),P),0);eq(tr(W)[0]/m,weighted);eq(g,a*a+b*b+2*c*c*weighted);ok(g>=1-h*h*(1-min)/2-eps&&g<=1+eps);
if(B===Bmin){eq(g,1-h*h*(1-min)/2);if(antipodal)eq(norm(R,Q),0)}
if(B===I)eq(norm(R,P),0);
const J=block(F,O,O,adj(F));eq(tr(prod(act(J,P),act(J,R)))[0]/m,g);eq(norm(act(act(J,U),act(J,C)),act(J,C)),0);
cases++}
}}
}
return {checks,cases,sign_controls:controls,max_residual:res.toExponential(6),status:"pass"};
}
console.log(JSON.stringify(verify()));
