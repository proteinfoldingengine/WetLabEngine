'use strict';
// Numerical checks of the explicit finite-dimensional examples. Proofs are in README.md.
// Node.js: node verify.js
const TOL=1e-12;
let checks=0,largest=0;
function near(a,b,msg){const e=Math.abs(a-b);largest=Math.max(largest,e);checks++;if(!(e<TOL))throw Error(msg+': '+a+' != '+b+' ('+e+')')}
function test(c,msg){checks++;if(!c)throw Error(msg)}
const C=(r=0,i=0)=>[r,i], add=(a,b)=>[a[0]+b[0],a[1]+b[1]], mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], sc=(a,s)=>a.map(x=>x*s);
const I=[[C(1),C()],[C(),C(1)]], Z=[[C(),C()],[C(),C(1)]].map(r=>r.map(x=>sc(x,0)));
const mAdd=(a,b)=>a.map((r,j)=>r.map((x,k)=>add(x,b[j][k]))), mSc=(a,s)=>a.map(r=>r.map(x=>sc(x,s))), mSub=(a,b)=>mAdd(a,mSc(b,-1)), mMul=(a,b)=>a.map((r,j)=>r.map((_,k)=>r.reduce((x,v,l)=>add(x,mul(v,b[l][k])),C()))), dag=a=>a.map((r,j)=>r.map((_,k)=>[a[k][j][0],-a[k][j][1]]));
function matrixNear(a,b,msg){for(let j=0;j<2;j++)for(let k=0;k<2;k++)for(let z=0;z<2;z++)near(a[j][k][z],b[j][k][z],msg)}
const sig=([x,y,z])=>[[C(z),C(x,-y)],[C(x,y),C(-z)]], dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),sub=(a,b)=>a.map((x,i)=>x-b[i]),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const u=[[1,0,0],[0,1,0],[0,0,1],[-2/7,-3/7,-6/7]],w=[2,3,6,7].map(x=>x/18),p=.75,q=.70,alpha=(p+q)/2,beta=(p-q)/2;
const eta=.5,d=4;
u.forEach(v=>near(dot(v,v),1,'unit direction'));for(let j=0;j<3;j++)near(u.reduce((a,v,k)=>a+w[k]*v[j],0),0,'weighted centroid');
let counts={orderedSectorPairs:0,orderedSectorLoops:0};
for(let s of [1,-1]){
 const t=s===1?p:-q,rho=u.map(v=>mSc(mAdd(I,mSc(sig(v),t)),.25)),P=u.map(v=>mSc(mAdd(I,mSc(sig(v),s)),.5));
 test((1-Math.abs(t))/4>0,'positive sector eigenvalues');
 const V=(a,b)=>mSc(mMul(P[a],P[b]),1/Math.sqrt((1+dot(u[a],u[b]))/2));
 const F=(a,b)=>mSc(mAdd(I,mMul(sig(u[a]),sig(u[b]))),1/Math.sqrt(2*(1+dot(u[a],u[b]))));
 matrixNear(rho.reduce((a,r,k)=>mAdd(a,mSc(r,w[k])),Z),mSc(I,.25),'density centroid');
 const triple=mMul(mMul(mSc(sig(u[0]),t),mSc(sig(u[1]),t)),mSc(sig(u[2]),t));
 matrixNear(triple,I.map(r=>r.map(x=>mul(x,C(0,t**3)))),'signed cubic chirality');
 for(let a=0;a<4;a++){matrixNear(mMul(mMul(I,rho[a]),I),rho[a],'stationary identity');for(let b=0;b<4;b++)if(a!==b){
  counts.orderedSectorPairs++;let v=V(a,b),f=F(a,b),c=(1+dot(u[a],u[b]))/2;test(c>=1/14-TOL,'direct-rotation domain');
  matrixNear(mMul(mMul(P[a],P[b]),P[a]),mSc(P[a],c),'partial comparison');
  matrixNear(dag(v),V(b,a),'reciprocity');matrixNear(mMul(dag(v),v),P[b],'initial support');matrixNear(mMul(v,dag(v)),P[a],'final support');
  matrixNear(mMul(mMul(f,rho[b]),dag(f)),rho[a],'full transport');matrixNear(mMul(f,dag(f)),I,'full unitarity');
 }}
 for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)if(new Set([a,b,c]).size===3){
  counts.orderedSectorLoops++;const parity=((b-a+3)%3===1)?1:-1,loop=mMul(mMul(V(a,b),V(b,c)),V(c,a)),f=mMul(mMul(F(a,b),F(b,c)),F(c,a)),iMult=(M,k)=>M.map(r=>r.map(x=>mul(x,C(0,k))));
  matrixNear(mMul(loop,loop),iMult(P[a],parity*s),'partial loop square');matrixNear(mMul(f,f),iMult(sig(u[a]),parity),'full loop square');
 }
}
let pairBounds=[],tripleOffsets=[];
for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
 let m=0;for(let k=0;k<4;k++)if(k!==i&&k!==j)m=Math.max(m,alpha/2*Math.abs(dot(u[k],u[i])-dot(u[k],u[j])));
 pairBounds.push(m);
 for(let k=j+1;k<4;k++){const n=cross(sub(u[j],u[i]),sub(u[k],u[i])),c=Math.abs(dot(n,u[i])/Math.hypot(...n));test(c>0,'triple nonzero affine offset');tripleOffsets.push(c)}
}
near(Math.min(...pairBounds),.05178571428571428,'uniform spectator bound');
const deltas=u.map(v=>u.map(w=>{let x=dot(v,w);return beta*x/(1+alpha*x)}));
test(new Set(deltas[3].map(x=>x.toFixed(12))).size===4,'four h-prune source imbalances');
let a=(Math.max(...deltas[3])-Math.min(...deltas[3]))/2;
near(a,.035548263604047024,'max h-prune distance');near((p*p-q*q)*a,.0025772491112934118,'magnitude effect contrast');
const b=Math.sqrt(1-eta),c=Math.sqrt(1+(d-1)*eta)-b,lambda=1-c*c/(d+1),r=(1-lambda)/d;
near(lambda,.8472135954999579,'unread contraction');
near(eta*a/2,.008887065901011756,'resolved ray TV');
near(a*((d-1)*r+Math.sqrt(r*r+2*lambda*r)),.013218451244415433,'full complement trace contrast');
near((1-lambda)*a,.005431291382282054,'joint contrast floor');
let pauliRots=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],centralSigns=[1,-1,-1,1],cov=0,ws=0;
for(let i=0;i<4;i++)for(let j=0;j<4;j++){
 let x=(1-lambda)/16+(i===0&&j===0?lambda:0),m=Math.max(Math.abs(centralSigns[j]-lambda),Math.hypot(...u[3].map((v,k)=>(pauliRots[i][k]-lambda)*v)));ws+=x;cov+=x*m;
}
near(ws,1,'flag probabilities');near(cov*a,.012709756080517935,'mixed flag covariance contrast');
const A=1-eta**2/(d+1),B=d*eta**2/(d+1),cum=[];
for(let n of [1,2,3,5,10]){
 let an=((A+B)**n+(A-B)**n)/2,bn=((A+B)**n-(A-B)**n)/2;
 let means=deltas[3].map(x=>an+bn*(1+x*x)/2);
 test(new Set(means.map(x=>x.toFixed(12))).size===4,'cumulative distinct means');
 cum.push({n,spread:Math.max(...means)-Math.min(...means)});
}
near(cum[0].spread,.0003122824940726687,'first weak mean spread');near(cum[4].spread,.0031144278369961143,'tenth weak mean spread');
near((1-eta)**2,.25,'quiet two-event cumulative density');near((1-eta)*(1+(d-1)*eta),1.25,'matched support two-event cumulative density');
const delta=deltas[3][2],wp=(1+delta)/2,wm=(1-delta)/2,t=(1-dot(u[3],u[2]))/2;
const zp=1-eta+d*eta*t*wp,zm=1-eta+d*eta*t*wm;
near(t,13/14,'quiet ray reopened overlap');near(zp,1.376010781671159,'conditional reuse + likelihood');near(zm,1.4811320754716981,'conditional reuse − likelihood');
const quietGap=Math.abs((1-eta+d*eta*t)*wp/zp-(1-eta)*wp/zm);
near(quietGap,.6487956730319345,'conditional reuse central contrast');
function reader(p){let y0=p,y1=1/2,y2=2/3;return y0/4+11*y1/18+y2/2-23/36}
near(reader(.1),.025,'old qutrit branch mass 1/10');near(reader(.5),.125,'old qutrit branch mass 1/2');

// Post-freeze: finite mass retention and archived two-outcome face path.
const h=u[3],cHz=(1+dot(h,u[2]))/2;
const mz=(1+alpha*dot(h,u[2]))/2,mh=(1+alpha)/2;
near(Math.abs((.5+(mz-.5)*dot(h,u[2]))-(.5+(mh-.5)*dot(h,u[2]))),.5770408163265306,'both-branch finite mass contrast');
near(cHz,1/14,'selected-only continuation probability');
for(let read=0;read<3;read++){
 const others=[0,1,2].filter(k=>k!==read);
 const want=read===1?.08877551020408161:.04438775510204081;
 for(const strength of [0,.1,.5,1]){
  const readings=others.map(k=>.5+(alpha/2)*((1-strength)*dot(u[read],u[k])+strength*dot(u[read],h)*dot(h,u[k])));
  near(Math.abs(readings[0]-readings[1]),strength*want,'matched receiver contrast under old face path');
 }
}
for(let s of [1,-1])for(let strength of [0,.1,.5,1]){
 const P=mSc(mAdd(I,mSc(sig(h),s)),.5),Q=mSub(I,P),K=mAdd(P,mSc(Q,1-strength)),J=mSc(Q,Math.sqrt(2*strength-strength*strength));
 matrixNear(mAdd(mMul(dag(K),K),mMul(dag(J),J)),I,'face-path trace preservation');
 for(let v of u){
  const t=s===1?p:-q,rho=mSc(mAdd(I,mSc(sig(v),t)),.25);
  const output=mAdd(mMul(mMul(K,rho),dag(K)),mMul(mMul(J,rho),dag(J)));
  const expected=mAdd(mSc(rho,1-strength),mSc(mAdd(mMul(mMul(P,rho),P),mMul(mMul(Q,rho),Q)),strength));
  matrixNear(output,expected,'face-path exact unread partial dephasing');
 }
}


// Post-freeze: zero-strength boundary and pure-dilation sector marker.
for(let strength of [0,.1,.5,.999,1]){
 let f=2*strength-strength*strength, a=1-strength, m=(1+alpha*dot(u[3],u[0]))/2;
 near(a*a+f,1,'two-branch normalization');
 const rankK=strength===1?2:4,rankJ=strength===0?0:2;
 test((rankK===2)===(strength===1),'strict survival support loss only at sharp endpoint');
 test((rankJ===0)===(strength===0),'failure branch absent only at zero');
 const lossProbability=(rankK===2 ? m+a*a*(1-m):0)+(rankJ===2?f*(1-m):0);
 near(lossProbability,strength===1?1:f*(1-m),'rank loss probability');
 near((1-a*a)-strength,strength*(1-strength),'unread idempotence defect');
 near(Math.sqrt(Math.max(0,1-a*a)),Math.sqrt(f),'pure dilation sector marker distance');
}


// Strict selected support identifies the oriented relationship in the native hub read.
const oriented=u.flatMap(v=>[v,v.map(x=>-x)]);
const hubReadValues=oriented.map(v=>(1+dot(u[3],v))/2).sort((a,b)=>a-b);
test(new Set(hubReadValues.map(x=>x.toFixed(12))).size===8,'eight distinct hub read values');
near(Math.min(...hubReadValues.slice(1).map((x,i)=>x-hubReadValues[i])),1/14,'minimum intrinsic oriented support read gap');
let minSupportDist=1;
for(let i=0;i<oriented.length;i++)for(let j=i+1;j<oriented.length;j++)minSupportDist=Math.min(minSupportDist,Math.sqrt(Math.max(0,(1-dot(oriented[i],oriented[j]))/2)));
near(minSupportDist,Math.sqrt(1/14),'minimum support trace-distance lower bound');
for(let s of [1,-1])for(let v of oriented)for(let w of u){
 const P=mSc(mAdd(I,mSc(sig(v),s)),.5),Q=mSc(mAdd(I,mSc(sig(w),s)),.5),a=(1+dot(v,w))/2;
 matrixNear(mMul(mMul(P,Q),P),mSc(P,a),'native read constant on selected oriented support');
}


// Unique unavailable oriented native relation and unread mass opening.
for(let i=0;i<oriented.length;i++){
 let zero=0,full=0;
 for(let j=0;j<oriented.length;j++){
  const c=(1+dot(oriented[i],oriented[j]))/2;
  if(c<TOL)zero++;else full++;
 }
 near(zero,1,'unique initially unavailable complementary relationship');near(full,7,'other native supports full-rank admissible');
}
near((1-lambda)/2,.07639320225002105,'one unread weak occurrence complement mass');
near((1-lambda**2)/2,.14111456180001686,'two unread weak occurrences complement mass');


// Intrinsic complement: one rank-one conditional filter is blind after renormalization;
// symmetric two-ray word transfers the two source weights with equal amplitudes.
const transfer=b*c/2,transferDensity=transfer*transfer,wordDensity=b*b*((b+c/2)**2+(c/2)**2);
near(transferDensity,.0954915028125263,'symmetric word complementary density');
near(wordDensity,.75,'symmetric full word cumulative density');
near(transferDensity/wordDensity,.127322003750035,'conditional selected complement mass');
const weights=deltas[3].map(x=>(1+x)/2);
for(let i=0;i<weights.length;i++)for(let j=i+1;j<weights.length;j++){
 const pi=w=>w*transferDensity/(w*transferDensity+(1-w)*transferDensity);
 near(Math.abs(pi(weights[i])-pi(weights[j])),Math.abs(weights[i]-weights[j]),'equal-amplitude complementary filter preserves source distance');
}


// Conditional unread complementary channel is constant, yet Pauli-flag joint
// completion preserves the entire input distinction on each nonzero arm.
for(let n of [1,2,5]){
 let total=0,retainedDistance=0;
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  const weight=(1-lambda**n)/16+(i===0&&j===0?lambda**n:0);
  const q=.5*(1-centralSigns[j]*u[3].reduce((sum,x,k)=>sum+x*x*pauliRots[i][k],0));
  total+=weight*q;retainedDistance+=weight*q*a;
 }
 near(total,(1-lambda**n)/2,'conditioned complement total probability');
 near(retainedDistance/total,a,'conditional flag+complement joint trace-distance preservation');
}


// Central targets are rank-one restricted initially; generic selected weak support
// opens both using cross-sector amplitudes, independently of ray-label retention.
const crossDet=b*c/4,gramDet=.75,detNorm=crossDet**2/gramDet;
near(crossDet,.15450849718747373,'selected equal-coordinate central rank determinant');
near((1-Math.sqrt(1-4*detNorm))/2,.03291382051864217,'central restriction smallest squared singular value');
near((1+Math.sqrt(1-4*detNorm))/2,.9670861794813579,'central restriction largest squared singular value');


// Central binary read after selected weak event: uniform analytic positive bound.
const along=Math.sqrt(1+3*eta), uniformFactor=(b*b/(along*along))*(2*b/(2*b+c));
near(uniformFactor,.12360679774997897,'central conditional contrast lower factor');
near(uniformFactor*a,.004394007029668379,'central contrast lower bound');
near(lambda*a,.03011697222176497,'unread central contrast');
let seed2=123456789;function rand2(){seed2=(1664525*seed2+1013904223)>>>0;return (seed2+.5)/4294967296}
let minSeen=Infinity;
const wlo=(1+Math.min(...deltas[3]))/2,whi=(1+Math.max(...deltas[3]))/2;
for(let i=0;i<1024;i++){
 const x=Array.from({length:4},()=>-Math.log(rand2())),s=x.reduce((v,z)=>v+z,0);x.forEach((v,k)=>x[k]=v/s);
 const A=x[0],B=x[1],g=x[0]+x[2],dplus=b*b+4*eta*A,dminus=b*b+4*eta*B,
  rplus=1-c*c*A*(1-g)/dplus,rminus=c*c*B*g/dminus;
 const prob=w=>(w*dplus*rplus+(1-w)*dminus*rminus)/(w*dplus+(1-w)*dminus);
 const gap=prob(whi)-prob(wlo);minSeen=Math.min(minSeen,gap);
 test(gap>=uniformFactor*a-TOL,'sampled outcome respects analytical bound');
}


// Coarse central-sector dominance event of original Haar weak instrument.
const M0=.5,Iy=11/32,Iy2=39/160,Imy=5/32,Imy2=9/160;
const binK=3*eta/16,binG=3*b*c/32+c*c/64;
near(Iy+Imy,M0,'coarse Haar first moments');
near(Iy2+Imy2,.3,'coarse Haar second moments');
near(b*b/2+b*c/4+c*c/40,lambda/2,'coarse sign numerator constant');
near(lambda*binK-binG,c*c*(5-6*eta)/160,'coarse sign blind-point factor');
const binMass=x=>.5+binK*x,binRead=(x,uv)=>.5*(1+uv*(lambda/2+binG*x)/binMass(x));
near(Math.abs(binMass(deltas[3][2])-binMass(deltas[3][3])),.006665299425758817,'finite coarse event mass distinction');
near(Math.abs(binRead(deltas[3][2],-6/7)-binRead(deltas[3][3],-6/7)),.0005865724619349977,'coarse conditioned original sign response');
for(let strength of [.1,.5,5/6,.95]){
 const bb=Math.sqrt(1-strength),cc=Math.sqrt(1+3*strength)-bb,ll=1-cc*cc/5,kk=3*strength/16,gg=3*bb*cc/32+cc*cc/64;
 near(ll*kk-gg,cc*cc*(5-6*strength)/160,'coarse sign response formula');
 const diff=(ll/2+gg*deltas[3][2])/(.5+kk*deltas[3][2])-(ll/2+gg*deltas[3][3])/(.5+kk*deltas[3][3]);
 if(strength===5/6)near(diff,0,'exact blind strength');else test(Math.abs(diff)>TOL,'nonzero coarse sign read away from blind strength');
}


// Outcome-bin identity retained imperfectly in same local carrier.
function coarseBlockState(delta,strength,plusBin){
 const bb=Math.sqrt(1-strength),cc=Math.sqrt(1+3*strength)-bb,w=(1+delta)/2;
 const iy=plusBin?11/32:5/32,iy2=plusBin?39/160:9/160,im=1/10;
 function block(w,W,I,I2){const base=bb*bb/2+bb*cc*I+cc*cc*I2/6,z=cc*cc*(I2*w/6+im*W/4);return[base*w+z,z]}
 return [...block(w,1-w,iy,iy2),...block(1-w,w,.5-iy,.3-iy2)];
}
for(let strength of [.1,.5,5/6,1])for(let delta of deltas[3]){
 const plus=coarseBlockState(delta,strength,true),minus=coarseBlockState(delta,strength,false);
 near(plus.reduce((a,x)=>a+x,0),.5+3*strength*delta/16,'coarse plus mass via block map');
 near(minus.reduce((a,x)=>a+x,0),.5-3*strength*delta/16,'coarse minus mass via block map');
 for(let i=0;i<4;i++)test(plus[i]>0&&minus[i]>0,'coarse outputs full rank');
 let dif=plus.map((x,i)=>x-minus[i]);test(dif[0]>0&&dif[1]>0&&dif[2]<0&&dif[3]<0,'Helstrom signs exactly native central sectors');
 near(.5*(1+dif.reduce((a,x)=>a+Math.abs(x),0)),.5+3*strength/16,'same-carrier optimal bin inference');
}


// Positive-measure central bins span the complete Kraus space.
// Analytic proof in §21; seeded rank witnesses are numerical controls.
{
 let seed=45678901;const rng=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296};
 function ray(){let weights=Array.from({length:4},()=>-Math.log(rng())),sum=weights.reduce((x,y)=>x+y,0);return weights.map(w=>{let t=2*Math.PI*rng(),m=Math.sqrt(w/sum);return C(m*Math.cos(t),m*Math.sin(t))})}
 function conj(z){return C(z[0],-z[1])}
 function div(a,b){let n=b[0]**2+b[1]**2;return sc(mul(a,conj(b)),1/n)}
 function rankCols(cols){let M=cols[0].map((_,r)=>cols.map(x=>x[r].slice())),n=M.length,m=M[0].length,k=0;
  for(let j=0;j<m&&k<n;j++){let piv=k;for(let i=k+1;i<n;i++)if(Math.hypot(...M[i][j])>Math.hypot(...M[piv][j]))piv=i;if(Math.hypot(...M[piv][j])<1e-9)continue;
   [M[k],M[piv]]=[M[piv],M[k]];let p=M[k][j];for(let x=j;x<m;x++)M[k][x]=div(M[k][x],p);
   for(let i=k+1;i<n;i++){let t=M[i][j].slice();for(let x=j;x<m;x++)M[i][x]=add(M[i][x],sc(mul(t,M[k][x]),-1))}k++;
  }return k;
 }
 let bins=[[],[]];while(bins.some(x=>x.length<32)){const q=ray(),y=q[0][0]**2+q[0][1]**2+q[1][0]**2+q[1][1]**2;const bin=y>.5?0:1;if(bins[bin].length<32)bins[bin].push(q)}
 for(let rays of bins){
  const cols4=rays.map(q=>Array.from({length:16},(_,k)=>{let row=k%4,col=Math.floor(k/4);return add(C(row===col?b:0),sc(mul(q[row],conj(q[col])),c))}));
  // Logical selected support one vector in each sector: columns 0 and 2.
  const cols2=cols4.map(x=>[...x.slice(0,4),...x.slice(8,12)]);
  near(rankCols(cols2),8,'coarse bin full selected-support Choi rank');
  near(rankCols(cols4),16,'coarse bin full carrier Choi rank');
 }
}


// Minimum-environment coarse effect spectrum (analytic invariant subspaces).
for(let strength of [.001,.1,.5,5/6,1]){
 const bb=Math.sqrt(1-strength),cc=Math.sqrt(1+3*strength)-bb,rr=cc*cc/20,ll=1-cc*cc/5;
 const m=(3*bb+cc)*Math.sqrt(20)/(16*Math.sqrt(2*ll+rr));
 test(m<=5/(4*Math.sqrt(3))+TOL,'uniform selected-support complement effect spectral bound');
 test(.5-Math.max(m,5/8)/2>0,'both effects strictly positive');
 if(strength===.5){near(m,.6360493325347889,'selected effect split at half strength');near((1-m)/2,.18197533373260555,'selected effect low eigenvalue');near((1+m)/2,.8180246662673945,'selected effect high eigenvalue')}
}
near(3*Math.sqrt(5)/8,.8385254915624212,'full-carrier scalar effect split');


// Probability-identical sharp environment outcome at eta=.5,
// but a different CP map and no downstream sign response.
{
 const rr=(1-lambda)/4,A=lambda+rr/2,B=rr/2,k=3*eta/16,x=(.5-B)/(A-B);
 const crossMax=2*Math.sqrt(A*B*x*(1-x)),cosPhi=k/crossMax;
 test(x>0&&x<1&&cosPhi<1,'rank-one environment read feasible');
 const up=A*x+B*(1-x)+crossMax*cosPhi,dn=A*x+B*(1-x)-crossMax*cosPhi;
 near(up,.5+k,'same finite plus outcome probability coefficient');near(dn,.5-k,'same finite minus coefficient');
 for(let delta of deltas[3])near(((1+delta)*up+(1-delta)*dn)/2,.5+k*delta,'probability equality on every retained source');
 near(crossMax,.12744571774269603,'phase correction capacity');
}


// Sector-covariant, probability-identical full-rank CP completion with erased sign response.
{
 const rr=c*c/20,ll=1-4*rr,kk=3*eta/16,gg=3*b*c/32+c*c/64;
 const eps=(gg-ll*kk)/2;
 near(eps,-rr/8,'half-strength exact covariant perturbation');
 const eigPlus=13*rr/16+eps,eigMinus=3*rr/16-eps;
 test(eigPlus>0&&eigMinus>0,'perturbed traceless blocks positive');
 const jI=4*ll+rr,jD=rr,t=3*c*(4*b+c)/32;
 const off=t/2-3*eps,lim=Math.sqrt(jI*jD)/2;
 test(Math.abs(off)<lim,'perturbed scalar block strictly positive');
 near(off/lim,.9177050983124843,'perturbed scalar positivity ratio');
 near(gg-2*eps,ll*kk,'exact sign-read cancellation coefficient');
 for(let delta of deltas[3]){
  const signRead=(ll/2+(gg-2*eps)*delta)/(.5+kk*delta);
  near(signRead,ll,'perturbed conditional sign response source independent');
 }
}


// Fine ray effect plus exact unread channel pins the positive-root CP refinement.
for(let strength of [.001,.1,.5,5/6,1]){
 const aa=Math.sqrt(1+3*strength),bb=Math.sqrt(1-strength),cc=aa-bb,lambdaRoot=1-cc*cc/5,rootF=(aa+3*bb)**2/16;
 near(rootF,(1+15*lambdaRoot)/16,'root fidelity equals inherited unread-channel fidelity');
 for(let theta of [0,.3,Math.PI]){
  const traceSq=aa*aa+9*bb*bb+6*aa*bb*Math.cos(theta);
  const lam=1-(aa*aa+bb*bb-2*aa*bb*Math.cos(theta))/5;
  near(traceSq/16,(1+15*lam)/16,'phase-twisted branch unread fidelity relation');
  test(traceSq/16<=rootF+TOL,'positive-root fidelity upper bound');
  if(strength<1&&theta>0)test(traceSq/16<rootF,'nontrivial relative phase strictly changes unread dynamics');
 }
}
near(2*4*Math.sqrt(2.5)*Math.sqrt(2*Math.sqrt(2.5)/(Math.sqrt(2.5)+3*Math.sqrt(.5))),11.690009178779524,'robust fine-refinement bound coefficient');


// Two scalar identification and sharp covariance-compatible unread interval.
for(let strength of [.1,.5,1]){
 const aa=Math.sqrt(1+3*strength),bb=Math.sqrt(1-strength),ll=1-(aa-bb)**2/5,dlt=deltas[3][2],p=.5+3*strength*dlt/16,unread=ll*dlt;
 near((16/(3*dlt))*(p-.5),strength,'recover fine strength from native coarse mass');
 near(unread/dlt,ll,'recover signed unread scalar from central contrast');
 near((1+15*(-1/15))/16,0,'lower endpoint entanglement fidelity');
 for(const t of [0,.3,1]){
  const lmix=t*ll+(1-t)*(-1/15);
  near((1+15*lmix)/16,t*(aa+3*bb)**2/16,'sharp feasible interval convex combination');
 }
}


// Full-covariant atomic phase family, unread erasure and phase-robust coarse signal.
{
 const lo=(5-Math.sqrt(5))/8,hi=(5+Math.sqrt(5))/8;
 for(const strength of [lo,.5,2/3,hi]){
  const aa=Math.sqrt(1+3*strength),bb=Math.sqrt(1-strength),min=1-(aa+bb)**2/5;
  test(min<=TOL,'atomic unread zero feasible on derived interval');
  if(strength===lo||strength===hi)near(min,0,'exact zero-erasure interval endpoint');
 }
 const aa=Math.sqrt(2.5),bb=Math.sqrt(.5),theta=Math.acos((aa*aa+bb*bb-5)/(2*aa*bb));
 near(1-(aa*aa+bb*bb-2*aa*bb*Math.cos(theta))/5,0,'atomic zero unread at half strength');
 let baseGap=null;
 for(const phase of [0,.5,theta,Math.PI]){
  const Re=aa*Math.cos(phase)-bb,C2=aa*aa+bb*bb-2*aa*bb*Math.cos(phase),l=1-C2/5,k=3*eta/16,g=3*bb*Re/32+C2/64;
  near(l*k-g,C2*(5-6*eta)/160,'phase-robust conditional sign coefficient');
  const f=x=>.5*(1+(-6/7)*(l/2+g*x)/(.5+k*x));
  const gap=Math.abs(f(deltas[3][2])-f(deltas[3][3]));
  if(phase===0)baseGap=gap;
  test(gap>=baseGap-TOL,'root phase minimizes conditional sign contrast in atomic family');
  if(phase===theta)test(gap>0,'coarse conditional consequence survives complete unread erasure');
 }
}



// Exact opposite-bin, distinct-source collisions of the entire normalized fine output.
{
 const bb=Math.sqrt(.5),aa=Math.sqrt(2.5),cc=aa-bb,k=bb/aa;
 const ds=[...deltas[3]].sort((x,y)=>x-y),od=x=>(1+x)/(1-x);
 const result=[];
 for(let i=0;i<ds.length;i++)for(let j=i+1;j<ds.length;j++){
  const low=ds[i],high=ds[j],s=Math.sqrt(od(high)/od(low));
  const R1=(k-s*k*k)/(s-k),R2=k*k/R1,t1=R1/(1+R1),t2=R2/(1+R2);
  const mid=(t1+t2)/2,yq=(.5-mid)/(1-mid);
  test(0<t1&&t1<t2&&t2<1&&yq>0&&yq<1,'opposite-bin collision parameters');
  const graph=t=>cc*Math.sqrt(t*(1-t))/(bb+cc*t);
  near(graph(t1),graph(t2),'identical full support graph');
  const amp=t=>bb*bb+4*eta*t;
  near(od(high)*amp(t1),od(low)*amp(t2),'identical normalized output eigenvalue ratio');
  function branch(t,delta){
   const r=[Math.sqrt(t),0,Math.sqrt((1-t)*yq),Math.sqrt((1-t)*(1-yq))];
   near(r.reduce((s,x)=>s+x*x,0),1,'unit fine ray');
   const K=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>(i===j?bb:0)+cc*r[i]*r[j]));
   const m=K.map((row,i)=>row.map((_,j)=>(1+delta)/2*K[i][0]*K[j][0]+(1-delta)/2*K[i][1]*K[j][1]));
   const z=m.reduce((s,row,i)=>s+row[i],0);
   return {state:m.map(row=>row.map(x=>x/z)),z,y:r[0]**2+r[2]**2};
  }
  const l=branch(t1,high),h=branch(t2,low);
  test(l.y<.5&&h.y>.5,'opposite intrinsic central bins');
  for(let x=0;x<4;x++)for(let y=0;y<4;y++)near(l.state[x][y],h.state[x][y],'all normalized density matrix entries coincide');
  near(h.z/l.z,(1-low)/(1-high),'likelihood ratio distinguishes the two pathways if delivered');
  test(h.z>l.z,'likelihood record differs');
  result.push({low,high,t1,t2,y1:l.y,y2:h.y,z1:l.z,z2:h.z});
 }
 counts.oppositeBinFullStateCollisions=result.length;
 near(result[2].y1,.47113249008605873,'extreme pair lower bin');
 near(result[2].y2,.5288675099139413,'extreme pair upper bin');
}



// State plus already computed fine likelihood determines the generic ray;
// the exact silent complement remains ambiguous.
{
 const bb=Math.sqrt(.5),aa=Math.sqrt(2.5),cc=aa-bb;
 const multiply=(A,B)=>A.map(row=>B[0].map((_,j)=>row.reduce((s,x,k)=>s+x*B[k][j],0)));
 const transpose=A=>A[0].map((_,j)=>A.map(row=>row[j]));
 const matNear=(A,B,msg)=>A.forEach((row,i)=>row.forEach((v,j)=>near(v,B[i][j],msg)));
 const det=P=>P[0][0]*P[1][1]-P[0][1]*P[1][0];
 const inv=P=>[[P[1][1],-P[0][1]],[-P[1][0],P[0][0]]].map(row=>row.map(x=>x/det(P)));
 const slice=(A,i,j)=>A.slice(i,i+2).map(row=>row.slice(j,j+2));
 const tr=A=>A.reduce((s,row,i)=>s+row[i],0);
 const fam=deltas[3];
 let generic=0,boundary=0;
 function event(r,delta){
  const w=(1+delta)/2,Q=r.map(x=>r.map(y=>x*y));
  const K=Q.map((row,i)=>row.map((v,j)=>cc*v+(i===j?bb:0)));
  const X=K.map((row,i)=>row.map((_,j)=>w*K[i][0]*K[j][0]+(1-w)*K[i][1]*K[j][1]));
  const z=tr(X);return {Q,X,z,state:X.map(row=>row.map(x=>x/z))};
 }
 for(const dlt of fam)for(const t of [.02,.15,.37,.65,.94])for(const th of [.1,.65,1.2])for(const ph of [.3,1.15]){
  const r=[Math.sqrt(t)*Math.cos(th),Math.sqrt(t)*Math.sin(th),Math.sqrt(1-t)*Math.cos(ph),-Math.sqrt(1-t)*Math.sin(ph)];
  const {Q,state,z}=event(r,dlt),X=state.map(row=>row.map(x=>x*z));
  const tt=1-(4*eta/cc**2)*tr(slice(X,2,2))/(z-bb*bb);
  near(tt,t,'recover P overlap from complete state plus likelihood');
  const XP=slice(X,0,0),M=multiply(slice(X,2,0),inv(XP)),MT=transpose(M),g=Math.sqrt(tr(multiply(MT,M)));
  const A=multiply(MT,M).map(row=>row.map(v=>tt*v/g**2)),D=multiply(M,MT).map(row=>row.map(v=>(1-tt)*v/g**2)),B=M.map(row=>row.map(v=>Math.sqrt(tt*(1-tt))*v/g));
  const Qr=A.map((row,i)=>row.concat(transpose(B)[i])).concat(B.map((row,i)=>row.concat(D[i])));
  matNear(Qr,Q,'complete ray projector reconstruction');
  near(Qr[0][0]+Qr[2][2],Q[0][0]+Q[2][2],'central event reconstructed');
  const vP=multiply(MT,M).map(row=>row.map(x=>x/g**2));
  const Kinv=vP.map((row,i)=>row.map((x,j)=>(i===j?1/bb:0)+(1/(bb+cc*tt)-1/bb)*x));
  matNear(multiply(multiply(Kinv,XP),Kinv),[[(1+dlt)/2,0],[0,(1-dlt)/2]],'source recovered');
  generic++;
 }
 for(const dlt of fam)for(const th of [0,.3,.8,1.5]){
  const {X,z}=event([Math.cos(th),Math.sin(th),0,0],dlt),XP=slice(X,0,0);
  const dsq=1-4*det(XP)/(aa*aa*bb*bb);
  near(dsq,dlt*dlt,'in-plane source identified by determinant');
  test(fam.filter(x=>Math.abs(x*x-dsq)<1e-12).length===1,'unique inherited source by squared delta');
  test(z>bb*bb,'in-plane occurrence above quiet density');
  boundary++;
 }
 for(const dlt of fam){
  const plus=event([0,0,1,0],dlt),minus=event([0,0,0,1],dlt);
  matNear(plus.state,minus.state,'exact silent opposite bin state collision');
  near(plus.z,minus.z,'exact silent opposite bin likelihood collision');
  near(plus.z,bb*bb,'silent density');
  for(const t of [.01,.0001,.000001]){
   const p=event([Math.sqrt(t),0,Math.sqrt(1-t),0],dlt),m=event([Math.sqrt(t),0,0,Math.sqrt(1-t)],dlt);
   near(p.z,m.z,'near-silent likelihood remains identical');
   const L=bb**2+4*eta*t,rhoOverlap=(bb+cc*t)**2/L,w=(1+dlt)/2;
   const dist=w*L/p.z*Math.sqrt(1-rhoOverlap**2);
   test(dist<=Math.sqrt(2)*cc/bb*Math.sqrt(t)+TOL,'near-silent trace distance vanishes');
   test(t<.5,'opposite bins stay opposite');
  }
 }
 counts.genericStateLikelihoodRecoveries=generic;counts.inPlaneSourceRecoveries=boundary;
}



// Two fine weak occurrences: a continuum of distinct final fine rays can
// have exactly the same normalized output and even identical per-step likelihoods.
{
 const bb=Math.sqrt(.5),aa=Math.sqrt(2.5),cc=aa-bb;
 const tr=A=>A.reduce((s,row,i)=>s+row[i],0);
 const mm=(A,B)=>A.map(row=>B[0].map((_,j)=>row.reduce((s,x,k)=>s+x*B[k][j],0)));
 const matNear=(A,B,msg)=>A.forEach((row,i)=>row.forEach((x,j)=>near(x,B[i][j],msg)));
 const K=r=>r.map((x,i)=>r.map((y,j)=>cc*x*y+(i===j?bb:0)));
 const rhoFor=x=>Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i===j?(i===0?(1+x)/2:i===1?(1-x)/2:0):0));
 const scale=(A,x)=>A.map(row=>row.map(v=>v*x));
 let matches=0;
 for(const dlt of deltas[3]){
  const wp=(1+dlt)/2,wm=(1-dlt)/2,m=Math.min(wp,wm)/2;
  const tp=m/wp,tm=m/wm;
  const ep=[Math.sqrt(tp),0,Math.sqrt(1-tp),0],em=[0,Math.sqrt(tm),0,Math.sqrt(1-tm)];
  const Pi=ep.map((x,i)=>ep.map((y,j)=>x*y+em[i]*em[j]));
  const prod=Pi.map((row,i)=>row.map((x,j)=>bb*cc*x+(i===j?bb*bb:0)));
  const R=rhoFor(dlt),X=mm(mm(prod,R),prod),Z=tr(X),z1=bb*bb+4*eta*m,z2=Z/z1;
  near(Z,bb**4+2*bb*bb*4*eta*m,'common two-step total density');
  test(z1>bb*bb&&z2>bb*bb,'each occurrence strictly above quiet density');
  for(const th of [0,.12,.48,.77,Math.PI/4,.95,1.21,Math.PI/2]){
   const r=ep.map((x,i)=>Math.cos(th)*x+Math.sin(th)*em[i]),s=ep.map((x,i)=>-Math.sin(th)*x+Math.cos(th)*em[i]);
   near(r.reduce((a,x,i)=>a+x*s[i],0),0,'orthogonal fine rays');
   const Kr=K(r),Ks=K(s);
   matNear(mm(Ks,Kr),prod,'basis-independent total amplitude');
   const X1=mm(mm(Kr,R),Kr),actual1=tr(X1),sigma1=scale(X1,1/actual1);
   const X2=mm(mm(Ks,sigma1),Ks),actual2=tr(X2);
   near(actual1,z1,'identical first density');near(actual2,z2,'identical second density');
   matNear(scale(X2,1/actual2),scale(X,1/Z),'identical complete final normalized state');
   near(s[0]**2+s[2]**2,Math.sin(th)**2,'last fine ray central weight spans both bins');
   matches++;
  }
 }
 counts.twoStepFullLikelihoodTranscriptCollisionHistories=matches;
}



// Intermediate existing signs resolve the class that final state+likelihood cannot;
// exact scores do not imply a single-copy, nondisturbing native read.
{
 const bb=Math.sqrt(.5),aa=Math.sqrt(2.5),cc=aa-bb;
 const mat=(n,f)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(i,j)));
 const traceR=(A,sign)=>A.reduce((s,row,i)=>s+sign[i]*row[i][0],0);
 const quat=r=>r.map(x=>r.map(y=>mul(x,[y[0],-y[1]])));
 const K=Q=>mat(4,(i,j)=>add(sc(Q[i][j],cc),C(i===j?bb:0)));
 let n=0,minH=1,maxH=0,minD=1,maxD=0;
 for(const delta of deltas[3]){
  const wp=(1+delta)/2,wm=(1-delta)/2,m=Math.min(wp,wm)/2,tp=m/wp,tm=m/wm;
  const z1=bb*bb+4*eta*m,Z=bb**4+2*bb*bb*4*eta*m;
  const R=mat(4,(i,j)=>C(i===j?(i===0?wp:i===1?wm:0):0));
  const D=[1,-1,1,-1],P=[1,1,0,0];
  const gapH=cc*cc*m*Math.abs(tp-tm)/z1,gapD=4*eta*m/z1;
  minH=Math.min(minH,gapH);maxH=Math.max(maxH,gapH);minD=Math.min(minD,gapD);maxD=Math.max(maxD,gapD);
  for(const th of [0,.3,.76,Math.PI/4,1.1,Math.PI/2])for(const ph of [0,.6,2.2]){
   const x=Math.cos(th),y=Math.sin(th),e=C(Math.cos(ph),Math.sin(ph));
   const r=[C(x*Math.sqrt(tp)),sc(e,y*Math.sqrt(tm)),C(x*Math.sqrt(1-tp)),sc(e,y*Math.sqrt(1-tm))];
   const s=[C(-y*Math.sqrt(tp)),sc(e,x*Math.sqrt(tm)),C(-y*Math.sqrt(1-tp)),sc(e,x*Math.sqrt(1-tm))];
   const A=K(quat(r)),B=K(quat(s)),X1=mMul(mMul(A,R),dag(A)),X2=mMul(mMul(B,X1),dag(B));
   const d1=traceR(X1,D),d2=traceR(X2,D),p1=traceR(X1,P)/z1,t=tp*x*x+tm*y*y;
   near(d1,bb**2*delta+4*eta*m*Math.cos(2*th),'intermediate central expectation');
   near(d2,bb**4*delta,'final central baseline');
   near((d1-d2/(bb*bb))/(4*eta*m),Math.cos(2*th),'source-label-free recovered orientation');
   near(p1,(bb**2+2*bb*cc*m+cc**2*m*t)/z1,'native h sign probability');
   near((z1*p1-bb**2-2*bb*cc*m)/(cc**2*m),t,'recover first support overlap from native sign probability');
   near((t-tm)/(tp-tm),x*x,'native sign identifies last class');
   const hDist=X1.slice(2,4).reduce((sum,row)=>sum+row.slice(0,2).reduce((s,v)=>s+v[0]**2+v[1]**2,0),0);
   test(hDist>0,'sharp intermediate h dephasing necessarily disturbs');
   const sectorOff=X1[0][1],sectorAbs=Math.hypot(...sectorOff);
   near(sectorAbs,Math.abs(x*y)*Math.sqrt(tp*tm)*(bb*cc+cc**2*m),'central dephasing cross-sector disturbance');
   if(th>0&&th<Math.PI/2)test(sectorAbs>0,'generic central read not nondisturbing');
   n++;
  }
 }
 near(minH,.00169748954579474,'minimum inherited h probability endpoint gap');
 near(maxH,.00993323538271777,'maximum inherited h probability endpoint gap');
 near(minD,.4854368932038834,'minimum central endpoint gap');
 near(maxD,.4977375565610859,'maximum central endpoint gap');
 counts.intermediateRelationalReadControls=n;
}



// Deferred central witness in canonical pure weak-channel environment.
// No intermediate system measurement; second channel is unread, not a fixed fine word.
{
 const bb=Math.sqrt(.5),aa=Math.sqrt(2.5),cc=aa-bb;
 const l=1-cc**2/5,p0=(1+15*l)/16,p=(1-l)/16,S=2*Math.sqrt(p0*p),d=4;
 near(p0+15*p,1,'canonical Pauli channel probabilities normalized');
 near(p0-p,l,'canonical Pauli channel depol scalar');
 near(S,.18090169943749476,'identity-central environmental coherence coefficient');
 const pauli=[[[C(1),C()],[C(),C(1)]],sig([1,0,0]),sig([0,1,0]),sig([0,0,1])];
 const kron=(A,B)=>A.flatMap(row=>B.map(br=>row.flatMap(x=>br.map(y=>mul(x,y)))));
 const U=pauli.flatMap((A,i)=>pauli.map((B,j)=>({M:kron(A,B),i,j,w:i===0&&j===0?p0:p})));
 const D=U.find(x=>x.i===0&&x.j===3).M;
 const tr=A=>A.reduce((s,row,i)=>add(s,row[i]),C());
 // use original ordering (spin then central), P eigenbasis e+=(0),e-=(3) for z etc.
 const Pplus=[1,0,1,0],sign=[1,-1,1,-1];
 let cases=0;
 for(const delta of deltas[3]){
  const wp=(1+delta)/2,wm=(1-delta)/2,m=Math.min(wp,wm)/2,z1=bb**2+4*eta*m;
  const tp=m/wp,tm=m/wm;
  for(const theta of [0,.23,.6,Math.PI/4,1.1,Math.PI/2]){
   const x=Math.cos(theta),y=Math.sin(theta);
   const ray=[x*Math.sqrt(tp),y*Math.sqrt(1-tm),x*Math.sqrt(1-tp),y*Math.sqrt(tm)];
   const K=ray.map((v,i)=>ray.map((w,j)=>C(cc*v*w+(i===j?bb:0))));
   const R=ray.map((_,i)=>ray.map((_,j)=>C(i===j?(i===0?wp:i===3?wm:0):0)));
   const X1=mMul(mMul(K,R),dag(K)),sigma=mSc(X1,1/z1);
   const d1=tr(mMul(D,sigma))[0];
   near(d1,(bb**2*delta+4*eta*m*Math.cos(2*theta))/z1,'intermediate D expectation');
   // Off-diagonal minimal environment entry between I and D.
   const envID=sc(tr(mMul(sigma,dag(D))),Math.sqrt(p0*p));
   near(2*envID[0],S*d1,'deferred environmental D witness');
   const unread=U.reduce((acc,u)=>mAdd(acc,mSc(mMul(mMul(u.M,sigma),dag(u.M)),u.w)),sigma.map(row=>row.map(()=>C())));
   const expected=sigma.map((row,i)=>row.map((v,j)=>add(sc(v,l),C(i===j?(1-l)/d:0))));
   unread.forEach((row,i)=>row.forEach((v,j)=>{near(v[0],expected[i][j][0],'Pauli completion matches unread channel');near(v[1],expected[i][j][1],'Pauli completion imaginary match')}));
   cases++;
  }
  // Coarse difference from the first use (section 20) in the original central sectors.
  const R=[wp,0,0,wm],sgn=[1,-1,1,-1],A=3*bb*cc/16+cc**2/32,B=cc**2/32;
  const diff=R.map((v,i)=>sgn[i]*(A*v+B*(sgn[i]>0?wp:wm)));
  const trDiff=diff.reduce((a,v)=>a+v,0),dDiff=diff.reduce((a,v,i)=>a+v*sgn[i],0);
  near(trDiff,3*eta*delta/8,'first coarse marginal imbalance');
  near(dDiff,3*eta/8,'joint coarse and intermediate D correlation');
  near(S*dDiff,.033919068644530266,'deferred two-environment correlation');
  near(S*dDiff-trDiff*S*l*delta,S*3*eta/8*(1-l*delta**2),'connected two-environment correlation');
  test(S*dDiff-trDiff*S*l*delta>0,'positive connected correlation');
 }
 counts.deferredEnvironmentReadControls=cases;
}



// Exact symmetric-odd postprocessing span and sharp operator norm approximation.
// Haar s=2y-1 has density 3(1-s^2)/4 on [-1,1].
{
 const sq5=Math.sqrt(5),T=5/3;
 const absMoment=k=>1.5*(1/(k+1)-1/(k+3));
 near(absMoment(1),3/8,'maximum odd fine score moment');
 near(absMoment(2),1/5,'linear score moment');
 near(absMoment(4),3/35,'cubic score moment');
 const Mmax=absMoment(1);
 near(sq5*Mmax,3*Math.sqrt(5)/8,'coarse scalar-block coefficient');
 near(T*Mmax,5/8,'coarse traceless-block coefficient');
 for(const k of [0,.1,.5,1]){
  const M=k/(sq5+T),E=k*T/(sq5+T);
  test(M<=Mmax,'optimal postprocessed approximation realizable');
  near(Math.abs(k-sq5*M),T*Math.abs(M),'equalized scalar and sector errors');
  near(Math.max(Math.abs(k-sq5*M),T*Math.abs(M)),E,'sharp minimax error');
  for(let j=-100;j<=100;j++){
   const m=Mmax*j/100;
   test(Math.max(Math.abs(k-sq5*m),T*Math.abs(m))>=E-TOL,'grid control of analytical minimax bound');
  }
 }
 for(const eta1 of [.1,.5,1])for(const eta2 of [.1,.5,1]){
  const c1=Math.sqrt(1+3*eta1)-Math.sqrt(1-eta1),l1=1-c1*c1/5,k1=3*eta1/8,k2=3*eta2/8;
  for(const delta of deltas[3]){
   const q11=(1+k1*delta+k2*l1*delta+k1*k2)/4,q10=(1+k1*delta-k2*l1*delta-k1*k2)/4,q01=(1-k1*delta+k2*l1*delta-k1*k2)/4,q00=(1-k1*delta-k2*l1*delta+k1*k2)/4;
   test(Math.min(q11,q10,q01,q00)>0,'coarse joint probabilities positive');
   near(q11+q10+q01+q00,1,'joint coarse probabilities normalized');
   near(q11+q00-q10-q01,k1*k2,'native two-fine-record correlation');
   near(q11+q00,.5*(1+k1*k2),'native coarse sign agreement');
   near(q11+q10-q01-q00,k1*delta,'first marginal');
   near(q11+q01-q10-q00,k2*l1*delta,'second marginal');
   test(k1*k2*(1-l1*delta**2)>0,'positive native connected correlation');
  }
 }
 near((3*.5/8)**2,.03515625,'half-strength original fine record correlation');
 near(.5*(1+(3*.5/8)**2),.517578125,'half-strength sign agreement');
 counts.fineScoreMinimaxGridControls=4*201;
}



// The entire original central-sign process closes on a two-state classical filter;
// independent diagonal matrix coarse integration versus the reduced law.
{
 let histories=0,momentChecks=0;
 const D=[1,1,-1,-1],Iyy=39/160,Izz=9/160,Iyz=1/10,Iy=11/32,Iz=5/32;
 const sum=A=>A.reduce((a,b)=>a+b,0),sgn=A=>A.reduce((a,x,i)=>a+x*D[i],0);
 for(const eta0 of [.01,.1,.5,.83,1]){
  const b0=Math.sqrt(1-eta0),c0=Math.sqrt(1+3*eta0)-b0,la=1-c0*c0/5,k=3*eta0/8;
  function coarse(R,h){
   const tplus=R[0]+R[1],tminus=R[2]+R[3];
   return R.map((x,i)=>{
    const pos=i<2,yHigh=(pos&&h===1)||(!pos&&h===-1),iy=yHigh?Iy:Iz,iyy=yHigh?Iyy:Izz,t=pos?tplus:tminus,o=pos?tminus:tplus;
    return (b0*b0/2+b0*c0*iy+c0*c0*iyy/6)*x+c0*c0*(iyy*t/6+Iyz*o/4);
   });
  }
  function step(v,h){return [(v[0]+h*k*v[1])/2,(h*k*v[0]+la*v[1])/2]}
  const N=7;
  for(const delta of [0,...deltas[3]]){
   const probs=[];
   for(let mask=0;mask<(1<<N);mask++){
    let R=[(1+delta)/2,0,(1-delta)/2,0],v=[1,delta],p=[(1+delta)/2,(1-delta)/2],signs=[];
    for(let j=0;j<N;j++){
     const h=mask&(1<<j)?1:-1;signs.push(h);
     R=coarse(R,h);v=step(v,h);
     p=[((1+la+2*h*k)*p[0]+(1-la)*p[1])/4,((1-la)*p[0]+(1+la-2*h*k)*p[1])/4];
     near(sum(R),v[0],'integrated full diagonal trace matches reduced process');
     near(sgn(R),v[1],'integrated central difference matches reduced process');
     near(p[0]+p[1],v[0],'classical probability matches');
     near(p[0]-p[1],v[1],'classical imbalance matches');
     test(Math.min(...p)>=-TOL,'nonnegative hidden-state distribution');
    }
    probs.push({prob:v[0],signs});histories++;
   }
   near(sum(probs.map(r=>r.prob)),1,'entire sign-word law normalized');
   for(let mask=1;mask<(1<<N);mask++){
    let indices=[];for(let j=0;j<N;j++)if(mask&(1<<j))indices.push(j);
    const n=indices.length,odd=n%2,exp=(odd?indices[0]:0)+indices.slice(odd).reduce((s,x,i,A)=>i%2?s+x-A[i-1]-1:s,0);
    const explicit=probs.reduce((s,r)=>s+r.prob*indices.reduce((p,j)=>p*r.signs[j],1),0);
    near(explicit,k**n*la**exp*(odd?delta:1),'exact arbitrary-order sign moment');
    momentChecks++;
   }
  }
  const q=k*k;
  const pos=(q+q*la)/(1+q),neg=(q-q*la)/(1-q);
  near(pos-neg,2*q*(la-q)/(1-q*q),'conditional next-event dependence on older sign');
  test(la>q,'nonzero observed higher history dependence');
 }
 const la=1-(Math.sqrt(2.5)-Math.sqrt(.5))**2/5,k=3*.5/8;
 near(k*k,.03515625,'nearest-neighbor stationary correlation');
 near(-1/Math.log(la),6.031274428495133,'event-index e-folding');
 counts.fullFineSignHistories=histories;counts.allOrderSignMomentControls=momentChecks;
}



// Full fine ray law: exact Haar tensor score insertion, universal unread-gap
// scale and a collective fourth-order relation invisible to all pair scores.
{
 const d=4,pauli=[[[C(1),C()],[C(),C(1)]],sig([1,0,0]),sig([0,1,0]),sig([0,0,1])],
 kron=(A,B)=>A.flatMap(row=>B.map(br=>row.flatMap(x=>br.map(y=>mul(x,y))))),
 J=kron(pauli[0],pauli[0]),A=kron(pauli[1],pauli[3]),B=kron(pauli[1],pauli[0]),F=kron(pauli[2],pauli[3]),G=kron(pauli[2],pauli[0]),
 perm=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
 const trace=X=>X.reduce((s,row,i)=>add(s,row[i]),C()),zero=()=>J.map(row=>row.map(()=>C()));
 const timesC=(X,z)=>X.map(row=>row.map(x=>mul(x,z)));
 const matrixClose=(X,Y,msg)=>X.forEach((row,i)=>row.forEach((x,j)=>{near(x[0],Y[i][j][0],msg);near(x[1],Y[i][j][1],msg)}));
 const haar3=(i1,i2,i3,j1,j2,j3)=>perm.reduce((n,p)=>n+([i1,i2,i3].every((x,i)=>x===[j1,j2,j3][p[i]])?1:0),0)/(d*(d+1)*(d+2));
 function independentQ3(X,R){
  const Y=zero();
  for(let i=0;i<d;i++)for(let j=0;j<d;j++)for(let a=0;a<d;a++)for(let b=0;b<d;b++)for(let k=0;k<d;k++)for(let l=0;l<d;l++){
   const w=haar3(b,i,l,a,k,j);
   if(w)Y[i][j]=add(Y[i][j],sc(mul(X[a][b],R[k][l]),w));
  }
  return Y;
 }
 let tested=0;
 for(const eta0 of [.02,.1,.5,.8,1]){
  const bb=Math.sqrt(1-eta0),cc=Math.sqrt(1+3*eta0)-bb,
  la=1-cc**2/5,L=bb*cc/20+cc**2/120,M=cc**2/120,g=eta0/5;
  near(2*L+4*M,g,'trace-score coefficient');
  const apply=(X,R)=>mAdd(mSc(mAdd(mMul(X,R),mMul(R,X)),L),mSc(mAdd(timesC(X,trace(R)),timesC(J,trace(mMul(X,R)))),M));
  for(const X of [A,B,F,G])for(const R of [mSc(J,.25),A,B,F,G,mSc(mAdd(J,mSc(G,.3)),.25)]){
   const direct=mAdd(mSc(mAdd(mMul(X,R),mMul(R,X)),bb*cc/20),mSc(independentQ3(X,R),cc**2));
   matrixClose(apply(X,R),direct,'independent Haar tensor integral agrees');tested++;
  }
  for(const X of [A,B,F,G])for(const Y of [A,B,F,G]){
   const t=trace(mMul(X,Y))[0];near(t,X===Y?4:0,'orthogonal native score modes');
   for(const gap of [0,1,3,8]){
    const R=apply(X,mSc(J,.25)),U=mSc(R,la**gap);
    near(trace(apply(Y,U))[0],la**gap*g*g*t/4,'one-scale full-score two-point moment');
   }
  }
  for(const gaps of [[0,0,0],[1,0,2],[3,2,1]]){
   const evolve=(R,n)=>mAdd(mSc(R,la**n),timesC(J,sc(trace(R),(1-la**n)/4)));
   const path=xs=>trace(xs.reduce((R,X,i)=>apply(X,i?evolve(R,gaps[i-1]):R),mSc(J,.25)))[0];
   near(path([A,B,F,G]),4*g*g*L*L*la**gaps.reduce((a,b)=>a+b,0),'nonzero collective four-score moment');
   near(path([A,F,B,G]),0,'reordering removes collective four-score moment');
  }
 }
 near(4*.1*.1*(Math.sqrt(.5)*(Math.sqrt(2.5)-Math.sqrt(.5))/20+(Math.sqrt(2.5)-Math.sqrt(.5))**2/120)**2,1/18000,'half-strength collective fourth moment');
 counts.independentHaarTensorMapControls=tested;
}



// Reconnect old four-ray geometry with the inherited fine likelihood itself.
// Exact unordered triple density and recovered unequal six-overlap witnesses.
{
 const d=4,J=Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>C(i===j?1:0)));
 const tr=X=>X.reduce((s,row,i)=>add(s,row[i]),C());
 const conj=z=>[z[0],-z[1]],abs2=z=>z[0]**2+z[1]**2,div=(z,t)=>sc(z,1/t);
 const pairs=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],rs=[.502,.505,.508,.511,.514,.517],ph=[C(1),C(1),C(1),C(0,-1),C(0,1),C(0,-1)];
 function gram(winding){
  const R=J.map(row=>row.map(z=>[...z]));
  pairs.forEach(([i,j],k)=>{R[i][j]=sc(winding?ph[k]:C(1),rs[k]);R[j][i]=conj(R[i][j]);});
  return R;
 }
 const H=gram(true).map((row,i)=>row.map((z,j)=>i===j?C():ph[pairs.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j))] ? div(z,rs[pairs.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j))]):C()));
 const H2=mMul(H,H);
 H2.forEach((row,i)=>row.forEach((z,j)=>{near(z[0],i===j?3:0,'conference square real');near(z[1],0,'conference square imaginary')}));
 const R0=gram(false),R1=gram(true);
 // Cholesky G=LL†; vectors are columns of L†. Positive diagonal verifies witnesses.
 function chol(G){
  const L=G.map(row=>row.map(()=>C()));
  for(let i=0;i<d;i++)for(let j=0;j<=i;j++){
   let z=G[i][j];for(let k=0;k<j;k++)z=add(z,sc(mul(L[i][k],conj(L[j][k])),-1));
   if(i===j){test(z[0]>0,'strictly positive Gram pivot');near(z[1],0,'real Gram pivot');L[i][j]=C(Math.sqrt(z[0]));}
   else L[i][j]=div(z,L[j][j][0]);
  }
  return dag(L);
 }
 const V0=chol(R0),V1=chol(R1),projectors=V=>Array.from({length:d},(_,i)=>V.map(row=>V.map(col=>mul(row[i],conj(col[i])))));
 const Q0=projectors(V0),Q1=projectors(V1);
 for(const [i,j] of pairs)near(tr(mMul(Q0[i],Q0[j]))[0],tr(mMul(Q1[i],Q1[j]))[0],'matched six pairwise strengths');
 const cycle=(R,i,j,k)=>mul(mul(R[i][j],R[j][k]),R[k][i]),angle=z=>Math.atan2(z[1],z[0]);
 for(const [R,w] of [[R0,0],[R1,1]]){
  const theta=angle(cycle(R,1,2,3))-angle(cycle(R,0,2,3))+angle(cycle(R,0,1,3))-angle(cycle(R,0,1,2));
  near(theta/(2*Math.PI),w,'reconstructed historical winding class');
 }
 const triples=[[0,1,2],[0,1,3],[0,2,3],[1,2,3]],perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
 let n=0;
 for(const strength of [.02,.1,.5,.9,1]){
  const bb=Math.sqrt(1-strength),cc=Math.sqrt(1+3*strength)-bb,B=bb*bb,e=d*strength,K=Q=>mAdd(mSc(J,bb),mSc(Q,cc));
  function z(Q,[i,j,k]){
   const U=mMul(mMul(K(Q[k]),K(Q[j])),K(Q[i]));
   return tr(mMul(U,dag(U)))[0]/d;
  }
  for(const triple of triples){
   let total0=0,total1=0;
   for(const p of perms){
    const [i,j,k]=p.map(a=>triple[a]),pij=abs2(R0[i][j]),pjk=abs2(R0[j][k]),pik=abs2(R0[i][k]);
    const formula=R=>(d*B**2+2*B**2*e+B*e**2*(pij+pjk+pik)+e**2*cc**2*pij*pjk+2*bb*cc*e**2*cycle(R,i,j,k)[0])/d;
    const z0=z(Q0,[i,j,k]),z1=z(Q1,[i,j,k]);
    near(z0,formula(R0),'native triple density closed formula W0');
    near(z1,formula(R1),'native triple density closed formula W1');
    near(z0-z1,2*bb*cc*e**2*cycle(R0,i,j,k)[0]/d,'matched-pair winding witness density difference');
    if(strength<1)test(z0>z1,'nonsharp direct likelihood distinguishes reconstructed winding witnesses');
    else near(z0,z1,'sharp fine sequence loses triple phase signature');
    total0+=z0;total1+=z1;n++;
   }
   near((total0-total1)/6,2*bb*cc*e**2*cycle(R0,...triple)[0]/d,'unordered triple density contrast');
  }
 }
 counts.recognizedGeometryFineDensityControls=n;
}



// Unordered full four-ray law distinguishes phase geometry even when every
// pair and every ordered triple fine density match. Gram determinant identity.
{
 const d=4, J=Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>C(i===j?1:0)));
 const tr=X=>X.reduce((s,row,i)=>add(s,row[i]),C()),conj=z=>[z[0],-z[1]],abs2=z=>z[0]**2+z[1]**2;
 const pairs=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],r0=[.502,.505,.508,.511,.514,.517],
 ph0=[C(1),C(1),C(1),C(0,1),C(0,1),C(0,1)],ph1=[C(1),C(1),C(1),C(0,-1),C(0,1),C(0,-1)];
 const perms=A=>A.length?A.flatMap(x=>perms(A.filter(y=>x!==y)).map(p=>[x,...p])):[[]];
 const p4=perms([0,1,2,3]),cycles=[[0,1,2,3],[0,1,3,2],[0,2,1,3]],triples=[[0,1,2],[0,1,3],[0,2,3],[1,2,3]];
 const loop=(R,inds)=>inds.reduce((z,x,i)=>mul(z,R[x][inds[(i+1)%inds.length]]),C(1));
 const sum4=R=>cycles.reduce((s,c)=>s+loop(R,c)[0],0);
 function gram(scale,phase){
  const R=J.map(row=>row.map(z=>[...z]));
  pairs.forEach(([i,j],k)=>{R[i][j]=sc(phase[k],r0[k]*scale);R[j][i]=conj(R[i][j]);});
  return R;
 }
 function chol(G){
  const L=G.map(row=>row.map(()=>C()));
  for(let i=0;i<d;i++)for(let j=0;j<=i;j++){
   let z=G[i][j];for(let k=0;k<j;k++)z=add(z,sc(mul(L[i][k],conj(L[j][k])),-1));
   if(i===j){test(z[0]>0,'four-ray full-rank Gram pivot');near(z[1],0,'real pivot');L[i][j]=C(Math.sqrt(z[0]));}
   else L[i][j]=sc(z,1/L[j][j][0]);
  }
  return {V:dag(L),det:L.reduce((s,row,i)=>s*abs2(row[i]),1)};
 }
 const projectors=V=>Array.from({length:d},(_,i)=>V.map(row=>V.map(col=>mul(row[i],conj(col[i])))));
 let n=0;
 for(const scale of [.4,.6,.7]){
  const R0=gram(scale,ph0),R1=gram(scale,ph1),a=chol(R0),b=chol(R1),Q0=projectors(a.V),Q1=projectors(b.V),delta4=sum4(R0)-sum4(R1);
  test(delta4>0,'four-cycle contrast');near(a.det-b.det,-2*delta4,'Gram volume difference determined by four cycles');
  for(const [i,j] of pairs)near(abs2(R0[i][j]),abs2(R1[i][j]),'all pair overlaps matched');
  for(const t of triples)near(loop(R0,t)[0],loop(R1,t)[0],'all real triangular invariants matched');
  for(const [R,w] of [[R0,0],[R1,1]]){
   const arg=t=>Math.atan2(loop(R,t)[1],loop(R,t)[0]);
   const W=(arg([1,2,3])-arg([0,2,3])+arg([0,1,3])-arg([0,1,2]))/(2*Math.PI);
   near(W,w,'matched real triangle winding distinction');
  }
  for(const eta0 of [.01,.1,.5,.8,1]){
   const bb=Math.sqrt(1-eta0),cc=Math.sqrt(1+3*eta0)-bb,e=d*eta0,K=Q=>mAdd(mSc(J,bb),mSc(Q,cc));
   function z(Q,w){
    const U=w.reduce((A,i)=>mMul(K(Q[i]),A),J);
    return tr(mMul(U,dag(U)))[0]/d;
   }
   for(const t of triples)for(const p of perms(t))near(z(Q0,p),z(Q1,p),'every ordered triple density matches');
   let z0=0,z1=0;
   for(const [i,j,k,l] of p4){
    const a0=z(Q0,[i,j,k,l]),a1=z(Q1,[i,j,k,l]);
    const diff=(loop(R0,[i,l,k,j])[0]+loop(R0,[i,j,l,k])[0])-(loop(R1,[i,l,k,j])[0]+loop(R1,[i,j,l,k])[0]);
    near(a0-a1,2*bb**2*cc**2*e**2*diff/d,'ordered four-density cycle contrast');
    z0+=a0;z1+=a1;n++;
   }
   const expected=4*bb**2*cc**2*e**2*delta4/(3*d);
   near((z0-z1)/24,expected,'unordered all-four density contrast');
   near((z0-z1)/24,-2*bb**2*cc**2*e**2*(a.det-b.det)/(3*d),'unordered likelihood versus Gram determinant');
   if(scale===.6&&eta0===.5)near(expected,.017787806021594327,'historical ratio scaled four-density gap');
   if(eta0<1)test(expected>0,'nonsharp phase-sensitive fourth density');
  }
 }
 counts.allFourUnorderedGeometryDensityControls=n;
}



// Fixed-strength root law: no uniform lower event-overlap floor, despite
// nontrivial one-step retention of the current quantum state.
{
 const epsilons=[.001,.05,.25,.5,.95],strengths=[0,.01,.1,.5,.9,1];
 const F=x=>1-(1-x)**3,mu=x=>1.5*x*x-2*x**3+.75*x**4;
 let tests=0;
 for(const eta0 of strengths)for(const eps of epsilons){
  const f=F(eps),m=mu(eps),floor=(1-eta0)*f+4*eta0*m;
  test(floor>0,'strictly positive low-overlap conditional floor even sharp');
  for(const x of [0,.1,.5,.9,1]){
   const p=(1-eta0)*f+4*eta0*(x*m+(1-x)*(f-m)/3);
   test(p>=floor-TOL&&p<=1+TOL,'conditional weak-overlap probability bound');
   if(x===1)near(p,floor,'sharp attained floor');
   tests++;
  }
 }
 near(.5*F(.25)+2*mu(.25),.419921875,'inherited half strength low overlap below .5 amplitude');
 near(4*mu(.25),.26171875,'sharp lowest-overlap probability');
 for(const eta0 of [.01,.1,.5,.9]){
  const b=Math.sqrt(1-eta0),a=Math.sqrt(1+3*eta0),c=a-b,min=4*a*b/(a+b)**2,t=b/(a+b);
  const overlap=x=>(b+c*x)**2/(b*b+4*eta0*x);
  near(overlap(t),min,'one-step pure-state retention optimum');
  for(let i=0;i<=100;i++)test(overlap(i/100)>=min-TOL,'one-step fidelity lower bound');
  for(const delta of deltas[3]){
   const w=(1+delta)/2,initial=[[w,0,0],[0,1-w,0],[0,0,0]],r=[Math.SQRT1_2,0,Math.SQRT1_2];
   const K=r.map((v,i)=>r.map((u,j)=>c*v*u+(i===j?b:0)));
   const m=(X,Y)=>X.map(row=>Y[0].map((_,j)=>row.reduce((s,x,k)=>s+x*Y[k][j],0)));
   let X=m(m(K,initial),K);
   for(let n=0;n<7;n++){
    const P=(X[0][0]+X[1][1])/(X[0][0]+X[1][1]+X[2][2]),A=w*(b+c/2)**2+(1-w)*b*b,C0=w*(c/2)**2;
    const predicted=A/(A+C0*(a/b)**(2*n));
    near(P,predicted,'old support population under repeated root rays');
    if(eta0===.5&&delta===deltas[3][2]&&n===5)near(P,.00312183960786881,'archived extreme source old support after six events');
    const diag=[b,b,a];X=X.map((row,i)=>row.map((v,j)=>v*diag[i]*diag[j]));
   }
  }
 }
 near(4*Math.sqrt(2.5)*Math.sqrt(.5)/(Math.sqrt(2.5)+Math.sqrt(.5))**2,.8541019662496844,'half-strength local fidelity guarantee');
 // Direct independent determinant expansion, not a rescaling of the claimed answer.
 const pairs=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],rv=[.3012,.303,.3048,.3066,.3084,.3102];
 const phases0=[C(1),C(1),C(1),C(0,1),C(0,1),C(0,1)],phases1=[C(1),C(1),C(1),C(0,-1),C(0,1),C(0,-1)];
 const perm=p=>p.length?p.flatMap(x=>perm(p.filter(y=>y!==x)).map(a=>[x,...a])):[[]];
 const ps=perm([0,1,2,3]);
 function detScaled(s,ph){
  const A=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>C(i===j?1:0)));
  pairs.forEach(([i,j],k)=>{A[i][j]=sc(ph[k],s*rv[k]);A[j][i]=[A[i][j][0],-A[i][j][1]]});
  return ps.reduce((sum,p)=>{let inv=0;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(p[i]>p[j])inv++;return sum+(inv%2?-1:1)*p.reduce((z,j,i)=>mul(z,A[i][j]),C(1))[0]},0);
 }
 const deltaDet=detScaled(1,phases0)-detScaled(1,phases1);
 near(deltaDet,-.06985362112473598,'original matched volume contrast');
 for(const s of [.001,.1,.25,.5,1])near(detScaled(s,phases0)-detScaled(s,phases1),deltaDet*s**4,'independent scaled volume determinant difference');
 counts.weakOverlapConditionalBoundControls=tests;
}



// Two nonparallel preserved pair distinctions block complementary source leakage.
// Explicit dephasing family tests sharp one-pair counterexample and stability bound.
{
 const ns=[];
 for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
  const v=sub(u[i],u[j]),len=Math.hypot(...v);
  ns.push({i,j,v,len,n:v.map(x=>x/len)});
 }
 const n1=ns.find(x=>x.i===0&&x.j===1),n2=ns.find(x=>x.i===2&&x.j===3);
 const cos=Math.abs(dot(n1.n,n2.n));
 near(cos,1/Math.sqrt(364),'two disjoint native pair directions almost orthogonal');
 for(const n of ns){
  const min= q*n.len/4,inputNorm=alpha*n.len;
  near(inputNorm/min,4*alpha/q,'native difference full-rank minimum and norm ratio');
 }
 const axes=[...ns.map(x=>x.n),[1,0,0],[0,1,0],[0,0,1],[1,1,1].map(x=>x/Math.sqrt(3))];
 let count=0;
 for(const axis of axes)for(const r of [0,.001,.01,.1,.25,.5]){
  const relativeLoss=s=>{
   const proj=dot(axis,s.n),parallel=axis.map(x=>x*proj),perp=sub(s.n,parallel),out=parallel.map((x,i)=>x+(1-2*r)*perp[i]);
   return Math.max(0,1-Math.hypot(...out));
  };
  const e1=Math.sqrt(8*alpha/q*relativeLoss(n1)),e2=Math.sqrt(8*alpha/q*relativeLoss(n2));
  const bound=Math.min(1,Math.sqrt((e1*e1+e2*e2)/(1-cos)));
  for(const s of ns){
   const ratio=2*Math.sqrt(r*(1-r))*Math.abs(dot(axis,s.n));
   test(ratio<=bound+TOL,'complement relative distance satisfies two-pair loss bound');
   count++;
  }
  if(axis===axes[0]){
   near(relativeLoss(n1),0,'one-pair dephasing preserves selected trace distance');
   if(r===.5)near(2*Math.sqrt(r*(1-r))*Math.abs(dot(axis,n1.n)),1,'one-pair conservative counterexample leaks full distinction');
  }
 }
 // Central-sector dephasing: all native block states unchanged; env depends only on equal central weights.
 for(const v of u)for(const w of u){
   near(tracesector(v,1),tracesector(w,1),'identical positive-sector mass');
   near(tracesector(v,-1),tracesector(w,-1),'identical negative-sector mass');
 }
 function tracesector(v,s){const R=mSc(mAdd(I,mSc(sig(v),s===1?p:-q)),.25);return R[0][0][0]+R[1][1][0];}
 near(Math.sqrt(16*alpha/(q*(1-cos))*.01),.41818717739501815,'one-percent illustrative upper bound');

 // Two conserved pair distances need not protect remaining pair geometry.
 const normal=cross(n1.n,n2.n),unit=normal.map(x=>x/Math.hypot(...normal));
 for(const s of ns){
  const nz=dot(s.n,unit),ratio=Math.sqrt(1-nz*nz+(beta/alpha)**2*nz*nz);
  if(s===n1||s===n2)near(ratio,1,'two selected required pair distances stay exact');
  else test(ratio<1,'other pair geometry can contract without complementary marginal leakage');
 }
 near(dot(unit,n1.n),0,'normal orthogonal to first pair');
 near(dot(unit,n2.n),0,'normal orthogonal to second pair');

 counts.twoPairComplementBoundControls=count;
}



// Exact two-direction normal form examples: center multiplicity controls
// the independent normal distinction, including a purely joint center record.
{
 const n1=sub(u[0],u[1]),n2=sub(u[2],u[3]),cross0=cross(n1,n2),n=cross0.map(x=>x/Math.hypot(...cross0));
 const plane=v=>v.map((x,i)=>x-dot(v,n)*n[i]);
 const f0=(t,k)=>k===0?1:0, f1=(t,k)=>k===0?1-t:t;
 let count=0;
 for(const t of [0,.01,.1,.25,.5,.75,.99,1]){
  const ratio=(p-q+2*q*t)/(p+q);
  near((Math.abs(p-q*(1-t))+q*t)/(p+q),ratio,'normal retention from two weighted sector states');
  if(t===0)near(ratio,beta/alpha,'minimum single logical register normal contrast');
  if(t===1)near(ratio,1,'orthogonal output central records preserve full normal');
  for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
   const v=sub(u[i],u[j]),vPlane=plane(v),dn=dot(v,n),nr=Math.hypot(...vPlane),input=alpha*Math.hypot(...v)/2;
   const ds=[0,1].reduce((s,k)=>s+Math.sqrt((p*f0(t,k)+q*f1(t,k))**2*nr**2+(p*f0(t,k)-q*f1(t,k))**2*dn**2),0)/4;
   test(ds<=input+TOL,'output trace distance contractive');
   if((i===0&&j===1)||(i===2&&j===3))near(ds,input,'both conserved pair distances exact for every record placement');
   else if(t<1)test(ds<input,'third independent direction not conserved unless center supports orthogonal');
   if(t===1)near(ds,input,'all original geometry retained with orthogonal central output records');
   count++;
  }
 }
 // Bell center encoding: both reductions I/2, joint relative sign is perfect.
 const bp=[Math.SQRT1_2,0,0,Math.SQRT1_2],bm=[Math.SQRT1_2,0,0,-Math.SQRT1_2],
 proj=v=>v.map(x=>v.map(y=>x*y)),Pp=proj(bp),Pm=proj(bm);
 const ptr=(A,which)=>Array.from({length:2},(_,i)=>Array.from({length:2},(_,j)=>[0,1].reduce((sum,k)=>sum+(which===0?A[2*i+k][2*j+k]:A[2*k+i][2*k+j]),0)));
 for(const A of [Pp,Pm])for(const w of [0,1])ptr(A,w).forEach((row,i)=>row.forEach((x,j)=>near(x,i===j?.5:0,'Bell central marginals identical')));
 const J=Pp.map((row,i)=>row.map((x,j)=>x-Pm[i][j]));
 const crossExp=(A,B)=>A.reduce((s,row,i)=>s+row.reduce((a,x,j)=>a+x*B[j][i],0),0);
 near(crossExp(J,Pp),1,'joint central role + perfectly identified');
 near(crossExp(J,Pm),-1,'joint central role - perfectly identified');
 for(const v of u){
  const a=dot(v,n),joint=(p*crossExp(J,Pp)-q*crossExp(J,Pm))*a/2,marg=(p-q)*a/2;
  near(joint,alpha*a,'joint normal signed expectation restores full contribution');
  near(marg,beta*a,'logical marginal retains only small normal contribution');
 }
 counts.twoDirectionNormalFormPlacementControls=count;
}



// Audit: even original centroid preservation on same four-dimensional output
// does not force local spectral radius gap. One extra local invariant would.
{
 const n1=sub(u[0],u[1]),n2=sub(u[2],u[3]),normal=cross(n1,n2),n=normal.map(x=>x/Math.hypot(...normal)),
 purity0=(1+alpha**2+beta**2)/4,gap0=p*p-q*q;
 let checks0=0;
 for(const s of [0,.01,.25,.5,.75,.99,1])for(const v of u){
  const vn=dot(v,n),vp=v.map((x,i)=>x-vn*n[i]),R=[];
  for(const z of [1,-1]){
   const tauP=(1+z*s)/2,tauM=(1-z*s)/2;
   const sPlane=p*tauP+q*tauM,sNorm=p*tauP-q*tauM;
   const spin=vp.map((x,i)=>sPlane*x+sNorm*vn*n[i]),A=mSc(mAdd(I,sig(spin)),.25);
   const cent=mSub(mSc(A,4),I),square=mMul(cent,cent);
   const rr=(alpha+z*beta*s)**2*(1-vn*vn)+(beta+z*alpha*s)**2*vn*vn;
   matrixNear(square,mSc(I,rr),'centered local squared radius');
   const A2=mMul(A,A);
   R.push({rr,purity:A2[0][0][0]+A2[1][1][0]});
  }
  near(R[0].rr-R[1].rr,gap0*s,'local radius gap directly tracks central record distinguishability');
  near(purity0-R[0].purity-R[1].purity,(1-s*s)*(beta*beta*(1-vn*vn)+alpha*alpha*vn*vn)/4,'single-source local purity deficit');
  if(s<1)test(purity0>R[0].purity+R[1].purity,'single source local purity not conserved unless central supports separate');
  else near(purity0,R[0].purity+R[1].purity,'orthogonal center records restore original spectral invariants');
  checks0++;
 }
 near(gap0,.0725,'original R28 squared-radius split');
 // Bell multiplicity realizes s=0 and fixed centroid; both source outputs are
 // reproduced by the preceding block computation with tau+ = tau- = I/2.
 const bplus=[Math.SQRT1_2,0,0,Math.SQRT1_2],bminus=[Math.SQRT1_2,0,0,-Math.SQRT1_2];
 const W=[bplus,bminus];near(dot(W[0],W[1]),0,'Bell isometric center placement');
 for(const v of W){
  near(v[0]**2+v[1]**2,.5,'Bell multiplicity first population');
  near(v[2]**2+v[3]**2,.5,'Bell multiplicity second population');
 }
 counts.localSpectralConservationAuditControls=checks0;
}



// Direct type-compatible path through archived v15.11 select_record/pinch
// and December qutrit consumer's original closure amplitude, with bypass.
{
 const J=[[1,0,0],[0,1,0],[0,0,1]],D=[[0,-6,17],[-6,12,-11],[17,-11,-12]],eps=1/144;
 const add=(A,B)=>A.map((row,i)=>row.map((x,j)=>x+B[i][j])),sc=(A,t)=>A.map(row=>row.map(x=>x*t)),
 mm=(A,B)=>A.map(row=>B[0].map((_,j)=>row.reduce((s,x,k)=>s+x*B[k][j],0))),
 tr=A=>A.reduce((s,row,i)=>s+row[i],0),T=A=>A[0].map((_,j)=>A.map(row=>row[j])),
 proj=v=>J.map((row,i)=>row.map((x,j)=>x-v[i]*v[j]/v.reduce((s,a)=>s+a*a,0))),
 nearM=(A,B,msg)=>A.forEach((row,i)=>row.forEach((v,j)=>near(v,B[i][j],msg)));
 const Ps=[[1,0,0],[1,1,0],[1,1,1]].map(proj),B=mm(mm(mm(Ps[0],Ps[2]),Ps[1]),Ps[0]),E=mm(T(B),B);
 nearM(B,[[0,0,0],[0,.5,-1/3],[0,0,2/3]],'native closure matrix');
 for(const P of Ps){nearM(mm(P,P),P,'archival event projector');near(tr(mm(P,D)),0,'same initial native event probability');}
 near(tr(D),0,'traceless matched difference');
 near(tr(mm(E,D)),0,'exact original closure bypass contrast zero');
 const rho=[add(sc(J,1/3),sc(D,eps)),add(sc(J,1/3),sc(D,-eps))];
 for(const R of rho){
  near(tr(R),1,'normalized original qutrit control');
  test(R.every((r,i)=>r[i]>r.reduce((s,x,j)=>s+(j===i?0:Math.abs(x)),0)),'positive definite by diagonal dominance');
  for(const P of Ps)near(tr(mm(P,R)),2/3,'same initial three event probabilities');
  near(tr(mm(E,R)),29/108,'same original closure absolute weight');
 }
 for(let i=0;i<3;i++){
  const P=Ps[i],Q=add(J,sc(P,-1)),sel=rho.map(R=>mm(mm(P,R),P)),oth=rho.map(R=>mm(mm(Q,R),Q));
  for(const X of sel)near(tr(X),2/3,'same positive branch weights');
  nearM(oth[0],oth[1],'other rank-one branch identical');
  const p1=sel.map(X=>tr(mm(E,X))),p2=sel.map(X=>tr(mm(E,sc(X,3/2)))),p3=sel.map((X,j)=>tr(mm(E,add(X,oth[j]))));
  const coeff=[0,-1/2,11/6][i];
  near(p1[0]-p1[1],2*eps*coeff,'unsubnormalized onward closure contrast');
  near(p2[0]-p2[1],3*eps*coeff,'conditional selected onward closure contrast');
  near(p3[0]-p3[1],2*eps*coeff,'unread all-outcome onward closure contrast');
  if(i===2){near(p2[0]-p2[1],11/288,'chosen native P2 conditional gap');near(p3[0]-p3[1],11/432,'chosen native P2 all-outcome gap');}
 }
 counts.typeCompatibleQutritEventRelayControls=3;
}


 // Complete real-effect accessibility of original qutrit projectors (two-event span).
 {
 const J=[[1,0,0],[0,1,0],[0,0,1]],
 R=[[[0,0,0],[0,1,0],[0,0,1]],[[1,-1,0],[-1,1,0],[0,0,2]],[[2,-1,-1],[-1,2,-1],[-1,-1,2]]],
 mm=(A,B)=>A.map(row=>B[0].map((_,j)=>row.reduce((s,x,k)=>s+x*B[k][j],0))),
 sc=(A,t)=>A.map(r=>r.map(x=>x*t)),T=A=>A[0].map((_,j)=>A.map(r=>r[j])),
 v=A=>[A[0][0],A[1][1],A[2][2],A[0][1],A[0][2],A[1][2]],
 det=A=>A.length===1?A[0][0]:A[0].reduce((s,x,j)=>s+(-1)**j*x*det(A.slice(1).map(r=>r.filter((_,k)=>k!==j))),0),
 tr=A=>A.reduce((s,r,i)=>s+r[i],0),diff=(A,B)=>A.map((r,i)=>r.map((x,j)=>x-B[i][j]));
 const X=mm(mm(R[0],R[1]),R[0]),Y=mm(mm(R[0],R[2]),R[0]);
 near(det([v(J),...R.map(v),v(X),v(Y)]),-1,'exact integer two-event basis determinant');
 // Single-event menu is rank four, adding closure gives rank five.
 const bases=[v(J),...R.map(v)],P=R.map((A,i)=>sc(A,1/(i+1))),B=mm(mm(mm(P[0],P[2]),P[1]),P[0]),E=mm(T(B),B);
 function minors(M){let n=M.length,N=M[0].length,out=[];
 function rec(idx,cols){if(cols.length===n){out.push(det(M.map(r=>cols.map(c=>r[c]))));return;}for(let j=idx;j<N;j++)rec(j+1,[...cols,j]);}
 rec(0,[]);return out;}
 test(minors(bases).some(x=>x!==0),'single-event effect span rank four');
 test(minors([...bases,v(sc(E,36))]).some(x=>x!==0),'closure adds fifth independent real effect');
 const D=[[0,-6,17],[-6,12,-11],[17,-11,-12]];
 near(tr(mm(sc(X,.5),D))/72,-1/12,'P0 then P1 absolute matched-state gap');
 near(tr(mm(sc(Y,1/3),D))/72,11/108,'P0 then P2 absolute matched-state gap');
 // Any word of real Kraus/projector operators has real symmetric effect.
 const F=[[0,0,0],[0,0,1],[0,-1,0]],ops=[...P,...P.map(A=>diff(J,A)),B];
 let words=0;function visit(W,depth){const E=mm(T(W),W);
 near(tr(mm(E,F)),0,'imaginary Hermitian difference invisible to each real word');
 if(depth===4)return;for(const A of ops){words++;visit(mm(A,W),depth+1);}}
 visit(J,0);
 // Canonical real lift direct inverse, no hidden real direction.
 for(const [a,b,d] of [[.19,-.07,.31],[.1,.2,.6],[.3,0,.5],[.18,.11,.25]]){
 const L=[[1-a-d,0,0],[0,a,b],[0,b,d]],s=P.map(A=>tr(mm(A,L)));
 near(s[0],a+d,'canonical trace');near(2*s[1]-1,d,'canonical d recovered');
 near(1-1.5*s[2],b,'canonical real coherence recovered');
 near(s[0]-(2*s[1]-1),a,'canonical a recovered');}
 counts.nativeQutritEffectClosureWordControls=words;
 }


 // Existing complex weak ray plus unchanged real qutrit consumer.
 {
 const J=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>C(+(i===j)))),conj=A=>A.map(r=>r.map(([x,y])=>C(x,-y))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),traceReal=A=>tr(A)[0],
 Q=v=>{let n=v.reduce((s,[x,y])=>s+x*x+y*y,0);return v.map(x=>v.map(([y,z])=>sc(mul(x,C(y,-z)),1/n)))},
 F=J.map((r,i)=>r.map((_,j)=>C(0,i===1&&j===2?1:i===2&&j===1?-1:0))),
 plus=mAdd(mSc(J,1/3),mSc(F,1/12)),minus=conj(plus),
 P=[[1,0,0],[1,1,0],[1,1,1]].map(v=>mSub(J,Q(v.map(x=>C(x))))),
 B=mMul(mMul(mMul(P[0],P[2]),P[1]),P[0]),E=mMul(dag(B),B),
 ray=Q([C(),C(1),C(0,-1)]),bb=Math.sqrt(.5),aa=Math.sqrt(2),
 weak=(rho,q)=>{let K=mAdd(mSc(J,bb),mSc(q,aa-bb)),X=mMul(mMul(K,rho),dag(K)),z=traceReal(X);return {z,X,r:mSc(X,1/z)}},
 read=(rho,e)=>traceReal(mMul(e,rho));
 const a=weak(plus,ray),b=weak(minus,ray);
 near(a.z,9/8,'complex ray density plus');near(b.z,7/8,'complex ray density minus');
 near(a.X[0][0][0],1/6,'fixed anchor weight plus');near(b.X[0][0][0],1/6,'fixed anchor weight minus');
 near(read(a.r,P[0]),23/27,'real consumer plus');near(read(b.r,P[0]),17/21,'real consumer minus');
 near(read(a.r,P[0])-read(b.r,P[0]),8/189,'normalized original real effect gap');
 near(read(a.r,E)-read(b.r,E),29/1701,'normalized original closure gap');
 near(read(a.X,E)-read(b.X,E),29/288,'joint original closure density contrast');
 let effects=[J,...P,E,mMul(mMul(P[0],P[1]),P[0]),mMul(mMul(P[0],P[2]),P[0])];
 let rays=[ray,conj(ray),Q([C(1),C(1,2),C(-2,1)]),Q([C(1,-1),C(2),C(1,1)]),Q([C(1),C(),C()])];
 let n=0;
 function visit(r,s,z,w,depth){
  near(z,w,'paired cumulative likelihood identical');
  for(let i=0;i<3;i++)for(let j=0;j<3;j++){near(r[i][j][0],s[i][j][0],'paired real components');near(r[i][j][1],-s[i][j][1],'paired imaginary components');}
  for(const e of effects)near(z*read(r,e),w*read(s,e),'paired joint scalar and real read density');
  if(depth===3)return;for(const q of rays){const A=weak(r,q),B=weak(s,conj(q));near(A.z,B.z,'paired individual branch likelihoods');n++;visit(A.r,B.r,z*A.z,w*B.z,depth+1);}
 }
 visit(plus,minus,1,1,0);
 for(const e of effects){near(read(a.X,e)+read(weak(plus,conj(ray)).X,e),read(b.X,e)+read(weak(minus,conj(ray)).X,e),'conjugate bin exact cancellation');}
 counts.weakQutritConjugateHistoryControls=n;
 }

 // Exact archived projector loop itself produces oriented spectral-ray candidates;
 // same-carrier closure state from maximally mixed pin supplies the test input.
 {
 const J=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>C(+(i===j)))),
 vec=[[1,0,0],[1,1,0],[1,1,1]].map(v=>v.map(x=>x/Math.hypot(...v))),
 outer=(v,w)=>v.map(x=>w.map(y=>C(x*y))),P=vec.map(v=>mSub(J,outer(v,v))),
 rotation=(v,w)=>{const A=mSub(outer(w,v),outer(v,w));return mAdd(mAdd(J,A),mSc(mMul(A,A),1/(1+dot(v,w))));},
 H=mMul(mMul(rotation(vec[2],vec[0]),rotation(vec[1],vec[2])),rotation(vec[0],vec[1])),
 O=mSc(mSub(H,dag(H)).map(r=>r.map(x=>mul(x,C(0,-1)))),1/(2*Math.sin(Math.PI/12))),
 F=J.map((r,i)=>r.map((_,j)=>C(0,i===1&&j===2?1:i===2&&j===1?-1:0))),
 near3=(A,B,s)=>A.forEach((r,i)=>r.forEach((x,j)=>x.forEach((e,k)=>near(e,B[i][j][k],s)))),
 tr=A=>A.reduce((s,r,i)=>s+r[i][0],0),
 prob=(R,E)=>tr(mMul(R,E)),
 conj=A=>A.map(r=>r.map(([x,y])=>C(x,-y)));
 near3(O,F,'archived loop orientation is exactly imaginary direction');
 near3(mMul(O,O),P[0],'orientation square equals active support');
 const Qp=mSc(mAdd(mMul(O,O),O),.5),Qm=mSc(mSub(mMul(O,O),O),.5);
 near3(mMul(Qp,Qp),Qp,'positive holonomy spectral ray');
 near3(mMul(Qm,Qm),Qm,'negative holonomy spectral ray');
 near3(conj(Qp),Qm,'reversed holonomy ray');
 near3(mAdd(Qp,Qm),P[0],'no outside ray supplied');
 const B=mMul(mMul(mMul(P[0],P[2]),P[1]),P[0]),E=mMul(dag(B),B),X=mSc(mMul(B,dag(B)),1/3),z0=tr(X),R=mSc(X,1/z0);
 near(z0,29/108,'actual branch from mixed pin');
 near3(R,[[C(),C(),C()],[C(),C(13/29),C(-8/29)],[C(),C(-8/29),C(16/29)]],'actual original closure normalized state');
 const weak=(r,q)=>{const K=mSc(mAdd(J,q),1/Math.sqrt(2)),X=mMul(mMul(K,r),dag(K)),z=tr(X);return {z,X,r:mSc(X,1/z)}};
 let a=weak(R,Qp),b=weak(R,Qm);
 near(a.z,5/4,'same prepared plus weak density');near(b.z,5/4,'same prepared minus weak density');
 near3(a.r,conj(b.r),'conjugate generated outputs');
 near(prob(a.r,E),prob(b.r,E),'real closure bypass zero');
 const aa=weak(a.r,Qp),ba=weak(b.r,Qp),ab=weak(a.r,Qm),bb=weak(b.r,Qm);
 near(aa.z,17/10,'same positive reference after plus');near(ba.z,4/5,'same positive reference after minus');
 near(prob(aa.r,E)-prob(ba.r,E),-225/3944,'conditional real closure gap with historical reference');
 near(prob(aa.X,E)-prob(ba.X,E),29/80,'absolute joint branch density gap with historic reference');
 near(prob(ab.r,E)-prob(bb.r,E),225/3944,'reverse reference flips conditional contrast');
 near(prob(ab.X,E)-prob(bb.X,E),-29/80,'reverse reference flips joint density contrast');
 const pin=(r)=>mAdd(mAdd(mMul(mMul(Qp,r),Qp),mMul(mMul(Qm,r),Qm)),mMul(mMul(mSub(J,P[0]),r),mSub(J,P[0])));
 near3(pin(R),mSc(P[0],.5),'original nonselective spectral descent loses real anisotropy');
 const pi=weak(pin(R),Qp),mi=weak(pin(R),Qm);
 near(prob(weak(pi.r,Qp).r,E)-prob(weak(mi.r,Qp).r,E),0,'nonselective descent removes conditional downstream contrast');
 counts.holonomyGeneratedRayControls=1;
 }


 // Native closure orientations have overlapping (indeed identical) supports.
 {
 const M=[[.5,-1/3],[0,2/3]],T=A=>A[0].map((_,j)=>A.map(r=>r[j])),
 mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0))),
 sc=(A,t)=>A.map(r=>r.map(x=>x*t)),tr=A=>A.reduce((s,r,i)=>s+r[i],0),
 diff=(A,B)=>A.map((r,i)=>r.map((x,j)=>x-B[i][j])),det=A=>A[0][0]*A[1][1]-A[0][1]*A[1][0],
 G=mm(M,T(M)),K=mm(T(M),M),X=sc(G,1/3),Y=sc(K,1/3);
 near(tr(X),29/108,'forward closure weight');near(tr(Y),29/108,'reverse closure weight');
 near(det(X),1/81,'forward full-rank active output');near(det(Y),1/81,'reverse full-rank active output');
 const D=diff(X,Y);
 near(D[0][0],1/27,'canonical orientation difference diagonal');near(D[0][1],-1/54,'canonical orientation difference real cross');
 const dist=Math.sqrt(D[0][0]**2+D[0][1]**2);near(dist,Math.sqrt(5)/54,'canonical single-copy trace distance');
 const R=sc(X,1/tr(X)),S=sc(Y,1/tr(Y)),Delta=diff(R,S);
 near(Math.sqrt(Delta[0][0]**2+Delta[0][1]**2),2*Math.sqrt(5)/29,'selected branch trace distance');
 const E1=[[.5,0],[0,1]],E2=[[2/3,-1/3],[-1/3,2/3]];
 near(tr(mm(E1,D)),-1/54,'original P1 canonical contrast');near(tr(mm(E2,D)),1/81,'original P2 canonical contrast');
 near(tr(mm(E1,Delta)),-2/29,'original P1 selected contrast');near(tr(mm(E2,Delta)),4/87,'original P2 selected contrast');
 const gamma=4/9;
 for(let k=0;k<5;k++){const n=11+24*k,m=n+2,a=gamma**n,b=gamma**m;
 test(a>b&&b>0&&a<1,'both reverse residues have same nonzero supports');
 test(Math.sin(-n*Math.PI/12)<0&&Math.sin(-m*Math.PI/12)>0,'opposite cumulative holonomy orientation');
 near((a-b)/a,65/81,'relative reverse branch distance coefficient');
 near((a-b)/(gamma**n),1-gamma**2,'anchor read saturates reverse-history trace distance');
 }
 near((4/9)**11*65/81,0.00010725576344807477,'opposite residue first pair exact probability gap');
 counts.orientationDecoderSupportPairs=6;
 }


 // Original stopped writer, reverse order matched by actual failure label.
 {
 const I=[[1,0,0],[0,1,0],[0,0,1]],J=[[0,0],[1,0],[0,1]],P=[[1,0,0],[1,1,0],[1,1,1]].map(v=>I.map((r,i)=>r.map((x,j)=>x-v[i]*v[j]/v.reduce((s,q)=>s+q*q,0)))),
 sub=(A,B)=>A.map((r,i)=>r.map((x,j)=>x-B[i][j])),Q=P.map(A=>sub(I,A)),
 mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0))),T=A=>A[0].map((_,j)=>A.map(r=>r[j])),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((x,j)=>near(x,B[i][j],msg))),norm2=A=>A.flat().reduce((s,x)=>s+x*x,0),dprod=(a,b)=>a.flat().reduce((s,x,j)=>s+x*b.flat()[j],0),
 det=A=>A.length===1?A[0][0]:A[0].reduce((s,x,j)=>s+(-1)**j*x*det(A.slice(1).map(r=>r.filter((_,k)=>k!==j))),0);
 const Bp=mm(mm(mm(P[0],P[2]),P[1]),J),Bm=mm(mm(mm(P[0],P[1]),P[2]),J),
 Fp=[mm(Q[1],J),mm(mm(Q[2],P[1]),J),mm(mm(mm(Q[0],P[2]),P[1]),J)].flat(),
 Fm=[mm(mm(Q[1],P[2]),J),mm(Q[2],J),mm(mm(mm(Q[0],P[1]),P[2]),J)].flat(),
 L=[[1/3,-2/3],[1,1]],Vp=[...Bp,...Fp],Vm=[...Bm,...Fm];
 near(det(L),1,'invertible path change on full raw loss support');
 nearM(Fm,mm(Fp,L),'reversed loss same support identity');
 nearM(mm(T(Vp),Vp),[[1,0],[0,1]],'forward stopped writer isometry');nearM(mm(T(Vm),Vm),[[1,0],[0,1]],'reverse stopped writer isometry');
 const G=mm(T(Vp),Vm);nearM(G,[[2/3,-1/3],[1/9,7/9]],'full coherent cross overlap');
 nearM(mm(T(G),G),[[37/81,-11/81],[-11/81,58/81]],'coherent principal angle Gram');
 near(1-norm2(G)/2,67/162,'exact positive reverse herald outside original forward joint support');
 test((95+5*Math.sqrt(37))/162<1,'two complete stopped supports have no intersection');
 for(const W of [Vp,Vm]){
 const blocks=Array.from({length:4},(_,i)=>W.slice(3*i,3*i+3)),gp=blocks.map(A=>blocks.map(B=>36*dprod(A,B))),integer=gp.map(r=>r.map(Math.round));
 nearM(gp,integer,'integer pointer Gram entries');
 near(det(integer),W===Vp?28512:24624,'pointer marginal full rank integer determinant');
 const probs=[0,1,2,3].map(k=>integer.reduce((s,r,i)=>s+r.reduce((t,x,j)=>t+x*Math.cos((j-i)*k*Math.PI/2),0),0)/288);
 const expected=W===Vp?[1/4,41/144,13/72,41/144]:[1/4,29/144,25/72,29/144];
 probs.forEach((v,i)=>near(v,expected[i],'original generic Fourier helper four-label probabilities'));
 }
 counts.stoppedOrientationCustodyControls=2;
 }


 // Use exact existing Fourier helper and old receiver's original K1=Q1 P0.
 {
 const vp=[[[0,0],[3,-2],[0,4]],[[3,0],[3,0],[0,0]],[[0,2],[0,2],[0,2]],[[-3,-2],[0,0],[0,0]]],
 vm=[[[0,0],[3,0],[-2,4]],[[1,-2],[1,-2],[0,0]],[[2,2],[2,2],[2,2]],[[-3,0],[0,0],[0,0]]],
 phase=[[1,0],[0,-1],[-1,0],[0,1]],
 norm=A=>A.flat(2).reduce((s,x)=>s+x*x,0),
 amp=(V,k,ids=[0,1,2,3])=>V[0].map((r,i)=>r.map((_,j)=>[0,1].map(c=>ids.reduce((s,m)=>s+V[m][i][j]*phase[(k*m)%4][c],0)))),
 P0=[[0,0,0],[0,1,0],[0,0,1]],Q1=[[.5,.5,0],[.5,.5,0],[0,0,0]],P1=[[.5,-.5,0],[-.5,.5,0],[0,0,1]],Q0=[[1,0,0],[0,0,0],[0,0,0]],
 mult=(A,B)=>A.map(r=>B[0].map((_,j)=>[0,1].map(c=>r.reduce((s,x,k)=>s+x*B[k][j][c],0)))),
 read=Z=>mult(Q1,mult(P0,Z)),back=Z=>mult(Q0,mult(P1,Z)),
 prob=Z=>norm(Z)/288;
 let values=[];
 for(const V of [vp,vm]){
  const joint=[0,1,2,3].map(k=>prob(read(amp(V,k)))),expected=V===vp?[1/16,17/288,0,17/288]:[1/16,5/288,1/18,5/288];
  joint.forEach((v,i)=>near(v,expected[i],'original Fourier+K1 joint distribution'));
  near(joint.reduce((s,x)=>s+x,0),V===vp?13/72:11/72,'forgetting Fourier label retains only statistical contrast');
  const deph=prob(read(amp(V,2,[0])))+prob(read(amp(V,2,[1,2,3])));
  near(deph,13/288,'survivor loss dephasing removes exact gap');
  near(prob(back(amp(V,2))),V===vp?1/72:0,'two existing reverse diagnostic projectors');
  near(prob(amp(V,2)),V===vp?13/72:25/72,'alternating Fourier weight');
  values.push(joint[2]);
 }
 near(values[1]/(25/72),4/25,'reverse conditional K1 probability');
 const z=read(amp(vm,2));
 for(const [i,j] of [[0,0],[0,1],[1,0],[1,1]]){
  const entry=z.reduce((s,r)=>s+r[i][0]*r[j][0]+r[i][1]*r[j][1],0)/144;
  near(entry,1/18,'rank-one logical conclusive effect');
 }
 near(norm(read(amp(vp,2))),0,'zero forward operator on all inputs');
 counts.nativeFourierStoppedOrientationControls=8;
 }


 // Original writer phase_gauge applied to the §48 exact conclusive read.
 {
 const plus=[[3,-2],[3,0],[0,2]],minus=[[3,0],[1,-2],[2,2]],phase=x=>C(Math.cos(x),Math.sin(x)),
 prob=(rows,a,b,k=2)=>{const ds=[C(1),phase(a),phase(b)];let r=[0,1].map(j=>rows.reduce((s,row,i)=>add(s,sc(mul(ds[i],phase(-k*i*Math.PI/2)),row[j])),C()));return r.reduce((s,x)=>s+x[0]**2+x[1]**2,0)/576;};
 for(let j=0;j<24;j++)for(let k=0;k<24;k++){
  let a=j*Math.PI/12,b=k*Math.PI/12,A=Math.cos(a),B=Math.cos(b),C0=Math.cos(b-a),f=prob(plus,a,b),r=prob(minus,a,b);
  near(f,(26-18*A-8*B)/576,'exact forward phase-dependent probability');
  near(r,(22-6*A+12*B+4*C0)/576,'exact reverse phase-dependent probability');
  near(r-f,(-1+3*A+5*B+C0)/144,'exact common-phase contrast');
  near([0,1,2,3].reduce((s,l)=>s+prob(plus,a,b,l),0),13/72,'unread Fourier invariant forward');
  near([0,1,2,3].reduce((s,l)=>s+prob(minus,a,b,l),0),11/72,'unread Fourier invariant reverse');
 }
 near(prob(plus,Math.PI/2,Math.PI/2),13/288,'coherent common loss phase counterexample forward');
 near(prob(minus,Math.PI/2,Math.PI/2),13/288,'coherent common loss phase counterexample reverse');
 for(let j=0;j<2;j++){
  near(plus[0][j]-plus[1][j]+plus[2][j],0,'forward K1 pointer null relation');
  near(minus[0][j]-minus[1][j]-minus[2][j],0,'reverse K1 pointer null relation');
 }
 const L=[[1/3,0],[1,1]], // exact relation under pointer sign flip computed below directly
 A=plus.map(r=>r.slice()),B=minus.map((r,i)=>r.map(x=>i===2?-x:x));
 // The two rank-two ranges coincide after flipping third pointer coordinate.
 // Solve from rows 1 and 2: A1 * X = B1, A2 * X = B2.
 const X=[[1/3,-2/3],[-1,-1]];
 near(X[0][0]*X[1][1]-X[0][1]*X[1][0],-1,'invertible K1 postselected range relation');
 for(let i=0;i<3;i++)for(let j=0;j<2;j++)near(A[i].reduce((s,x,k)=>s+x*X[k][j],0),B[i][j],'gauge-flipped pointer support equality');
 counts.writerGaugePhaseGridControls=576;
 }


 // Two successive stopped records on the same carrier, common fixed forward continuation.
 {
 const vp=[[[0,0],[3,-2],[0,4]],[[3,0],[3,0],[0,0]],[[0,2],[0,2],[0,2]],[[-3,-2],[0,0],[0,0]]],
 vm=[[[0,0],[3,0],[-2,4]],[[1,-2],[1,-2],[0,0]],[[2,2],[2,2],[2,2]],[[-3,0],[0,0],[0,0]]],
 mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0))),
 P0=[[0,0,0],[0,1,0],[0,0,1]],P1=[[1,-1,0],[-1,1,0],[0,0,2]],Q2=[[1,1,1],[1,1,1],[1,1,1]],K2=mm(mm(Q2,P1),P0),
 norm=A=>A.flat().reduce((s,x)=>s+x*x,0),prod=(A,B)=>A.flat().reduce((s,x,i)=>s+x*B.flat()[i],0),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((x,j)=>near(x,B[i][j],msg))),
 A=(V)=>mm(K2,mm(vp[2],V[0].slice(1))),B=(V)=>mm(K2,mm(vp[0],V[2].slice(1))),
 af=A(vp),bf=B(vp),ar=A(vm),br=B(vm),den=4*216**2;
 nearM(af,[[0,16],[0,16],[0,16]],'old K2 first label path forward');
 nearM(bf,af,'mirrored forward record path exactly equal');
 nearM(ar,[[-8,16],[-8,16],[-8,16]],'old K2 first label path reverse');
 nearM(br,[[16,16],[16,16],[16,16]],'old K2 mirrored reverse path');
 near((norm(ar)+norm(br)-2*prod(ar,br))/den,1/108,'reverse conclusive gauge-insensitive case');
 near((norm(ar)+norm(br)+2*prod(ar,br))/den,17/972,'reverse phase mismatch upper bound');
 near((norm(af)+norm(bf))/den,2/243,'remove exchange coherence forward');
 near((norm(ar)+norm(br))/den,13/972,'remove exchange coherence reverse');
 for(let j=0;j<72;j++){
  const d=j*Math.PI/36,c=Math.cos(d);
  const f=(norm(af)+norm(bf)-2*c*prod(af,bf))/den,r=(norm(ar)+norm(br)-2*c*prod(ar,br))/den;
  near(f,2*(1-c)/243,'forward phase drift exact rule');
  near(r,(13-4*c)/972,'reverse arbitrary phase drift exact rule');
  test(r>=1/108-1e-13,'reverse joint witness uniformly positive');
 }
 // Shared arbitrary individual phases cancel because two histories have the same label multiset.
 for(let j=0;j<24;j++)for(let k=0;k<24;k++){
  let d0=C(Math.cos(j*Math.PI/12),Math.sin(j*Math.PI/12)),d2=C(Math.cos(k*Math.PI/12),Math.sin(k*Math.PI/12)),p=mul(d0,d2),q=mul(d2,d0);
  near(p[0],q[0],'same absolute phase products real');near(p[1],q[1],'same absolute phase products imaginary');
  near((p[0]**2+p[1]**2)/108,1/108,'reverse contrast unchanged by common gauge');
 }
 counts.sameCarrierExchangePhaseControls=576;
 }


 // Terminal old K2 intrinsically narrows the two full stopped records to two binary records.
 {
 const vp=[[[0,0],[3,-2],[0,4]],[[3,0],[3,0],[0,0]],[[0,2],[0,2],[0,2]],[[-3,-2],[0,0],[0,0]]],
 vm=[[[0,0],[3,0],[-2,4]],[[1,-2],[1,-2],[0,0]],[[2,2],[2,2],[2,2]],[[-3,0],[0,0],[0,0]]],
 mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0))),P0=[[0,0,0],[0,1,0],[0,0,1]],P1=[[1,-1,0],[-1,1,0],[0,0,2]],Q2=[[1,1,1],[1,1,1],[1,1,1]],K2=mm(mm(Q2,P1),P0),
 gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b),
 rank=A=>{let X=A.map(r=>r.map(BigInt)),z=0;for(let c=0;c<X[0].length&&z<X.length;c++){let k=X.findIndex((r,i)=>i>=z&&r[c]!==0n);if(k<0)continue;[X[z],X[k]]=[X[k],X[z]];for(let i=z+1;i<X.length;i++)if(X[i][c]!==0n){let a=X[z][c],b=X[i][c];X[i]=X[i].map((v,j)=>v*a-X[z][j]*b);let g=X[i].reduce((s,x)=>gcd(s,x),0n);if(g!==0n)X[i]=X[i].map(x=>x/g);}z++;}return z;},
 U=V=>V.flatMap(A=>vp.map(B=>mm(B,A.slice(1)))),F=U(vp),R=U(vm),flat=A=>A.map(M=>M.flat()),joint=(F,R)=>F.map((x,i)=>[...x.flat(),...R[i].flat()]),
 X=joint(F,R),f=F.map(A=>mm(K2,A)),r=R.map(A=>mm(K2,A)),Y=joint(f,r);
 near(rank(flat(F)),5,'exact forward full pointer rank');near(rank(flat(R)),6,'exact reversed full pointer rank');near(rank(X),9,'exact common intact pointer rank');
 near(rank(flat(f)),1,'forward selected record rank');near(rank(flat(r)),2,'reverse selected record rank');near(rank(Y),2,'common selected record rank');
 const orbit=A=>{let s=0;for(let i=0;i<4;i++)for(let j=i;j<4;j++)s+=rank(i===j?[A[4*i+j]]:[A[4*i+j],A[4*j+i]]);return s;};
 near(orbit(X),11,'unselected common phase gauge pointer orbit dimension');near(orbit(Y),4,'selected common phase gauge pointer orbit dimension');
 const v=[2,1],u=[-1,1];
 let n=0;for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  const idx=4*i+j,ii=i===0?0:i===2?1:-1,jj=j===0?0:j===2?1:-1;
  const a=ii<0||jj<0?0:8*v[ii]*v[jj],b=ii<0||jj<0?0:8*u[ii]*v[jj];
  for(let k=0;k<3;k++){near(f[idx][k][0],0,'forward first-input zero');near(f[idx][k][1],a,'factorized two binary record forward');near(r[idx][k][0],b,'factorized reverse first input');near(r[idx][k][1],a,'factorized reverse second input');}
  if(ii>=0&&jj>=0)n++;
 }
 near(n,4,'only four histories survive terminal K2');
 const norm2=A=>A.flat(2).reduce((s,x)=>s+x*x,0);
 near(norm2(f)/2/216**2,25/486,'unresolved terminal K2 forward weight');
 near(norm2(r)/2/216**2,35/486,'unresolved terminal K2 reverse weight');
 near((2/7)*(1-1/10)/2,9/70,'conditional reverse antisymmetric port');
 near(35/486*9/70,1/108,'unconditional same prior certificate');
 counts.intrinsicBinaryRecordSupportControls=16;
 }


 // Online alternatives: permanent dark paths, complete abort accounting, existing early K2 herald.
 {
 const vp=[[[0,0],[3,-2],[0,4]],[[3,0],[3,0],[0,0]],[[0,2],[0,2],[0,2]],[[-3,-2],[0,0],[0,0]]],
 vm=[[[0,0],[3,0],[-2,4]],[[1,-2],[1,-2],[0,0]],[[2,2],[2,2],[2,2]],[[-3,0],[0,0],[0,0]]],
 mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0))),
 norm=A=>A.flat(2).reduce((s,x)=>s+x*x,0),
 P0=[[0,0,0],[0,1,0],[0,0,1]],Q0=[[1,0,0],[0,0,0],[0,0,0]],
 P1=[[1,-1,0],[-1,1,0],[0,0,2]],Q2=[[1,1,1],[1,1,1],[1,1,1]],K=mm(mm(Q2,P1),P0),
 M=(A,s)=>A.map(r=>r.map(x=>x*s)),nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((x,j)=>near(x,B[i][j],msg))),
 B3=vp.map(A=>A.map(r=>[0,...r]));
 for(const A of [Q0,...B3]){near(A[2][0],0,'dark anchor stays dark');near(A[2][1],0,'dark active axis stays dark under forward full stopped instrument');}
 for(const V of [vp,vm]){
  for(const i of [1,3])near(norm(mm(K,V[i])),0,'first dark loss cannot fire early or later K2');
  let L=0, E=0, S=0;for(const i of [0,2]){L+=norm(V[i]);E+=norm(V[i].slice(1));for(const j of [0,2])S+=norm(mm(vp[j],V[i].slice(1)));}
  const values=[(72-L)/72,(L-E)/72,(36*E-S)/2592,S/2592],
  expect=V===vp?[31/72,1/18,491/2592,841/2592]:[19/72,1/9,595/2592,1025/2592];
  values.forEach((x,i)=>near(x,expect[i],'online coarse abort and retained weights'));
  near(values.reduce((s,x)=>s+x,0),1,'complete rejection and live accounting');
  let Eprob=0,Tbefore=0,Tafter=0;
  for(const A of V){
   Eprob+=norm(mm(K,A));
   for(const B of vp){
    let orig=mm(K,mm(B,A.slice(1))),early=mm(K,mm(B,mm(K,A).slice(1)));
    nearM(early,M(orig,2),'scaled integer early K2 factor');
    Tbefore+=norm(orig);Tafter+=norm(early);
   }
  }
  near(Eprob/(2*36**2),V===vp?5/54:7/54,'original early K2 occurrence probability');
  near(Tbefore/(2*216**2),V===vp?25/486:35/486,'original terminal weight');
  near(Tafter/(2*1296**2),V===vp?25/4374:35/4374,'early-herald new terminal weight');
 }
 near((1/108)/9,1/972,'early K2 route exact conclusive joint probability');
 counts.onlineDarkRecordControls=2;
 }


 // Capacity of complete coherent record including second-entry abort, not selected history only.
 {
 const vp=[[[0,0],[3,-2],[0,4]],[[3,0],[3,0],[0,0]],[[0,2],[0,2],[0,2]],[[-3,-2],[0,0],[0,0]]],
 vm=[[[0,0],[3,0],[-2,4]],[[1,-2],[1,-2],[0,0]],[[2,2],[2,2],[2,2]],[[-3,0],[0,0],[0,0]]],
 mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0))),T=A=>A[0].map((_,j)=>A.map(r=>r[j])),
 W=[...vp.map(A=>A.map(r=>[0,...r])),[[6,0,0],[0,0,0],[0,0,0]]],chain=V=>V.flatMap(A=>W.map(B=>mm(B,A))),F=chain(vp),R=chain(vm),
 gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b),
 rank=A=>{if(!A.length)return 0;let X=A.map(r=>r.map(BigInt)),z=0;for(let c=0;c<X[0].length&&z<X.length;c++){let k=X.findIndex((r,i)=>i>=z&&r[c]!==0n);if(k<0)continue;[X[z],X[k]]=[X[k],X[z]];for(let i=z+1;i<X.length;i++)if(X[i][c]!==0n){let a=X[z][c],b=X[i][c];X[i]=X[i].map((v,j)=>v*a-X[z][j]*b);let g=X[i].reduce((s,x)=>gcd(s,x),0n);if(g!==0n)X[i]=X[i].map(x=>x/g);}z++;}return z;},
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((x,j)=>near(x,B[i][j],msg))),
 rows=(ids,sector=[0,1,2])=>ids.flatMap(t=>sector.map(i=>[...F[t][i],...R[t][i]]));
 const Wflat=W.flat();
 nearM(mm(T(Wflat),Wflat),[[36,0,0],[0,36,0],[0,0,36]],'complete second writer isometry including entry abort');
 for(let V of [F,R])nearM(mm(T(V.flat()),V.flat()),[[1296,0],[0,1296]],'complete two-writer isometry');
 const all=Array.from({length:20},(_,i)=>i);
 near(rank(rows(all)),4,'fixed phase common joint span');
 near(rank(rows(all,[0,1])),4,'fixed phase common dark projected span');
 near(rank(rows(all,[2])),2,'fixed phase common bright projected span');
 const expect=[[13,12,4,10],[13,12,4,10],[14,13,4,10],[13,12,4,11],[15,14,4,13],[12,11,4,10]];
 for(let tie=0;tie<6;tie++){
  let groups=new Map();
  for(let i=0;i<4;i++)for(let j=0;j<5;j++){if(tie===5&&j===4)continue;let m=j===4?tie:j,k=i<m?i+','+m:m+','+i,a=groups.get(k)||[];a.push(5*i+j);groups.set(k,a);}
  let common=0,dark=0,bright=0,pointer=0;
  for(let ids of groups.values()){
   let a=rank(rows(ids)),d=rank(rows(ids,[0,1])),b=rank(rows(ids,[2]));
   common+=a;dark+=d;bright+=b;pointer+=Math.max(Math.ceil(d/2),b);
  }
  [common,dark,bright,pointer].forEach((x,i)=>near(x,expect[tie][i],'exact phase-sector ranks and pointer capacity'));
  if(tie<5)test(common>12,'complete branch orbit cannot fit original total Hilbert dimension 12');
 }
 counts.completeRejectionCapacityControls=6;
 }


 // Shared-family Julia embedding and exact phase-class capacity, no calibrated absolute phase.
 {
 const vp=[[[0,0],[3,-2],[0,4]],[[3,0],[3,0],[0,0]],[[0,2],[0,2],[0,2]],[[-3,-2],[0,0],[0,0]]],
 vm=[[[0,0],[3,0],[-2,4]],[[1,-2],[1,-2],[0,0]],[[2,2],[2,2],[2,2]],[[-3,0],[0,0],[0,0]]],
 realI=[[1,0,0],[0,1,0],[0,0,1]],realP=[[1,0,0],[1,1,0],[1,1,1]].map(v=>realI.map((r,i)=>r.map((x,j)=>x-v[i]*v[j]/v.reduce((s,x)=>s+x*x,0)))),
 Q=realP.map(A=>A.map((r,i)=>r.map((x,j)=>realI[i][j]-x))),
 mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0))),
 cm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>add(s,sc(B[k][j],x)),C()))),
 cadd=(A,B)=>A.map((r,i)=>r.map((x,j)=>add(x,B[i][j]))),cp=(A,z)=>A.map(r=>r.map(x=>mul(x,z))),
 make=(A)=>A.map(r=>r.map(x=>C(x))),zero=(n)=>Array.from({length:3},()=>Array.from({length:n},()=>C())),
 J=[[0,0],[1,0],[0,1]],blocks=(n,A)=>[make(A),...Array.from({length:n-1},()=>zero(A[0].length))],
 step=(B,p,j,z)=>{let r=B.slice(),q=Q[p],P=realP[p];r[0]=cadd(cm(P,B[0]),cp(cm(q,B[j]),C(z[0],-z[1])));r[j]=cadd(cp(cm(q,B[0]),z),cp(cm(P,B[j]),C(-1)));return r;},
 near3=(A,B,msg)=>A.forEach((r,i)=>r.forEach((x,j)=>x.forEach((v,k)=>near(v,B[i][j][k],msg)))),
 W=[...vp.map(A=>A.map(r=>[0,...r])),[[6,0,0],[0,0,0],[0,0,0]]];
 for(let k=0;k<24;k++){
  const z=C(Math.cos(k*Math.PI/12),Math.sin(k*Math.PI/12));
  for(const V of [vp,vm]){
   let B=blocks(4,J);
   for(let p of (V===vp?[1,2,0]:[2,1,0]))B=step(B,p,p===0?3:p,z);
   for(let j=0;j<4;j++)near3(B[j],cp(make(V[j]),j===0?C(1/6):sc(z,1/6)),'original embedded Julia stopped record common failure phase');
  }
  let B=blocks(5,realI);for(let [p,j] of [[0,4],[1,1],[2,2],[0,3]])B=step(B,p,j,z);
  for(let j=0;j<5;j++)near3(B[j],cp(make(W[j]),j===0?C(1/6):sc(z,1/6)),'complete second entry-abort Julia phase relation');
 }
 const chain=V=>V.flatMap(A=>W.map(B=>mm(B,A))),F=chain(vp),R=chain(vm),rows=(ids,sector=[0,1,2])=>ids.flatMap(t=>sector.map(i=>[...F[t][i],...R[t][i]])),
 gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b),
 rank=A=>{if(!A.length)return 0;let X=A.map(r=>r.map(BigInt)),z=0;for(let c=0;c<X[0].length&&z<X.length;c++){let k=X.findIndex((r,i)=>i>=z&&r[c]!==0n);if(k<0)continue;[X[z],X[k]]=[X[k],X[z]];for(let i=z+1;i<X.length;i++)if(X[i][c]!==0n){let a=X[z][c],b=X[i][c];X[i]=X[i].map((v,j)=>v*a-X[z][j]*b);let g=X[i].reduce((s,x)=>gcd(s,x),0n);if(g!==0n)X[i]=X[i].map(x=>x/g);}z++;}return z;};
 for(let c=0;c<3;c++){
  let ids=[];for(let i=0;i<4;i++)for(let j=0;j<5;j++)if(Number(i!==0)+Number(j!==0)===c)ids.push(i*5+j);
  let full=rank(rows(ids)),dark=rank(rows(ids,[0,1])),bright=rank(rows(ids,[2])),N=Math.max(Math.ceil(dark/2),bright);
  [full,dark,bright,N].forEach((x,i)=>near(x,[[2,1,1,1],[4,4,2,2],[2,2,1,1]][c][i],'common loss phase charge ranks'));
 }
 let all=[];
 function part(m){if(m.length<5){for(let k=0;k<=Math.max(...m)+1;k++)part([...m,k]);return;}
  let groups=new Map();for(let i=0;i<4;i++)for(let j=0;j<5;j++){let a=m[i],b=m[j],k=a<b?a+','+b:b+','+a,ids=groups.get(k)||[];ids.push(5*i+j);groups.set(k,ids);}
  let d=0,b=0,N=0;
  for(let ids of groups.values()){let x=rank(rows(ids,[0,1])),y=rank(rows(ids,[2]));d+=x;b+=y;N+=Math.max(Math.ceil(x/2),y);}
  all.push({g:Math.max(...m)+1,minimum:Math.max(Math.ceil(d/2),b),factor:N});
 }
 part([0]);near(all.length,52,'all equality partitions of five label phases');
 for(let j=1;j<=5;j++){let a=all.filter(x=>x.g===j);near(Math.min(...a.map(x=>x.minimum)),[2,3,5,6,7][j-1],'min capacity by equality partition classes');near(Math.min(...a.map(x=>x.factor)),[2,3,5,8,13][j-1],'min pointer character capacity by partitions');}
 counts.commonJuliaPhaseControls=24;
 }


 // Minimal coherent transport compatibility and idle-phase condition.
 {
 const I=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>C(+(i===j)))),
 vec=[[1,0,0],[1,1,0],[1,1,1]].map(v=>v.map(x=>x/Math.hypot(...v))),outer=(v,w)=>v.map(x=>w.map(y=>C(x*y))),
 P=vec.map(v=>mSub(I,outer(v,v))),Q=P.map(A=>mSub(I,A)),
 rot=(v,w)=>{const A=mSub(outer(w,v),outer(v,w));return mAdd(mAdd(I,A),mSc(mMul(A,A),1/(1+dot(v,w))));},
 phase=x=>C(Math.cos(x),Math.sin(x)),cp=(A,z)=>A.map(r=>r.map(x=>mul(x,z))),nearM=(A,B,s)=>A.forEach((r,i)=>r.forEach((x,j)=>x.forEach((v,k)=>near(v,B[i][j][k],s)))),
 inner=(v,w)=>v.reduce((s,x,i)=>add(s,mul(C(x[0],-x[1]),w[i])),C()),vnorm=v=>v.reduce((s,x)=>s+x[0]**2+x[1]**2,0),
 matv=(A,x)=>A.map(r=>r.reduce((s,a,k)=>add(s,mul(a,x[k])),C())),
 z=phase(.79);
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j){
  const T=rot(vec[i],vec[j]);
  nearM(mMul(T,P[i]),mMul(P[j],T),'old Kato survivor intertwining');
  nearM(mMul(T,Q[i]),mMul(Q[j],T),'old Kato complement intertwining');
  nearM(mMul(T,cp(Q[i],z)),mMul(cp(Q[j],z),T),'common relative phase coherent transport condition');
  let p=vec[i][0]>.99?[0,1,0]:[1,0,0],d=dot(p,vec[i]);p=p.map((x,k)=>x-d*vec[i][k]);p=p.map(x=>x/Math.hypot(...p));
  let x=p.map((v,k)=>C((v+vec[i][k])/Math.sqrt(2))),y=matv(T,x),
  lhs=[...matv(T,matv(P[i],x)),...matv(T,matv(cp(Q[i],z),x))];
  for(let delta of [0,.2,Math.PI/2,Math.PI]){
   let rhs=[...matv(P[j],y),...matv(cp(Q[j],mul(z,phase(delta))),y)];
   let c=inner(lhs,rhs);near(vnorm(lhs),1,'coherent writer mixed probe norm');near(vnorm(rhs),1,'transported coherent writer mixed probe norm');
   near(c[0]**2+c[1]**2,(1+Math.cos(delta))/2,'relative phase mismatch projective fidelity');
  }
 }
 const H=mMul(mMul(rot(vec[2],vec[0]),rot(vec[1],vec[2])),rot(vec[0],vec[1]));
 nearM(mMul(H,P[0]),mMul(P[0],H),'loop noncentral but commutes with retained support');
 nearM(mMul(H,cp(Q[0],z)),mMul(cp(Q[0],z),H),'loop does not rotate relative pointer phase');
 function stoppedPhase(a,z,idle){let survivor=C(1),loss=[];for(let i=0;i<a.length;i++){loss=loss.map(x=>mul(x,idle?a[i]:C(1)));loss.push(mul(mul(survivor,a[i]),z));survivor=mul(survivor,a[i]);}return {survivor,loss};}
 for(let j=0;j<24;j++){
  let a=[phase(j*Math.PI/12),phase((2*j+1)*Math.PI/12),phase((3*j+2)*Math.PI/12)],b=stoppedPhase(a,z,true);
  for(let d of b.loss){let r=mul(b.survivor,z);near(d[0],r[0],'matching idle phase cancels stopped-label history real');near(d[1],r[1],'matching idle phase cancels stopped-label history imaginary');}
 }
 let b=stoppedPhase([C(0,1),C(0,1),C(0,1)],C(1),false),rel=b.loss.map(x=>mul(x,C(b.survivor[0],-b.survivor[1])));
 near(rel[0][0],-1,'identity idle counterexample first loss');near(rel[1][1],-1,'identity idle counterexample second loss');
 near((26-18*rel[0][0]-8*rel[1][0])/576,11/144,'same binary transition but mismatched idle phase spoils original dark read');
 counts.relativeTransportPhaseControls=24;
 }


// PR348 existing loss support constrains exactly the relative stopped-label phases.
{
 const T=[[1/Math.sqrt(2),0],[0,1/Math.sqrt(3)],[-1/2,-1/3]],chi=[Math.sqrt(3/11),Math.sqrt(2/11),Math.sqrt(6/11)],
 tr=(A)=>A[0].map((_,j)=>A.map(r=>r[j])),
 mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0))),
 H=mm(tr(T),T),inv=[[H[1][1],-H[0][1]],[-H[1][0],H[0][0]]].map(r=>r.map(x=>x/(H[0][0]*H[1][1]-H[0][1]*H[1][0]))),
 R=mm(mm(T,inv),tr(T)),ph=x=>C(Math.cos(x),Math.sin(x)),
 norm=v=>v[0]**2+v[1]**2,conj=v=>C(v[0],-v[1]);
 for(let a=0;a<3;a++)for(let b=0;b<3;b++)near(R[a][b],+(a===b)-chi[a]*chi[b],'PR348 original derived defect support');
 for(let k=0;k<24;k++)for(let l=0;l<24;l++){
  let d=[ph(k*Math.PI/12),ph(l*Math.PI/12),ph(.31)];
  // choose common reference d[2] and test exact branch leakage to the old null.
  let amp=[0,1].map(j=>d.reduce((s,z,i)=>add(s,sc(z,chi[i]*T[i][j])),C()));
  const p=amp.reduce((s,z)=>s+norm(z),0)/2;
  near(p,3/44*norm(sub(d[0],d[2]))+1/33*norm(sub(d[1],d[2])),'original unnormalized null leakage exact');
  let overlap=d.reduce((s,z,i)=>add(s,sc(z,chi[i]**2)),C()),leak=0;
  for(let i=0;i<3;i++)for(let j=0;j<3;j++)leak+=chi[i]*chi[j]*R[i][j]*mul(d[i],conj(d[j]))[0]/2;
  near(leak,(1-norm(overlap))/2,'normalized defect null leakage exact');
  // Same-support distance is projective distance between excluded rays.
  let defect=0;for(let i=0;i<3;i++)for(let j=0;j<3;j++){
   let x=sub(sc(mul(d[i],conj(d[j])),R[i][j]),C(R[i][j]));defect+=norm(x);
  }
  near(defect,2*(1-norm(overlap)),'exact Frobenius drift of derived support');
 }
 for(let k=0;k<24;k++){
  let z=ph(k*Math.PI/12);for(let j=0;j<2;j++){let amp=T.reduce((s,r,i)=>add(s,sc(z,chi[i]*r[j])),C());near(norm(amp),0,'unknown common failure phase preserves derived support');}
 }
 const L=[[1/3,-2/3],[1,1]],Tm=[[1/(3*Math.sqrt(2)),-2/(3*Math.sqrt(2))],[1/Math.sqrt(3),1/Math.sqrt(3)],[-1/2,0]],TL=mm(T,L);
 for(let i=0;i<3;i++)for(let j=0;j<2;j++)near(Tm[i][j],TL[i][j],'reverse transported defect has same support');
 for(let k=0;k<24;k++){
  let d=[ph(.31),ph(.79),ph(1.07)],d2=d.map(z=>mul(z,ph(k*Math.PI/12)));
  for(let i=0;i<3;i++)for(let j=0;j<3;j++){
   let a=mul(d[i],conj(d[j])),b=mul(d2[i],conj(d2[j]));near(a[0],b[0],'same unknown support under common shift real');near(a[1],b[1],'same unknown support under common shift imaginary');
  }
 }
 const p=(3/44)*4+(1/33)*2;near(p,1/3,'identity-idle example null leakage');
 counts.derivedLossSupportPhaseControls=576;
}


// PR348 defect plane re-used as old predictive consumer input: exact read and decoder boundary.
{
 const I=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>C(+(i===j)))),chi=[Math.sqrt(3/11),Math.sqrt(2/11),Math.sqrt(6/11)],
 outer=(v,w)=>v.map(x=>w.map(y=>mul(x,C(y[0],-y[1])))),tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),
 normals=[[1,0,0],[1,1,0],[1,1,1]].map(v=>v.map(x=>C(x/Math.hypot(...v)))),
 P=normals.map(v=>mSub(I,outer(v,v))),B=mMul(mMul(mMul(P[0],P[2]),P[1]),P[0]),E=mMul(dag(B),B),
 A=mSub(mAdd(mAdd(mSc(P[0],1/4),mSc(P[1],11/18)),mSc(P[2],1/2)),mSc(I,23/36)),
 N=mSub(A,E),ex=[[0,-17/36,-1/6],[-17/36,0,0],[-1/6,0,0]],
 phase=x=>C(Math.cos(x),Math.sin(x)),abs2=z=>z[0]**2+z[1]**2,
 n2=normals[2],cl=(17*Math.sqrt(6/11)-6*Math.sqrt(2/11))/36;
 N.forEach((r,i)=>r.forEach((x,j)=>{near(x[0],ex[i][j],'exact old predictive formula error matrix');near(x[1],0,'real error matrix');}));
 for(let i=0;i<24;i++)for(let j=0;j<24;j++){
  const v=[C(chi[0]),sc(phase(i*Math.PI/12),chi[1]),sc(phase(j*Math.PI/12),chi[2])],
  S=mSub(I,outer(v,v)),rho=mSc(S,1/2),Q=mMul(mMul(S,N),S),trace=tr(Q)[0],s2=tr(mMul(Q,Q))[0],
  det=(trace*trace-s2)/2, expected=-abs2(sub(sc(v[2],17/36),sc(v[1],1/6))),
  norm=(Math.abs(trace)+Math.sqrt(trace*trace-4*det))/2,
  y=tr(mMul(P[2],rho))[0],z=v.reduce((s,x,k)=>add(s,mul(C(n2[k][0],-n2[k][1]),x)),C()),h=abs2(z);
  near(det,expected,'compressed logical decoder error determinant');test(norm>=cl-1e-12,'uniform unavoidable worst-case decoder error');
  near(y,(1+h)/2,'old native P2 single read explicit phase dependence');
  test(h<=(chi[0]+chi[1]+chi[2])**2/3+1e-12,'canonical aligned phase maximizes this fixed read for normalized mixed defect');
  near(tr(mMul(P[2],mSc(mSub(I,outer(v,v)),1/2)))[0],y,'direct original P2 evaluation');
  if(i===j&&i===0)near(y,(1+(chi[0]+chi[1]+chi[2])**2/3)/2,'original canonical fixed read');
  if(i===j&&i===6){near(trace,0,'sharp floor trace vanishes');near(norm,cl,'sharp all-gauge minimax decoder error attained');}
 }
 const Q= P.map(p=>mSub(I,p)),legs=[Q[0],mMul(Q[1],P[0]),mMul(mMul(Q[2],P[1]),P[0]),mMul(mMul(mMul(Q[0],P[2]),P[1]),P[0]),B],rho0=mSc(mSub(I,outer(chi.map(x=>C(x)),chi.map(x=>C(x)))),1/2);
 for(let k=0;k<24;k++){
  let v=chi.map((x,i)=>sc(i===0?phase(k*Math.PI/12):C(1),x)),rho=mSc(mSub(I,outer(v,v)),1/2);
  legs.forEach(K=>{let X=mMul(mMul(K,rho),dag(K)),Y=mMul(mMul(K,rho0),dag(K)); X.forEach((r,i)=>r.forEach((x,j)=>{near(x[0],Y[i][j][0],'old complete receiver anchor phase blind real');near(x[1],Y[i][j][1],'old complete receiver anchor phase blind imaginary');}));});
 }
 counts.defectConsumerPhaseControls=576;
}


// Original canonical transport and sharp phase-uncertain logical recovery limits.
{
 const chi=[Math.sqrt(3/11),Math.sqrt(2/11),Math.sqrt(6/11)],I=[[1,0,0],[0,1,0],[0,0,1]],e=[1,0,0],
 T=[[1/Math.sqrt(2),0],[0,1/Math.sqrt(3)],[-1/2,-1/3]],
 tr=A=>A[0].map((_,j)=>A.map(r=>r[j])),
 mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0))),
 ad=(A,B)=>A.map((r,i)=>r.map((x,j)=>x+B[i][j])),scm=(A,s)=>A.map(r=>r.map(x=>x*s)),
 out=(a,b)=>a.map(x=>b.map(y=>x*y)),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((x,j)=>near(x,B[i][j],msg))),
 eye2=[[1,0],[0,1]],trace=A=>A.reduce((s,r,i)=>s+r[i],0),
 inv2=A=>scm([[A[1][1],-A[0][1]],[-A[1][0],A[0][0]]],1/(A[0][0]*A[1][1]-A[0][1]*A[1][0])),
 sqrt2=A=>{const d=Math.sqrt(Math.max(0,A[0][0]*A[1][1]-A[0][1]*A[1][0]));return scm(ad(A,scm(eye2,d)),1/Math.sqrt(trace(A)+2*d));},
 H=mm(tr(T),T),R=mm(T,inv2(sqrt2(H))),c=chi[0],
 G=ad(out(e,chi),scm(out(chi,e),-1)),U=ad(ad(I,G),scm(mm(G,G),1/(1+c))),UR=mm(U,R);
 nearM(mm(tr(R),R),eye2,'old defect normalized isometry');
 nearM(mm(tr(U),U),I,'original canonical transport unitary');
 nearM(mm(U,chi.map(x=>[x])),[[1],[0],[0]],'old normal moved to old anchor');
 nearM([UR[0]],[[0,0]],'full defect retained in canonical active plane');
 nearM(mm(tr(UR.slice(1)),UR.slice(1)),eye2,'exact no-loss relocation to active plane');
 // Group-relative phase channels, optimal polar decoding of each group.
 const partitions=[[[0,1,2]],[[0],[1,2]],[[1],[0,2]],[[2],[0,1]],[[0],[1],[2]]];
 for(let p=0;p<partitions.length;p++){
  let gs=partitions[p],rec=[],herald=[],expected=p===0?1:p===4?.5:(1+chi[p-1])/2,expectedH=p===0?1:p===4?0:chi[p-1]**2;
  for(let g of gs){
   let A=R.map((r,i)=>g.includes(i)?r:[0,0]),W=mm(tr(A),A),root=g.length===1?scm(W,1/Math.sqrt(trace(W))):sqrt2(W),
   inv=g.length===1?scm(W,1/Math.pow(trace(W),1.5)):inv2(root),K=mm(inv,tr(A));
   nearM(mm(K,A),root,'polar recovery reaches positive sector contraction');
   rec.push(K);if(g.length>=2){let prob=p===0?1:chi[p-1]**2,X=scm(mm(inv2(W),tr(A)),Math.sqrt(prob));nearM(mm(X,A),scm(eye2,Math.sqrt(prob)),'optimal exact universal heralded filter');herald.push(X);}
  }
  if(p===0)rec.push([chi,[0,0,0]]);
  let total=rec.map(K=>mm(tr(K),K)).reduce(ad);
  nearM(total,I,'class-polar recovery complete CPTP');
  for(let k=0;k<24;k++)for(let l=0;l<24;l++){
   let phases=[k*Math.PI/12,l*Math.PI/12,(k+2*l)*Math.PI/12],d=Array.from({length:3},(_,i)=>{let a=phases[gs.findIndex(g=>g.includes(i))];return C(Math.cos(a),Math.sin(a));});
   let f=0;
   for(let K of rec){
    let z=C();for(let i=0;i<2;i++)for(let j=0;j<3;j++)z=add(z,sc(d[j],K[i][j]*R[j][i]));
    f+=(z[0]**2+z[1]**2)/4;
   }
   near(f,expected,'sharp phase-uniform entanglement fidelity by partition');
   let h=0;for(let K of herald){let Z=Array.from({length:2},(_,i)=>Array.from({length:2},(_,l)=>R.reduce((s,r,j)=>add(s,sc(d[j],K[i][j]*r[l])),C())));
     near(Z[0][1][0],0,'heralded off-diagonal real zero');near(Z[0][1][1],0,'heralded off-diagonal imaginary zero');near(Z[1][0][0],0,'heralded off-diagonal real zero');near(Z[1][0][1],0,'heralded off-diagonal imaginary zero');
     near(Z[0][0][0],Z[1][1][0],'heralded universal scalar real');near(Z[0][0][1],Z[1][1][1],'heralded universal scalar imaginary');h+=Z[0][0][0]**2+Z[0][0][1]**2;}
   near(h,expectedH,'sharp universal exact heralded probability by partition');
  }
 }
 counts.defectPhaseRecoveryControls=2880;
}


// PR348 raw-carrier reciprocal phase reference: exact character-sector obstruction.
{
 const chi=[Math.sqrt(3/11),Math.sqrt(2/11),Math.sqrt(6/11)],rays=[[1,1,0],[1,1,1],[1,0,0]].map(v=>v.map(x=>x/Math.hypot(...v))),
 T=[[1/Math.sqrt(2),0],[0,1/Math.sqrt(3)],[-1/2,-1/3]],
 det=(A)=>A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])-A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])+A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]),
 E=T.map(r=>[r[0]**2,r[0]*r[1],r[1]**2]);
 near(det(E),-1/36,'exact independence of logical rank-one defect effects before invertible congruence');
 for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
   let h=dot(rays[i],rays[j]);near(h,[[1,Math.sqrt(2/3),1/Math.sqrt(2)],[0,1,1/Math.sqrt(3)]][i][j],'old source loss-ray overlap');
   test(h>1/2,'all carrier ray overlaps exceed maximum two-character shared weight');
 }
 const combos=(A,k)=>{let o=[];function rec(s,i){if(s.length===k){o.push(s);return}for(;i<A.length;i++)rec([...s,A[i]],i+1)}rec([],0);return o};
 const charGrids=[Array.from({length:11},(_,i)=>[i-5,0]),Array.from({length:25},(_,i)=>[Math.floor(i/5)-2,i%5-2])];
 const charges=[[[0,0],[1,0]],[[0,0],[1,0],[0,1]]],key=v=>v.join(','),plus=(a,b)=>a.map((x,i)=>x+b[i]),minus=(a,b)=>a.map((x,i)=>x-b[i]);
 let checksChar=0;
 for(let p=0;p<2;p++)for(let k=1;k<=3;k++)for(let chars of combos(charGrids[p],k)){
   let sets=charges[p].map(e=>new Set(chars.map(f=>key(plus(f,e))))),
   common=chars.map(f=>plus(f,charges[p][0])).filter(h=>sets.every(s=>s.has(key(h))));
   test(common.length<=(p===0?2:1),'original three-dimensional reciprocal character support bound');
   if(p===0&&common.length===2){
    const a=new Set(common.map(h=>key(minus(h,charges[p][0])))),b=new Set(common.map(h=>key(minus(h,charges[p][1]))));
    near([...a].filter(x=>b.has(x)).length,1,'two shared charges force exactly one common carrier sector');near(new Set([...a,...b]).size,3,'three one-dimensional carrier sectors necessary');
    for(let w=0;w<=20;w++){let t=w/20;test(Math.sqrt(t*(1-t))<=.5+1e-12,'maximum overlap with equal logical charge distributions');}
   }
   checksChar++;
 }
 counts.reciprocalPhaseCharacterControls=checksChar;
}


// Complete old survivor plus loss stack: reciprocal survival/loss phase obstruction.
{
 const M=[[1/2,-1/3],[0,2/3]],T=[[1/Math.sqrt(2),0],[0,1/Math.sqrt(3)],[-1/2,-1/3]],I2=[[1,0],[0,1]],
 tr=A=>A[0].map((_,j)=>A.map(r=>r[j])),
 mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0))),
 ad=(A,B)=>A.map((r,i)=>r.map((x,j)=>x+B[i][j])),sm=(A,s)=>A.map(r=>r.map(x=>x*s)),
 trace=A=>A.reduce((s,r,i)=>s+r[i],0),det=A=>A[0][0]*A[1][1]-A[0][1]*A[1][0],
 nearM=(A,B,s)=>A.forEach((r,i)=>r.forEach((x,j)=>near(x,B[i][j],s))),
 inv=A=>sm([[A[1][1],-A[0][1]],[-A[1][0],A[0][0]]],1/det(A)),
 root=A=>{let d=Math.sqrt(Math.max(0,det(A)));return sm(ad(A,sm(I2,d)),1/Math.sqrt(trace(A)+2*d));},
 E=mm(tr(M),M),H=mm(tr(T),T),loss=T.map(r=>r.map(x=>r.map(y=>x*y))),
 La=loss.map((x,i)=>sm(x,[1/2,1/3,1][i])).reduce(ad),Lp=loss.map((x,i)=>sm(x,[1/2,2/3,0][i])).reduce(ad),
 c=(13+Math.sqrt(61))/36,Z=ad(sm(I2,c),sm(La,-1)),Mi=inv(M),W=mm(mm(tr(Mi),Z),Mi);
 nearM(ad(E,H),I2,'actual full survivor plus all losses isometric');
 nearM(La,[[1/2,1/6],[1/6,2/9]],'loss contribution at minimum old carrier anchor charge');
 nearM(Lp,[[1/4,0],[0,2/9]],'top loss-only original active carrier effect not scalar');
 near(det(Z),0,'forced rank-one survivor correction determinant');
 near(trace(W),(29*Math.sqrt(61)-127)/144,'forced would-be middle carrier projector trace exact');
 test(Math.abs(trace(W)-1)>.3,'required middle carrier effect is not rank-one unit projector');
 for(let k=0;k<24;k++)for(let l=0;l<24;l++){
   let th=k*Math.PI/24,ph=l*Math.PI/12,v=[C(Math.cos(th)),sc(C(Math.cos(ph),Math.sin(ph)),Math.sin(th))];
   // Rank-one middle sector on the exact old survivor plane; trace condition certifies it cannot satisfy scalar middle charge.
   let p=v.map(x=>v.map(y=>mul(x,C(y[0],-y[1])))),Mc=M.map(r=>r.map(x=>C(x))),B=mMul(mMul(dag(Mc),p),Mc),
   F=mAdd(B,La.map(r=>r.map(x=>C(x)))),off=F[0][1],gap=Math.sqrt((F[0][0][0]-F[1][1][0])**2+4*(off[0]**2+off[1]**2));
   test(gap>=4*(1-trace(W))/29-1e-12,'analytic positive lower bound on middle charge spectral gap');
 }
 // No reciprocal carrier phase, exact grouped recovery benchmarks on complete original stack.
 const blocks=[M,...T.map(r=>[r])],lam=(29-Math.sqrt(265))/72,lamMax=(29+Math.sqrt(265))/72;
 near(trace(E),29/36,'survivor exact trace');near(det(E),1/9,'survivor exact determinant');
 near(det(H),11/36,'all-loss exact determinant');
 near((trace(E)+2*Math.sqrt(det(E))+trace(H)+2*Math.sqrt(det(H)))/4,(8+Math.sqrt(11))/12,'two-class full-stack sharp deterministic fidelity');
 near(lam+(1-lamMax),1-Math.sqrt(265)/36,'two-class full-stack sharp exact heralding');
 near((trace(E)+2*Math.sqrt(det(E))+trace(H))/4,2/3,'four-class full-stack fixed decoder fidelity');
 const groups=[[[0],[1,2,3]],[[0],[1],[2],[3]]];
 for(let g of groups){
   let f=0,h=0;
   for(let ids of g){let A=ids.flatMap(i=>blocks[i]),X=mm(tr(A),A);
    if(A.length===1){f+=trace(X)/4;continue}
    let Q=mm(inv(root(X)),tr(A)),R=mm(Q,A),la=(trace(X)-Math.sqrt(trace(X)**2-4*det(X)))/2,K=sm(mm(inv(X),tr(A)),Math.sqrt(la));
    nearM(R,root(X),'full writer grouped polar correction');nearM(mm(K,A),sm(I2,Math.sqrt(la)),'full writer exact heralded correction');f+=trace(R)**2/4;h+=la;
   }
   near(f,g.length===2?(8+Math.sqrt(11))/12:2/3,'full stack recovery benchmark fidelity');
   near(h,g.length===2?1-Math.sqrt(265)/36:lam,'full stack exact heralded benchmark');
 }
 counts.fullSurvivorPhaseControls=576;
}


// Same-phase repeated complete original stopped records, including second-entry abort.
{

const M=[[.5,-1/3],[0,2/3]],S=[[0,0,0],[0,.5,-1/3],[0,0,2/3]],N=[[[0,.5,0],[0,.5,0],[0,0,0]],[[0,0,1/3],[0,0,1/3],[0,0,1/3]],[[0,-.5,-1/3],[0,0,0],[0,0,0]],[[1,0,0],[0,0,0],[0,0,0]]],I=[[1,0,0],[0,1,0],[0,0,1]],Z=I.map(r=>r.map(()=>0)),tr=A=>A[0].map((_,j)=>A.map(r=>r[j])),mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0))),ad=(A,B)=>A.map((r,i)=>r.map((x,j)=>x+B[i][j])),dual=(K,X)=>mm(mm(tr(K),X),K),L=X=>N.map(K=>dual(K,X)).reduce(ad),active=X=>X.slice(1).map(r=>r.slice(1)),trace=A=>A[0][0]+A[1][1],det=A=>A[0][0]*A[1][1]-A[0][1]*A[1][0],gap=A=>Math.hypot(A[0][0]-A[1][1],2*A[0][1]),score=A=>[A.reduce((s,x)=>s+(trace(x)+2*Math.sqrt(Math.max(0,det(x))))/4,0),A.reduce((s,x)=>s+(trace(x)-gap(x))/2,0)];
let X=[I],values=[];
 const nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((x,j)=>near(x,B[i][j],msg)));
 nearM(ad(L(I),dual(S,I)),I,'all stopped outcomes complete including second-entry abort');
for(let n=1;n<=64;n++){
 let Y=Array.from({length:n+1},(_,j)=>ad(j<X.length?L(X[j]):Z,j?dual(S,X[j-1]):Z));X=Y;
 nearM(X.reduce(ad),I,'all repeated branch charge effects conserve complete input');
 const Q=active(X[0]);nearM(Q,[[2/3+Math.pow(4,-n)/3,1/6],[1/6,3/8+4/15*Math.pow(4,-n)+Math.pow(9,-n)/40]],'exact no-survivor fixed-point and transient coefficients');
 const Sx=score(X.map(active));test(Sx[1]<=1-Math.sqrt(113)/24+1e-12,'depth-independent exact heralding obstruction');
 test(Sx[0]<1,'phase-unknown deterministic logical recovery not restored');
 if([1,2,3,4,8,16,32,64].includes(n))values.push({n,score:score(X.map(active)),zero:active(X[0]),all:active(X[n])});
}

 let sep=[L(L(I)),L(dual(S,I)),dual(S,L(I)),dual(S,dual(S,I))].map(active);
 nearM(sep[0],[[11/16,1/6],[1/6,127/324]],'two loss charge exact');
 nearM(sep[1],[[1/16,0],[0,17/324]],'loss first survivor second charge exact');
 nearM(sep[2],[[3/16,-5/72],[-5/72,67/324]],'survivor first loss second charge exact');
 nearM(sep[3],[[1/16,-7/72],[-7/72,113/324]],'two survivor charge exact');
 let ind=score(sep),shared=score([sep[0],ad(sep[1],sep[2]),sep[3]]);
 near(ind[0],.922134339082604,'independent occurrence phase fidelity');
 near(ind[1],.5291078720595341,'independent occurrence phase exact heralding');
 near(shared[0],.9238398064541952,'same phase occurrence fidelity');
 near(shared[1],.5346357508841435,'same phase occurrence exact heralding');
 test(shared[1]>ind[1]&&shared[0]>ind[0],'true shared phase collective recovery advantage');
 let v=values.at(-1);
 near(v.score[0],.9211208956726794,'64-occurrence numeric fidelity');
 near(v.score[1],.5221095973114732,'64-occurrence numeric heralding');
 counts.repeatedSamePhaseRecordControls=64;
}


// Mixed orientation charge recurrence and word-independent lower bound for no-survivor gap.
{

const vp=[[[0,0],[3,-2],[0,4]],[[3,0],[3,0],[0,0]],[[0,2],[0,2],[0,2]],[[-3,-2],[0,0],[0,0]]],
 vm=[[[0,0],[3,0],[-2,4]],[[1,-2],[1,-2],[0,0]],[[2,2],[2,2],[2,2]],[[-3,0],[0,0],[0,0]]],
 I=[[1,0,0],[0,1,0],[0,0,1]],Z=I.map(r=>r.map(()=>0)),tr=A=>A[0].map((_,j)=>A.map(r=>r[j])),mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0))),ad=(A,B)=>A.map((r,i)=>r.map((x,j)=>x+B[i][j])),dual=(K,X)=>mm(mm(tr(K),X),K),
 active=X=>X.slice(1).map(r=>r.slice(1)),trace=A=>A[0][0]+A[1][1],det=A=>A[0][0]*A[1][1]-A[0][1]*A[1][0],gap=A=>Math.hypot(A[0][0]-A[1][1],2*A[0][1]),score=A=>[A.reduce((s,x)=>s+(trace(x)+2*Math.sqrt(Math.max(0,det(x))))/4,0),A.reduce((s,x)=>s+(trace(x)-gap(x))/2,0)],
 Ws=[vp,vm].map(V=>[...V.map(A=>A.map(r=>[0,...r.map(x=>x/6)])),[[1,0,0],[0,0,0],[0,0,0]]]),
 L=(w,X)=>Ws[w].slice(1).map(K=>dual(K,X)).reduce(ad),S=(w,X)=>dual(Ws[w][0],X),
 step=(w,X)=>Array.from({length:X.length+1},(_,j)=>ad(j<X.length?L(w,X[j]):Z,j?S(w,X[j-1]):Z));
const F=([a,b,d])=>[(2+a)/4,1/6,(2+a+2*b+d)/9],R=([a,b,d])=>[1/4+(1+a)/36+(1+a+2*b+d)/9,(1+a+4*b+2*d)/18,(2+2*a+2*b+d)/9],
 lo=[48/89,43/267,191/534],hi=[3/4,2/9,5/9],gamma=Math.sqrt(33809)/534,
 from=A=>[A[1][1],A[1][2],A[2][2]],nearM=(A,B,s)=>A.forEach((r,i)=>r.forEach((x,j)=>near(x,B[i][j],s))),
 matrix=([a,b,d])=>[[1,0,0],[0,a,b],[0,b,d]];
 for(let w=0;w<2;w++){
  let fun=w?R:F;nearM(ad(L(w,I),S(w,I)),I,'both complete orientations preserve total trace');
  for(let x of [lo,hi,[1,0,1],[.65,.19,.43]])nearM(L(w,matrix(x)),matrix(fun(x)),'exact orientation loss-effect recurrence');
  fun(lo).forEach((v,i)=>test(v>=lo[i]-1e-12,'common lower invariant box'));
  fun(hi).forEach((v,i)=>test(v<=hi[i]+1e-12,'common upper invariant box'));
 }
 near(R(lo)[0],lo[0],'sharp lower box R a');near(R(lo)[1],lo[1],'sharp lower box R b');near(F(lo)[2],lo[2],'sharp lower box F d');
 near(Math.hypot((2-lo[0])/12,2*lo[1]),gamma,'analytic orientation-independent gamma arithmetic');
 test(-(2-lo[0])/72+2*(1+lo[0]+4*lo[1]+2*lo[2])/81>0,'reverse spectral-gap lower envelope increasing');
 test(Math.hypot((6+5*lo[0])/36,1/3)>gamma,'forward spectral-gap lower bound stronger');
 let frontier=[{word:"",X:[I]}],results=[];
for(let n=1;n<=10;n++){frontier=frontier.flatMap(({word,X})=>[0,1].map(w=>({word:(w?"R":"F")+word,X:step(w,X)})));
let scored=frontier.map(({word,X})=>{
  nearM(X.reduce(ad),I,'all mixed-orientation coherent charge effects complete');
  let Q=active(X[0]),v=from(X[0]);v.forEach((x,i)=>test(x>=lo[i]-1e-12&&x<=hi[i]+1e-12,'mixed loss sector stays in invariant box'));
  test(gap(Q)>=gamma-1e-12,'all sampled mixed words satisfy analytic gap');
  let [f,p]=score(X.map(active));test(p<=1-gamma+1e-12,'every mixed word exact herald ceiling');
  return {word,F:f,P:p,gap:gap(Q)};
 });
results.push({n,bestP:scored.reduce((a,b)=>a.P>b.P?a:b),bestF:scored.reduce((a,b)=>a.F>b.F?a:b),worst:scored.reduce((a,b)=>a.P<b.P?a:b),two:n===2?scored:undefined});}

 const w2=results[1].two;
 const target={FF:[.9238398064541952,.5346357508841435],RF:[.9306509910748609,.6078947722096856],FR:[.9262323743969468,.5751668891963809],RR:[.926232374396947,.5458674310379943]};
 for(let q of w2){near(q.F,target[q.word][0],'two-step orientation exact fidelity control');near(q.P,target[q.word][1],'two-step orientation exact herald control');}
 const exactRF=[[[751/1296,119/648],[119/648,77/162]],[[13/54,-1/216],[-1/216,5/18]],[[233/1296,-29/162],[-29/162,20/81]]];
 step(1,step(0,[I])).map(active).forEach((x,i)=>nearM(x,exactRF[i],'reverse then forward exact charge matrix'));
 near(results[9].bestP.P,.6319994910030817,'finite depth10 largest sampled heralding');
 test(results[9].bestP.P>results[0].bestP.P,'orientation mixing materially improves recovery');
 counts.mixedOrientationWordControls=2046;
}


// Coherently outcome-controlled orientation: adaptive exact bound and finite policy enumeration.
{

const vp=[[[0,0],[3,-2],[0,4]],[[3,0],[3,0],[0,0]],[[0,2],[0,2],[0,2]],[[-3,-2],[0,0],[0,0]]],
 vm=[[[0,0],[3,0],[-2,4]],[[1,-2],[1,-2],[0,0]],[[2,2],[2,2],[2,2]],[[-3,0],[0,0],[0,0]]],
 I=[[1,0,0],[0,1,0],[0,0,1]],Z=I.map(r=>r.map(()=>0)),tr=A=>A[0].map((_,j)=>A.map(r=>r[j])),mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0))),ad=(A,B)=>A.map((r,i)=>r.map((x,j)=>x+B[i][j])),dual=(K,X)=>mm(mm(tr(K),X),K),
 active=X=>X.slice(1).map(r=>r.slice(1)),trace=A=>A[0][0]+A[1][1],det=A=>A[0][0]*A[1][1]-A[0][1]*A[1][0],gap=A=>Math.hypot(A[0][0]-A[1][1],2*A[0][1]),score=A=>[A.reduce((s,x)=>s+(trace(x)+2*Math.sqrt(Math.max(0,det(x))))/4,0),A.reduce((s,x)=>s+(trace(x)-gap(x))/2,0)],
 Ws=[vp,vm].map(V=>[...V.map(A=>A.map(r=>[0,...r.map(x=>x/6)])),[[1,0,0],[0,0,0],[0,0,0]]]),
 L=(w,X)=>Ws[w].slice(1).map(K=>dual(K,X)).reduce(ad),S=(w,X)=>dual(Ws[w][0],X),
 charge=(w,policy)=>{let E=[Z,Z,Z];for(let i=0;i<5;i++){let K=Ws[w][i],q=policy[i]||0;for(let j=0;j<2;j++){let n=(i===0?1:0)+j;E[n]=ad(E[n],dual(K,j?S(q,I):L(q,I)));}}return E};
let values=[];
for(let w=0;w<2;w++)for(let m=0;m<16;m++){let policy=Array.from({length:4},(_,i)=>(m>>i)&1),E=charge(w,policy);let [F,p]=score(E.map(active));values.push({w,policy, E,F,p});}
let best=values.reduce((a,b)=>a.p>b.p?a:b),bestF=values.reduce((a,b)=>a.F>b.F?a:b);

 const lo=[31/58,151/1044,737/2088],hi=[3/4,2/9,5/9],
 f=(x,y)=>[(2+x[0])/4,1/6,(2+y[0]+2*y[1]+y[2])/9],
 r=(x,y)=>[1/4+(1+x[0])/36+(1+y[0]+2*y[1]+y[2])/9,-(1+x[0])/18+(1+y[0]+2*y[1]+y[2])/9,(1+x[0])/9+(1+y[0]+2*y[1]+y[2])/9],
 gamma=Math.hypot(5/48,151/522),
 box=E=>{const v=[E[0][0],E[0][1],E[1][1]];v.forEach((x,i)=>test(x>=lo[i]-1e-12&&x<=hi[i]+1e-12,'adaptive no-survivor invariant box'));test(gap(E)>=gamma-1e-12,'adaptive uniform no-survivor gap');};
 for(let i=0;i<3;i++){
  test(f(lo,lo)[i]>=lo[i]-1e-12&&f(hi,hi)[i]<=hi[i]+1e-12,'forward adaptive box endpoints');
  test((i===1?r(hi,lo)[i]:r(lo,lo)[i])>=lo[i]-1e-12&&(i===1?r(lo,hi)[i]:r(hi,hi)[i])<=hi[i]+1e-12,'reverse adaptive box endpoints');
 }
 near(r(lo,lo)[0],lo[0],'adaptive lower box a exact');near(r(hi,lo)[1],lo[1],'adaptive lower box b exact');near(f(lo,lo)[2],lo[2],'adaptive lower box d exact');
 test(Math.hypot((6+5*lo[0])/36,1/3)>gamma,'forward gap stronger than adaptive uniform lower bound');
 const nearM=(A,B,s)=>A.forEach((r,i)=>r.forEach((x,j)=>near(x,B[i][j],s)));
 for(let q of values){nearM(q.E.reduce(ad),I,'all adaptive depth-two outcomes conserve full input');box(active(q.E[0]));test(q.p<=1-gamma+1e-12,'adaptive ceiling on depth-two policy');}

let tree2=values.filter(q=>q.policy[3]===0),best3={p:-1},bestF3={F:-1},count=0;
for(let w=0;w<2;w++)for(let a=0;a<tree2.length;a++)for(let b=0;b<tree2.length;b++)for(let c=0;c<tree2.length;c++){
 let inds=[a,b,c,0,0],E=[Z,Z,Z,Z];
 for(let i=0;i<5;i++){let K=Ws[w][i],branch=tree2[inds[i]].E;for(let j=0;j<3;j++){let n=(i===0?1:0)+j;E[n]=ad(E[n],dual(K,branch[j]));}}
 nearM(E.reduce(ad),I,'all adaptive depth-three outcomes conserve full input');box(active(E[0]));let [F,p]=score(E.map(active));test(p<=1-gamma+1e-12,'adaptive ceiling on depth-three policy');let q={w,inds:inds.slice(0,3),trees:inds.slice(0,3).map(i=>({w:tree2[i].w,policy:tree2[i].policy})),F,p,E:E.map(active)};
 if(p>best3.p)best3=q;if(F>bestF3.F)bestF3=q;count++;
}
near(best3.p,.6291567223749601,'best depth-three adaptive exact heralding');near(bestF3.F,.9370944823338525,'best depth-three adaptive fidelity');near(count,8192,'depth-three adaptive policy trees');
 const ref=[[26215/46656,3995/23328,2639/5832],[9911/46656,-23/5832,367/1458],[5645/46656,-1115/23328,853/5832],[4885/46656,-697/5832,109/729]];
 best3.E.forEach((A,i)=>{near(A[0][0],ref[i][0],'optimal adaptive charge effect a');near(A[0][1],ref[i][1],'optimal adaptive charge effect b');near(A[1][1],ref[i][2],'optimal adaptive charge effect d');});
 near(best.p,.6078947722096856,'depth-two adaptive exact optimum unchanged');near(bestF.F,.9313124743641479,'depth-two adaptive fidelity slight improvement');

 counts.adaptiveOrientationPolicyControls=8224;
}


// Genuine first-failure termination: asymptotic recovery and hidden stop-depth phase.
{
 const M=[[1/2,-1/3],[0,2/3]],I=[[1,0],[0,1]],Z=[[0,0],[0,0]],tr=A=>A[0].map((_,j)=>A.map(r=>r[j])),
 mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0))),
 ad=(A,B)=>A.map((r,i)=>r.map((x,j)=>x+B[i][j])),subm=(A,B)=>A.map((r,i)=>r.map((x,j)=>x-B[i][j])),
 trace=A=>A[0][0]+A[1][1],det=A=>A[0][0]*A[1][1]-A[0][1]*A[1][0],gap=A=>Math.hypot(A[0][0]-A[1][1],2*A[0][1]),
 score=A=>[A.reduce((s,x)=>s+(trace(x)+2*Math.sqrt(Math.max(0,det(x))))/4,0),A.reduce((s,x)=>s+(trace(x)-gap(x))/2,0)],
 nearM=(A,B,s)=>A.forEach((r,i)=>r.forEach((x,j)=>near(x,B[i][j],s))),
 Ms=[M,tr(M)],lamMax=(29+Math.sqrt(265))/72,
 get=(P,w)=>{let E=mm(tr(P),P),Q=mm(Ms[w],P),G=mm(tr(Q),Q);return {next:Q,loss:subm(E,G),surv:G};};
 let front=[{P:I,losses:[],word:""}],total=0;
 for(let n=1;n<=10;n++){
  front=front.flatMap(({P,losses,word})=>[0,1].map(w=>{let q=get(P,w);return {P:q.next,losses:[...losses,q.loss],word:word+(w?"R":"F")};}));
  for(let {P,losses} of front){
   let E=mm(tr(P),P),H=losses.reduce(ad,Z),detRes=score([E,H]),depthRes=score([...losses,E]);
   nearM(ad(E,H),I,'genuine stopping telescope preserves complete original logical input');
   near(detRes[1],1-gap(E),'same stop phase exact recovery formula');
   test(detRes[1]>=1-lamMax**n-1e-12,'uniform arbitrary orientation eventual recovery lower bound');
   test(gap(E)>0,'all-survivor nonscalar at finite word');
   near(depthRes[0],.5+Math.sqrt(11)/8+(.5-Math.sqrt(11)/8)*Math.pow(3,-n),'unknown projective depth phase exact orientation-invariant fidelity');
   test(depthRes[1]<=1-Math.sqrt(265)/36+1e-12,'unknown depth phase herald cap');
   losses.forEach((A,k)=>near(det(A),(11/36)*Math.pow(9,-k),'exact depth sector determinant'));
   total++;
  }
 }
 let P=I,A=[],rows=[];
 for(let n=1;n<=64;n++){
  let q=get(P,0);P=q.next;A.push(q.loss);let H=A.reduce(ad,Z),x=score([q.surv,H]),y=score([...A,q.surv]);
  nearM(ad(H,q.surv),I,'forward first-loss telescope');
  near(x[1],1-gap(q.surv),'first-loss shared stop phase finite recovery');
  near(y[0],.5+Math.sqrt(11)/8+(.5-Math.sqrt(11)/8)*Math.pow(3,-n),'unknown depth phase finite fidelity');
  if([1,2,4,8,16,32,64].includes(n))rows.push({n,x,y,surv:trace(q.surv)/2});
 }
 test(rows.at(-1).x[1]>1-1e-10,'unified stop phase exact recovery approaches one');
 near(rows.at(-1).y[0],.5+Math.sqrt(11)/8,'depth-uncertain exact asymptotic fidelity');
 counts.firstFailureTerminationControls=total+64;
}


// Actual archived coherent absorber and all its block-diagonal-law completions with old pointer capacity.
{
 const M=[[1/2,-1/3],[0,2/3]],T=[[1/Math.sqrt(2),0],[0,1/Math.sqrt(3)],[-1/2,-1/3]],chi=[Math.sqrt(3/11),Math.sqrt(2/11),Math.sqrt(6/11)],
 I=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>C(+(i===j)))),
 zr=()=>Array.from({length:3},()=>Array.from({length:3},()=>C())),
 K=(a)=>[[a,C(),C()],[C(),C(M[0][0]),C(M[0][1])],[C(),C(M[1][0]),C(M[1][1])]],
 out=(v,w)=>v.map(x=>w.map(y=>mul(x,C(y[0],-y[1])))),
 P1=mSub(I,out([C(Math.SQRT1_2),C(Math.SQRT1_2),C()],[C(Math.SQRT1_2),C(Math.SQRT1_2),C()])),
 rhoN= mSub(I,P1),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),nearM=(A,B,s)=>A.forEach((r,i)=>r.forEach((x,j)=>{near(x[0],B[i][j][0],s);near(x[1],B[i][j][1],s);})),
 phase=x=>C(Math.cos(x),Math.sin(x)),
 make=(alpha)=>{
   let mag=Math.sqrt(Math.max(0,1-alpha[0]**2-alpha[1]**2));
   // Environment coordinate r=(conj(alpha),sqrt(1-|alpha|²)chi), survival reference coordinate s=(1,0,0,0).
   return [K(C(alpha[0],-alpha[1])),...T.map((r,i)=>[[C(mag*chi[i]),C(r[0]),C(r[1])],[C(),C(),C()],[C(),C(),C()]])];
 },
 Phi=(ks,X)=>ks.map(k=>mMul(mMul(k,X),dag(k))).reduce(mAdd),
 canonical=make(C(1)),
 unit=(i,j)=>{let X=zr();X[i][j]=C(1);return X;};
 for(let k=0;k<24;k++)for(let l=0;l<=12;l++){
   let alpha=sc(phase(k*Math.PI/12),l/12),ks=make(alpha);
   nearM(ks.map(k=>mMul(dag(k),k)).reduce(mAdd),I,'all absorber completions TP on same four original pointer labels');
   for(let i=0;i<3;i++)for(let j=0;j<3;j++){
    let X=unit(i,j),old=Phi(canonical,X),newX=Phi(ks,X);
    if((i===0)===(j===0))nearM(newX,old,'all canonical block matrix units indistinguishable');
    else nearM(newX,old.map(r=>r.map(x=>mul(x,i===0?C(alpha[0],-alpha[1]):alpha))),'exact absorber alpha cross action');
    if(i&&j)ks.forEach((K,l)=>nearM(mMul(mMul(K,X),dag(K)),mMul(mMul(canonical[l],X),dag(canonical[l])),'same individual original active branch CP map'));
   }
   near(tr(mMul(P1,Phi(ks,rhoN)))[0],.5-alpha[0]/4,'existing N1 ray and P1 read distinguish absorber completion');
   let X=unit(1,0),Y=X,p=C(1);for(let n=1;n<=4;n++){X=Phi(ks,X);Y=Phi(canonical,Y);p=mul(p,alpha);nearM(X,Y.map(r=>r.map(x=>mul(x,p))),'exact repeated absorber cross coefficient power');}
 }
 // Exact old loss null direction remains internal to the existing pointer.
 for(let j=0;j<2;j++)near(T.reduce((s,r,i)=>s+r[j]*chi[i],0),0,'original excluded loss ray orthogonal to both defect columns');
 counts.absorberAnchorCompatibilityControls=312;
}


// Original entry guard uncomputation gives full coherent absorber with no fresh record.
{
 const I=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>C(+(i===j)))),Q0=[[C(1),C(),C()],[C(),C(),C()],[C(),C(),C()]],P0=mSub(I,Q0),
 M=[[C(),C(),C()],[C(),C(1/2),C(-1/3)],[C(),C(),C(2/3)]],
 n1=[1/Math.sqrt(2),1/Math.sqrt(2),0],n2=[1/Math.sqrt(3),1/Math.sqrt(3),1/Math.sqrt(3)],n0=[1,0,0],
 outer=(v,w)=>v.map(x=>w.map(y=>C(x*y))),P1=mSub(I,outer(n1,n1)),P2=mSub(I,outer(n2,n2)),Q1=mSub(I,P1),Q2=mSub(I,P2),
 raw=[M,mMul(Q1,P0),mMul(mMul(Q2,P1),P0),mMul(mMul(mMul(Q0,P2),P1),P0),Q0],
 rot=(v,w)=>{let A=mSub(outer(w,v),outer(v,w));return mAdd(mAdd(I,A),mSc(mMul(A,A),1/(1+dot(v,w))));},
 settled=[M,mMul(rot(n1,n0),raw[1]),mMul(rot(n2,n0),raw[2]),raw[3],Q0],
 zero=()=>I.map(r=>r.map(()=>C())),phase=t=>C(Math.cos(t),Math.sin(t)),conj=z=>C(z[0],-z[1]),cp=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),
 nearM=(A,B,s)=>A.forEach((r,i)=>r.forEach((x,j)=>{near(x[0],B[i][j][0],s);near(x[1],B[i][j][1],s);})),
 chan=(ks,X)=>ks.map(k=>mMul(mMul(k,X),dag(k))).reduce(mAdd),
 unit=(i,j)=>{let A=zero();A[i][j]=C(1);return A;},
 ideal=[mAdd(M,Q0),...settled.slice(1,4)],
 guard=(blocks,p,j,z)=>{let q=mSub(I,p),a=blocks[0],b=blocks[j],O=blocks.slice();O[0]=mAdd(mMul(p,a),cp(mMul(q,b),conj(z)));O[j]=mSub(cp(mMul(q,a),z),mMul(p,b));return O;};
 nearM(raw.map(k=>mMul(dag(k),k)).reduce(mAdd),I,'original five-label complete entry instrument TP');
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){
   if((i===0)!==(j===0))nearM(chan(settled,unit(i,j)),zero(),'separate original entry abort kills anchor-live cross matrix units');
   else nearM(chan(settled,unit(i,j)),chan(ideal,unit(i,j)),'separate abort agrees on original block law');
 }
 for(let k=0;k<24;k++){
   let z=phase(k*Math.PI/12),loss=[phase((k+1)*Math.PI/13),phase((k+2)*Math.PI/17),phase((k+3)*Math.PI/19)],a=phase((2*k+1)*Math.PI/23);
   // Coherent actual old entry guard, original P1,P2,P0 steps, controlled return of raw losses.
   let B=guard([I,zero(),zero(),zero(),zero()],P0,4,z);
   for(let [p,j] of [[P1,1],[P2,2],[P0,3]])B=guard(B,p,j,loss[j-1]);
   B[1]=mMul(rot(n1,n0),B[1]);B[2]=mMul(rot(n2,n0),B[2]);
   B=B.map(A=>cp(A,a)); // one common physical whole-stage scalar
   let G=guard(B,P0,4,z); // same Julia guard acts as inverse projectively
   nearM(G[0],cp(ideal[0],a),'same original Julia entry inverse merges idle/survivor amplitudes');
   nearM(G[4],zero(),'complete entry abort coordinate returns exactly empty');
   for(let j=1;j<4;j++)nearM(G[j],cp(ideal[j],mul(a,loss[j-1])),'all original loss amplitudes preserved including independent phase');
   for(let i=0;i<3;i++)for(let j=0;j<3;j++)nearM(chan(G,unit(i,j)),chan(ideal,unit(i,j)),'full old absorber action every qutrit matrix unit');
   // An independent mismatch of idle phase in the middle is not canceled by undoing entry guard.
   let delta=phase(.31+k*Math.PI/12),X=B.slice();X[4]=cp(X[4],delta);let bad=guard(X,P0,4,z);
   nearM(bad[0],cp(mAdd(M,cp(Q0,delta)),a),'guard inverse preserves adverse intermediate relative idle phase');
   for(let i=1;i<3;i++)nearM(chan(bad,unit(i,0)),cp(chan(ideal,unit(i,0)),conj(delta)),'exact adverse cross coefficient');
 }
 counts.entryGuardUncomputeControls=24;
}


// Original atomic repeatability on the complete guarded survivor+idle branch.
{
 const normals=[[1,0,0],[1/Math.sqrt(2),1/Math.sqrt(2),0],[1/Math.sqrt(3),1/Math.sqrt(3),1/Math.sqrt(3)]],
 I=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>C(+(i===j)))),P=normals.map(v=>mSub(I,v.map(x=>v.map(y=>C(x*y))))),
 ph=t=>C(Math.cos(t),Math.sin(t)),conj=z=>C(z[0],-z[1]),cp=(A,z)=>A.map(r=>r.map(x=>mul(x,z))),abs2=z=>z[0]**2+z[1]**2,
 choi=K=>{let v=K.flat();return v.map(x=>v.map(y=>mul(x,conj(y))))},
 norm2=A=>A.flat().reduce((s,z)=>s+abs2(z),0),
 K=(p,a,c)=>[...cp(p,a).map(r=>[...r,C()]),[C(),C(),C(),c]],
 u=[C(1/Math.sqrt(2)),C(-1/Math.sqrt(2)),C()],e=[C(0),C(1),C(0)],
 proj=(v)=>v.map(x=>v.map(y=>mul(x,conj(y)))),
 matv=(A,x)=>A.map(r=>r.reduce((s,a,k)=>add(s,mul(a,x[k])),C())),
 normv=v=>Math.sqrt(v.reduce((s,z)=>s+abs2(z),0)),
 read=(r)=>r.map(x=>sc(x,1/normv(r))),
 inn=(a,b)=>a.reduce((s,x,i)=>add(s,mul(conj(x),b[i])),C());
 for(let k=0;k<24;k++)for(let j=0;j<3;j++){
  let a=ph((k+1)*Math.PI/11),c=ph(k*Math.PI/12),p=P[j],A=K(p,a,c);
  near(norm2(mSub(choi(mMul(A,A)),choi(A))),4*abs2(sub(a,c)),'rank-two full extended atomic idempotence error');
  near(norm2(mSub(choi(mMul(cp(p,a),cp(p,a))),choi(cp(p,a)))),0,'old independently active phase remains atomic');
  let v=read(matv(p,e));let x=[...v.map(z=>sc(z,Math.SQRT1_2)),C(Math.SQRT1_2)],y=matv(A,x),z=matv(A,y);
  near(1-abs2(inn(y,z)),abs2(sub(a,c))/4,'mixed active/idle single-probe repeatability certificate');
 }
 // Even a generalized unread extension with |alpha|<=1 has idempotence exactly alpha=0 or 1.
 for(let k=0;k<24;k++)for(let l=0;l<=12;l++){
   let alpha=sc(ph(k*Math.PI/12),l/12),p=P[1],q=matv(p,e),v=read(q),rho=proj([...v.map(z=>sc(z,Math.SQRT1_2)),C(Math.SQRT1_2)]);
   let Phi=X=>{let A=X.slice(0,3).map(r=>r.slice(0,3)),t=X.slice(0,3).map(r=>r[3]),b=cp([matv(p,t)],alpha)[0],O=mMul(mMul(p,A),p);return [...O.map((r,i)=>[...r,b[i]]),[...b.map(conj),X[3][3]]]};
   let once=Phi(rho),twice=Phi(once);
   near(norm2(mSub(twice,once)),abs2(sub(mul(alpha,alpha),alpha))/2,'unread atomic extension idempotence deficit');
 }
 let path=e;for(let j of [1,2,0]){path=matv(P[j],path);test(normv(path)>0,'old n1 coherent active route remains nonzero through every sharp old projector');}
 counts.fullAtomicRepeatabilityControls=384;
}


// Old retained-face theorem applied to the actual guarded algebra, with/without original return.
{
 const I=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>C(+(i===j)))),
 rays=[[1,0,0,0],[1,1,0,0],[1,1,1,0]].map(v=>v.map(x=>C(x/Math.hypot(...v)))),
 e=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>C(+(i===j)))),
 conj=x=>C(x[0],-x[1]),out=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),
 Q=rays.map(v=>out(v,v)),P=Q.map(x=>mSub(I,x)),cp=(A,z)=>A.map(r=>r.map(x=>mul(x,z))),ph=t=>C(Math.cos(t),Math.sin(t)),
 trace=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),matv=(A,v)=>A.map(r=>r.reduce((s,x,i)=>add(s,mul(x,v[i])),C())),
 abs2=z=>z[0]**2+z[1]**2,norm=v=>Math.sqrt(v.reduce((s,x)=>s+abs2(x),0)),
 nearM=(A,B,s)=>A.forEach((r,i)=>r.forEach((x,j)=>{near(x[0],B[i][j][0],s);near(x[1],B[i][j][1],s);})),
 inner=(a,b)=>a.reduce((s,x,i)=>add(s,mul(conj(x),b[i])),C()),Qa=out(e[3],e[3]),
 liveProj=mSub(I,Qa);
 // All original pair products generate live outer products; n_i span via unit determinant on unnormalized rows.
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){let ov=inner(rays[i],rays[j])[0];test(ov>0,'old three nonorthogonal loss normals positive overlap');nearM(mMul(Q[i],Q[j]),mSc(out(rays[i],rays[j]),ov),'original projector pair products span all live rank-one dyads');}
 const v0=e[0],v1=e[1],v2=e[2],E=[v0,v1,v2,e[3]];
 for(let k=0;k<24;k++){
  let z=ph(k*Math.PI/12),U=mAdd(mSub(mSub(I,Q[0]),Qa),mAdd(cp(out(e[3],e[0]),z),cp(out(e[0],e[3]),conj(z))));
  nearM(mMul(U,U),I,'original guard involution on old live+idle sector');
  nearM(mMul(U,Qa),cp(out(e[0],e[3]),conj(z)),'same guard supplies cross dyad from existing abort projector');
  for(let i=0;i<3;i++){
   nearM(mMul(out(e[i],e[0]),mMul(U,Qa)),cp(out(e[i],e[3]),conj(z)),'guard and live dyad generate each live-idle matrix unit');
   nearM(mMul(P[i],Qa),Qa,'original live projector alone preserves idle central block');
  }
  let O=mMul(mMul(U,P[1]),U),live=e[1],coeff=[1/3,1/3,2/5];
  for(let stage=0;stage<3;stage++){
    let j=[1,2,0][stage];live=matv(P[j],live);
    // After initial n1 guard, success amplitude is live/sqrt2, idle z/sqrt2.
    let v=live.slice();v[3]=z;let s=norm(v);v=v.map(x=>sc(x,1/s));let rho=out(v,v);
    nearM(mMul(mMul(P[j],rho),P[j]),rho,'actual coherent source lies in guarded retained face');
    for(let m=0;m<24;m++){
     let alpha= (m===0? C():ph(m*Math.PI/12)),R=rho.map((r,i)=>r.map((x,l)=>((i===3)!==(l===3))?mul(x,i===3?conj(alpha):alpha):x));
     near(trace(mMul(O,R))[0]-trace(mMul(O,rho))[0],coeff[stage]*(1-alpha[0]),'old guard-return P1 detects exact retained-face cross disturbance');
     nearM(mMul(mMul(P[j],R),P[j]),R,'adverse output has same retained face');
     // Without same original guard, each accessible live-only projector sees identical state.
     for(let t=0;t<3;t++)near(trace(mMul(P[t],R))[0],trace(mMul(P[t],rho))[0],'separated old live readouts blind to cross coherence');
    }
  }
 }
 counts.guardedRetainedFaceControls=1728;
}


// An existing coherent guarded copy of original N1 encodes the guard-return phase without a supplied inverse.
{
 const I=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>C(+(i===j)))),E=Array.from({length:4},(_,i)=>I.map((r,j)=>C(+(i===j)))),
 s=E[0],x=E[1],u=E[2],a=E[3],conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(p=>w.map(q=>mul(p,conj(q)))),
 S=out(s,s),A=out(a,a),X=out(x,x),Q=out(s.map((v,i)=>sc(add(v,x[i]),Math.SQRT1_2)),s.map((v,i)=>sc(add(v,x[i]),Math.SQRT1_2))),
 cp=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),ph=t=>C(Math.cos(t),Math.sin(t)),abs2=v=>v[0]**2+v[1]**2,
 matv=(M,v)=>M.map(r=>r.reduce((p,w,i)=>add(p,mul(w,v[i])),C())),norm2=M=>M.flat().reduce((s,w)=>s+abs2(w),0),
 nearM=(L,R,msg)=>L.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],R[i][j][0],msg);near(v[1],R[i][j][1],msg);})),
 nearV=(L,R,msg)=>L.forEach((v,i)=>{near(v[0],R[i][0],msg);near(v[1],R[i][1],msg);}),
 support=mAdd(S,A),T=(p,q)=>mAdd(mAdd(mSub(I,support),mSc(support,Math.SQRT1_2)),mSc(mSub(mMul(q,p),mMul(p,q)),Math.SQRT2)),
 base=mSc(mAdd(X,A),1/2);
 for(let k=0;k<24;k++){
   let z=ph(k*Math.PI/12),ep=cp(out(x,a),conj(z));
   for(let t=0;t<24;t++)for(let m=0;m<=4;m++){
     let alpha=sc(ph(t*Math.PI/12),m/4),R=mAdd(base,mSc(mAdd(cp(ep,alpha),dag(cp(ep,alpha))),1/2)),
     W=mSc(mMul(mMul(mMul(mMul(S,Q),X),R),A),4),want=cp(out(s,a),mul(alpha,conj(z)));
     nearM(W,want,'original source projectors extract guarded coherence with no inverse');
     near(norm2(W),abs2(alpha),'reconstructed cross amplitude squared norm exact');
     if(m===0)continue;
     let V=mSc(W,4/m),mid=mSc(mAdd(support,mAdd(V,dag(V))),1/2),
     U=mMul(T(mid,S),T(A,mid));
     nearM(mMul(mid,mid),mid,'source-derived midpoint is exact projector');
     nearM(mMul(dag(U),U),I,'original canonical ray transports compose to unitary');
     nearV(matv(U,x),x,'old guarded return preserves first active direction');nearV(matv(U,u),u,'old guarded return preserves second active direction');
     nearV(matv(U,a.map(v=>mul(z,v))),s.map(v=>mul(ph(t*Math.PI/12),v)),'source-derived return matches physical phase of accessible cross amplitude');
     if(t===0&&m===4)nearV(matv(U,a.map(v=>mul(z,v))),s,'pure inherited coherent guard return exact for any unknown initial phase');
     nearM(mMul(U,mMul(A,dag(U))),S,'returns guarded anchor support to original carrier support');
   }
 }
 counts.guardReturnSourceReferenceControls=2880;
}


// Ordinary guarded source versus exact original qutrit writer token as quantum program.
{
 const C0=C(),C1=C(1),I=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>C(+(i===j)))),A=[[C1,C0,C0],[C0,C0,C0],[C0,C0,C0]],P=mSub(I,A),Z=I.map(r=>r.map(()=>C())),
 conj=z=>C(z[0],-z[1]),cp=(M,z)=>M.map(r=>r.map(x=>mul(x,z))),ph=t=>C(Math.cos(t),Math.sin(t)),
 nearM=(L,R,s)=>L.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],R[i][j][0],s);near(v[1],R[i][j][1],s);})),
 rd=M=>M[0].map((_,j)=>M.map(r=>conj(r[j]))),
 rect=(blocks)=>blocks[0].map((_,i)=>blocks.flatMap(B=>B[i])),
 mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>add(s,mul(x,B[k][j])),C()))),
 apply=(blocks,zs)=>blocks.map((B,i)=>cp(B,zs[i])).reduce(mAdd),
 out=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),
 inner=(a,b)=>a.reduce((s,x,i)=>add(s,mul(conj(x),b[i])),C()),norm2=v=>v.reduce((s,z)=>s+z[0]**2+z[1]**2,0);
 const ordinary=[A,P],token1=[A,P,Z],token2=[Z,A,P],K=rect(ordinary),T1=rect(token1),T2=rect(token2);
 nearM(mm(K,rd(K)),I,'ordinary coherent-return program success contraction');
 const PI=mm(rd(T1),T1),PJ=mm(rd(T2),T2);
 for(let i=0;i<9;i++)for(let j=0;j<9;j++){const exp=(i===j&&((i<3&&i===0)||(i>=3&&i<6)||(i>=6&&i!==6)))?1:0;near(add(PI[i][j],PJ[i][j])[0],exp,'old token two success effects form positive contraction');}
 const e0=[C1,C0,C0],e1=[C0,C1,C0],Q0=mSc(mAdd(out(e0,e0),out(e1,e1)),1/2),Qm=mSc(out(e0,e1),1/2),Qp=mSc(out(e1,e0),1/2),
 Gblocks=[mSc(Qm,Math.SQRT2),mSc(Q0,Math.SQRT2),mSc(Qp,Math.SQRT2)],GP=rect(Gblocks);
 nearM(mm(GP,rd(GP)),mSc(Q0,2),'sharp projector token program contraction');
 const tokenM=mSc(Qm,2/Math.sqrt(3)),tokenP=mSc(Qp,2/Math.sqrt(3)),tokenC=mSc(mSub(mSc(Q0,6),I),1/(3*Math.sqrt(3)));
 near(norm2(tokenM.flat()),1/3,'actual token negative Fourier norm');near(norm2(tokenP.flat()),1/3,'actual token positive Fourier norm');near(norm2(tokenC.flat()),1/3,'actual token zero mode norm');
 for(let t=0;t<48;t++){
   let z=ph(t*Math.PI/24),Q=mAdd(Q0,mAdd(cp(Qm,conj(z)),cp(Qp,z))),L=mAdd(cp(A,conj(z)),P),modes=[sc(conj(z),1/Math.sqrt(3)),C(1/Math.sqrt(3)),sc(z,1/Math.sqrt(3))];
   nearM(mAdd(tokenC,mAdd(cp(tokenM,conj(z)),cp(tokenP,z))),mSc(mSub(mSc(Q,6),I),1/(3*Math.sqrt(3))),'actual original qutrit selected token Fourier coefficients');
   nearM(apply(ordinary,[C(Math.SQRT1_2),sc(z,Math.SQRT1_2)]),cp(L,sc(z,Math.SQRT1_2)),'single ordinary program achieves exact return half probability');
   nearM(apply(token1,modes),mSc(L,1/Math.sqrt(3)),'actual token first return success');
   nearM(apply(token2,modes),cp(L,sc(z,1/Math.sqrt(3))),'actual token second return success');
   nearM(apply(Gblocks,modes),mSc(Q,Math.sqrt(2/3)),'old token achieves exact guarded projector at two thirds coefficient');
   for(let i=0;i<3;i++)for(let j=0;j<3;j++){let R=out(I[i],I[j]),V=apply(token1,modes),W=apply(token2,modes);
     nearM(mAdd(mMul(mMul(V,R),rd(V)),mMul(mMul(W,R),rd(W))),mSc(mMul(mMul(L,R),rd(L)),2/3),'two token successes recover exact return CP map on all units');}
 }
 counts.ordinaryVsTokenGuardProgramControls=48;
}


// Original token ket/dual guard synchronization and exact phase-character return resource.
{
 const I=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>C(+(i===j)))),Z=I.map(r=>r.map(()=>C())),A=[[C(1),C(),C()],[C(),C(),C()],[C(),C(),C()]],P=mSub(I,A),D=mSub(A,P),
 conj=z=>C(z[0],-z[1]),cp=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),ph=t=>C(Math.cos(t),Math.sin(t)),
 mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>add(s,mul(x,B[k][j])),C()))),
 rd=M=>M[0].map((_,j)=>M.map(r=>conj(r[j]))),
 nearM=(L,R,s)=>L.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],R[i][j][0],s);near(v[1],R[i][j][1],s);})),
 rect=B=>B[0].map((_,i)=>B.flatMap(M=>M[i])),
 blk=(A,B,C,D)=>[...A.map((r,i)=>[...r,...B[i]]),...C.map((r,i)=>[...r,...D[i]])],
 J=z=>blk(P,cp(A,conj(z)),cp(A,z),mSc(P,-1)),swap=blk(Z,I,I,Z),sign=blk(D,Z,Z,D),
 token=[[2,3,0],[3,2,0],[0,0,-1]].map(r=>r.map(v=>v/(3*Math.sqrt(3)))),
 key=v=>v.join(','),addw=(a,b)=>a.map((x,i)=>x+b[i]),
 groups=(ket,bra)=>{let g=new Map();for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(token[i][j]){let c=addw(i===0?ket:[0,0],j===0?bra:[0,0]);let k=key(c);g.set(k,(g.get(k)||0)+token[i][j]**2);}return g;},
 make=(ket,bra)=>{let g=groups(ket,bra),chars=[...g.keys()].map(x=>x.split(',').map(Number)),p=chars.map(c=>g.get(key(c))),pairs=[];
 for(let i=0;i<chars.length;i++){let j=chars.findIndex(c=>key(c)===key(addw(chars[i],[1,0])));if(j>=0)pairs.push([i,j,Math.min(p[i],p[j])]);}
 return {chars,p,pairs};};
 const modes=[make([0,0],[0,0]),make([1,0],[0,0]),make([0,0],[-1,0]),make([1,0],[-1,0]),make([1,0],[1,0]),make([1,0],[0,1])],
 expected=[0,13/27,13/27,2/3,1/3,1/3];
 for(let p=0;p<modes.length;p++){
   let {chars,p:weights,pairs}=modes[p],prob=pairs.reduce((s,x)=>s+x[2],0);near(weights.reduce((s,x)=>s+x,0),1,'actual original token phase weight normalization');near(prob,expected[p],'sharp guarded token phase-mode return capacity');
   let blocks=pairs.map(([i,j,c])=>chars.map((_,k)=>k===i?mSc(A,Math.sqrt(c/weights[i])):k===j?mSc(P,Math.sqrt(c/weights[j])):Z)),
   eff=blocks.map(B=>{let K=rect(B);return mm(rd(K),K);}).reduce(mAdd,Array.from({length:3*chars.length},()=>Array.from({length:3*chars.length},()=>C())));
   for(let i=0;i<eff.length;i++)for(let j=0;j<eff.length;j++){if(i===j)test(eff[i][j][0]<=1+1e-12,'optimal phase-character success contractions');else near(eff[i][j][0],0,'orthogonal target sectors give diagonal success effect');}
   for(let k=0;k<24;k++){
    let theta=k*Math.PI/12,eta=(k*2+1)*Math.PI/13,z=ph(theta),L=mAdd(cp(A,conj(z)),P),amp=chars.map((c,i)=>sc(ph(c[0]*theta+c[1]*eta),Math.sqrt(weights[i])));
    for(let b=0;b<blocks.length;b++){
      let [i,j,c]=pairs[b],out=blocks[b].map((M,l)=>cp(M,amp[l])).reduce(mAdd);
      nearM(out,cp(L,sc(ph(chars[j][0]*theta+chars[j][1]*eta),Math.sqrt(c))),'phase-character matched Kraus exact guarded return');
    }
   }
 }
 for(let k=0;k<48;k++){let z=ph(k*Math.PI/24);nearM(mm(mm(sign,swap),mm(J(z),swap)),J(conj(z)),'same original Julia with swapped labels and fixed P0 sign realizes conjugate gate');}
 counts.tokenDualPhaseBindingControls=144;
}


// Exact original exchange phase-routing interface, actual paired carrier and old K2 herald.
{
 const C0=C(),I3=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),cp=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),ph=t=>C(Math.cos(t),Math.sin(t)),
 norm2=v=>v.reduce((s,x)=>s+x[0]**2+x[1]**2,0),outer=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,s)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],s);near(v[1],B[i][j][1],s);})),
 trace=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),
 q=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],Q=outer(q,q),
 rho=[[C(),C(),C()],[C(),C(9/14),C(-Math.sqrt(12)/14)],[C(),C(-Math.sqrt(12)/14),C(5/14)]],
 K=mSc(mAdd(I3,Q),Math.SQRT1_2),raw=mMul(mMul(K,rho),dag(K)),den=trace(raw)[0],sigma=mSc(raw,1/den),
 tok=[[2,3,0],[3,2,0],[0,0,-1]].flat().map(x=>C(x/(3*Math.sqrt(3)))),
 J=mSc(I3,0),idx=(a,b,c)=>(a*3+b)*3+c,i1=idx(2,1,0),i2=idx(0,1,2),
 swap=i=>i===i1?i2:i===i2?i1:i,cv=i=>i%3,mid=i=>Math.floor(i/3)%3,
 mat=Array.from({length:27},(_,i)=>Array.from({length:27},(_,j)=>mul(mul(tok[Math.floor(i/3)],conj(tok[Math.floor(j/3)])),sigma[cv(i)][cv(j)]))),
 K2effect=[[C(),C(),C()],[C(),C(),C()],[C(),C(),C(1/3)]],
 redTok=(R)=>Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>[0,1,2].reduce((s,c)=>add(s,R[3*i+c][3*j+c]),C()))),
 redC=(R)=>Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>Array.from({length:9},(_,k)=>R[3*k+i][3*k+j]).reduce(add,C())));
 near(den,55/56,'original matched paired focus density');near(sigma[2][2][0],2/11,'actual old paired carrier u population');
 for(let i=0;i<27;i++)if(mid(i)!==1)near(swap(i),i,'stock exchange identity outside old dual marker x');
 for(let k=0;k<24;k++){
   let z=ph(k*Math.PI/12),D=i=>cv(i)===0?z:C(1),d=Array.from({length:27},(_,i)=>mul(D(swap(i)),conj(D(i)))),
   tt=tok.map((v,i)=>i===1?mul(v,z):v),phi=outer(tok,tok),tag=outer(tt,tt),
   output=mat.map((r,i)=>r.map((v,j)=>mul(v,mul(d[i],conj(d[j]))))),
   hit=Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>sc(output[3*i+2][3*j+2],1/3))),p=trace(hit)[0];
   near(p,2/33,'actual old terminal K2 hit independent of unknown phase');
   nearM(mSc(hit,1/p),tag,'old K2 heralds exact single tok entry phase with same occurrence');
   nearM(redTok(output),mAdd(mSc(phi,9/11),mSc(tag,2/11)),'unread mixed phase token exact');
   near(norm2(tt),1,'heralded token normalized');
   // Actual token B=x weight 13/27; remaining unchanged block overlap with reciprocal ideal.
   let ideal=tok.map((v,i)=>mul(v,mul(Math.floor(i/3)===0?z:C(1),i%3===0?conj(z):C(1)))),
   cross=tok.reduce((s,v,i)=>i%3===1?s:add(s,mul(conj(v),ideal[i])),C());
   near(cross[0],(5+9*z[0])/27,'stock exchange inaccessible dual-block overlap real');
   near(cross[1],-9*z[1]/27,'stock exchange inaccessible dual-block overlap imag');
   near(tok.filter((_,i)=>i%3===1).reduce((s,v)=>s+v[0]**2+v[1]**2,0),13/27,'original exchange controlled dual marker weight');
 }
 near((17/27)**2,289/729,'exact adverse sign reciprocal-token fidelity upper bound');
 // Closed paired Julia return word parity: if both live and idle labels return, gate count even.
 let words=[{l:0,a:0,n:0,e:0}],closed=0;
 for(let k=1;k<=8;k++){words=words.flatMap(w=>[{...w,l:1-w.l,a:1-w.a},{...w,a:1-w.a,n:w.n+1,e:w.e+(w.a===0?1:-1)},{...w,a:1-w.a,n:w.n+1,e:w.e+(w.a===0?-1:1)}]);for(let w of words)if(w.l===0&&w.a===0){test(w.n%2===0&&w.e%2===0,'actual closed guard/label swap word carries even phase exponent');closed++;}}
 counts.closedGuardParityControls=closed;
 counts.stockExchangePhaseRoutingControls=24;
}


// Original Fourier/phase ports and same Julia synthesize exact signed carrier phase with temporary label reset.
{
 const I3=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>C(+(i===j)))),Q=[[C(1),C(),C()],[C(),C(),C()],[C(),C(),C()]],P=mSub(I3,Q),O=Q.map(r=>r.map(()=>C())),
 conj=z=>C(z[0],-z[1]),ph=t=>C(Math.cos(t),Math.sin(t)),cp=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),
 blk=(A,B,C,D)=>[...A.map((r,i)=>[...r,...B[i]]),...C.map((r,i)=>[...r,...D[i]])],
 U=z=>blk(P,cp(Q,conj(z)),cp(Q,z),mSc(P,-1)),
 H=mSc(blk(I3,I3,I3,mSc(I3,-1)),Math.SQRT1_2),S=blk(I3,O,O,cp(I3,C(0,1))),Sd=dag(S),
 chain=(z1,z2,z3)=>[H,S,U(z3),Sd,U(z2),H,S,U(z1)].reduce(mMul),
 nearM=(A,B,s)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],s);near(v[1],B[i][j][1],s);})),
 I6=blk(I3,O,O,I3),blocks=V=>[V.slice(0,3).map(r=>r.slice(0,3)),V.slice(3).map(r=>r.slice(0,3))];
 nearM(mMul(H,H),I6,'old binary Fourier is involution');
 for(let k=0;k<24;k++)for(let l=0;l<24;l++){
   let z1=ph(k*Math.PI/12),z2=ph(l*Math.PI/12),z3=ph((k+2*l)*Math.PI/12),V=chain(z1,z2,z3),B=blocks(V),
   lambda=mul(z2,conj(z3)),active=mAdd(P,cp(Q,sc(z1,lambda[0]))),loss=cp(Q,mul(z1,C(0,lambda[1])));
   nearM(mMul(dag(V),V),I6,'closed original Julia Fourier sequence unitary');
   nearM(B[0],active,'exact signed phase and intermediate drift on returned label');
   nearM(B[1],loss,'exact intermediate drift leakage into old temporary label');
   let clean=blocks(chain(z1,z2,z2));
   nearM(clean[0],mAdd(P,cp(Q,z1)),'exact first guard signed phase with later gates matched independently');
   nearM(clean[1],O,'same old two-state label fully restored for every input');
   // The parity blind counterexample with different second/third physical phases but no label leakage.
   let bad=blocks(chain(z1,z2,sc(z2,-1)));
   nearM(bad[0],mSub(P,cp(Q,z1)),'pi drift gives wrong relative sign while label is empty');
   nearM(bad[1],O,'pi drift escapes record-empty check');
 }
 for(let k=0;k<24;k++)for(let m=0;m<24;m++){
   let z=ph(k*Math.PI/12),w=ph(m*Math.PI/12),W=blk(I3,O,O,cp(I3,w)),Hw=mMul(mMul(W,H),dag(W)),
   V=[Hw,S,U(z),Sd,U(z),Hw,S,U(z)].reduce(mMul),B=blocks(V);
   nearM(B[0],mAdd(P,cp(Q,mul(z,conj(w)))),'same physical Fourier frame extracts relative Julia/Fourier phase');
   nearM(B[1],O,'matched unknown Fourier frame still returns temporary label');
 }
 counts.signedGuardFourierControls=1152;
}


// Same-occurrence original raw ray: carrier sharp branch steers physical Fourier-basis record.
{
 const C0=C(),C1=C(1),I2=[[C1,C0],[C0,C1]],ph=t=>C(Math.cos(t),Math.sin(t)),conj=z=>C(z[0],-z[1]),
 cp=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 abs2=z=>z[0]**2+z[1]**2,inner=(v,w)=>v.reduce((s,x,i)=>add(s,mul(conj(x),w[i])),C()),
 norm2=v=>v.reduce((s,x)=>s+abs2(x),0),nearM=(A,B,s)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],s);near(v[1],B[i][j][1],s);})),
 trace=A=>A.reduce((s,r,i)=>add(s,r[i]),C());
 // Coherent state with record rows (live,idle), old carrier columns (live,anchor).
 for(let k=0;k<24;k++)for(let p of [.1,.2,.3,.4,.5,2/3,.8,.9]){
   let q=1-p,z=ph(k*Math.PI/12),D=[[C(Math.sqrt(p)),C0],[C0,sc(z,Math.sqrt(q))]],
   Di=[[C(1/Math.sqrt(p)),C0],[C0,sc(conj(z),1/Math.sqrt(q))]],
   n=[C(Math.sqrt(p)),C(Math.sqrt(q))],m=[C(Math.sqrt(q)),C(-Math.sqrt(p))],Q=out(n,n),P=out(m,m),
   B=mMul(mMul(D,Q),Di),F=mMul(mMul(D,P),Di),plus=[C(p),sc(z,q)],minus=[C(Math.sqrt(p*q)),sc(z,-Math.sqrt(p*q))];
   // Local carrier branch on this pair equals exact pointer action B or F on same physical state.
   nearM(mMul(B,D),mMul(D,Q),'actual sharp carrier branch mirrors relational pointer operation');
   nearM(mMul(F,D),mMul(D,P),'actual complementary carrier branch mirrors pointer operation');
   nearM(mMul(B,B),B,'mirrored branch an idempotent on occupied pointer support');
   near(norm2(plus),p*p+q*q,'conditional old Qn probability');near(norm2(minus),2*p*q,'conditional old Pn probability');
   let s1=plus.map(v=>sc(v,1/Math.sqrt(norm2(plus)))),s2=minus.map(v=>sc(v,1/Math.sqrt(norm2(minus))));
   near(abs2(inner(s1,s2)),(2*p-1)**2/(2*(p*p+q*q)),'old source phase record conditional overlap');
   let normB=B.flat().reduce((s,z)=>s+abs2(z),0);near(normB,2*(p*p+q*q),'mirrored rank-one projector squared operator norm');
   const d1=out(s1,s1),d2=out(s2,s2);
   if(p===.5){
     nearM(B,d1,'balanced original N1 exact sharp pointer Fourier projector');
     nearM(F,d2,'balanced original N1 exact complementary pointer Fourier projector');
     nearM(mAdd(d1,d2),I2,'balanced same-source pointer reference orthogonal complete basis');
     near(Math.sqrt(1-abs2(inner(s1,s2))),1,'balanced coherent same occurrence record states perfectly distinguishable');
     near(d1[0][0][0]-d2[0][0][0],0,'balanced dephased record states identical diagonals');
   }
   if(p===2/3){near(normB,10/9,'raw N2 tilted mirror is noncontractive');near(abs2(inner(s1,s2)),1/10,'raw N2 conditional phase rays not orthogonal');near(Math.abs(d1[0][0][0]-d2[0][0][0]),.3,'raw N2 dephased output contrast');}
   // Same original guard phase covariantly rotates every conditional pointer record; no separate phase frame.
   let W=[[C1,C0],[C0,z]],Qpure=out([C(p),C(q)],[C(p),C(q)]);nearM(out(plus,plus),mMul(mMul(W,Qpure),dag(W)),'source-generated reference tracks same guard phase');
 }
 counts.sameOccurrenceFourierReferenceControls=192;
}


// Two same-source balanced guarded references with old sharp outcomes retained/unread.
{
 const C0=C(),C1=C(1),ph=t=>C(Math.cos(t),Math.sin(t)),conj=z=>C(z[0],-z[1]),abs2=z=>z[0]**2+z[1]**2,
 cp=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 tensor=(v,w)=>v.flatMap(x=>w.map(y=>mul(x,y))),trace=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),
 nearM=(A,B,s)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],s);near(v[1],B[i][j][1],s);})),
 inner=(v,w)=>v.reduce((s,x,i)=>add(s,mul(conj(x),w[i])),C()),norm2=v=>v.reduce((s,x)=>s+abs2(x),0),
 ket=(z,s)=>[C(Math.SQRT1_2),sc(z,s*Math.SQRT1_2)],I2=[[C1,C0],[C0,C1]],I4=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>C(+(i===j)))),
 anti=out([C0,C(Math.SQRT1_2),C(-Math.SQRT1_2),C0],[C0,C(Math.SQRT1_2),C(-Math.SQRT1_2),C0]),
 sym=out([C0,C(Math.SQRT1_2),C(Math.SQRT1_2),C0],[C0,C(Math.SQRT1_2),C(Math.SQRT1_2),C0]),
 even=mSub(mSub(I4,anti),sym),
 redA=R=>Array.from({length:2},(_,i)=>Array.from({length:2},(_,j)=>add(R[2*i][2*j],R[2*i+1][2*j+1]))),
 redB=R=>Array.from({length:2},(_,i)=>Array.from({length:2},(_,j)=>add(R[i][j],R[2+i][2+j]))),
 pin=R=>[anti,sym,even].map(q=>mMul(mMul(q,R),q)).reduce(mAdd);
 for(let k=0;k<24;k++)for(let l=0;l<24;l++){
   let z1=ph(k*Math.PI/12),z2=ph(l*Math.PI/12),cd=mul(conj(z1),z2)[0],sd=mul(conj(z1),z2)[1];
   // Direct same-carrier guard isometry and original Q1/P1 branches on the actual two-axis source.
   const G=z=>[[C1,C0],[C0,C0],[C0,C0],[C0,z]],rm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>add(s,mul(x,B[k][j])),C()))),
   apply=(s,z,t)=>{let g=tensor([C1,C0],[C1,C0]);g=G(z).map(r=>inner(r.map(v=>conj(v)),ket(C1,s)));let target=ket(C1,t),P=out(target,target),Y=[g.slice(0,2),g.slice(2)].flatMap(v=>P.map(r=>r.reduce((acc,x,i)=>add(acc,mul(x,v[i])),C())));return Y;};
   for(let s of [-1,1])for(let t of [-1,1]){
     let actual=apply(s,z1,t),expect=tensor(ket(z1,s*t),ket(C1,t)).map(v=>sc(v,Math.SQRT1_2));
     nearM([actual],[expect],'direct original qutrit-span guard and sharp outcome gives exact paired phase ray');
   }
   let ghz=[C(Math.SQRT1_2),C0,C0,C0,C0,C0,C0,sc(mul(z1,z2),Math.SQRT1_2)],tw=ph(.37),alt=[...ghz];alt[7]=sc(mul(mul(z1,tw),mul(z2,conj(tw))),Math.SQRT1_2);
   nearM([ghz],[alt],'without intervening old sharp event successive guards only retain product phase');
   let tot=0;
   for(let s2 of [-1,1]){
     let states=[];
     for(let s1 of [-1,1]){
       // Actual two repeated old guarded sharp carrier outcomes: each amplitude factor 1/sqrt2.
       let p1=ket(z1,s1),p2=ket(z2,s1*s2),c=ket(C1,s2),branch=sc(C1,1/2),
       amp=tensor(tensor(p1,p2),c).map(v=>mul(v,branch));
       near(norm2(amp),1/4,'all four successive original source outcomes accounted');
       let r=out(tensor(p1,p2),tensor(p1,p2));states.push(r);tot+=norm2(amp);
       near(trace(mMul(anti,r))[0],(1-s2*cd)/4,'same-source signed antisymmetric comparison');
       let R=pin(r),diff=mSub(redA(R),redA(r));
       let d=Math.hypot(diff[0][0][0],diff[0][1][0],diff[0][1][1]);
       near(d,.5,'pure prior reference fully dephased by complete three-port pinching');
       let oldPin=mAdd(mMul(mMul(anti,r),anti),mMul(mMul(mSub(I4,anti),r),mSub(I4,anti))),od=mSub(redA(oldPin),redA(r));near(od[0][0][0]**2+od[0][1][0]**2+od[0][1][1]**2,(1-s2*cd)/8,'old two-outcome swap pinching pure reference disturbance');
     }
     let rho=mSc(mAdd(states[0],states[1]),1/2),R=pin(rho);
     nearM(redA(rho),mSc(I2,1/2),'earlier individual reference marginal phase blind');nearM(redB(rho),mSc(I2,1/2),'later individual reference marginal phase blind');
     near(trace(mMul(anti,rho))[0],(1-s2*cd)/4,'unread earlier sign still retains relative phase');
     near(trace(mMul(sym,rho))[0],(1+s2*cd)/4,'two original coherent odd ports complementary');
     near(trace(mMul(even,rho))[0],.5,'always-inconclusive even history charge');
     nearM(redA(R),redA(rho),'nonselective parity comparison preserves earlier unread marginal');nearM(redB(R),redB(rho),'nonselective parity comparison preserves later unread marginal');
     let dif=mSub(R,rho);near(Math.sqrt(dif.flat().reduce((s,v)=>s+abs2(v),0)),Math.abs(sd)/(2*Math.sqrt(2)),'full sign-unread joint correlation disturbance exact Frobenius');
     if(Math.abs(sd)<1e-12)nearM(R,rho,'exact aligned/opposed unread joint relational state nondisturbed');
     near(trace(mMul(anti,mSc(I4,1/4)))[0],.25,'independently matched marginals erase relational phase');
   }
   near(tot,1,'complete successive original carrier outcomes sum one');
 }
 counts.sameSourceRelativeReferenceControls=576;
}


// Successive original same-carrier outcomes: intrinsic higher-order relational phase memory.
{
 const ph=t=>C(Math.cos(t),Math.sin(t)),conj=z=>C(z[0],-z[1]),abs2=z=>z[0]**2+z[1]**2,
 pop=x=>{let n=0;while(x){n+=x&1;x>>=1}return n},bit=(b,j)=>(b>>j)&1,
 mulall=v=>v.reduce(mul,C(1)),nearC=(x,y,s)=>{near(x[0],y[0],s);near(x[1],y[1],s);};
 let words=0;
 for(let n=1;n<=6;n++){
   let N=1<<n,z=Array.from({length:n},(_,j)=>ph((j+1)*(j+2)*.31));
   let amp=Array.from({length:N},(_,b)=>mulall(z.filter((_,j)=>bit(b,j))));
   for(let last of [-1,1]){
    // The signs t_j=s_(j-1)s_j arise from actual original outcomes, s0=+1, s_n fixed.
    let signs=[];
    for(let m=0;m<(1<<(n-1));m++){
      let prev=1,b=0;for(let j=0;j<n;j++){let s=j===n-1?last:(bit(m,j)?-1:1);if(prev*s<0)b|=1<<j;prev=s;}
      signs.push(b);near((-1)**pop(b),last,'actual source history sign parity');
    }
    const rho=Array.from({length:N},(_,b)=>Array.from({length:N},(_,c)=>{
      let sign=signs.reduce((x,m)=>x+(-1)**pop(m&(b^c)),0)/signs.length;
      let v=sc(mul(amp[b],conj(amp[c])),sign/N);
      let want=b===c?C(1/N):((b^c)===N-1?sc(mul(amp[b],conj(amp[c])),last/N):C());
      nearC(v,want,'all unread intermediate outcomes produce exact n-body relational density');return v;
    }));
    // Every proper partial trace follows from tracing just one individual record.
    for(let j=0;j<n;j++){
     let ids=Array.from({length:N},(_,i)=>i).filter(b=>!bit(b,j));
     for(let b of ids)for(let c of ids)nearC(add(rho[b][c],rho[b|(1<<j)][c|(1<<j)]),C(b===c?2/N:0),'every omitted record destroys all earlier phase correlation');
    }
    let pairs=0,diag=0;
    for(let b=0;b<N;b++)for(let c=0;c<N;c++)if(pop(b)===pop(c)){
      if(b===c)diag+=rho[b][c][0];else if(b<c&&abs2(rho[b][c])>1e-15){pairs++;near(abs2(rho[b][c]),1/N**2,'balanced complementary phase block pure conditional amplitude');}
    }
    near(diag,1,'common phase invariant trace');
    let num=n%2?0:Array.from({length:N},(_,i)=>i).filter(i=>pop(i)===n/2).length;
    near(pairs,num/2,'common phase twirl retains only balanced complement pairs');
    words+=signs.length;
   }
 }
 for(let k=0;k<24;k++)for(let l=0;l<24;l++){
   let z=[ph(k*Math.PI/12),ph(l*Math.PI/12),ph((k+2)*Math.PI/13),ph((l+4)*Math.PI/17)],delta=mul(mul(z[0],z[3]),conj(mul(z[1],z[2]))),
   common=ph(.71),z2=z.map(v=>mul(v,common)),same=mul(mul(z2[0],z2[3]),conj(mul(z2[1],z2[2])));
   nearC(delta,same,'four-source difference of two differences independent common phase');
   for(let s of [-1,1]){
    let plus=(1+s*delta[0])/16,minus=(1-s*delta[0])/16;near(plus+minus,1/8,'four-record relative comparison conclusive charge-pair weight');
    let d=mul(C(s),delta),B=[[C(1/16),sc(conj(d),1/16)],[sc(d,1/16),C(1/16)]],sym=[[C(.5),C(.5)],[C(.5),C(.5)]],anti=[[C(.5),C(-.5)],[C(-.5),C(.5)]],R=mAdd(mMul(mMul(sym,B),sym),mMul(mMul(anti,B),anti)),diff=mSub(R,B);
    near(diff[0][0][0],0,'four-reference comparison preserves old populations');near(Math.hypot(diff[1][0][0],diff[1][0][1]),Math.abs(delta[1])/16,'four-record exact joint disturbance equals only relative-phase imaginary component');
    let phase=ph(.31),u=ph(.41),v=[C(1),phase,u,mul(phase,u)];let equal=mul(mul(v[0],v[3]),conj(mul(v[1],v[2])));nearC(equal,C(1),'two equal relative differences produce exact same-comparison port');
   }
   let flip=z.map((v,i)=>i===0||i===2?sc(v,-1):v);
   for(let b=0;b<16;b++)if(pop(b)===2){let val=mulall(z.map((v,j)=>bit(b,j)?conj(v):v)),vv=mulall(flip.map((v,j)=>bit(b,j)?conj(v):v));nearC(val,vv,'even sign flips invisible to full balanced relative character family');}
 }
 counts.higherOrderRelationalPhaseControls=words+576;
}


// Hierarchical coarse parity recoding via actual projector Julia formula, exact recursive relative comparison.
{
 const ph=t=>C(Math.cos(t),Math.sin(t)),conj=z=>C(z[0],-z[1]),abs2=z=>z[0]**2+z[1]**2,
 pop=x=>{let n=0;while(x){n+=x&1;x>>=1}return n},bit=(b,j)=>(b>>j)&1,mulall=v=>v.reduce(mul,C(1)),
 nearC=(v,w,msg)=>{near(v[0],w[0],msg);near(v[1],w[1],msg);},
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>nearC(v,B[i][j],msg))),
 comp=(b,n)=>b^((1<<n)-1),
 coeff=(b,z)=>mulall(z.map((v,j)=>bit(b,j)?conj(v):v)),
 density=(z,s)=>{let n=z.length,N=1<<n;return Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?C(1/N):j===comp(i,n)?sc(coeff(j,z),s/N):C()));},
 map=(b,g,m)=>{let r=0,p=0,phase=C(1);for(let i=0;i<m;i++){let a=bit(b,2*i),c=bit(b,2*i+1),q=a^c;r|=a<<i;p|=q<<i;phase=mul(phase,a?(c?conj(g[i]):g[i]):C((-1)**c));}return {out:(p<<m)|r,phase}},
 trans=(M,g,m)=>{let N=M.length,R=Array.from({length:N},()=>Array.from({length:N},()=>C()));for(let i=0;i<N;i++)for(let j=0;j<N;j++){let a=map(i,g,m),b=map(j,g,m);R[a.out][b.out]=mul(M[i][j],mul(a.phase,conj(b.phase)));}return R;},
 phase=(a,b,p,g)=>mul(mul(a,p?conj(b):b),p?sc(g,-1):conj(g)),
 port=(M,i,j,sg)=>.5*(M[i][i][0]+M[j][j][0]+2*sg*M[i][j][0]);
 for(let k=0;k<24;k++)for(let l=0;l<24;l++){
  let z=[ph(k*Math.PI/12),ph(l*Math.PI/12),ph((k+1)*Math.PI/13),ph((l+3)*Math.PI/17)],g=[ph(k*Math.PI/19),ph(l*Math.PI/23)],M=density(z,1),N=trans(M,g,2);
  // All original four records retained under fixed local pair Julia recodings.
  for(let r=0;r<4;r++)for(let p=0;p<4;p++){
   let W=[phase(z[0],z[1],bit(p,0),g[0]),phase(z[2],z[3],bit(p,1),g[1])],B=density(W,1);
   for(let c=0;c<4;c++)nearC(N[4*p+r][4*p+c],sc(B[r][c],1/4),'conditional same original two-record density after parity recoding');
   for(let q=0;q<4;q++)if(q!==p)for(let c=0;c<4;c++)nearC(N[4*p+r][4*q+c],C(),'coarse pair parity is already exact block diagonal');
  }
  let same=trans(M,[g[0],g[0]],2),delta=mul(mul(z[0],z[3]),conj(mul(z[1],z[2]))),
  pPlus=port(same,13,14,1),pMinus=port(same,13,14,-1);
  near(pPlus,(1+delta[0])/16,'recursive old two-record port reproduces original 4-record comparison');near(pMinus,(1-delta[0])/16,'recursive old two-record opposite port');
  let shift=mul(g[0],conj(g[1]));near(port(N,13,14,1),(1+mul(delta,shift)[0])/16,'independent pair Julia phase causes exact relative calibration drift');
 }
 // Coarse pair parity is nondisturbing; fine local charge kills relational complementary pairs.
 let lossAll=0,lossBal=0;
 for(let b=0;b<16;b++){let c=comp(b,4);if(b>=c)continue;
   let pa=bit(b,0)^bit(b,1),pb=bit(b,2)^bit(b,3),qa=bit(c,0)^bit(c,1),qb=bit(c,2)^bit(c,3);
   near(pa,qa,'complements share first pair parity');near(pb,qb,'complements share second pair parity');
   let fine=pa===1&&pb===1;if(!fine){lossAll++;if(pop(b)===2)lossBal++;}
 }
 near(lossAll/16,3/8,'fine charge pinching loses exact global relational trace distance');
 near(lossBal/16,1/16,'fine pair charge pinching loses one balanced relational block');
 // Check recursive exact gauge cancellation through 8 records: pair blocks are logical source family.
 for(let k=0;k<24;k++){
  let z=Array.from({length:8},(_,j)=>ph((j+1)*(k+2)*.173)),g1=ph(.37+k/20),g2=ph(.79+k/30),
   w=Array.from({length:4},(_,i)=>phase(z[2*i],z[2*i+1],1,g1)),v=Array.from({length:2},(_,i)=>phase(w[2*i],w[2*i+1],1,g2));
  let expected=mul(mul(mul(z[0],z[3]),mul(z[5],z[6])),conj(mul(mul(z[1],z[2]),mul(z[4],z[7]))));
  nearC(mul(v[0],conj(v[1])),expected,'recursive equal-parity original gate frame cancels at each comparison level');
 }
 counts.recursiveRelationalPairControls=600;
}


// Nondisturbing complement-algebra records and a shared-phase same-source Bell resource.
{
 const ph=t=>C(Math.cos(t),Math.sin(t)),conj=z=>C(z[0],-z[1]),abs2=z=>z[0]**2+z[1]**2,
 nearC=(v,w,msg)=>{near(v[0],w[0],msg);near(v[1],w[1],msg);},
 out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>nearC(v,B[i][j],msg)));
 for(let n of [2,3,4]){
   let N=1<<n,all=N-1,limit=1<<N,good=0;
   for(let m=0;m<limit;m++){
    let split=0;for(let b=0;b<N;b++)if(((m>>b)&1)!==((m>>(b^all))&1))split++;
    if(!split)good++;
   }
   near(good,2**(N/2),'exact nondisturbing diagonal sharp record count over complement pairs');
 }
 // Product branch support check: all 4 local computational support masks; exact parity implies one basis input at most.
 for(let a=0;a<4;a++)for(let b=0;b<4;b++){
   let supp=[];for(let i=0;i<2;i++)for(let j=0;j<2;j++)if((a&(1<<i))&&(b&(1<<j)))supp.push([i,j]);
   for(let p=0;p<2;p++)if(supp.every(([i,j])=>(i^j)===p))test(supp.length<=1,'product Kraus exact parity cannot retain complement pair coherence');
 }
 // One phase-bearing Bell pair: local controlled flips and local label outcomes implement parity but rotate unknown coherence.
 for(let k=0;k<24;k++){
   let z=ph(k*Math.PI/12),q=[ph(.41),ph(.73)],I4=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>C(+(i===j)))),
   X1=[[C(),conj(q[0])],[q[0],C()]],X2=[[C(),conj(q[1])],[q[1],C()]],
   rho=I4.map((r,i)=>r.map((v,j)=>sc(add(v,mul(X1[i>>1][j>>1],X2[i&1][j&1])),1/4))),
   acc=I4.map(r=>r.map(()=>C())),sum=0;
   for(let m=0;m<2;m++)for(let n=0;n<2;n++){
    let p=m^n,d=Array.from({length:4},(_,b)=>(((b>>1)^(b&1))===p?sc((m^(b>>1))?z:C(1),Math.SQRT1_2):C()));
    let R=rho.map((r,i)=>r.map((v,j)=>mul(v,mul(d[i],conj(d[j])))));
    sum+=R.reduce((s,r,i)=>s+r[i][0],0);acc=mAdd(acc,R);
   }
   near(sum,1,'local controlled data-to-Bell resource parity read complete');
   for(let i=0;i<4;i++)for(let j=0;j<4;j++)nearC(acc[i][j],i===j?rho[i][j]:sc(rho[i][j],z[0]),'unknown Bell phase attenuates actual original relational coherence');
   // Same original carrier produced two Bell resources from two paired guards without intermediate read in each pair.
   for(let s2 of [-1,1])for(let s4 of [-1,1]){
    let beta1=sc(mul(z,z),s2),beta2=sc(mul(z,z),s2*s4),
     bell=b=>[C(Math.SQRT1_2),C(),C(),sc(b,Math.SQRT1_2)],
     psi=bell(beta1).flatMap(v=>bell(beta2).map(w=>mul(v,w))),
     // physical order (A1,B1,A2,B2), local odd pairs at A and B select strings 0011 and 1100
     a=[psi[3],psi[12]],p=a.reduce((s,x)=>s+abs2(x),0),rel=mul(a[1],conj(a[0]));
    near(p,.5,'two same-source coherent Bell resources local odd projection weight');nearC(sc(rel,4),C(s4),'unknown shared guard product and unread first sign cancel in logical Bell resource');
    nearC(sc(out(a,a)[1][0],2),C(s4/2),'normalized same-source logical Bell offdiagonal exact');
   }
 }
 counts.parityResourceControls=24;
}



// Actual old PR358 exchange and original two projector signs synthesize controlled parity without an added qutrit.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 trace=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),basis=(n,i)=>id(n)[i],
 idx=(a,b,c)=>(3*a+b)*3+c,I3=id(3),I27=id(27),a=idx(2,1,0),b=idx(0,1,2),ap=idx(2,1,1),
 g=basis(27,a).map((v,i)=>sc(add(v,sc(basis(27,b)[i],-1)),Math.SQRT1_2)),
 R=mSub(I27,mSc(out(g,g),2)),n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=[C(1/Math.sqrt(3)),C(1/Math.sqrt(3)),C(1/Math.sqrt(3))],
 F3=mSub(I3,mSc(out(n1,n1),2)),D3=mSub(I3,mSc(out(basis(3,0),basis(3,0)),2)),
 lift=M=>I27.map((r,i)=>r.map((v,j)=>Math.floor(i/3)===Math.floor(j/3)?M[i%3][j%3]:C())),
 F=lift(F3),D=lift(D3),
 E=[R,D,R,D].reduce(mMul),T=[R,F,R,F,R].reduce(mMul),L=[E,F,E,F].reduce(mMul),U=mMul(L,T),
 perm=i=>i===a?ap:i===ap?a:i,
 want=I27.map((r,i)=>r.map((_,j)=>C(+(i===perm(j)))));
 nearM(U,want,'actual exchange and old P0/P1 signs give exact full 27D controlled carrier swap');
 for(let i=0;i<27;i++)for(let j=0;j<27;j++){
  near(E[i][j][0],i===j?(i===a||i===b?-1:1):0,'exchange sign echo selects its two old exchanged vectors');
  near(T[i][j][0],i===perm(j)?(j===a||j===ap?-1:1):0,'old reflected exchange conjugate gives controlled signed swap');
  near(L[i][j][0],i===j?(i===a||i===ap?-1:1):0,'paired echoes cancel shared line and correct conditional swap sign');
 }
 nearM(mMul(dag(U),U),I27,'controlled swap unitarity and no extra dimension');
 // Both data bits are retained: sharp old Q0 on carrier after the controlled swap, then uncompute.
 const Q=lift(out(basis(3,0),basis(3,0))),M=mMul(mMul(U,Q),U),
 code=[idx(0,1,0),idx(0,1,1),idx(2,1,0),idx(2,1,1)];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)near(M[code[i]][code[j]][0],i===j&&((i>>1)===(i&1))?1:0,'old carrier Q0 read and uncompute equals exact parity on typed old binary block');
 for(let k=0;k<24;k++){
  let z1=C(Math.cos(k*.19),Math.sin(k*.19)),z2=C(Math.cos(k*.37),Math.sin(k*.37)),
  X=z=>[[C(),conj(z)],[z,C()]],x=X(z1),y=X(z2),r=I27.map(row=>row.map(()=>C()));
  for(let i=0;i<4;i++)for(let j=0;j<4;j++)r[code[i]][code[j]]=sc(add(C(+(i===j)),mul(x[i>>1][j>>1],y[i&1][j&1])),.25);
  const N=mSub(I27,M),rout=mAdd(mMul(mMul(M,r),M),mMul(mMul(N,r),N));
  nearM(rout,r,'actual old full gate parity read preserves the full sign-unread relational family on typed code');
 }
 // Genuine archived weak-ray preparation: focus N1 has no A=u,B=x support; N2 does.
 const rho=[[C(),C(),C()],[C(),C(9/14),C(-Math.sqrt(12)/14)],[C(),C(-Math.sqrt(12)/14),C(5/14)]],
 X=I3.map((row,i)=>row.map((_,j)=>C(+(i===(j===0?1:j===1?0:j))))),
 p0=mSub(I3,out(basis(3,0),basis(3,0))),p1=mSub(I3,out(n1,n1)),p2=mSub(I3,out(n2,n2)),
 legs=[mSub(I3,p0),mMul(mSub(I3,p1),p0),[mSub(I3,p2),p1,p0].reduce(mMul),[mSub(I3,p0),p2,p1,p0].reduce(mMul),[p0,p2,p1,p0].reduce(mMul)],
 redC=R=>I3.map((row,i)=>row.map((_,j)=>Array.from({length:9},(_,k)=>R[3*k+i][3*k+j]).reduce(add,C()))),
 redT=R=>id(9).map((row,i)=>row.map((_,j)=>[0,1,2].map(c=>R[3*i+c][3*j+c]).reduce(add,C()))),
 weights=s=>legs.map(k=>trace(mMul(mMul(k,s),dag(k)))[0]);
 for(let [q,w] of [[n1,0],[n2,4/27]]){
  let Qq=out(q,q),K=mSc(mAdd(I3,Qq),Math.SQRT1_2),raw=mMul(mMul(K,rho),dag(K)),den=trace(raw)[0],s=mSc(raw,1/den),
  phi=mSc(mSub(mSc(Qq,6),I3),1/(3*Math.sqrt(3))).flat(),
  r=I27.map((row,i)=>row.map((_,j)=>mul(mul(phi[Math.floor(i/3)],conj(phi[Math.floor(j/3)])),s[i%3][j%3]))),
  newr=mMul(mMul(U,r),dag(U)),newc=redC(newr),expected=mAdd(mSc(s,1-w),mSc(mMul(mMul(X,s),X),w)),
  actual=weights(newc),old=weights(s);
  near(phi[7][0]**2,w,'actual old token control-role weight');
  nearM(newc,expected,'actual paired source carrier consequence is exact control-weighted old swap');
  near(actual[0]-old[0],w*(s[1][1][0]-s[0][0][0]),'old Q0 receiver detects control-mediated carrier change');
  near(actual[2]-old[2],0,'old K2 receiver blind to new carrier-axis recoding');
  near(actual.reduce((s,x)=>s+x,0),1,'all original stopped receiver possibilities complete');
  if(w===0)nearM(newr,r,'old N1 actual focus entirely idle under controlled swap');
  else {test(Math.abs(actual[0]-old[0])>1e-3,'actual N2 paired source gives nonzero old Q0 change');nearM(redT(r),out(phi,phi),'initial old token pure');}
  counts.oldControlledParityRawSource=counts.oldControlledParityRawSource||[];
  counts.oldControlledParityRawSource.push({w,den,carrierBefore:s.map((r,i)=>r[i][0]),carrierAfter:newc.map((r,i)=>r[i][0]),oldWeights:old,newWeights:actual});
 }
 counts.oldControlledParityControls=24;
}



// Original allowed phase family: same coherent mediator can be idle, partially compare or exactly compare.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 trace=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),basis=(n,i)=>id(n)[i],
 idx=(a,b,c)=>(3*a+b)*3+c,I3=id(3),I27=id(27),a=idx(2,1,0),b=idx(0,1,2),ap=idx(2,1,1),
 g=basis(27,a).map((v,i)=>sc(add(v,sc(basis(27,b)[i],-1)),Math.SQRT1_2)),
 G=out(g,g),v=basis(27,a).map((v,i)=>sc(add(v,sc(basis(27,ap)[i],-1)),Math.SQRT1_2)),H=out(v,v),
 R=mSub(I27,mSc(G,2)),n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=[C(1/Math.sqrt(3)),C(1/Math.sqrt(3)),C(1/Math.sqrt(3))],
 F3=mSub(I3,mSc(out(n1,n1),2)),D3=mSub(I3,mSc(out(basis(3,0),basis(3,0)),2)),
 lift=M=>I27.map((r,i)=>r.map((v,j)=>Math.floor(i/3)===Math.floor(j/3)?M[i%3][j%3]:C())),
 F=lift(F3),D=lift(D3),V=[D,R,F].reduce(mMul),
 redC=R=>I3.map((row,i)=>row.map((_,j)=>Array.from({length:9},(_,k)=>R[3*k+i][3*k+j]).reduce(add,C()))),
 cp=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),sourceRho=[[C(),C(),C()],[C(),C(9/14),C(-Math.sqrt(12)/14)],[C(),C(-Math.sqrt(12)/14),C(5/14)]],
 code=[idx(0,1,0),idx(0,1,1),idx(2,1,0),idx(2,1,1)],
 embed=(p,z)=>{let w=basis(27,code[p]).map((x,i)=>sc(add(x,i===code[3-p]?z:C()),Math.SQRT1_2));return out(w,w)},
 source=q=>{let P=out(q,q),K=mSc(mAdd(I3,P),Math.SQRT1_2),raw=mMul(mMul(K,sourceRho),dag(K)),den=trace(raw)[0],s=mSc(raw,1/den),
  phi=mSc(mSub(mSc(P,6),I3),1/(3*Math.sqrt(3))).flat();
  return {s,r:I27.map((row,i)=>row.map((_,j)=>mul(mul(phi[Math.floor(i/3)],conj(phi[Math.floor(j/3)])),s[i%3][j%3])))};};
 nearM(mMul(mMul(V,G),dag(V)),H,'exact archived phase line conjugates to controlled comparison antisymmetric line');
 let raw1=source(n1),raw2=source(n2),gain=4/27*(raw2.s[1][1][0]-raw2.s[0][0][0]);
 near(gain,(4/27)*(45-2*Math.sqrt(12))/(84*(1-Math.sqrt(12)/14)),'old selected N2 full Q0 response exact radical');
 let phases=[0,Math.PI/2,Math.PI,3*Math.PI/2,...Array.from({length:24},(_,i)=>(i+.3)*Math.PI/12),1e-6,1e-4];
 for(let theta of phases){
  let lambda=C(Math.cos(theta),Math.sin(theta)),W=mAdd(I27,cp(H,add(lambda,C(-1)))),Rlam=mAdd(I27,cp(G,add(lambda,C(-1)))),
  p=Math.sin(theta/2)**2;
  nearM(W,mMul(mMul(V,Rlam),dag(V)),'original phase family exactly generates variable comparison');
  nearM(mMul(dag(W),W),I27,'all comparison strengths preserve global quantum information unitarily');
  nearM(mMul(mMul(W,mSub(I27,H)),dag(W)),mSub(I27,H),'same quiet complement for every old phase including identity');
  let y1=mMul(mMul(W,raw1.r),dag(W)),y2=mMul(mMul(W,raw2.r),dag(W)),c=redC(y2);
  nearM(y1,raw1.r,'archived N1 remains exactly idle for all phase completions');
  near(c[0][0][0]-raw2.s[0][0][0],p*gain,'archived N2 Q0 gain continuously tunable to zero');
  near(c[2][2][0]/3,raw2.s[2][2][0]/3,'old K2 is silent throughout comparison phase family');
  // Conditioned parity states are already orthogonal but each carrier marginal is maximally mixed.
  for(let k=0;k<4;k++){
   let z=C(Math.cos(k*.37),Math.sin(k*.37)),orig=[embed(0,z),embed(1,z)],cs=orig.map(r=>redC(mMul(mMul(W,r),dag(W))));
   for(let r of orig)nearM(redC(r),mSc(mSub(I3,out(basis(3,2),basis(3,2))),.5),'no original carrier read can distinguish relational parity before comparison');
   near(cs[0][0][0][0],(1+p)/2,'original Q0 correct even parity with partial exchange');
   near(cs[1][0][0][0],(1-p)/2,'original Q0 wrong odd parity with partial exchange');
   let delta=mSub(cs[0],cs[1]),d2=delta[0][0][0]**2+delta[0][1][0]**2+delta[0][1][1]**2;
   near(d2,p,'optimal carrier trace distance squared equals sine-squared half comparison phase');
   near(cs[0][0][0][0]-cs[1][0][0][0],p,'fixed old Q0 trace variation equals squared optimal distinguishability');
  }
  let ww=mMul(W,W);nearM(ww,mAdd(I27,cp(H,add(mul(lambda,lambda),C(-1)))),'involution restricts phase to roots of unity but includes identity');
 }
 // Exact sharp carrier ownership entails a strictly positive non-stasis gap on every conditional parity input.
 // For target receiver basis |p>, the squared overlap with the input Bell ray is <=1/2 for ANY product output.
 // Over the complete phase family with one fixed unitary, max worst-case squared overlap <=1/4 for original Q0 basis.
 for(let k=0;k<=64;k++){
   let x=Math.cos(k*Math.PI/128),y=Math.sin(k*Math.PI/128);
   test((Math.abs(x-y)/2)**2<=1/4+1e-12,'original basis exact read imposes worst-case input-output fidelity at most one quarter');
 }
 counts.unavoidableComparisonControls=phases.length;
}



// Exact original continuation of hidden parity and archived exchange: conditional old token ownership without new parity gate.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),basis=(n,i)=>id(n)[i],
 idx=(a,b,c)=>(3*a+b)*3+c,I3=id(3),I27=id(27),a=idx(2,1,0),b=idx(0,1,2),
 g=basis(27,a).map((v,i)=>sc(add(v,sc(basis(27,b)[i],-1)),Math.SQRT1_2)),R=mSub(I27,mSc(out(g,g),2)),
 Q0=out(basis(3,0),basis(3,0)),Q1=out([C(Math.SQRT1_2),C(Math.SQRT1_2),C()],[C(Math.SQRT1_2),C(Math.SQRT1_2),C()]),
 n2=Array.from({length:3},()=>C(1/Math.sqrt(3))),Q2=out(n2,n2),P0=mSub(I3,Q0),P1=mSub(I3,Q1),P2=mSub(I3,Q2),
 legs=[Q0,mMul(Q1,P0),[Q2,P1,P0].reduce(mMul),[Q0,P2,P1,P0].reduce(mMul),[P0,P2,P1,P0].reduce(mMul)],
 lift=M=>I27.map((r,i)=>r.map((_,j)=>Math.floor(i/3)===Math.floor(j/3)?M[i%3][j%3]:C())),
 redC=R=>I3.map((row,i)=>row.map((_,j)=>Array.from({length:9},(_,k)=>R[3*k+i][3*k+j]).reduce(add,C()))),
 redT=R=>id(9).map((row,i)=>row.map((_,j)=>[0,1,2].map(c=>R[3*i+c][3*j+c]).reduce(add,C()))),
 act=(K,r)=>mMul(mMul(K,r),dag(K)),code=[idx(0,1,0),idx(0,1,1),idx(2,1,0),idx(2,1,1)],
 embed=(p,z)=>{let w=basis(27,code[p]).map((x,i)=>sc(add(x,i===code[3-p]?z:C()),Math.SQRT1_2));return out(w,w)},
 weights=s=>legs.map(k=>tr(act(k,s))[0]),diag=s=>s.map((r,i)=>r[i][0]),expect=[.5,.25,0,.125,.125];
 nearM(legs.map(k=>mMul(dag(k),k)).reduce(mAdd),I3,'actual old stopped receiver complete');
 // Each leg is rank at most one on the original z,x carrier support, with no interference between input axes.
 for(let j=0;j<legs.length;j++){
   let k=legs[j],s0=k.map(r=>r[0]),s1=k.map(r=>r[1]);
   near(tr(out(s0,s0))[0],j===0?1:0,'old abort only nonzero on original z input');
   near(tr(out(s1,s1))[0],2*expect[j]-(j===0?1:0),'old continued branches only on original x input');
 }
 for(let k=0;k<24;k++){
  let phase=C(Math.cos(k*.37),Math.sin(k*.37));
  for(let parity=0;parity<2;parity++){
   let r=embed(parity,phase),initial=redC(r),before=weights(initial),afterR=weights(redC(act(R,r)));
   for(let j=0;j<5;j++)near(before[j],expect[j],'all original old local continuation probabilities parity blind');
   let branch=legs.map(K=>act(lift(K),r));
   for(let j=0;j<5;j++){
    near(tr(branch[j])[0],expect[j],'all five stopped branches counted without selected outcome');
    let tok=redT(branch[j]),t=(j===0?parity:1-parity)?7:1;
    nearM(tok,mSc(out(basis(9,t),basis(9,t)),expect[j]),'each nonzero old branch forces parity into actual original token coordinate');
   }
   let unread=branch.reduce(mAdd),tok0=redT(r);
   nearM(redT(unread),tok0,'unread old carrier outcomes erase local parity ownership from token');
   let surv=branch.slice(1).reduce(mAdd),t=parity?1:7;
   nearM(redT(surv),mSc(out(basis(9,t),basis(9,t)),.5),'every nonabort old continuation carries parity in token without choosing a later outcome');
   let forward=redC(act(R,unread)),forwardSurv=redC(act(R,mSc(surv,2))),
   expectDiag=parity?[.25,.25,.5]:[.5,.25,.25],
   expectSurv=parity?[.5,.5,0]:[0,.5,.5];
   for(let j=0;j<3;j++){near(diag(forward)[j],expectDiag[j],'old exchange after all stopped branches transfers parity contrast to carrier');near(diag(forwardSurv)[j],expectSurv[j],'same old exchange after nonabort continuation yields conditional carrier contrast');}
   near(weights(forward)[2],parity?1/6:1/12,'fixed original K2 reads parity distinction after all old outputs; no outcome selected');
   near(weights(forwardSurv)[2],parity?0:1/6,'fixed old K2 after nonabort continuation detects only one parity');
   near(afterR[0],parity?0:.5,'original exchange before stopped receiver: old Q0 unambiguously certifies even parity');
   near(afterR[2],parity?1/6:0,'original exchange before stopped receiver: old K2 unambiguously certifies odd parity');
   // Old carrier P0 only: continued branch x does not itself activate old R.
   let continued=act(lift(P0),r);nearM(act(R,continued),continued,'initial sharp entry continuation leaves stock exchange idle');
  }
 }
 counts.oldNativeContinuationParityControls=48;
}



// Coherent original five-leg receiver, original exchange, original Fourier record and fixed second receiver.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),
 a2=z=>z[0]**2+z[1]**2,norm=v=>v.reduce((s,z)=>s+a2(z),0),
 nearC=(a,b,msg)=>{near(a[0],b[0],msg);near(a[1],b[1],msg)},
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>nearC(v,B[i][j],msg))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),basis=(n,i)=>id(n)[i],I3=id(3),
 Q0=out(basis(3,0),basis(3,0)),n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=Array.from({length:3},()=>C(1/Math.sqrt(3))),
 Q1=out(n1,n1),Q2=out(n2,n2),P0=mSub(I3,Q0),P1=mSub(I3,Q1),P2=mSub(I3,Q2),
 legs=[Q0,mMul(Q1,P0),[Q2,P1,P0].reduce(mMul),[Q0,P2,P1,P0].reduce(mMul),[P0,P2,P1,P0].reduce(mMul)],
 N=9*5*3,idx=(t,l,c)=>(t*5+l)*3+c,coord=i=>[Math.floor(i/15),Math.floor(i/3)%5,i%3],
 tk=[1,7],tmp=(t,c)=>Array.from({length:N},(_,i)=>{let [ti,l,ci]=coord(i);return ti===t?legs[l][ci][c]:C()}),
 oldR=v=>v.map((z,i)=>{let [t,l,c]=coord(i);return t===7&&c===0?v[idx(1,l,2)]:t===1&&c===2?v[idx(7,l,0)]:z}),
 vec=(p,l)=>oldR(tmp(tk[l],p^l)),
 tensorCross=(v,w,drop)=>{let dims=[9,5,3],keep=[0,1,2].filter(i=>i!==drop),dim=dims[keep[0]]*dims[keep[1]],result=Array.from({length:dim},()=>Array.from({length:dim},()=>C()));
  for(let i=0;i<N;i++)for(let j=0;j<N;j++){let x=coord(i),y=coord(j);if(x[drop]!==y[drop])continue;
   let k=x[keep[0]]*dims[keep[1]]+x[keep[1]],l=y[keep[0]]*dims[keep[1]]+y[keep[1]];
   result[k][l]=add(result[k][l],mul(v[i],conj(w[j])));
  }return result;},
 port=(v,m)=>Array.from({length:9},(_,t)=>Array.from({length:3},(_,c)=>Array.from({length:5},(_,l)=>{
   let theta=-2*Math.PI*m*l/5;return mul(v[idx(t,l,c)],C(Math.cos(theta)/Math.sqrt(5),Math.sin(theta)/Math.sqrt(5)))
  }).reduce(add,C()))),
 rowAct=(K,v)=>K.map(row=>row.reduce((s,z,j)=>add(s,mul(z,v[j])),C())),
 prob=(K,rows)=>rows.reduce((s,row)=>s+norm(rowAct(K,row)),0),
 frob2=M=>M.flat().reduce((s,z)=>s+a2(z),0);
 nearM(legs.map(k=>mMul(dag(k),k)).reduce(mAdd),I3,'five-leg original receiver stack is isometry');
 for(let p=0;p<2;p++){
  let a=vec(p,0),b=vec(p,1);
  near(norm(a),1,'original coherent initial component retained');near(norm(b),1,'original coherent second component retained');
  nearC(a.reduce((s,z,i)=>add(s,mul(conj(z),b[i])),C()),C(),'coherent receiver and old exchange preserve orthogonal inputs');
  let cross=[0,1,2].map(d=>tensorCross(a,b,d));
  near(frob2(cross[0]),p?1:.5,'prior phase cross term survives exactly in old coherent record and carrier');
  near(frob2(cross[1]),0,'old token and carrier without coherent entry label entirely phase blind');
  near(frob2(cross[2]),0,'old token and entry label without carrier entirely phase blind');
  for(let k=0;k<24;k++){
   let phi=k*Math.PI/12,z=C(Math.cos(phi),Math.sin(phi)),psi=a.map((v,i)=>sc(add(v,mul(z,b[i])),Math.SQRT1_2)),
   total=0;
   for(let m=0;m<5;m++){
    let rows=port(psi,m),mass=rows.reduce((s,r)=>s+norm(r),0),v=legs.map(K=>prob(K,rows)),baseA=port(a,m),baseB=port(b,m),
       avg=legs.map(K=>(prob(K,baseA)+prob(K,baseB))/2);
    near(v.reduce((s,x)=>s+x,0),mass,'all original fixed second receiver outcomes accounted per Fourier port');
    total+=mass;
    if(p===0)for(let j=0;j<5;j++)near(v[j],avg[j],'even phase retained globally but every old second stopped outcome phase blind after Fourier');
    if(p===1&&m===0){
      near(mass,1/5,'odd old Fourier constant port weight phase independent');
      near(v[4],29/360-Math.cos(phi)/30,'old closure reads odd relational phase through actual coherent record');
      near(v[3],13/360+Math.cos(phi)/30,'old K3 complement reads opposite phase contrast');
      near(v[2],1/30,'old K2 remains phase blind in odd Fourier zero port');
    }
   }
   near(total,1,'all coherent record Fourier outcomes retained and normalized');
  }
 }
 counts.originalCoherentContinuationControls=48;
}



// A second original coherent continuation creates a phase-bearing relation between its two actual outcome registers.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),
 a2=z=>z[0]**2+z[1]**2,norm=v=>v.reduce((s,z)=>s+a2(z),0),
 ph=t=>C(Math.cos(t),Math.sin(t)),minus=(a,b)=>add(a,sc(b,-1)),
 nearC=(a,b,msg)=>{near(a[0],b[0],msg);near(a[1],b[1],msg)},
 basis=(n,i)=>id(n)[i],I3=id(3),z=basis(3,0),x=basis(3,1),u=basis(3,2),
 Q0=out(z,z),n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=Array.from({length:3},()=>C(1/Math.sqrt(3))),
 Q1=out(n1,n1),Q2=out(n2,n2),P0=mSub(I3,Q0),P1=mSub(I3,Q1),P2=mSub(I3,Q2),
 legs=[Q0,mMul(Q1,P0),[Q2,P1,P0].reduce(mMul),[Q0,P2,P1,P0].reduce(mMul),[P0,P2,P1,P0].reduce(mMul)],
 cp=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),fa=(m,l)=>ph(-2*Math.PI*m*l/5),
 apply=(M,v)=>M.map(row=>row.reduce((s,z,j)=>add(s,mul(z,v[j])),C())),
 va=(a,q,b)=>a.map((v,i)=>add(v,mul(q,b[i]))),
 W=Array.from({length:5},(_,n)=>legs.map((K,l)=>cp(K,sc(fa(n,l),1/Math.sqrt(5)))).reduce(mAdd)),
 A=m=>minus(fa(m,1),fa(m,3)),B=n=>minus(fa(n,2),fa(n,3)),H=m=>add(fa(m,1),fa(m,4)),
 coeff=(m,n)=>sc(mul(A(m),B(n)),1/30),
 aux=(m,n)=>sc(mul(H(m),A(n)),1/20);
 for(let n=0;n<5;n++)for(let c=0;c<3;c++)nearC(W[n][c][0],C(c===0?1/Math.sqrt(5):0),'second coherent stopped stack keeps original z exclusively in old Q0 label before Fourier');
 near(legs.reduce((s,k)=>s+a2(k[0][2]),0),2/9,'original coherent second receiver retains exact u-to-z record amplitude norm');
 near(.5*2/9,1/9,'two historical outcome registers retain one-ninth squared phase cross amplitude after carrier trace');
 let c=coeff(1,1),d=coeff(4,4);nearC(d,conj(c),'paired old Fourier ports give conjugate phase contrasts');test(Math.abs(c[0]*c[1])>1e-6,'two original double Fourier ports determine sine and cosine independently');
 counts.oldEvenDoublePortCoefficients=[c,d];
 for(let k=0;k<24;k++){
  let q=ph(k*Math.PI/12),tot=0,sumM=Array(5).fill(0),sumN=Array(5).fill(0),baseM=Array(5).fill(0),baseN=Array(5).fill(0);
  for(let m=0;m<5;m++)for(let n=0;n<5;n++){
   // Original E after first stack + historical joint exchange, Fourier first label, second unchanged coherent stack and Fourier second label.
   let z0=apply(W[n],z).map(v=>sc(v,1/Math.sqrt(10))),
       zu=apply(W[n],u).map(v=>mul(v,sc(A(m),1/Math.sqrt(40)))),
       ux=apply(W[n],x).map(v=>mul(v,sc(H(m),1/Math.sqrt(40)))),
       first=va(z0,q,zu),second=ux.map(v=>mul(q,v)),mass=norm(first)+norm(second),base=norm(z0)+norm(zu)+norm(ux);
   let corr=coeff(m,n),other=aux(m,n),
       expected=.5*(a2(add(C(.2),mul(q,corr)))+a2(other));
   near(a2(first[0])+a2(second[0]),expected,'original double Fourier labels plus third Q0 exact phase formula');
   near(mass-base,2*mul(q,corr)[0]/10,'joint old outcome records alone retain exact phase effect without any final carrier read');
   let pp=legs.map(K=>norm(apply(K,first))+norm(apply(K,second)));
   near(pp.reduce((s,v)=>s+v,0),mass,'full third old receiver normalized for each joint record port');
   for(let j=1;j<5;j++)near(pp[j],norm(apply(legs[j],z0))+norm(apply(legs[j],zu))+norm(apply(legs[j],ux)),'all productive third stopped outcomes phase blind because entry first removes z');
   tot+=mass;sumM[m]+=mass;sumN[n]+=mass;baseM[m]+=base;baseN[n]+=base;
  }
  near(tot,1,'all two-label Fourier pairs normalized without selecting any result');
  for(let m=0;m<5;m++){near(sumM[m],baseM[m],'marginal of first old outcome read remains phase blind');near(sumN[m],baseN[m],'marginal of second old outcome read remains phase blind');}
 }
 counts.evenDoubleContinuationControls=24;
}



// Exact integer Choi-rank capacity of the actual two stopped stacks, with and without old joint exchange.
{
 const K=[[[6,0,0],[0,0,0],[0,0,0]],[[0,3,0],[0,3,0],[0,0,0]],[[0,0,2],[0,0,2],[0,0,2]],[[0,-3,-2],[0,0,0],[0,0,0]],[[0,0,0],[0,3,-2],[0,0,4]]],
 idx=(a,b,c)=>(3*a+b)*3+c,a=idx(2,1,0),b=idx(0,1,2),
 basis=i=>Array.from({length:27},(_,j)=>+(i===j)),
 L=(k,v)=>Array.from({length:27},(_,i)=>[0,1,2].reduce((s,j)=>s+K[k][i%3][j]*v[3*Math.floor(i/3)+j],0)),
 R=v=>v.map((x,i)=>i===a?v[b]:i===b?v[a]:x);
 // Exact fraction-free elimination with full row pivot and integer divisibility check.
 function rank(rows){
  let M=rows.map(r=>r.map(BigInt)),n=M.length,m=M[0].length,ri=0,div=1n,piv=[];
  for(let c=0;c<m&&ri<n;c++){let p=M.findIndex((r,i)=>i>=ri&&r[c]!==0n);if(p<0)continue;[M[ri],M[p]]=[M[p],M[ri]];let x=M[ri][c];
   for(let i=ri+1;i<n;i++){for(let j=c+1;j<m;j++){let num=x*M[i][j]-M[i][c]*M[ri][j];if(num%div!==0n)throw Error('integer exact elimination failed');M[i][j]=num/div}M[i][c]=0n;}div=x;ri++;piv.push(c);}
  return {rank:ri,piv};
 }
 function det(rows){
  let M=rows.map(r=>r.map(BigInt)),n=M.length,div=1n,sign=1n;
  for(let c=0;c<n-1;c++){let p=M.findIndex((r,i)=>i>=c&&r[c]!==0n);if(p<0)return 0n;if(c!==p){[M[c],M[p]]=[M[p],M[c]];sign=-sign;}let x=M[c][c];
   for(let i=c+1;i<n;i++){for(let j=c+1;j<n;j++){let num=x*M[i][j]-M[i][c]*M[c][j];if(num%div!==0n)throw Error('integer determinant failed');M[i][j]=num/div;}M[i][c]=0n}div=x;}
  return sign*M[n-1][n-1];
 }
 const ranges={full:Array.from({length:27},(_,i)=>i),marker:Array.from({length:9},(_,i)=>idx(Math.floor(i/3),1,i%3)),tokenAxes:[0,2].flatMap(t=>[0,1,2].map(c=>idx(t,1,c))),typed:[idx(0,1,0),idx(0,1,1),idx(2,1,0),idx(2,1,1)],even:[idx(0,1,0),idx(2,1,1)],odd:[idx(0,1,1),idx(2,1,0)]},
 single=Array.from({length:5},(_,i)=>Array.from({length:27},(_,k)=>L(i,basis(k)))),
 make=exchange=>Array.from({length:25},(_,ij)=>{let i=Math.floor(ij/5),j=ij%5;return Array.from({length:27},(_,k)=>L(j,exchange?R(L(i,basis(k))):L(i,basis(k))))}),
 row=(cols,inputs)=>inputs.flatMap(k=>Array.from({length:27},(_,out)=>cols.map(B=>B[k][out]))),
 same=make(false),withR=make(true),names=Object.keys(ranges),rank1=[5,5,5,3,3,3],rank0=[6,6,6,3,3,3],rankR=[19,19,19,10,6,5];
 for(let k=0;k<names.length;k++){
  let inputs=ranges[names[k]];
  near(rank(row(single,inputs)).rank,rank1[k],'exact original one-stack integer Choi rank');
  near(rank(row(same,inputs)).rank,rank0[k],'exact two original stacks without joint exchange integer Choi rank');
  near(rank(row(withR,inputs)).rank,rankR[k],'exact joint-exchanged two original stack integer Choi rank');
 }
 let active=row(withR,ranges.even).filter(r=>r.some(x=>x)),G=active.map(r=>active.map(t=>r.reduce((s,v,k)=>s+v*t[k],0))),
 want=[[1296,0,0,0,0,0],[0,144,72,72,54,0],[0,72,144,-72,0,-54],[0,72,-72,360,0,108],[0,54,0,0,324,162],[0,0,-54,108,162,324]];
 near(active.length,6,'even source Choi support exactly six nonzero rows');
 for(let i=0;i<6;i++)for(let j=0;j<6;j++)near(G[i][j],want[i][j],'exact even-source normalized Choi numerator');
 near(G.reduce((s,r,i)=>s+r[i],0),2592,'even source normalized Choi trace one');
 let below=G.map((r,i)=>r.map((v,j)=>5000*v-(i===j?63*2592:0))),above=G.map((r,i)=>r.map((v,j)=>10000*v-(i===j?127*2592:0)));
 for(let k=1;k<=6;k++)test(det(below.slice(0,k).map(r=>r.slice(0,k)))>0n,'exact Sylvester lower eigenvalue certificate 0.0126');
 test(det(above)<0n,'exact upper eigenvalue certificate 0.0127');
 // Numeric spectral indication, exact bracket above is the rigorous certificate.
 let A=G.map(r=>r.map(v=>v/2592));for(let it=0;it<100;it++){let p=0,q=1,max=0;
  for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)if(Math.abs(A[i][j])>max){max=Math.abs(A[i][j]);p=i;q=j;}if(max<1e-15)break;
  let t=.5*Math.atan2(2*A[p][q],A[q][q]-A[p][p]),c=Math.cos(t),s=Math.sin(t),x=A[p][p],y=A[q][q],z=A[p][q];
  for(let i=0;i<6;i++)if(i!==p&&i!==q){let ap=A[i][p],aq=A[i][q];A[i][p]=A[p][i]=c*ap-s*aq;A[i][q]=A[q][i]=s*ap+c*aq;}
  A[p][p]=c*c*x-2*c*s*z+s*s*y;A[q][q]=s*s*x+2*c*s*z+c*c*y;A[p][q]=A[q][p]=0;
 }
 let eigs=A.map((r,i)=>r[i]).sort((a,b)=>a-b);near(eigs.reduce((s,z)=>s+z,0),1,'even source Choi eigenvalue normalization');test(eigs[0]>.0126&&eigs[0]<.0127,'numeric smallest Choi eig agrees with exact bracket');
 counts.oldTwoStackCapacityRanks={single:rank1,withoutExchange:rank0,withExchange:rankR,evenSmallestChoiEigenvalue:eigs[0]};
}



// Even-sector phase-only compression vs full channel capacity; optimal classical comparison bound.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),
 a2=z=>z[0]**2+z[1]**2,ph=t=>C(Math.cos(t),Math.sin(t)),
 nearC=(a,b,msg)=>{near(a[0],b[0],msg);near(a[1],b[1],msg)},
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>nearC(v,B[i][j],msg))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),basis=(n,i)=>id(n)[i],I3=id(3),I5=id(5),I25=id(25),
 z=basis(3,0),x=basis(3,1),u=basis(3,2),Q0=out(z,z),n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=Array.from({length:3},()=>C(1/Math.sqrt(3))),
 Q1=out(n1,n1),Q2=out(n2,n2),P0=mSub(I3,Q0),P1=mSub(I3,Q1),P2=mSub(I3,Q2),
 legs=[Q0,mMul(Q1,P0),[Q2,P1,P0].reduce(mMul),[Q0,P2,P1,P0].reduce(mMul),[P0,P2,P1,P0].reduce(mMul)],
 apply=(M,v)=>M.map(row=>row.reduce((s,z,j)=>add(s,mul(z,v[j])),C())),
 dot=(v,w)=>v.reduce((s,x,i)=>add(s,mul(conj(x),w[i])),C()),
 tensor=(v,w)=>v.flatMap(x=>w.map(y=>mul(x,y))),
 a=basis(5,1).map((v,i)=>sc(add(v,sc(basis(5,3)[i],-1)),Math.SQRT1_2)),
 b=basis(5,2).map((v,i)=>sc(add(v,sc(basis(5,3)[i],-1)),Math.SQRT1_2)),e=basis(25,0),v=tensor(a,b),
 // E' -> second original stack, amplitudes over two existing token roles, 25 outcome pair labels, 3 carrier directions.
 amp=(phi)=>Array.from({length:2},(_,t)=>Array.from({length:25},(_,l)=>{
   let i=Math.floor(l/5),j=l%5,delta0=+(i===0),f=(+(i===1)-+(i===3))/2,h=(+(i===1)+ +(i===4))/2,q=ph(phi);
   let r=t===0?z.map((v,k)=>add(sc(v,delta0),mul(q,sc(u[k],f)))):x.map(v=>mul(q,sc(v,h)));
   return apply(legs[j],r).map(v=>sc(v,Math.SQRT1_2));
 })),
 rho=phi=>{let A=amp(phi);return I25.map((r,i)=>r.map((_,j)=>A.reduce((s,t)=>add(s,dot(t[j],t[i])),C())))},
 E=out(e,e),V=out(v,v),cross=out(v,e),P=mAdd(E,V),X=(q)=>mAdd(out(basis(5,0),q),out(q,basis(5,0))),
 X1=X(a),X2=X(b),kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),
 base=mSc(mAdd(rho(0),rho(Math.PI)),.5),
 compress=R=>{let a=dot(e,apply(R,e)),b=dot(v,apply(R,v)),off=dot(e,apply(R,v)),rem=tr(mMul(mSub(I25,P),R));return [[add(a,rem),off],[conj(off),b]];};
 nearC(dot(e,v),C(),'old two phase-bearing outcome rays orthogonal');
 for(let k=0;k<48;k++){
  let theta=k*Math.PI/24,z=ph(theta),R=rho(theta),expected=mAdd(base,mSc(mAdd(cross.map(r=>r.map(x=>mul(x,z))),dag(cross.map(r=>r.map(x=>mul(x,z))))),1/6));
  nearM(R,expected,'exact original old two-record phase support rank-two cross term');
  let q=compress(R),q0=compress(base);nearC(tr(q),C(1),'two-state phase-only record compression trace preserving');
  nearC(q[0][1],sc(conj(z),1/6),'compressed two-state record retains entire prior phase term');
  nearC(q[0][0],q0[0][0],'compressed phase family diagonal unchanged');nearC(q[1][1],q0[1][1],'compressed phase family diagonal constant');
  for(let r of [-1,1])for(let t of [-1,1]){
   let p=tr(mMul(kron(mSc(mAdd(I5,mSc(X1,r)),.5),mSc(mAdd(I5,mSc(X2,t)),.5)),R))[0];
   near(p,(1+r*t*Math.cos(theta)/3)/4,'separate coherent local quadratures give exact paired phase evidence');
  }
  // Phase contrast of compressed qubit exactly equals the full rank-two original record contrast.
  let other=rho(theta+.41),dq=mSub(q,compress(other));
  near(Math.sqrt(a2(dq[0][1])),Math.abs(Math.sin(.41/2))/3,'phase-only compression retains full pairwise trace distance');
 }
 // A fixed phase read (even arbitrarily many classical outcomes) has directional TV contraction.
 // Finite equally spaced phase POVM approximates sharp 2/pi worst-direction factor.
 for(let n of [4,8,16,64,256]){
  let min=1,max=0,avg=0,N=1024;
  for(let k=0;k<N;k++){let t=(k+.31)*2*Math.PI/N,q=Array.from({length:n},(_,j)=>Math.abs(Math.cos(t-2*Math.PI*j/n))/n).reduce((a,b)=>a+b,0);min=Math.min(min,q);max=Math.max(max,q);avg+=q/N;}
  test(min<=2/Math.PI+1e-4&&max>=2/Math.PI-1e-4,'finite fixed classical phase read cannot beat uniform directional average');
  test(Math.abs(avg-2/Math.PI)<1e-5,'uniform directional mean of fixed covariant phase POVM');
  if(n===256)test(2/Math.PI-min<.0002,'many fixed phase outcomes approach but do not reach perfect quantum distance');
 }
 counts.phaseOnlyCompressionControls=48;
}

// Even-sector phase-only compression vs full channel capacity; optimal classical comparison bound.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),
 a2=z=>z[0]**2+z[1]**2,ph=t=>C(Math.cos(t),Math.sin(t)),
 nearC=(a,b,msg)=>{near(a[0],b[0],msg);near(a[1],b[1],msg)},
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>nearC(v,B[i][j],msg))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),basis=(n,i)=>id(n)[i],I3=id(3),I5=id(5),I25=id(25),
 z=basis(3,0),x=basis(3,1),u=basis(3,2),Q0=out(z,z),n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=Array.from({length:3},()=>C(1/Math.sqrt(3))),
 Q1=out(n1,n1),Q2=out(n2,n2),P0=mSub(I3,Q0),P1=mSub(I3,Q1),P2=mSub(I3,Q2),
 legs=[Q0,mMul(Q1,P0),[Q2,P1,P0].reduce(mMul),[Q0,P2,P1,P0].reduce(mMul),[P0,P2,P1,P0].reduce(mMul)],
 apply=(M,v)=>M.map(row=>row.reduce((s,z,j)=>add(s,mul(z,v[j])),C())),
 dot=(v,w)=>v.reduce((s,x,i)=>add(s,mul(conj(x),w[i])),C()),
 tensor=(v,w)=>v.flatMap(x=>w.map(y=>mul(x,y))),
 a=basis(5,1).map((v,i)=>sc(add(v,sc(basis(5,3)[i],-1)),Math.SQRT1_2)),
 b=basis(5,2).map((v,i)=>sc(add(v,sc(basis(5,3)[i],-1)),Math.SQRT1_2)),e=basis(25,0),v=tensor(a,b),
 // E' -> second original stack, amplitudes over two existing token roles, 25 outcome pair labels, 3 carrier directions.
 amp=(phi)=>Array.from({length:2},(_,t)=>Array.from({length:25},(_,l)=>{
   let i=Math.floor(l/5),j=l%5,delta0=+(i===0),f=(+(i===1)-+(i===3))/2,h=(+(i===1)+ +(i===4))/2,q=ph(phi);
   let r=t===0?z.map((v,k)=>add(sc(v,delta0),mul(q,sc(u[k],f)))):x.map(v=>mul(q,sc(v,h)));
   return apply(legs[j],r).map(v=>sc(v,Math.SQRT1_2));
 })),
 rho=phi=>{let A=amp(phi);return I25.map((r,i)=>r.map((_,j)=>A.reduce((s,t)=>add(s,dot(t[j],t[i])),C())))},
 E=out(e,e),V=out(v,v),cross=out(v,e),P=mAdd(E,V),X=(q)=>mAdd(out(basis(5,0),q),out(q,basis(5,0))),
 X1=X(a),X2=X(b),kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),
 base=mSc(mAdd(rho(0),rho(Math.PI)),.5),
 compress=R=>{let a=dot(e,apply(R,e)),b=dot(v,apply(R,v)),off=dot(e,apply(R,v)),rem=tr(mMul(mSub(I25,P),R));return [[add(a,rem),off],[conj(off),b]];};
 
 // Reconstructing the complete original phase-state family is stronger than preserving its distances.
 // The fixed mean density couples its phase-bearing ray to all five continuation directions.
 const M=base.map(r=>r.map(z=>{near(z[1],0,'old phase mean real');let a=Math.round(288*z[0]);near(z[0],a/288,'exact old mean density integer scale 288');return BigInt(a)})),
 ve=v.map(z=>{near(z[1],0,'phase mode real');let a=Math.round(2*z[0]);near(z[0],a/2,'old phase support integer vector');return BigInt(a)}),
 ee=e.map(z=>BigInt(z[0])),vecs=[ee,ve];
 for(let i=0;i<4;i++){let w=vecs[vecs.length-1];vecs.push(M.map(r=>r.reduce((s,x,j)=>s+x*w[j],0n)))}
 function det(rows){
  let A=rows.map(r=>[...r]),n=A.length,div=1n,sg=1n;
  for(let c=0;c<n-1;c++){let p=A.findIndex((r,i)=>i>=c&&r[c]!==0n);if(p<0)return 0n;if(p!==c){[A[p],A[c]]=[A[c],A[p]];sg=-sg;}let x=A[c][c];for(let i=c+1;i<n;i++){for(let j=c+1;j<n;j++){let num=A[i][j]*x-A[i][c]*A[c][j];if(num%div!==0n)throw Error('exact cyclic certificate');A[i][j]=num/div;}A[i][c]=0n;}div=x;}return sg*A[n-1][n-1];
 }
 const rows=[0,6,7,8,9,18].map(i=>vecs.map(w=>w[i]));
 test(det(rows)===123532397568n,'exact old phase-family six-dimensional cyclic support determinant');
 nearC(dot(e,apply(base,e)),C(.5),'old entry ray is a mean eigenvector');
 nearC(dot(v,apply(base,v)),C(35/384),'old phase-bearing continuation direction mean weight');
 let cyclic=apply(base,v).map((z,i)=>add(z,sc(v[i],-35/384)));
 test(cyclic.reduce((s,z)=>s+a2(z),0)>.0016,'old phase ray couples beyond the phase-only qubit through fixed mean relationships');
 // At most six support vectors: one branch e and five independent outputs from the other old component.
 let oldA=amp(0),oldB=amp(Math.PI),support=[];
 for(let t=0;t<2;t++)for(let j=0;j<3;j++){
  let a=oldA[t].map((r,i)=>sc(add(r[j],oldB[t][i][j]),.5)),
      b=oldA[t].map((r,i)=>sc(add(r[j],sc(oldB[t][i][j],-1)),.5));
  if(a.reduce((s,z)=>s+a2(z),0)>1e-15)support.push(a);
  if(b.reduce((s,z)=>s+a2(z),0)>1e-15)support.push(b);
 }
 near(support.length,6,'source mean at most six support directions from exact old branch amplitudes');
 counts.recoverablePhaseFamilyRank=6;
}




// Exact operational read completeness on the six-dimensional original even phase-family support.
{
 // Columns are the six integer branch-amplitude support directions (scaled from the preceding coherent stack by 12 sqrt(2)).
 const columns=[
  [[0,12]],[[7,2],[8,-2],[17,-2],[18,2]],[[7,2],[9,-2],[17,-2],[19,2]],
  [[7,2],[9,4],[17,-2],[19,-4]],[[6,3],[8,-3],[21,3],[23,-3]],[[6,3],[9,3],[21,3],[24,3]]
 ].map(v=>Array.from({length:25},(_,i)=>v.find(([j])=>j===i)?.[1]||0));
 // Verify integer columns independently from actual original integer legs (6 K) and post-exchange even source.
 const K=[[[6,0,0],[0,0,0],[0,0,0]],[[0,3,0],[0,3,0],[0,0,0]],[[0,0,2],[0,0,2],[0,0,2]],[[0,-3,-2],[0,0,0],[0,0,0]],[[0,0,0],[0,3,-2],[0,0,4]]];
 let actual=[Array.from({length:25},(_,i)=>i===0?12:0)];
 for(let [token,cs] of [[0,[0,1,2]],[1,[0,1]]])for(let c of cs){
   actual.push(Array.from({length:25},(_,l)=>{let i=Math.floor(l/5),j=l%5;return token===0?((i===1?1:i===3?-1:0)*K[j][c][2]):((i===1||i===4?1:0)*K[j][c][1])}));
 }
 for(let i=0;i<6;i++)for(let j=0;j<25;j++)near(actual[i][j],columns[i][j],'read completeness support exactly from inherited source Kraus amplitudes');
 // Polynomial in primitive fifth root, with exponent modulo five. Fourier normalization omitted as nonzero common effect factor.
 const addP=(a,b)=>a.map((x,i)=>x+b[i]),neg=a=>a.map(x=>-x),conj=a=>[a[0],a[4],a[3],a[2],a[1]],
 mulP=(a,b)=>Array.from({length:5},(_,k)=>a.reduce((s,x,i)=>s+x*b[(k-i+5)%5],0)),
 poly=()=>[0,0,0,0,0],roots=[];
 const desc=[];for(let k=0;k<6;k++){desc.push([k,k,0]);for(let l=k+1;l<6;l++)desc.push([k,l,0],[k,l,1]);}
 const nulls=[{10:1},{12:-3,20:2,21:1},{13:-1,15:-2,22:1}];
 for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let i=0;i<5;i++)for(let j=0;j<5;j++){
  let q=columns.map(s=>{let r=poly();for(let l=0;l<25;l++){let m=Math.floor(l/5),n=l%5;if((!a&&m!==i)||(!b&&n!==j))continue;let k=((a?-m*i:0)+(b?-n*j:0))%5;r[(k+5)%5]+=s[l];}return r;});
  let terms=desc.map(([k,l,im])=>{let z=mulP(q[k],conj(q[l]));return im?addP(z,neg(conj(z))):addP(z,conj(z));});
  for(let ns of nulls){let r=poly();for(let [i,v] of Object.entries(ns))r=addP(r,terms[i].map(x=>x*v));test(r.every(x=>x===r[0]),'exact fifth-root polynomial upper-rank null witness');}
  roots.push(terms);
 }
 const P=101,mod=x=>((x%P)+P)%P,pow=(x,n)=>{let y=1;for(let i=0;i<n;i++)y=mod(y*x);return y},zeta=pow(2,20),ii=pow(2,25),inv=x=>pow(mod(x),99),ev=poly=>mod(poly.reduce((s,x,i)=>s+x*pow(zeta,i),0));
 test(zeta!==1&&pow(zeta,5)===1&&mod(ii*ii)===100,'finite-field primitive fifth and fourth roots exact');
 const rows=roots.map(terms=>terms.map((v,i)=>mod(ev(v)*inv(2)*(desc[i][2]?inv(ii):1))));
 function rank(A){let M=A.map(r=>r.slice()),n=M.length,p=0;for(let c=0;c<36&&p<n;c++){let k=M.findIndex((r,i)=>i>=p&&r[c]);if(k<0)continue;[M[k],M[p]]=[M[p],M[k]];let v=inv(M[p][c]);M[p]=M[p].map(x=>mod(x*v));for(let i=p+1;i<n;i++){let t=M[i][c];M[i]=M[i].map((x,j)=>mod(x-t*M[p][j]));}p++;}return p;}
 near(rank(rows),33,'exact modular lower certificate original four joint record bases rank 33');
 const extra=[[0,6,1],[7,8,0],[7,8,1]];
 for(let [a,b,q] of extra){let z=columns.map(s=>[s[a]+(q?0:s[b]),q?-s[b]:0]);
  rows.push(desc.map(([k,l,im])=>mod(im?z[k][1]*z[l][0]-z[k][0]*z[l][1]:z[k][0]*z[l][0]+z[k][1]*z[l][1])));
 }
 near(rank(rows),36,'three existing type coherent ports complete all Hermitian reads on original six-support state');
 counts.sourceReadCompleteness={oldProductBases:33,withThreeOldCoherentPorts:36};
}

// Exact operational read completeness on the six-dimensional original even phase-family support.
{
 // Columns are the six integer branch-amplitude support directions (scaled from the preceding coherent stack by 12 sqrt(2)).
 const columns=[
  [[0,12]],[[7,2],[8,-2],[17,-2],[18,2]],[[7,2],[9,-2],[17,-2],[19,2]],
  [[7,2],[9,4],[17,-2],[19,-4]],[[6,3],[8,-3],[21,3],[23,-3]],[[6,3],[9,3],[21,3],[24,3]]
 ].map(v=>Array.from({length:25},(_,i)=>v.find(([j])=>j===i)?.[1]||0));
 // Verify integer columns independently from actual original integer legs (6 K) and post-exchange even source.
 const K=[[[6,0,0],[0,0,0],[0,0,0]],[[0,3,0],[0,3,0],[0,0,0]],[[0,0,2],[0,0,2],[0,0,2]],[[0,-3,-2],[0,0,0],[0,0,0]],[[0,0,0],[0,3,-2],[0,0,4]]];
 let actual=[Array.from({length:25},(_,i)=>i===0?12:0)];
 for(let [token,cs] of [[0,[0,1,2]],[1,[0,1]]])for(let c of cs){
   actual.push(Array.from({length:25},(_,l)=>{let i=Math.floor(l/5),j=l%5;return token===0?((i===1?1:i===3?-1:0)*K[j][c][2]):((i===1||i===4?1:0)*K[j][c][1])}));
 }
 for(let i=0;i<6;i++)for(let j=0;j<25;j++)near(actual[i][j],columns[i][j],'read completeness support exactly from inherited source Kraus amplitudes');
 // Polynomial in primitive fifth root, with exponent modulo five. Fourier normalization omitted as nonzero common effect factor.
 const addP=(a,b)=>a.map((x,i)=>x+b[i]),neg=a=>a.map(x=>-x),conj=a=>[a[0],a[4],a[3],a[2],a[1]],
 mulP=(a,b)=>Array.from({length:5},(_,k)=>a.reduce((s,x,i)=>s+x*b[(k-i+5)%5],0)),
 poly=()=>[0,0,0,0,0],roots=[];
 const desc=[];for(let k=0;k<6;k++){desc.push([k,k,0]);for(let l=k+1;l<6;l++)desc.push([k,l,0],[k,l,1]);}
 const nulls=[{10:1},{12:-3,20:2,21:1},{13:-1,15:-2,22:1}];
 for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let i=0;i<5;i++)for(let j=0;j<5;j++){
  let q=columns.map(s=>{let r=poly();for(let l=0;l<25;l++){let m=Math.floor(l/5),n=l%5;if((!a&&m!==i)||(!b&&n!==j))continue;let k=((a?-m*i:0)+(b?-n*j:0))%5;r[(k+5)%5]+=s[l];}return r;});
  let terms=desc.map(([k,l,im])=>{let z=mulP(q[k],conj(q[l]));return im?addP(z,neg(conj(z))):addP(z,conj(z));});
  for(let ns of nulls){let r=poly();for(let [i,v] of Object.entries(ns))r=addP(r,terms[i].map(x=>x*v));test(r.every(x=>x===r[0]),'exact fifth-root polynomial upper-rank null witness');}
  roots.push(terms);
 }
 const P=101,mod=x=>((x%P)+P)%P,pow=(x,n)=>{let y=1;for(let i=0;i<n;i++)y=mod(y*x);return y},zeta=pow(2,20),ii=pow(2,25),inv=x=>pow(mod(x),99),ev=poly=>mod(poly.reduce((s,x,i)=>s+x*pow(zeta,i),0));
 test(zeta!==1&&pow(zeta,5)===1&&mod(ii*ii)===100,'finite-field primitive fifth and fourth roots exact');
 const rows=roots.map(terms=>terms.map((v,i)=>mod(ev(v)*inv(2)*(desc[i][2]?inv(ii):1))));
 function rank(A){let M=A.map(r=>r.slice()),n=M.length,p=0;for(let c=0;c<36&&p<n;c++){let k=M.findIndex((r,i)=>i>=p&&r[c]);if(k<0)continue;[M[k],M[p]]=[M[p],M[k]];let v=inv(M[p][c]);M[p]=M[p].map(x=>mod(x*v));for(let i=p+1;i<n;i++){let t=M[i][c];M[i]=M[i].map((x,j)=>mod(x-t*M[p][j]));}p++;}return p;}
 near(rank(rows),33,'exact modular lower certificate original four joint record bases rank 33');

 // Exact family-specific uniqueness among positive retained states on the six-dimensional support.
 const dims=6,Id=Array.from({length:dims},(_,i)=>Array.from({length:dims},(_,j)=>C(+(i===j)))),
 vout=(a,b)=>a.map(x=>b.map(y=>mul(x,C(y[0],-y[1])))),
 vapply=(M,w)=>M.map(r=>r.reduce((s,x,i)=>add(s,mul(x,w[i])),C())),
 nmat=ns=>{let M=Id.map(r=>r.map(()=>C()));for(let [j,c] of Object.entries(ns)){let [k,l,im]=desc[j];if(k===l)M[k][l]=C(c);else {M[k][l]=im?C(0,c/2):C(c/2);M[l][k]=C(M[k][l][0],-M[k][l][1]);}}return M;},
 N=nulls.map(nmat);
 for(let k=0;k<48;k++){
  let phase=C(Math.cos(k*Math.PI/24),Math.sin(k*Math.PI/24)),p=Id[0].map((z,i)=>i===1?phase:z),n=Id[0].map((z,i)=>i===1?sc(phase,-1):z),
  A=mAdd(vout(p,p),Id.map((r,i)=>r.map((v,j)=>i>=2&&i===j?v:C()))),an=vapply(A,n);
  for(let z of an){near(z[0],0,'original family rank-one entry/continuation block has exact phase-dependent null');near(z[1],0,'same original phase-specific null imag');}
  // Each original support column is an actual old outcome amplitude, so S A S† /288 is the directly computed original source family.
  let D=columns[0].map((_,i)=>columns[0].map((_,j)=>columns.reduce((s,x,k)=>add(s,columns.reduce((q,y,l)=>add(q,sc(A[k][l],x[i]*y[j]/288)),C())),C())));
  let amplitudes=Array.from({length:2},(_,t)=>Array.from({length:25},(_,l)=>{let i=Math.floor(l/5),j=l%5;return Array.from({length:3},(_,c)=>t===0?sc(add(C(i===0?K[j][c][0]/6:0),sc(phase,((i===1?1:i===3?-1:0)*K[j][c][2])/12)),Math.SQRT1_2):sc(phase,Math.SQRT1_2*((i===1||i===4)?K[j][c][1]/12:0)))}));let r2=columns[0].map((_,i)=>columns[0].map((_,j)=>amplitudes.reduce((s,t)=>t[i].reduce((z,v,k)=>add(z,mul(v,C(t[j][k][0],-t[j][k][1]))),s),C())));
  for(let i=0;i<25;i++)for(let j=0;j<25;j++){near(D[i][j][0],r2[i][j][0],'direct old state family support factorization real');near(D[i][j][1],r2[i][j][1],'direct old support factorization imaginary');}
  let w=N.map(M=>vapply(M,n));
  for(let M of N)for(let i=0;i<2;i++)for(let j=0;j<2;j++)near(M[i][j][0]**2+M[i][j][1]**2,0,'all old product-read blind directions leave phase-specific top-left block fixed');
  near(w[0][5][0],0,'fifth label row isolates first blind direction real');near(w[0][5][1],-.5,'fifth label row isolates first blind direction imag');
  for(let a=1;a<=2;a++)near(w[a][5][0]**2+w[a][5][1]**2,0,'other blind directions vanish in fifth row');
  let b=mul(w[1][2],C(phase[0],-phase[1])),c=mul(w[2][2],C(phase[0],-phase[1]));
  near(b[0],1.5,'row two after removing common phase isolates remaining real witness');near(b[1],0,'row two real witness imag zero');
  near(c[0],0,'row two imaginary witness real zero');near(c[1],-.5,'row two isolates remaining imaginary witness');
 }
 // Coordinate and Fourier zero probabilities alone guarantee only a 10-dimensional compatible support.
 let zeroCounts=[0,0,0,0],zeroCC=[],zeroFC=[];
 for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let i=0;i<5;i++)for(let j=0;j<5;j++){
  let q=columns.map(s=>{let r=poly();for(let l=0;l<25;l++){let m=Math.floor(l/5),n=l%5;if((!a&&m!==i)||(!b&&n!==j))continue;let k=((a?-m*i:0)+(b?-n*j:0))%5;r[(k+5)%5]+=s[l];}return r;});
  if(q.every(r=>r.every(x=>x===r[0]))){zeroCounts[2*a+b]++;if(!a&&!b)zeroCC.push(5*i+j);if(a&&!b)zeroFC.push([i,j]);}
 }
 for(let i=0;i<4;i++)near(zeroCounts[i],[14,5,1,0][i],'actual old mean zero probability support counts');
 near(zeroFC[0][0],0,'extra zero Fourier first label constant port');near(zeroFC[0][1],2,'extra zero second coordinate 2');
 test(!zeroCC.includes(7)&&!zeroCC.includes(17),'extra zero imposes independent constraint on two occupied coordinates');
 // Fixed support source has equal coefficients at old coordinates 6 and 21, whereas |6> meets every old zero constraint.
 test(columns.every(s=>s[6]===s[21]),'old six dimensional support has exact extra equality not forced by zero-only record tests');
 test(!zeroCC.includes(6)&&6%5!==2,'old coordinate direction 6 lies in zero-test compatible support but not source support');
 counts.familySpecificReadUniquenessControls=48;
}

// Even-sector phase-only compression vs full channel capacity; optimal classical comparison bound.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),
 a2=z=>z[0]**2+z[1]**2,ph=t=>C(Math.cos(t),Math.sin(t)),
 nearC=(a,b,msg)=>{near(a[0],b[0],msg);near(a[1],b[1],msg)},
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>nearC(v,B[i][j],msg))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),basis=(n,i)=>id(n)[i],I3=id(3),I5=id(5),I25=id(25),
 z=basis(3,0),x=basis(3,1),u=basis(3,2),Q0=out(z,z),n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=Array.from({length:3},()=>C(1/Math.sqrt(3))),
 Q1=out(n1,n1),Q2=out(n2,n2),P0=mSub(I3,Q0),P1=mSub(I3,Q1),P2=mSub(I3,Q2),
 legs=[Q0,mMul(Q1,P0),[Q2,P1,P0].reduce(mMul),[Q0,P2,P1,P0].reduce(mMul),[P0,P2,P1,P0].reduce(mMul)],
 apply=(M,v)=>M.map(row=>row.reduce((s,z,j)=>add(s,mul(z,v[j])),C())),
 dot=(v,w)=>v.reduce((s,x,i)=>add(s,mul(conj(x),w[i])),C()),
 tensor=(v,w)=>v.flatMap(x=>w.map(y=>mul(x,y))),
 a=basis(5,1).map((v,i)=>sc(add(v,sc(basis(5,3)[i],-1)),Math.SQRT1_2)),
 b=basis(5,2).map((v,i)=>sc(add(v,sc(basis(5,3)[i],-1)),Math.SQRT1_2)),e=basis(25,0),v=tensor(a,b),
 // E' -> second original stack, amplitudes over two existing token roles, 25 outcome pair labels, 3 carrier directions.
 amp=(phi)=>Array.from({length:2},(_,t)=>Array.from({length:25},(_,l)=>{
   let i=Math.floor(l/5),j=l%5,delta0=+(i===0),f=(+(i===1)-+(i===3))/2,h=(+(i===1)+ +(i===4))/2,q=ph(phi);
   let r=t===0?z.map((v,k)=>add(sc(v,delta0),mul(q,sc(u[k],f)))):x.map(v=>mul(q,sc(v,h)));
   return apply(legs[j],r).map(v=>sc(v,Math.SQRT1_2));
 })),
 rho=phi=>{let A=amp(phi);return I25.map((r,i)=>r.map((_,j)=>A.reduce((s,t)=>add(s,dot(t[j],t[i])),C())))},
 E=out(e,e),V=out(v,v),cross=out(v,e),P=mAdd(E,V),X=(q)=>mAdd(out(basis(5,0),q),out(q,basis(5,0))),
 X1=X(a),X2=X(b),kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),
 base=mSc(mAdd(rho(0),rho(Math.PI)),.5),
 compress=R=>{let a=dot(e,apply(R,e)),b=dot(v,apply(R,v)),off=dot(e,apply(R,v)),rem=tr(mMul(mSub(I25,P),R));return [[add(a,rem),off],[conj(off),b]];};
 

 // The same exact family admits every phase displacement, including identity, with identical capacity/support.
 const zDiag=t=>I25.map((r,i)=>r.map((v,j)=>i===j?(i===0?ph(t):C(1)):C())),
 op=(U,R)=>mMul(mMul(U,R),dag(U));
 for(let i=0;i<24;i++){
  let theta=i*Math.PI/12,U=zDiag(theta);
  nearM(mMul(dag(U),U),I25,'original phase family countermodel is globally reversible');
  nearM(op(U,base),base,'original fixed mean invariant under every allowed phase orbit displacement');
  for(let k=0;k<24;k++){
   let p=k*Math.PI/12,cur=rho(p),nex=op(U,cur);
   nearM(nex,rho(p-theta),'same original support state family closes under phase displacement including idle');
   nearM(op(dag(U),nex),cur,'all original phase family states exactly reversibly recovered');
   let diff=mSub(nex,cur),sq=diff.flat().reduce((s,z)=>s+a2(z),0);
   near(sq,2*(Math.sin(theta/2)/3)**2,'phase orbit source-destination trace distance squared from rank-two difference');
  }
 }
 counts.r29StaticPreservationOrbitControls=576;
}



// Original stopped relation gives a strict, non-reflexive native-type dependency on active support, but not invocation.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),basis=(n,i)=>id(n)[i],I3=id(3),z=basis(3,0),x=basis(3,1),u=basis(3,2),
 Q0=out(z,z),n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=Array.from({length:3},()=>C(1/Math.sqrt(3))),
 Q1=out(n1,n1),Q2=out(n2,n2),P0=mSub(I3,Q0),P1=mSub(I3,Q1),P2=mSub(I3,Q2),
 legs=[Q0,mMul(Q1,P0),[Q2,P1,P0].reduce(mMul),[Q0,P2,P1,P0].reduce(mMul),[P0,P2,P1,P0].reduce(mMul)],
 adj=(K,E)=>mMul(mMul(dag(K),E),K),act=(K,r)=>mMul(mMul(K,r),dag(K)),
 phi=r=>legs.map(K=>act(K,r)).reduce(mAdd),expect=(P,r)=>tr(mMul(P,r))[0],
 nearM=(a,b,msg)=>a.forEach((row,i)=>row.forEach((v,j)=>{near(v[0],b[i][j][0],msg);near(v[1],b[i][j][1],msg)}));
 const L=mSub(legs.map(K=>adj(K,Q0)).reduce(mAdd),Q0),
 exact=[[C(),C(),C()],[C(),C(.5),C(1/6)],[C(),C(1/6),C(2/9)]],
 lo=(13-Math.sqrt(61))/36,hi=(13+Math.sqrt(61))/36,
 minSurv=1-hi,maxSurv=1-lo;
 nearM(L,exact,'original complete receiver anchor gain operator exactly positive definite on active plane');
 nearM(legs.map(K=>adj(K,I3)).reduce(mAdd),I3,'original complete stopped channel trace preserving');
 nearM(phi(Q0),Q0,'original anchor unique candidate idle carrier');
 const eig=l=>{let v=[C(),C(1),C(6*(l-.5))],n=Math.sqrt(v.reduce((s,z)=>s+z[0]**2,0));return v.map(z=>sc(z,1/n))};
 for(let l of [lo,hi]){let r=out(eig(l),eig(l));near(expect(Q0,phi(r)),l,'sharp original active leakage bound attained by its eigenray');}
 for(let k=0;k<48;k++){
  let q=Array.from({length:3},(_,i)=>C(Math.cos((i+1)*(k+1)*.37),Math.sin((i+2)*(k+3)*.23))),norm=Math.sqrt(q.reduce((s,z)=>s+z[0]**2+z[1]**2,0)),r=out(q.map(z=>sc(z,1/norm)),q.map(z=>sc(z,1/norm))),p=expect(P0,r);
  for(let n=0;n<24;n++){
   let current=expect(P0,r),next=phi(r),v=expect(P0,next);
   near(v,current-expect(L,r),'actual local continuation active measure exact difference');
   test(v<=maxSurv*current+1e-12&&v>=minSurv*current-1e-12,'strict two-sided native active-dependence contraction');
   if(current>1e-9)test(v<current,'non-anchor state cannot be an idle self-consistent old successor');
   r=next;
   test(expect(P0,r)<=p*maxSurv**(n+1)+1e-12&&expect(P0,r)>=p*minSurv**(n+1)-1e-12,'finite chain positive active weight upper/lower bounds');
  }
 }
 // A static relational encoding of a supplied continuation, using the same original typed entangled source.
 // Token A=z/u contains the source-axis marker, C=z/x; coherent old receiver gives exact global isometry.
 const A0=legs.flatMap(K=>K.map(r=>r[0])),A1=legs.flatMap(K=>K.map(r=>r[1])),
 n=v=>v.reduce((s,z)=>s+z[0]**2+z[1]**2,0),
 overlap=A0.reduce((s,v,i)=>add(s,mul(conj(v),A1[i])),C());
 near(n(A0),1,'old coherent anchor output norm');near(n(A1),1,'old coherent active output norm');near(overlap[0],0,'old coherent source directions remain distinguishable');near(overlap[1],0,'old coherent source directions remain distinguishable imaginary');
 let active=0;for(let j=0;j<15;j++)if(j%3!==0)active+=.5*(A0[j][0]**2+A0[j][1]**2+A1[j][0]**2+A1[j][1]**2);
 near(active,.25,'static typed equal-weight source relation has output active population one quarter');
 counts.originalDirectedContinuationControls=48*24;
}



// Actual v15.14 readiness: state support itself determines committed-event presence and value in the full-rank original fixture.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),I16=id(16),i2=id(2),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 pauli={I:i2,X:[[C(),C(1)],[C(1),C()]],Y:[[C(),C(0,-1)],[C(0,1),C()]],Z:[[C(1),C()],[C(),C(-1)]]},
 kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),
 tensor=w=>[...w].map(c=>pauli[c]).reduce(kron),
 cp=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),
 exp2=(a,w,b,v,t)=>{let r=Math.hypot(a,b),H=mAdd(mSc(tensor(w),a),mSc(tensor(v),b));return mAdd(mSc(I16,Math.cos(t*r)),cp(H,C(0,-Math.sin(t*r)/r)))},
 exp1=(w,t)=>mAdd(mSc(I16,Math.cos(t)),cp(tensor(w),C(0,-Math.sin(t)))),
 Uinit=mMul(exp1("IZIZ",.9*.27),exp2(.39,"ZIZI",.17,"YIII",.9)),
 spec=[[.47,"YIII",.19,"ZXII",.65],[.41,"IYII",.17,"ZXII",.55],[.37,"IIYI",.23,"IIZX",-.45],[.43,"IIIY",.13,"IIZX",.70]],
 U=spec.map(q=>exp2(...q)),READS=[[],[0],[],[0,2]],P=(q,b)=>I16.map((r,i)=>r.map((v,j)=>i===j&&((i>>(3-q))&1)===b?C(1):C())),
 initV=Array.from({length:16},()=>C(.25)),vec=(A,v)=>A.map(r=>r.reduce((s,x,k)=>add(s,mul(x,v[k])),C())),psi0=vec(Uinit,initV),
 initial=mAdd(mSc(out(psi0,psi0),.9),mSc(I16,.1/16)),
 key=r=>r.join(','),seen=new Map(),queue=[{r:[-1,-1,-1,-1],tau:initial,psi:psi0}],
 enabled=r=>[0,1,2,3].filter(e=>r[e]<0&&READS[e].every(k=>r[k]>=0)),
 expect=(q,r)=>tr(mMul(q,r))[0];
 let edges=0,terminal=0,lower=1,branchLower=1;
 while(queue.length){let f=queue.shift(),k=key(f.r);if(seen.has(k)){nearM(f.tau,seen.get(k).tau,'confluent actual source prefix density equal');continue;}seen.set(k,f);
  let d=16/2**f.r.filter(x=>x>=0).length,face=f.r.reduce((A,b,e)=>b<0?A:mMul(A,P(e,b)),I16),mass=tr(f.tau)[0],rho=mSc(f.tau,1/mass);
  nearM(f.tau,mAdd(mSc(face,.1/16),mSc(out(f.psi,f.psi),.9)),'source full-rank floor persists exactly on current record face');
  let inferred=f.r.map((b,e)=>{
   let p=expect(P(e,1),rho);if(b<0){let bound=d/(288+2*d);test(p>=bound-1e-12&&p<=1-bound+1e-12,'uncommitted record has strictly nontrivial both values with exact margin');lower=Math.min(lower,p,1-p);return -1;}
   near(p,b,'committed original value read directly from state support');return p>.5?1:0;});
  test(key(inferred)===k,'actual state intrinsically determines every original committed record presence and value');
  test(enabled(inferred).join(',')===enabled(f.r).join(','),'original ready events determined without separate metadata in faithful fixture');
  if(!enabled(f.r).length){terminal++;continue;}
  for(let e of enabled(f.r)){
   let V=e===3?mMul(exp1("IIIY",f.r[0]===0?.6:-.6),U[e]):U[e];
   nearM(mMul(V,face),mMul(face,V),'every inherited enabled unitary preserves previously committed face');
   for(let b=0;b<2;b++){
    let K=mMul(P(e,b),V),next=mMul(mMul(K,f.tau),dag(K)),w=tr(next)[0]/mass,
     newr=f.r.map((v,i)=>i===e?b:v),Q=mMul(face,P(e,b));
    nearM(mMul(mMul(K,face),dag(K)),Q,'actual selected leg coisometry onto exact half-size record face');
    test(w>=d/(288+2*d)-1e-12,'both inherited possible outcomes have fixed positive branch bound');branchLower=Math.min(branchLower,w);
    queue.push({r:newr,tau:next,psi:vec(K,f.psi)});edges++;
   }
  }
 }
 near(seen.size,45,'old original 45 valid contexts reproduced');near(edges,72,'all 72 original readiness edges reproduced');near(terminal,16,'original 16 terminal full records reproduced');
 // Actual old initial state is a valid uncommitted state, despite positive enabled list: no event must be committed by consistency.
 test(enabled([-1,-1,-1,-1]).join(',')==='0,2','old valid root has both existing A1/B1 permissions and no compulsory chosen event');
 // Adverse unfaithful source: zero vector basis ray has every original coordinate sharp, yet can bear no declared record.
 let pure=out(I16[0],I16[0]);for(let e=0;e<4;e++)near(expect(P(e,1),pure),0,'unfaithful hypothetical initial ray produces false record-presence inference');
 counts.originalReadySupportControls={contexts:seen.size,edges,terminal,minimumUncommittedCoordinateMargin:lower,minimumBranchProbability:branchLower};
}

// Actual v15.14 readiness: state support itself determines committed-event presence and value in the full-rank original fixture.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),I16=id(16),i2=id(2),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 pauli={I:i2,X:[[C(),C(1)],[C(1),C()]],Y:[[C(),C(0,-1)],[C(0,1),C()]],Z:[[C(1),C()],[C(),C(-1)]]},
 kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),
 tensor=w=>[...w].map(c=>pauli[c]).reduce(kron),
 cp=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),
 exp2=(a,w,b,v,t)=>{let r=Math.hypot(a,b),H=mAdd(mSc(tensor(w),a),mSc(tensor(v),b));return mAdd(mSc(I16,Math.cos(t*r)),cp(H,C(0,-Math.sin(t*r)/r)))},
 exp1=(w,t)=>mAdd(mSc(I16,Math.cos(t)),cp(tensor(w),C(0,-Math.sin(t)))),
 Uinit=mMul(exp1("IZIZ",.9*.27),exp2(.39,"ZIZI",.17,"YIII",.9)),
 spec=[[.47,"YIII",.19,"ZXII",.65],[.41,"IYII",.17,"ZXII",.55],[.37,"IIYI",.23,"IIZX",-.45],[.43,"IIIY",.13,"IIZX",.70]],
 U=spec.map(q=>exp2(...q)),READS=[[],[0],[],[0,2]],P=(q,b)=>I16.map((r,i)=>r.map((v,j)=>i===j&&((i>>(3-q))&1)===b?C(1):C())),
 initV=Array.from({length:16},()=>C(.25)),vec=(A,v)=>A.map(r=>r.reduce((s,x,k)=>add(s,mul(x,v[k])),C())),psi0=vec(Uinit,initV),
 initial=mAdd(mSc(out(psi0,psi0),.9),mSc(I16,.1/16)),
 key=r=>r.join(','),seen=new Map(),queue=[{r:[-1,-1,-1,-1],tau:initial,psi:psi0}],
 enabled=r=>[0,1,2,3].filter(e=>r[e]<0&&READS[e].every(k=>r[k]>=0)),
 expect=(q,r)=>tr(mMul(q,r))[0];

 // The same four original event qubits suffice for a static coherent completion of every legal prefix.
 const Bctrl=mAdd(mMul(P(0,0),mMul(exp1("IIIY",.6),U[3])),mMul(P(0,1),mMul(exp1("IIIY",-.6),U[3]))),
 Wops=[U[0],U[1],U[2],Bctrl],prod=ops=>ops.reduce((M,V)=>mMul(V,M),I16),
 perms=a=>a.length===0?[[]]:a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(q=>[x,...q])),
 legal=perms([0,1,2,3]).filter(s=>READS.every((r,e)=>r.every(k=>s.indexOf(k)<s.indexOf(e)))),
 W=prod(legal[0].map(e=>Wops[e])),staticR=mMul(mMul(W,initial),dag(W));
 nearM(mMul(dag(Bctrl),Bctrl),I16,'coherent old B2 conditional resolver on the original qubits unitary');
 nearM(mMul(dag(W),W),I16,'static full old relational completion globally reversible');
 nearM(mMul(mMul(dag(W),staticR),W),initial,'full stationary coherent completion exactly recovers original global input');
 for(let [a,b] of [[0,2],[1,2],[1,3]])nearM(mMul(Wops[a],Wops[b]),mMul(Wops[b],Wops[a]),'actual incomparable coherent old operations commute');
 near(legal.length,5,'all five old legal orders retained');
 let terminalMass=0,terminalMin=1,contexts=new Map(),readEffects=[],prefixChecks=0;
 for(let s of legal){
  nearM(prod(s.map(e=>Wops[e])),W,'all original legal topological orders give same static coherent completion');
  for(let word=0;word<16;word++){
   let bits=Array.from({length:4},(_,i)=>(word>>(3-i))&1),Pcur=I16,tau=initial,r=[-1,-1,-1,-1],Mh=I16;
   for(let n=0;n<=4;n++){
    let Wh=prod(s.slice(0,n).map(e=>Wops[e])),Vh=prod(s.slice(n).map(e=>Wops[e]));
    nearM(Mh,mMul(Pcur,Wh),'actual selected old prefix equals static projection of coherent prefix unitary');
    nearM(mMul(Vh,Pcur),mMul(Pcur,Vh),'all compatible remaining coherent old events commute with retained prefix face');
    let block=mMul(mMul(Pcur,staticR),Pcur),want=mMul(mMul(Vh,tau),dag(Vh));
    nearM(block,want,'single stationary four-qubit whole represents every actual old conditional prefix');
    near(tr(block)[0],tr(tau)[0],'prefix probability exactly reproduced by single static old distribution');
    nearM(mMul(mMul(dag(Vh),block),Vh),tau,'same old prefix quantum state recovered by suffix inverse without extra record space');
    let E=mMul(mMul(dag(W),Pcur),W),k=key(r);
    nearM(E,mMul(dag(Mh),Mh),'all actual old prefix effects belong to one commuting static algebra');
    if(!contexts.has(k)){contexts.set(k,{face:Pcur,prob:tr(tau)[0],effect:E,depth:n});readEffects.push(E);}
    else {near(tr(tau)[0],contexts.get(k).prob,'same static prefix has identical original branch mass across legal orders');}
    if(n===4&&s===legal[0]){let p=tr(tau)[0];terminalMass+=p;terminalMin=Math.min(terminalMin,p);}
    prefixChecks++;
    if(n===4)break;let e=s[n],bit=bits[e],V=e===3?mMul(exp1("IIIY",bits[0]===0?.6:-.6),U[e]):U[e],K=mMul(P(e,bit),V);
    tau=mMul(mMul(K,tau),dag(K));Mh=mMul(K,Mh);Pcur=mMul(Pcur,P(e,bit));r[e]=bit;
   }
  }
 }
 near(terminalMass,1,'one stationary coherent whole carries complete normalized original terminal assignment probabilities');
 test(terminalMin>=.1/16-1e-12,'every actual terminal assignment remains possible in single stationary faithful whole');
 near(contexts.size,45,'all original reachable prefix contexts appear in same static complete algebra');
 // Test all marginal relationships against the terminal assignment distribution, not just a single schedule.
 let terminal=[...contexts.entries()].filter(([k,v])=>v.depth===4);
 for(let [k,f] of contexts){
   let r=k.split(',').map(Number),matching=terminal.filter(([t])=>t.split(',').map(Number).every((b,i)=>r[i]<0||r[i]===b)),
   sum=matching.reduce((s,[k,v])=>s+v.prob,0),proj=matching.map(([k,v])=>v.effect).reduce(mAdd);
   near(sum,f.prob,'stationary terminal probabilities give every original prefix by ordinary marginalization');
   nearM(proj,f.effect,'all prefix effects exactly sums of terminal projections in same old algebra');
 }
 counts.originalStaticCompletionControls={schedules:legal.length,prefixChecks,contexts:contexts.size,minimumTerminalMass:terminalMin};
}

// Actual v15.14 readiness: state support itself determines committed-event presence and value in the full-rank original fixture.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),I16=id(16),i2=id(2),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 pauli={I:i2,X:[[C(),C(1)],[C(1),C()]],Y:[[C(),C(0,-1)],[C(0,1),C()]],Z:[[C(1),C()],[C(),C(-1)]]},
 kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),
 tensor=w=>[...w].map(c=>pauli[c]).reduce(kron),
 cp=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),
 exp2=(a,w,b,v,t)=>{let r=Math.hypot(a,b),H=mAdd(mSc(tensor(w),a),mSc(tensor(v),b));return mAdd(mSc(I16,Math.cos(t*r)),cp(H,C(0,-Math.sin(t*r)/r)))},
 exp1=(w,t)=>mAdd(mSc(I16,Math.cos(t)),cp(tensor(w),C(0,-Math.sin(t)))),
 Uinit=mMul(exp1("IZIZ",.9*.27),exp2(.39,"ZIZI",.17,"YIII",.9)),
 spec=[[.47,"YIII",.19,"ZXII",.65],[.41,"IYII",.17,"ZXII",.55],[.37,"IIYI",.23,"IIZX",-.45],[.43,"IIIY",.13,"IIZX",.70]],
 U=spec.map(q=>exp2(...q)),READS=[[],[0],[],[0,2]],P=(q,b)=>I16.map((r,i)=>r.map((v,j)=>i===j&&((i>>(3-q))&1)===b?C(1):C())),
 initV=Array.from({length:16},()=>C(.25)),vec=(A,v)=>A.map(r=>r.reduce((s,x,k)=>add(s,mul(x,v[k])),C())),psi0=vec(Uinit,initV),
 initial=mAdd(mSc(out(psi0,psi0),.9),mSc(I16,.1/16)),
 key=r=>r.join(','),seen=new Map(),queue=[{r:[-1,-1,-1,-1],tau:initial,psi:psi0}],
 enabled=r=>[0,1,2,3].filter(e=>r[e]<0&&READS[e].every(k=>r[k]>=0)),
 expect=(q,r)=>tr(mMul(q,r))[0];

 // The same four original event qubits suffice for a static coherent completion of every legal prefix.
 const Bctrl=mAdd(mMul(P(0,0),mMul(exp1("IIIY",.6),U[3])),mMul(P(0,1),mMul(exp1("IIIY",-.6),U[3]))),
 Wops=[U[0],U[1],U[2],Bctrl],prod=ops=>ops.reduce((M,V)=>mMul(V,M),I16),
 perms=a=>a.length===0?[[]]:a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(q=>[x,...q])),
 legal=perms([0,1,2,3]).filter(s=>READS.every((r,e)=>r.every(k=>s.indexOf(k)<s.indexOf(e)))),
 W=prod(legal[0].map(e=>Wops[e])),staticR=mMul(mMul(W,initial),dag(W));

 // Exact fixed-state lower bound: no pure initial environment of dimension <=10 can realize the original diagonal record marginal.
 const probs=staticR.map((r,i)=>({idx:i,p:r[i][0]})).sort((a,b)=>b.p-a.p),cum10=probs.slice(0,10).reduce((s,x)=>s+x.p,0),lambda=.90625,mu=.00625;
 // Rational polynomial certificate for all source probabilities, avoiding dependence on a numerical eigensolver.
 const abs=n=>n<0n?-n:n,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){let t=a%b;a=b;b=t}return a||1n},
 R=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]},
 rp=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),rm=(a,b)=>R(a[0]*b[0],a[1]*b[1]),
 rs=(a,n)=>R(a[0]*BigInt(n),a[1]),rd=(a,n)=>R(a[0],a[1]*BigInt(n)),rn=a=>Number(a[0]*1000000000000000000n/a[1])/1e18,
 rc=(a,b=R(0))=>[a,b],ca=(a,b)=>[rp(a[0],b[0]),rp(a[1],b[1])],cs=(a,s)=>a.map(v=>rm(v,s)),ci=a=>[a[1],rs(a[0],-1)],
 monomial=(w,v)=>v.map((_,i)=>{let j=i;for(let k=0;k<4;k++)if(w[k]==='X'||w[k]==='Y')j^=1<<(3-k);let f=0;for(let k=0;k<4;k++){let bit=(j>>(3-k))&1;if(w[k]==='Y')f+=bit?3:1;if(w[k]==='Z'&&bit)f+=2;}let x=v[j];for(let k=0;k<f%4;k++)x=[rs(x[1],-1),x[0]];return x;}),
 series=(q,odd)=>{let sum=R(1),term=R(1);for(let k=1;k<=8;k++){term=rd(rs(rm(term,q),-1),(2*k+odd)*(2*k+odd-1));sum=rp(sum,term);}return sum;},
 e2=(v,a,w,b,z,t)=>{let q=rm(rp(rm(a,a),rm(b,b)),rm(t,t)),co=series(q,0),si=rm(t,series(q,1)),g=monomial(w,v).map((x,i)=>ca(cs(x,a),cs(monomial(z,v)[i],b)));return v.map((x,i)=>ca(cs(x,co),cs(ci(g[i]),si)));},
 e1=(v,w,t)=>e2(v,R(1),w,R(0),"IIII",t);
 let seed=Array.from({length:16},()=>rc(R(1,4)));
 seed=e2(seed,R(39,100),"ZIZI",R(17,100),"YIII",R(9,10));seed=e1(seed,"IZIZ",R(243,1000));
 const specs=[[47,"YIII",19,"ZXII",65],[41,"IYII",17,"ZXII",55],[37,"IIYI",23,"IIZX",-45],[43,"IIIY",13,"IIZX",70]];
 for(let q of specs)seed=e2(seed,R(q[0],100),q[1],R(q[2],100),q[3],R(q[4],100));
 let plus=e1(seed,"IIIY",R(3,5)),minus=e1(seed,"IIIY",R(-3,5));seed=seed.map((v,i)=>i<8?plus[i]:minus[i]);
 let exactApprox=seed.map(v=>rp(R(1,160),rm(R(9,10),rp(rm(v[0],v[0]),rm(v[1],v[1])))));
 for(let i=0;i<16;i++)near(rn(exactApprox[i]),staticR[i][i][0],'exact rational truncated source amplitudes agree with original numeric record probabilities');
 let compare=(a,b)=>a[0]*b[1]-b[0]*a[1],
 exactSorted=exactApprox.slice().sort((a,b)=>compare(a,b)>0n?-1:compare(a,b)<0n?1:0),q10=exactSorted.slice(0,10).reduce(rp,R(0)),q11=rp(q10,exactSorted[10]);
 test(compare(q10,R(905946,1000000))<0n&&compare(q10,R(905944,1000000))>0n,'rational certificate brackets ten largest output probabilities within one micro-unit');
 test(compare(q11,R(937608,1000000))>0n,'rational certificate brackets eleven largest probabilities above leading source eigenvalue');
 // Every generator extent norm is below 1, cos/sinc truncation after n=8 has operator error < 2/18!.
 // Seven exact products thus yield probability error < 1e-12 per entry, far below the rational cutoff margins.
 test(cum10<lambda-0.0003,'ten-dimensional environment ruled out even on the actual fixed source');
 let a=Array(16).fill(0),rem=lambda;
 for(let j=0;j<11;j++){let i=probs[j].idx,t=Math.min(rem,probs[j].p);a[i]=t/lambda;rem-=t;}
 near(rem,0,'eleven-dimensional leading-pure-state output distribution fits exact old marginal');
 let residual=probs.map(x=>({i:x.idx,r:(x.p-lambda*a[x.idx])/mu})).filter(x=>x.r>1e-9);
 near(residual.reduce((s,x)=>s+x.r,0),15,'small eigenvalue residual total fifteen orthonormal states');
 near(residual.length,6,'residual classical terminal probability carried by six outcome coordinates');
 // Partition 15 unit intervals into six adjacent residual bins; edges represent coefficients of orthonormal subleading eigenvectors.
 let edge=[],start=0;for(let {i,r} of residual){let stop=start+r;for(let j=0;j<15;j++){let w=Math.max(0,Math.min(stop,j+1)-Math.max(start,j));if(w>1e-10)edge.push({i,j,w})}start=stop;}
 let rowColors=Array.from({length:16},()=>new Set()),colColors=Array.from({length:15},()=>new Set());
 for(let e of edge){let color=Array.from({length:10},(_,i)=>i).find(c=>!rowColors[e.i].has(c)&&!colColors[e.j].has(c));test(color!==undefined,'ten spare environment labels suffice to color residual allocation');e.c=color;rowColors[e.i].add(color);colColors[e.j].add(color);}
 let V=Array.from({length:16},()=>Array(16*11).fill(0));for(let j=0;j<11;j++){let i=probs[j].idx;V[0][i*11+j]=Math.sqrt(a[i]);}
 // All residual rows occur at rank >=11; shared rank-11 row uses leading environment index 10, excluded from other labels.
 for(let e of edge)V[e.j+1][e.i*11+e.c]=Math.sqrt(e.w);
 for(let i=0;i<16;i++)for(let j=0;j<16;j++)near(V[i].reduce((s,x,k)=>s+x*V[j][k],0),+(i===j),'eleven-dimensional environment exact fixed-source isometry construction orthonormal eigenvectors');
 for(let i=0;i<16;i++)for(let j=0;j<16;j++){let p=V.reduce((s,v,k)=>s+(k===0?lambda:mu)*Array.from({length:11},(_,c)=>v[11*i+c]*v[11*j+c]).reduce((s,z)=>s+z,0),0);near(p,i===j?staticR[i][i][0]:0,'fixed-source eleven-dimensional environment realizes original fully diagonal record marginal');}
 counts.oldActualClassicalCompletion={minEnvironment:11,topTenProbability:cum10,topElevenProbability:probs.slice(0,11).reduce((s,v)=>s+v.p,0),residualDegree:Math.max(...rowColors.map(x=>x.size)),terminalEntropy:probs.reduce((s,v)=>s-v.p*Math.log2(v.p),0)};
}

// Actual v15.14 readiness: state support itself determines committed-event presence and value in the full-rank original fixture.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),I16=id(16),i2=id(2),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 pauli={I:i2,X:[[C(),C(1)],[C(1),C()]],Y:[[C(),C(0,-1)],[C(0,1),C()]],Z:[[C(1),C()],[C(),C(-1)]]},
 kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),
 tensor=w=>[...w].map(c=>pauli[c]).reduce(kron),
 cp=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),
 exp2=(a,w,b,v,t)=>{let r=Math.hypot(a,b),H=mAdd(mSc(tensor(w),a),mSc(tensor(v),b));return mAdd(mSc(I16,Math.cos(t*r)),cp(H,C(0,-Math.sin(t*r)/r)))},
 exp1=(w,t)=>mAdd(mSc(I16,Math.cos(t)),cp(tensor(w),C(0,-Math.sin(t)))),
 Uinit=mMul(exp1("IZIZ",.9*.27),exp2(.39,"ZIZI",.17,"YIII",.9)),
 spec=[[.47,"YIII",.19,"ZXII",.65],[.41,"IYII",.17,"ZXII",.55],[.37,"IIYI",.23,"IIZX",-.45],[.43,"IIIY",.13,"IIZX",.70]],
 U=spec.map(q=>exp2(...q)),READS=[[],[0],[],[0,2]],P=(q,b)=>I16.map((r,i)=>r.map((v,j)=>i===j&&((i>>(3-q))&1)===b?C(1):C())),
 initV=Array.from({length:16},()=>C(.25)),vec=(A,v)=>A.map(r=>r.reduce((s,x,k)=>add(s,mul(x,v[k])),C())),psi0=vec(Uinit,initV),
 initial=mAdd(mSc(out(psi0,psi0),.9),mSc(I16,.1/16)),
 key=r=>r.join(','),seen=new Map(),queue=[{r:[-1,-1,-1,-1],tau:initial,psi:psi0}],
 enabled=r=>[0,1,2,3].filter(e=>r[e]<0&&READS[e].every(k=>r[k]>=0)),
 expect=(q,r)=>tr(mMul(q,r))[0];
 // Actual v15.15 memory copy blocks equal an encoding of the original four-qubit coherent relation;
 // alignment, not a selected outcome, determines readiness on the coherent prefix family.
 const Bplus=mMul(exp1("IIIY",.6),U[3]),Bminus=mMul(exp1("IIIY",-.6),U[3]),
 Bctrl=mAdd(mMul(P(0,0),Bplus),mMul(P(0,1),Bminus)),Wops=[U[0],U[1],U[2],Bctrl],
 perms=a=>a.length===0?[[]]:a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(q=>[x,...q])),
 legal=perms([0,1,2,3]).filter(s=>READS.every((r,e)=>r.every(k=>s.indexOf(k)<s.indexOf(e)))),
 bit=(x,q)=>(x>>(3-q))&1,zero=()=>I16.map(r=>r.map(()=>C())),
 initialBlocks=()=>Array.from({length:16},(_,j)=>j===0?I16:zero()),
 advance=(V,e,systemControl)=>{let B=Array.from({length:16},()=>zero());
  for(let m=0;m<16;m++){
   let H=e!==3?U[e]:systemControl?Bctrl:bit(m,0)?Bminus:Bplus,block=mMul(H,V[m]);
   for(let s=0;s<16;s++){let t=m^(bit(s,e)<<(3-e));B[t][s]=B[t][s].map((v,j)=>add(v,block[s][j]));}
  }return B;},
 expected=(W,mask)=>Array.from({length:16},(_,m)=>W.map((r,i)=>(i&mask)===m?r:r.map(()=>C()))),
 blockNear=(A,B,msg)=>A.forEach((M,i)=>nearM(M,B[i],msg)),
 cumulative=ops=>ops.reduce((A,B)=>mMul(B,A),I16);
 let prefixes=0,comparisons=0,minGap=1,maxCommittedPurity=0,distinct=new Set();
 for(let s of legal){let B=initialBlocks(),D=initialBlocks(),W=I16,mask=0;
  for(let n=0;n<=4;n++){
   let oldExpected=expected(W,mask);blockNear(B,oldExpected,'actual original memory-copy isometry equals redundant coherent original source encoding');blockNear(D,B,'system-controlled alternative equals original memory-controlled on actual populated code');
   let rho=mMul(mMul(W,initial),dag(W)),p=rho.map((r,i)=>r[i][0]),A=[],weights=B.map(M=>M.map(row=>{if(row.every(x=>x[0]===0&&x[1]===0))return 0;return row.reduce((sum,x,k)=>sum+row.reduce((s,y,l)=>s+mul(mul(x,initial[k][l]),conj(y))[0],0),0);}));
   for(let q=0;q<4;q++){
    let m=(mask>>(3-q))&1,p1=p.reduce((sum,v,i)=>sum+bit(i,q)*v,0),alignment=m?1:1-2*p1;
    let actualAlignment=0;for(let mem=0;mem<16;mem++)for(let sys=0;sys<16;sys++){let weight=weights[mem][sys];actualAlignment+=((bit(mem,q)^bit(sys,q))?-1:1)*weight;}
    near(actualAlignment,alignment,'actual coherent source pair-alignment expectation from same original quantum record code');
    if(m){near(alignment,1,'committed pair aligned perfectly without selecting either bit');test(p1>=.05-1e-12&&p1<=.95+1e-12,'both committed values remain mathematically possible in coherent whole');maxCommittedPurity=Math.max(maxCommittedPurity,Math.max(p1,1-p1));}
    else {test(alignment<=.9+1e-12,'faithful original uncommitted pair has exact strict alignment gap');minGap=Math.min(minGap,1-alignment);}
    A.push(Math.abs(actualAlignment-1)<1e-10?1:0);
   }
   test(A.every((v,q)=>v===bit(mask,q)),'same original coherent state identifies all committed pair presences without selected outcomes');
   let ready=[0,1,2,3].filter(e=>!A[e]&&READS[e].every(i=>A[i]));
   test(ready.join(',')===enabled(A.map(v=>v?0:-1)).join(','),'coherent pair alignment reconstructs original declared ready set');
   // Every individual committed pair can be exchanged without changing the complete original isometry.
   for(let q=0;q<4;q++)if(bit(mask,q)){
    for(let mem=0;mem<16;mem++)for(let sys=0;sys<16;sys++){
     let toggle=(bit(mem,q)^bit(sys,q))<<(3-q),a=B[mem][sys],b=B[mem^toggle][sys^toggle];
     for(let j=0;j<16;j++){near(a[j][0],b[j][0],'committed pair swap leaves full coherent source encoding invariant');near(a[j][1],b[j][1],'committed swap imag invariant');}
    }comparisons++;
   }
   distinct.add(mask);prefixes++;
   if(n===4)break;
   let e=s[n];B=advance(B,e,false);D=advance(D,e,true);W=mMul(Wops[e],W);mask|=1<<(3-e);
  }
 }
 // Off-code test: when actual mA1 and A1 differ, the original two controller branches are physically distinct.
 let diff=mSub(Bplus,Bminus);
 nearM(mMul(dag(diff),diff),mSc(I16,4*Math.sin(.6)**2),'old off-code differing source/record values expose distinct controllers');
 near(prefixes,25,'all original coherent prefixes across five legal orders');near(distinct.size,8,'all 8 distinct original record-presence ideals'); 
 counts.oldCoherentReadiness={prefixes,ideals:distinct.size,swapComparisons:comparisons,minUncommittedAlignmentGap:minGap,maxCommittedBitProbability:maxCommittedPurity};
}


// Actual v15.14 readiness: state support itself determines committed-event presence and value in the full-rank original fixture.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),I16=id(16),i2=id(2),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 pauli={I:i2,X:[[C(),C(1)],[C(1),C()]],Y:[[C(),C(0,-1)],[C(0,1),C()]],Z:[[C(1),C()],[C(),C(-1)]]},
 kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),
 tensor=w=>[...w].map(c=>pauli[c]).reduce(kron),
 cp=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),
 exp2=(a,w,b,v,t)=>{let r=Math.hypot(a,b),H=mAdd(mSc(tensor(w),a),mSc(tensor(v),b));return mAdd(mSc(I16,Math.cos(t*r)),cp(H,C(0,-Math.sin(t*r)/r)))},
 exp1=(w,t)=>mAdd(mSc(I16,Math.cos(t)),cp(tensor(w),C(0,-Math.sin(t)))),
 Uinit=mMul(exp1("IZIZ",.9*.27),exp2(.39,"ZIZI",.17,"YIII",.9)),
 spec=[[.47,"YIII",.19,"ZXII",.65],[.41,"IYII",.17,"ZXII",.55],[.37,"IIYI",.23,"IIZX",-.45],[.43,"IIIY",.13,"IIZX",.70]],
 U=spec.map(q=>exp2(...q)),READS=[[],[0],[],[0,2]],P=(q,b)=>I16.map((r,i)=>r.map((v,j)=>i===j&&((i>>(3-q))&1)===b?C(1):C())),
 initV=Array.from({length:16},()=>C(.25)),vec=(A,v)=>A.map(r=>r.reduce((s,x,k)=>add(s,mul(x,v[k])),C())),psi0=vec(Uinit,initV),
 initial=mAdd(mSc(out(psi0,psi0),.9),mSc(I16,.1/16)),
 key=r=>r.join(','),seen=new Map(),queue=[{r:[-1,-1,-1,-1],tau:initial,psi:psi0}],
 enabled=r=>[0,1,2,3].filter(e=>r[e]<0&&READS[e].every(k=>r[k]>=0)),
 expect=(q,r)=>tr(mMul(q,r))[0];

 // Coherent old A1-copy inverse discriminates source versus record control only off the valid aligned code.
 const Bplus=mMul(exp1("IIIY",.6),U[3]),Bminus=mMul(exp1("IIIY",-.6),U[3]),
 Bctrl=mAdd(mMul(P(0,0),Bplus),mMul(P(0,1),Bminus)),act=(V,r)=>mMul(mMul(V,r),dag(V)),
 Wh=[U[0],U[1],U[2]].reduce((A,B)=>mMul(B,A),I16),rh=act(Wh,initial),
 B2read=P(3,1),E0=mMul(mMul(dag(Bplus),B2read),Bplus),E1=mMul(mMul(dag(Bminus),B2read),Bminus),
 D=mSub(E0,E1),ordinary=expect(B2read,act(Bctrl,rh)),erased=expect(B2read,act(Bplus,rh)),pA=expect(P(0,1),rh);
 test(Math.abs(ordinary-.386570)<1e-6,'actual original coherent normal memory B2 probability');
 test(Math.abs(erased-.887026)<1e-6,'actual original A1 memory cleared before old B2 probability');
 near(erased-ordinary,expect(mMul(P(0,1),D),rh),'conditional difference determined only by the mismatched A1 source sector');
 nearM(mMul(D,D),mSc(I16,Math.sin(1.2)**2),'old fixed B2-control response contrast has exact sharp operator norm');
 test(Math.abs(erased-ordinary)<=pA*Math.abs(Math.sin(1.2))+1e-12,'off-code response contrast bounded by actual source misalignment weight');
 // Copy embedding for same original prefix: mask 1110, original copy inverse changes only A1 memory; system unchanged.
 const bit=(v,q)=>(v>>(3-q))&1,
 bMarginal=(rho,mask)=>{
  let B=id(16).map(r=>r.map(()=>C()));
  for(let s=0;s<16;s++)for(let t=0;t<16;t++)if((s>>2)===(t>>2)&&((s&mask)>>2)===((t&mask)>>2)){
   let i=((s&mask)&3)*4+(s&3),j=((t&mask)&3)*4+(t&3);B[i][j]=add(B[i][j],rho[s][t]);
  }return B;};
 nearM(bMarginal(rh,14),bMarginal(rh,6),'reapplying actual old A1 copy leaves all B system and memory marginals unchanged');
 let final=act(Bctrl,rh);
 nearM(bMarginal(final,15),bMarginal(final,7),'same A-only copy after completed stationary state leaves B read unchanged');
 near(expect(B2read,act(Bctrl,rh)),ordinary,'source-controlled alternative unaffected by memory copy inverse');
 // Transport of original A copy across actual memory control on mismatch part:
 // W1 W0† has precisely relative B2 rotation exp(+i1.2Y), old B2 copy is the same fixed final map.
 let R10=mMul(Bminus,dag(Bplus)),R01=mMul(Bplus,dag(Bminus));
 nearM(R10,exp1("IIIY",-1.2),'old controlled B2 suffix relative transport +i1.2Y');
 nearM(R01,dag(R10),'reverse transported local toggle has adjoint B rotation');
 let Rdiff=mSub(R10,I16);nearM(mMul(dag(Rdiff),Rdiff),mSc(I16,4*Math.sin(.6)**2),'exact nontrivial transported B action magnitude');
 // For all four source/memory value combinations, the sharp read effect difference is supported exclusively on mismatch.
 for(let a=0;a<2;a++)for(let m=0;m<2;m++){
   let dm=mSub(m===0?E0:E1,a===0?E0:E1);
   nearM(dm,a===m?zero16():mSc(D,m===0?1:-1),'difference effect vanishes on aligned source code, opposite signs on mismatch');
 }
 function zero16(){return I16.map(r=>r.map(()=>C()))}
 counts.oldControllerIntervention={normal:ordinary,erased,change:erased-ordinary,mismatchWeight:pA,bound:pA*Math.abs(Math.sin(1.2))};
}


// §96: exact self-normalizing prior-carrier record in the actual PR358 exchange.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I3=id(3),I27=id(27),idx=(a,b,c)=>9*a+3*b+c,at=7,bt=1,a=idx(2,1,0),b=idx(0,1,2),
 perm=Array.from({length:27},(_,i)=>i===a?b:i===b?a:i),rdT=r=>Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>[0,1,2].reduce((s,k)=>add(s,r[3*i+k][3*j+k]),C()))),
 rdC=r=>Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>Array.from({length:9},(_,k)=>r[3*k+i][3*k+j]).reduce(add,C()))),
 source=[[C(),C(),C()],[C(),C(9/14),C(-Math.sqrt(12)/14)],[C(),C(-Math.sqrt(12)/14),C(5/14)]],
 focus={},grid=[];
 function run(q,rho,focused=false){
  let Q=out(q,q),K=mSc(mAdd(I3,Q),1/Math.sqrt(2)),post=mMul(mMul(K,rho),dag(K)),den=tr(post)[0];post=mSc(post,1/den);
  let t=mSc(mSub(mSc(Q,6),I3),1/(3*Math.sqrt(3))).flat(),T=out(t,t),joint=kron(T,post),R=joint.map((_,i)=>joint[perm[i]].map((_,j)=>joint[perm[i]][perm[j]])),
   tok=rdT(R),car=rdC(R),w=T[bt][bt][0],m=w*post[2][2][0],
   block=[at,bt].map(i=>[at,bt].map(j=>tok[i][j]));
  near(T[at][at][0],0,'actual q in x,z plane has absent old token marker');
  near(tr(R)[0],1,'unread actual old R preserves total mass');
  nearM(rdC(joint),post,'before old R carrier matches actual weak branch');
  nearM(block,mSc([[post[2][2],post[2][0]],[post[0][2],add(post[0][0],post[1][1])]],w),'exact self-normalizing old two-coordinate retained block');
  near(tok[at][at][0],m,'old token marker probability equals native transfer mass');
  near(tok[at][at][0]+tok[bt][bt][0],w,'original token coordinate mass remains the internal normalization');
  near(car[0][0][0]-post[0][0][0],m,'original Q0 gain equals token marker probability');
  near(post[2][2][0]-car[2][2][0],m,'old u loss equals token marker probability');
  near(car[1][1][0],post[1][1][0],'old x population unchanged');
  near(car[2][2][0]/3+tok[at][at][0]/3,post[2][2][0]/3,'original K2 lost probability exactly accounted for by token marker');
  for(let i=0;i<3;i++)near(R[3*at+i][3*at+i][0],i===0?m:0,'new old-token marker exclusively carries carrier z');
  if(w>1e-12)near(tok[at][at][0]/(tok[at][at][0]+tok[bt][bt][0]),post[2][2][0],'token-only conditional proportion recovers earlier carrier u without source calibration');
  if(focused){near(den,55/56,'actual old focused density');near(w,1/3,'actual old token normalization');near(m,2/33,'actual old token marker');near(tok[bt][bt][0],3/11,'actual old surviving coordinate mass');near(post[2][2][0],2/11,'actual prior population recovered from old token');Object.assign(focus,{density:den,marker:m,survivingCoordinate:tok[bt][bt][0],priorU:post[2][2][0],postU:car[2][2][0],priorZ:post[0][0][0],postZ:car[0][0][0],retainedCoherence:block[0][1]});}
 }
 run([C(Math.SQRT1_2),C(Math.SQRT1_2),C()],source,true);
 for(let k=0;k<=8;k++)for(let j=0;j<8;j++){
  let th=k*Math.PI/16,ph=j*Math.PI/4,q=[C(Math.cos(th)),C(Math.sin(th)*Math.cos(ph),Math.sin(th)*Math.sin(ph)),C()];
  for(let z of [0,.2,.7,1]){
   let v=[C(),C(Math.sqrt(1-z)),C(Math.sqrt(z)*Math.cos(ph),Math.sqrt(z)*Math.sin(ph))];
   run(q,out(v,v));grid.push(1);
  }
  run(q,source);grid.push(1);
 }
 // Exact adverse case: idle carries no prior u information in token; even R cannot recover all arbitrary-carrier coherence.
 let q=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],Q=out(q,q),t=mSc(mSub(mSc(Q,6),I3),1/(3*Math.sqrt(3))).flat(),T=out(t,t);
 const tokenAfter=s=>rdT(kron(T,s).map((_,i)=>kron(T,s)[perm[i]].map((_,j)=>kron(T,s)[perm[i]][perm[j]])));
 let v=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],v2=[C(Math.SQRT1_2),C(-Math.SQRT1_2),C()];
 let s1=out(v,v),s2=out(v2,v2);
 nearM(rdT(kron(T,s1)),rdT(kron(T,s2)),'idle leaves prior carrier distinctions invisible to token');
 nearM(tokenAfter(s1),tokenAfter(s2),'old R leaves orthogonal z,x carrier coherence invisible to token');
 // Actual intact writer, expressed in the physical vectorized basis.
 for(let eta of [.25,.5,.75]){
  let kap=(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,h=Math.sqrt(kap),k=(Math.sqrt(3-8*kap)-h)/3,
   V=Array.from({length:27},(_,row)=>Array.from({length:3},(_,d)=>{let i=Math.floor(row/9),j=Math.floor(row/3)%3,c=row%3;return C(h*(i===d&&j===c?1:0)+k*(i===j&&c===d?1:0));}));
  for(let d=0;d<3;d++){near(V[a][d][0],0,'actual intact weak writer has zero a amplitude');near(V[b][d][0],0,'actual intact weak writer has zero b amplitude');}
  V.forEach((r,i)=>r.forEach((x,j)=>near(x[0],V[perm[i]][j][0],'same R fixes entire intact original writer identically')));
  for(let d=0;d<3;d++)for(let f=0;f<3;f++)near(V.reduce((s,r)=>s+r[d][0]*r[f][0],0),+(d===f),'full actual writer is isometric before branch selection');
 }
 // All original phase-family exchanges, including identity: internal conservation reconstructs the prior population even at unknown strength.
 let weak=mSc(mAdd(I3,Q),1/Math.sqrt(2)),sig=mMul(mMul(weak,source),dag(weak));sig=mSc(sig,1/tr(sig)[0]);
 let joint=kron(T,sig),w=T[bt][bt][0];
 for(let j=0;j<32;j++){
  let lam=C(Math.cos(j*Math.PI/16),Math.sin(j*Math.PI/16)),alpha=sc(add(C(1),sc(lam,-1)),.5),delta=sc(add(C(1),lam),.5),p=mul(alpha,conj(alpha))[0],
   U=I27.map(r=>r.slice());U[a][a]=delta;U[b][b]=delta;U[a][b]=alpha;U[b][a]=alpha;
  let J=mMul(mMul(U,joint),dag(U)),tok=rdT(J),car=rdC(J),m=tok[at][at][0],block=[at,bt].map(i=>[at,bt].map(k=>tok[i][k]));
  nearM(block,mSc([[sc(sig[2][2],p),mul(alpha,sig[2][0])],[mul(conj(alpha),sig[0][2]),add(C(1),sc(sig[2][2],-p))]],w),'original phase family preserves exact self-normalizing record');
  near(m,w*p*sig[2][2][0],'phase family token marker mass');
  near(car[2][2][0]+m,sig[2][2][0],'token and carrier jointly recover prior u population independent of exchange strength');
  near(car[0][0][0]-m,sig[0][0][0],'token and carrier jointly recover prior z population independent of exchange strength');
  near(m/((tok[at][at][0]+tok[bt][bt][0])*(car[2][2][0]+m)),p,'same retained token and carrier identify unknown transfer magnitude without external calibration');
 }
 counts.oldRselfNormalizingRecord={...focus,grid:grid.length,phaseTests:32};
}


// §97: actual intact weak writer, complete original stopped receiver, and original R, without selecting a weak ray.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),
 kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 mulR=(A,B)=>A.map(r=>Array.from({length:B[0].length},(_,j)=>r.reduce((s,v,k)=>add(s,mul(v,B[k][j])),C()))),
 adj=A=>Array.from({length:A[0].length},(_,i)=>A.map(r=>conj(r[i]))),
 act=(A,r)=>mulR(mulR(A,r),adj(A)),I3=id(3),I9=id(9),I27=id(27),
 pr=v=>out(v,v),Q0=pr([C(1),C(),C()]),Q1=pr([C(Math.SQRT1_2),C(Math.SQRT1_2),C()]),Q2=pr(Array(3).fill(C(1/Math.sqrt(3)))),
 P0=mSub(I3,Q0),P1=mSub(I3,Q1),P2=mSub(I3,Q2),
 K=[Q0,mMul(Q1,P0),mMul(mMul(Q2,P1),P0),mMul(mMul(mMul(Q0,P2),P1),P0),mMul(mMul(mMul(P0,P2),P1),P0)],
 idx=(a,b,c)=>9*a+3*b+c,at=7,bt=1,a=idx(2,1,0),b=idx(0,1,2),
 perm=Array.from({length:27},(_,i)=>i===a?b:i===b?a:i),
 R=I27.map((_,i)=>I27[perm[i]]),
 rdT=r=>Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>[0,1,2].reduce((s,k)=>add(s,r[3*i+k][3*j+k]),C()))),
 rdC=r=>Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>Array.from({length:9},(_,k)=>r[3*k+i][3*k+j]).reduce(add,C()))),
 source=[[C(),C(),C()],[C(),C(9/14),C(-Math.sqrt(12)/14)],[C(),C(-Math.sqrt(12)/14),C(5/14)]];
 nearM(K.map(k=>mMul(dag(k),k)).reduce(mAdd),I3,'original stopped receiver complete');
 near(K.reduce((s,k)=>s+mul(k[0][1],conj(k[0][1]))[0],0),.5,'actual receiver sends half x mass to z');
 K.forEach(k=>near(mul(k[2][1],conj(k[2][1]))[0],0,'each original receiver leg has zero x-to-u amplitude'));
 nearM(mMul(dag(K[2]),K[2]),mSc(pr([C(),C(),C(1)]),1/3),'actual K2 effect');
 // First nonzero legal stopped prefix and exact rank of the original full receiver.
 const prefixes=[[Q0,P0],[Q0,mMul(Q1,P0),mMul(P1,P0)],K];
 const det=A=>{if(A.length===1)return A[0][0];return A[0].reduce((v,x,j)=>v+(j%2?-1:1)*x*det(A.slice(1).map(r=>r.filter((_,i)=>i!==j))),0)};
 let minor=[[0,0],[1,1],[0,1],[1,2],[2,2]].map(([i,j])=>K.map(L=>L[i][j][0]));
 near(Math.abs(det(minor)),1/12,'five original stopped Kraus operators independent by exact nonzero minor');
 for(let p=0;p<3;p++){
  let legs=prefixes[p];nearM(legs.map(l=>mMul(dag(l),l)).reduce(mAdd),I3,'each original stopped prefix complete without selected outcome');
  near(legs.reduce((s,l)=>s+l[0][1][0]**2,0),p===0?0:.5,'earliest legal stopped prefix with actual x-to-z response');
  legs.forEach(l=>near(l[2][1][0],0,'every prefix retains zero x-to-u transfer'));
 }
 let checksFocus={},samples=0;
 for(let eta of [.25,.5,.75]){
  let kap=(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,h=Math.sqrt(kap),k=(Math.sqrt(3-8*kap)-h)/3,
   V=Array.from({length:27},(_,row)=>Array.from({length:3},(_,d)=>{let i=Math.floor(row/9),j=Math.floor(row/3)%3,c=row%3;return C(h*(i===d&&j===c?1:0)+k*(i===j&&c===d?1:0));})),
   W=K.map(L=>mulR(kron(I9,L),V)),WR=W.map(L=>mulR(R,L));
  nearM(mulR(adj(V),V),I3,'original intact writer is isometry');
  nearM(mulR(R,V),V,'exchange before receiver is silent on full intact writer');
  nearM(W.map(L=>mulR(adj(L),L)).reduce(mAdd),I3,'complete coherent old receiver retains global input isometrically');
  // Recover each K matrix element from actual intact-code rows with token i != j.
  let codeMinor=[[0,0],[1,1],[0,1],[1,2],[2,2]].map(([c,j])=>{let i=(j+1)%3;return W.map(L=>L[idx(i,j,c)][i][0]);});
  near(Math.abs(det(codeMinor)),h**5/12,'actual intact writer code preserves full five-dimensional Kraus rank');
  nearM(WR.map(L=>mulR(adj(L),L)).reduce(mAdd),I3,'original R after coherent old receiver retains global input isometrically');
  W.forEach((L,j)=>{
   for(let d=0;d<3;d++){
    near(L[a][d][0],d===2?h*K[j][0][1][0]:0,'a row of actual complete receiver from original input u');
    near(L[b][d][0],0,'b row absent on all original receiver legs');
   }
  });
  let inputs=[source];
  for(let i=0;i<3;i++){let v=I3[i];inputs.push(pr(v));for(let j=i+1;j<3;j++)for(let phase of [C(1),C(-1),C(0,1),C(0,-1)]){let t=v.map((x,d)=>sc(add(x,mul(phase,I3[j][d])),Math.SQRT1_2));inputs.push(pr(t));}}
  for(let rho of inputs){
   let before=act(V,rho),branches=W.map(L=>act(L,rho)),without=branches.reduce(mAdd),after=WR.map(L=>act(L,rho)).reduce(mAdd),
    c0=rdC(without),c1=rdC(after),t0=rdT(without),t1=rdT(after),m=kap*rho[2][2][0]/2;
   nearM(act(R,before),before,'actual R before old receiver fixes arbitrary original input');
   nearM(act(R,without),after,'all original outcome labels unread gives same R response');
   near(tr(after)[0],1,'complete original sequence normalized without selected ray');
   near(without[a][a][0],m,'complete old receiver opens exact a coordinate');
   near(without[b][b][0],0,'b coordinate absent after complete old receiver');
   near(after[b][b][0],m,'original exchange transfers entire a mass to b');
   near(after[a][a][0],0,'original exchange empties old a coordinate');
   near(c0[0][0][0]-c1[0][0][0],m,'opposite original Q0 response from intact-input route');
   near(c1[2][2][0]-c0[2][2][0],m,'old carrier u gain from unselected intact writer');
   near(c1[1][1][0],c0[1][1][0],'old x population unchanged');
   near(t0[at][at][0]-t1[at][at][0],m,'same old token a marginal loses transfer mass');
   near(t1[bt][bt][0]-t0[bt][bt][0],m,'same old token b marginal gains transfer mass');
   near((c1[2][2][0]-c0[2][2][0])/3,m/3,'next actual K2 observation responds without selecting weak ray');
   near(after[b][b][0]/3,m/3,'joint existing token b and next K2 read has exact new weight');
   // Both originally nonzero contributing histories give exactly one quarter of u weight times kappa.
   for(let j=0;j<5;j++)near(branches[j][a][a][0],j===1||j===3?kap*rho[2][2][0]/4:0,'both contributing old receiver outcomes included, no branch choice');
   for(let p=0;p<2;p++){
    let Wp=prefixes[p].map(L=>mulR(kron(I9,L),V)),pre=Wp.map(L=>act(L,rho)).reduce(mAdd),post=act(R,pre),gain=rdC(post)[2][2][0]-rdC(pre)[2][2][0];
    near(gain,p===0?0:m,'first legal stopped prefix silent, second already reaches full original exchange gain');
    near(pre[b][b][0],0,'no old prefix contains occupied b before R');
   }
   if(eta===.5&&rho===source){near(m,5/672,'original source exact transfer');near(c0[2][2][0]/3,85/1296,'original prior K2 probability');Object.assign(checksFocus,{priorK2:c0[2][2][0]/3,afterK2:c1[2][2][0]/3,transfer:m,oldTokenA:t1[at][at][0],oldTokenB:t1[bt][bt][0]});}
   samples++;
  }
  // Entanglement-recovery adverse control: if the original outcome is discarded, K0's code effect is non-scalar.
  let effect=mulR(adj(W[0]),W[0]);
  nearM(effect,mAdd(mSc(Q0,1-3*kap),mSc(I3,kap)),'unread exact error-correction obstruction from original K0 effect');
  test(effect[0][0][0]>effect[1][1][0]+.1,'unread stopped receiver not reversibly correctable on full writer code');
 }
 counts.intactWriterOldReceiverExchange={...checksFocus,samples};
}


// §98: actual PR365 unread continuation is controlled by the weak-written carrier, not acting on it.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 mulR=(A,B)=>A.map(r=>Array.from({length:B[0].length},(_,j)=>r.reduce((s,v,k)=>add(s,mul(v,B[k][j])),C()))),
 adj=A=>Array.from({length:A[0].length},(_,i)=>A.map(r=>conj(r[i]))),act=(A,r)=>mulR(mulR(A,r),adj(A)),
 I3=id(3),z=[C(1),C(),C()],x=[C(),C(1),C()],u=[C(),C(),C(1)],
 n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=Array(3).fill(C(1/Math.sqrt(3))),d=[C(),C(Math.SQRT1_2),C(Math.SQRT1_2)],
 pr=v=>out(v,v),Q0=pr(z),Q1=pr(n1),Q2=pr(n2),P0=mSub(I3,Q0),P1=mSub(I3,Q1),P2=mSub(I3,Q2),
 K2=mMul(mMul(Q2,P1),P0),
 transport=(v,w)=>{let c=v.reduce((s,a,i)=>s+mul(conj(a),w[i])[0],0),s=Math.sqrt(1-c*c),e=w.map((a,i)=>sc(add(a,sc(v[i],-c)),1/s));return mAdd(mAdd(I3,mSc(mAdd(out(v,v),out(e,e)),c-1)),mSc(mSub(out(e,v),out(v,e)),s));},
 routes={archived:[transport(n1,z),transport(n2,z),I3],partial:[I3,transport(d,x),transport(d,x)],optimal:[transport(d,u),transport(d,x),transport(d,x)],idle:[transport(d,x),transport(d,x),transport(d,x)]},
 raw=[[C(9/14),C(-Math.sqrt(12)/14)],[C(-Math.sqrt(12)/14),C(5/14)]],
 input=Array.from({length:9},(_,i)=>[Math.floor(i/3)===1?n2[i%3]:C(),Math.floor(i/3)===2?z[i%3]:C()]),
 tA=7,tB=1,idx=(t,p,s)=>9*t+3*p+s,
 perm=Array.from({length:81},(_,i)=>{let t=Math.floor(i/9),p=Math.floor(i/3)%3,s=i%3;return t===tA&&p===0?idx(tB,2,s):t===tB&&p===2?idx(tA,0,s):i;}),
 wrong=Array.from({length:81},(_,i)=>{let t=Math.floor(i/9),p=Math.floor(i/3)%3,s=i%3;return t===tA&&s===0?idx(tB,p,2):t===tB&&s===2?idx(tA,p,0):i;}),
 marginalTarget=J=>Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>Array.from({length:27},(_,k)=>J[3*k+i][3*k+j]).reduce(add,C()))),
 marginalPointer=J=>Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>Array.from({length:27},(_,k)=>J[idx(Math.floor(k/3),i,k%3)][idx(Math.floor(k/3),j,k%3)]).reduce(add,C()))),
 mark=J=>Array.from({length:9},(_,k)=>J[9*tB+k][9*tB+k][0]).reduce((s,x)=>s+x,0),
 results={};
 nearM(mMul(dag(K2),K2),mSc(pr(u),1/3),'old actual K2 effect');
 nearM(mulR(adj(input),input),I,'raw original source isometry');
 for(let eta of [.25,.5,.75]){
  let kap=(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,h=Math.sqrt(kap),k=(Math.sqrt(3-8*kap)-h)/3;
  for(let [name,blocks] of Object.entries(routes)){
   blocks.forEach(M=>nearM(mMul(dag(M),M),I3,'actual canonical old targeted route unitary'));
   let W=Array.from({length:81},(_,row)=>Array.from({length:9},(_,col)=>{let t=Math.floor(row/9),p=Math.floor(row/3)%3,s=row%3,i=Math.floor(t/3),j=t%3,pd=Math.floor(col/3),sd=col%3;return sc(blocks[p][s][sd],h*(i===pd&&j===p?1:0)+k*(i===j&&p===pd?1:0));}));
   nearM(mulR(adj(W),W),id(9),'actual complete unread original continuation if weak token kept is an isometry');
   nearM(perm.map(i=>W[i]),W,'native same-written-carrier R remains identically silent on every input after actual routed continuation');
   for(let s=0;s<3;s++)for(let c=0;c<9;c++){
    near(W[idx(tA,0,s)][c][0],0,'old a coordinate absent after actual controlled continuation');
    near(W[idx(tB,2,s)][c][0],0,'old b coordinate absent after actual controlled continuation');
   }
   let F=mulR(W,input),J=act(F,raw),old=marginalTarget(J),after=act(wrong.map(i=>F[i]),raw),marg=marginalTarget(after),
    m=kap*raw[1][1][0]*blocks[1][0][0][0]**2;
   near(tr(J)[0],1,'actual old raw source normalization');
   near(mark(J),0,'actual raw source supplied no original pointer-z input; b token absent before redirect');
   near(mark(after),m,'new token marker from hypothetical exchange to distinct old target');
   near(marg[2][2][0]-old[2][2][0],m,'wrong-target hypothetical R produces apparent carrier consequence');
   near(old[0][0][0]-marg[0][0][0],m,'wrong target old anchor population loss');
   nearM(marginalPointer(J),marginalPointer(after),'target redirect never changes native corresponding pointer marginal');
   if(eta===.5){
    let hit=old[2][2][0]/3,expect={archived:23/3024,partial:1/336,optimal:1/168,idle:0}[name];
    near(hit,expect,'published actual original unselected route K2 probability');
    near(m,name==='archived'?5/1008:5/336,'exact wrong-target diagnostic mass');
    results[name]={nativeHit:hit,originalSameCarrierR:0,redirectedHit:marg[2][2][0]/3,redirectedIncrement:m/3};
   }
  }
 }
 counts.actualUnreadContinuationCustody=results;
}


// §99: exact PR367 twice-unread source lift, original same-carrier R, correct old separate receiver.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 mulR=(A,B)=>A.map(r=>Array.from({length:B[0].length},(_,j)=>r.reduce((s,v,k)=>add(s,mul(v,B[k][j])),C()))),
 adj=A=>Array.from({length:A[0].length},(_,i)=>A.map(r=>conj(r[i]))),act=(A,r)=>mulR(mulR(A,r),adj(A)),
 kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),
 I3=id(3),z=[C(1),C(),C()],x=[C(),C(1),C()],u=[C(),C(),C(1)],
 n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=Array(3).fill(C(1/Math.sqrt(3))),d=[C(),C(Math.SQRT1_2),C(Math.SQRT1_2)],
 pr=v=>out(v,v),Q0=pr(z),Q1=pr(n1),Q2=pr(n2),P0=mSub(I3,Q0),P1=mSub(I3,Q1),P2=mSub(I3,Q2),
 K=[Q0,mMul(Q1,P0),mMul(mMul(Q2,P1),P0),mMul(mMul(mMul(Q0,P2),P1),P0),mMul(mMul(mMul(P0,P2),P1),P0)],
 transport=(v,w)=>{let c=v.reduce((s,a,i)=>s+mul(conj(a),w[i])[0],0),s=Math.sqrt(1-c*c),e=w.map((a,i)=>sc(add(a,sc(v[i],-c)),1/s));return mAdd(mAdd(I3,mSc(mAdd(out(v,v),out(e,e)),c-1)),mSc(mSub(out(e,v),out(v,e)),s));},
 Az=transport(n1,z),Ax=transport(n2,z),Au=transport(d,x),
 routes={original:[Az,Ax,I3],calibrated:[Az,mMul(Au,Ax),Au],idle:[Au,Au,Au]},
 covariance=[[C(9/14),C(-Math.sqrt(12)/14)],[C(-Math.sqrt(12)/14),C(5/14)]],
 raw=Array.from({length:9},(_,i)=>[Math.floor(i/3)===1?n2[i%3]:C(),Math.floor(i/3)===2?z[i%3]:C()]),
 aT=7,bT=1,fresh=3,n=729,idx=(a,b,p,s)=>81*a+9*b+3*p+s,
 perm=Array.from({length:n},(_,i)=>{let a=Math.floor(i/81),b=Math.floor(i/9)%9,p=Math.floor(i/3)%3,s=i%3;return a===aT&&p===0?idx(bT,b,2,s):a===bT&&p===2?idx(aT,b,0,s):i;}),
 writer=eta=>{let kap=(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,h=Math.sqrt(kap),k=(Math.sqrt(3-8*kap)-h)/3;return {kap,V:Array.from({length:27},(_,row)=>Array.from({length:3},(_,d)=>{let i=Math.floor(row/9),j=Math.floor(row/3)%3,c=row%3;return C(h*(i===d&&j===c?1:0)+k*(i===j&&c===d?1:0));}))};},
 rows=(F,i,j,rho)=>F[i].reduce((v,a,k)=>add(v,F[j].reduce((t,b,l)=>add(t,mul(mul(a,rho[k][l]),conj(b))),C())),C()),
 reducePair=(F,rho)=>Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>Array.from({length:F.length/9},(_,k)=>rows(F,k*9+i,k*9+j,rho)).reduce(add,C()))),
 reduceTarget=J=>Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>Array.from({length:3},(_,k)=>J[k*3+i][k*3+j]).reduce(add,C()))),
 depol=(J,kap)=>mAdd(mSc(J,1-3*kap),mSc(kron(I3,reduceTarget(J)),kap)),
 execute=(F,blocks)=>F.map((_,row)=>{let s=row%3,p=Math.floor(row/3)%3,b=row-s;return [0,1].map(c=>blocks[p][s].reduce((v,a,j)=>add(v,mul(a,F[b+j][c])),C()));}),
 oldMixer=blocks=>id(9).map((_,i)=>Array.from({length:9},(_,j)=>Math.floor(i/3)===Math.floor(j/3)?blocks[Math.floor(i/3)][i%3][j%3]:C())),
 results={};
 for(let eta1 of [.25,.5,.75])for(let eta2 of [.25,.5,.75]){
  let {kap:k1,V:V1}=writer(eta1),{kap:k2,V:V2}=writer(eta2);
  nearM(mulR(adj(V1),V1),I3,'first original weak writer isometry');
  nearM(mulR(adj(V2),V2),I3,'second original weak writer isometry');
  for(let [name,blocks] of Object.entries(routes)){
   let F1=execute(Array.from({length:81},(_,row)=>{let t=Math.floor(row/9),p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>[0,1,2].reduce((v,j)=>add(v,mul(V1[t*3+p][j],raw[j*3+s][c])),C()));}),blocks),
    F2=Array.from({length:n},(_,row)=>{let a=Math.floor(row/81),b=Math.floor(row/9)%9,p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>[0,1,2].reduce((v,j)=>add(v,mul(V2[b*3+p][j],F1[9*a+3*j+s][c])),C()));}),
    after=execute(F2,blocks),beforeR=execute(perm.map(i=>F2[i]),blocks),afterR=perm.map(i=>after[i]),
    U=oldMixer(blocks),reference=act(U,depol(act(U,depol(act(raw,covariance),k1)),k2)),
    S0=reduceTarget(reducePair(after,covariance)),S1=reduceTarget(reducePair(beforeR,covariance)),S2=reduceTarget(reducePair(afterR,covariance)),
    m=k1*k2*covariance[1][1][0],r=blocks[1].map(row=>row[0]),
    rz=blocks[0].map(row=>row.reduce((v,a,j)=>add(v,mul(a,r[j])),C())),ru=blocks[2].map(row=>row.reduce((v,a,j)=>add(v,mul(a,r[j])),C())),
    prediction=mSc(mSub(pr(ru),pr(rz)),m);
   nearM(mulR(adj(F1),F1),I,'first complete source lift isometry');
   nearM(mulR(adj(F2),F2),I,'two original unread calls with both history tokens kept are isometric');
   nearM(mulR(adj(beforeR),beforeR),I,'same-carrier R preserves coherent two-round source');
   nearM(reducePair(after,covariance),reference,'full coherent two-record lift reproduces exact PR367 reduced two-round call');
   nearM(S2,S0,'same R after second actual mixer cannot change separate old receiver');
   nearM(mSub(S1,S0),prediction,'actual same-carrier R before second original mixer has exact spectator consequence');
   let preMass=0,postMass=0,wrongLabel=0,wrongPointer=0;
   for(let i=0;i<n;i++){
    let a=Math.floor(i/81),b=Math.floor(i/9)%9,p=Math.floor(i/3)%3;
    if(a===aT&&p===0){let w=rows(F2,i,i,covariance)[0];preMass+=w;if(b!==fresh)wrongLabel+=w;}
    if(a===bT){near(rows(F2,i,i,covariance)[0],0,'original raw source has no first b token before exchange');let w=rows(beforeR,i,i,covariance)[0];postMass+=w;if(b!==fresh||p!==2)wrongPointer+=w;}
   }
   near(preMass,m,'second original weak writer opens first token exchange without selected ray');
   near(postMass,m,'first token marker after actual R');
   near(wrongLabel,0,'original opening necessarily has second token coordinate |x,z>');
   near(wrongPointer,0,'first and second retained markers necessarily bind same moved carrier u');
   if(eta1===.5&&eta2===.5){
    let gains=K.map(L=>tr(act(L,mSub(S1,S0)))[0]),before=K.map(L=>tr(act(L,S0))[0]);
    near(m,5/8064,'actual twice-original writer marker probability');
    if(name==='original'){near(gains[0],m/3,'actual original old Q0 gain');near(gains[2],0,'actual original K2 remains silent to inserted R');}
    if(name==='calibrated')near(gains[2],m/9,'authored calibration gives positive exact old K2 gain');
    if(name==='idle')nearM(S1,S0,'idle coupling cannot deliver new distinction to separate target');
    results[name]={m,before,after:before.map((x,i)=>x+gains[i]),gains};
   }
  }
 }
 counts.actualTwiceUnreadFirstToken=results;
}


// §100: delayed original K2 read from the exact §99 recorded difference, original PR367 recurrence only.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 mulR=(A,B)=>A.map(r=>Array.from({length:B[0].length},(_,j)=>r.reduce((s,v,k)=>add(s,mul(v,B[k][j])),C()))),
 adj=A=>Array.from({length:A[0].length},(_,i)=>A.map(r=>conj(r[i]))),act=(A,r)=>mulR(mulR(A,r),adj(A)),
 kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),
 I3=id(3),z=[C(1),C(),C()],x=[C(),C(1),C()],u=[C(),C(),C(1)],
 n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=Array(3).fill(C(1/Math.sqrt(3))),pr=v=>out(v,v),
 transport=(v,w)=>{let c=v.reduce((s,a,i)=>s+mul(conj(a),w[i])[0],0),s=Math.sqrt(1-c*c),e=w.map((a,i)=>sc(add(a,sc(v[i],-c)),1/s));return mAdd(mAdd(I3,mSc(mAdd(out(v,v),out(e,e)),c-1)),mSc(mSub(out(e,v),out(v,e)),s));},
 Az=transport(n1,z),Ax=transport(n2,z),blocks=[Az,Ax,I3],
 U=id(9).map((_,i)=>Array.from({length:9},(_,j)=>Math.floor(i/3)===Math.floor(j/3)?blocks[Math.floor(i/3)][i%3][j%3]:C())),
 raw=Array.from({length:9},(_,i)=>[Math.floor(i/3)===1?n2[i%3]:C(),Math.floor(i/3)===2?z[i%3]:C()]),
 cov=[[C(9/14),C(-Math.sqrt(12)/14)],[C(-Math.sqrt(12)/14),C(5/14)]],
 marginal=J=>Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>Array.from({length:3},(_,k)=>J[k*3+i][k*3+j]).reduce(add,C()))),
 depol=(J,k)=>mAdd(mSc(J,1-3*k),mSc(kron(I3,marginal(J)),k)),
 round=(J,k)=>act(U,depol(J,k)),kap=1/24,m=5/8064,
 matV=(A,v)=>A.map(r=>r.reduce((s,a,i)=>add(s,mul(a,v[i])),C())),r=matV(Ax,z),rz=matV(Az,r),
 diag=(J,i)=>Array.from({length:3},(_,a)=>Array.from({length:3},(_,b)=>J[3*i+a][3*i+b])),
 delta=mSc(mSub(kron(pr(u),pr(r)),kron(pr(z),pr(rz))),m),
 old=round(round(act(raw,cov),kap),kap),plus=mAdd(old,delta),
 k2=J=>marginal(J)[2][2][0]/3,
 shock=4/9-(Math.SQRT2*(1/Math.sqrt(3)-1)+1+1/Math.sqrt(3))**2/12;
 near(marginal(delta)[0][0][0],m/3,'exact prior Q0 signal recovered');
 near(k2(delta),0,'round-two original active K2 remains blind');
 near(tr(delta)[0],0,'actual marker contrast has zero total trace');
 near(matV(Ax,r)[2][0]**2,4/9,'exact original x-route u probability of marker receiving arm');
 near(matV(Ax,rz)[2][0]**2,(Math.SQRT2*(1/Math.sqrt(3)-1)+1+1/Math.sqrt(3))**2/12,'exact original x-route opposite arm u probability');
 test(shock>1/9,'explicit strict positivity of original x-route contrast');
 let prior=old,next=plus;
 for(let k of [0,1e-6,1/1000,1/24,1/8,1/4]){
   let wp=depol(plus,k),wo=depol(old,k),rp=act(U,wp),ro=act(U,wo);
   nearM(marginal(wp),marginal(plus),'any third local writer alone leaves receiver unchanged');
   near(k2(wp)-k2(wo),0,'third writer alone cannot expose original active read');
   near(k2(depol(act(U,plus),k))-k2(depol(act(U,old),k)),0,'reverse extra transport then writer remains silent');
   near(k2(rp)-k2(ro),m*k*shock/3,'exact third-round active response linear in the supplied writer strength');
   for(let i=0;i<3;i++)nearM(diag(mSub(rp,ro),i),act(blocks[i],mAdd(mSc(diag(delta,i),1-3*k),mSc(marginal(delta),k))),'actual pointer-diagonal recurrence exact');
   if(k===kap){prior=ro;next=rp;}
 }
 near(k2(prior),.0879889985554365,'historical source third-round base old K2 probability');
 near(k2(next),.0879921372565587,'historical source third-round inserted original exchange K2 probability');
 near(k2(next)-k2(prior),m*shock/72,'exact delayed original K2 increment');
 for(let j=0,now=delta;j<16;j++,now=act(U,now))near(k2(now),0,'arbitrary repeated transports without pointer mixing preserve exact original K2 blindness');
 // Off-diagonal pointer blocks never enter the stock receiver marginal at any later old round.
 let off=Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>Math.floor(i/3)===Math.floor(j/3)?C():C((i+j)/17,(i-j)/19)));
 for(let j=0;j<8;j++){nearM(marginal(off),mSc(I3,0),'off-diagonal pointer distinctions remain invisible under these unread rounds');off=round(off,kap);}
 counts.delayedOriginalActiveRead={prior:k2(prior),after:k2(next),increment:k2(next)-k2(prior),coefficient:m*shock/3,positive:shock};
}


// §101: actual PR367 two-round predictive reference with NO inserted joint exchange.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 mulR=(A,B)=>A.map(r=>Array.from({length:B[0].length},(_,j)=>r.reduce((s,v,k)=>add(s,mul(v,B[k][j])),C()))),
 adj=A=>Array.from({length:A[0].length},(_,i)=>A.map(r=>conj(r[i]))),act=(A,r)=>mulR(mulR(A,r),adj(A)),
 I3=id(3),z=[C(1),C(),C()],x=[C(),C(1),C()],u=[C(),C(),C(1)],n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=Array(3).fill(C(1/Math.sqrt(3))),
 transport=(v,w)=>{let c=v.reduce((s,a,i)=>s+mul(conj(a),w[i])[0],0),s=Math.sqrt(1-c*c),e=w.map((a,i)=>sc(add(a,sc(v[i],-c)),1/s));return mAdd(mAdd(I3,mSc(mAdd(out(v,v),out(e,e)),c-1)),mSc(mSub(out(e,v),out(v,e)),s));},
 blocks=[transport(n1,z),transport(n2,z),I3],
 cov=[[C(9/14),C(-Math.sqrt(12)/14)],[C(-Math.sqrt(12)/14),C(5/14)]],
 raw=Array.from({length:9},(_,i)=>[Math.floor(i/3)===1?n2[i%3]:C(),Math.floor(i/3)===2?z[i%3]:C()]),
 idx=(a,b,p,s)=>81*a+9*b+3*p+s,
 writer=eta=>{let kap=(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,h=Math.sqrt(kap),k=(Math.sqrt(3-8*kap)-h)/3;return {kap,h,k,V:Array.from({length:27},(_,row)=>Array.from({length:3},(_,d)=>{let i=Math.floor(row/9),j=Math.floor(row/3)%3,c=row%3;return C(h*(i===d&&j===c?1:0)+k*(i===j&&c===d?1:0));}))};},
 execute=F=>F.map((_,row)=>{let s=row%3,p=Math.floor(row/3)%3,b=row-s;return [0,1].map(c=>blocks[p][s].reduce((v,a,j)=>add(v,mul(a,F[b+j][c])),C()));}),
 target=J=>Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>Array.from({length:9},(_,k)=>J[3*k+i][3*k+j]).reduce(add,C()))),
 matV=(A,v)=>A.map(r=>r.reduce((s,a,i)=>add(s,mul(a,v[i])),C())),
 norm=v=>v.reduce((s,a)=>s+mul(a,conj(a))[0],0),results={};
 for(let eta1 of [.25,.5,.75])for(let eta2 of [.25,.5,.75]){
  let {kap:k1,h,k,V:V1}=writer(eta1),{kap:k2,V:V2}=writer(eta2),
   F1=execute(Array.from({length:81},(_,row)=>{let t=Math.floor(row/9),p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>[0,1,2].reduce((v,j)=>add(v,mul(V1[t*3+p][j],raw[j*3+s][c])),C()));})),
   F2=execute(Array.from({length:729},(_,row)=>{let a=Math.floor(row/81),b=Math.floor(row/9)%9,p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>[0,1,2].reduce((v,j)=>add(v,mul(V2[b*3+p][j],F1[9*a+3*j+s][c])),C()));})),
   D=Array.from({length:9},(_,i)=>C((i%4===0?k:0)+(i===4?h:0))),r=matV(blocks[1],z),t=norm(D),m=k1*k2*cov[1][1][0],n=k2*t*cov[0][0][0];
  near(t,1-2*k1,'original first diagonal token carries x to x with exact mass');
  nearM(mulR(adj(F2),F2),I,'original no-R two-record map isometric');
  for(let p of [0,2]){
   let b=3+p,F=Array.from({length:27},(_,i)=>F2[idx(Math.floor(i/3),b,p,i%3)]),J=act(F,cov),sX=matV(blocks[p],z),sU=matV(blocks[p],r),
    expected=Array.from({length:27},(_,i)=>[sc(mul(D[Math.floor(i/3)],sX[i%3]),Math.sqrt(k2)),Math.floor(i/3)===7?sc(sU[i%3],Math.sqrt(k1*k2)):C()]);
   nearM(F,expected,'exact conditional two-token map uses existing prior carrier, same present carrier and second token, no inserted R');
   near(tr(J)[0],m+n,'original second token offdiagonal block normalization');
   let sourceU=J.slice(21,24).map(r=>r.slice(21,24)),sourceX=target(J.map((r,i)=>r.map((v,j)=>Math.floor(i/3)!==7&&Math.floor(j/3)!==7?v:C())));
   nearM(sourceU,mSc(prv(sU),m),'first old a_t marker predicts pure old receiver U');
   nearM(sourceX,mSc(prv(sX),n),'complementary first diagonal marker predicts pure old receiver X');
   let targetMix=target(J);
   nearM(targetMix,mAdd(mSc(prv(sX),n),mSc(prv(sU),m)),'T2 alone carries mixture because first record distinguishes earlier source');
   near(norm(sX),1,'old receiver first branch normalized');near(norm(sU),1,'old receiver second branch normalized');
   let ov=sX.reduce((s,v,i)=>add(s,mul(conj(v),sU[i])),C());near(mul(ov,conj(ov))[0],1/3,'old conditional receiver rays have invariant squared overlap 1/3');
   if(p===2){near(sourceU[2][2][0]/(3*m),1/9,'existing active K2 responds to retained early marker without new inserted R');near(sourceX[2][2][0]/(3*n),0,'same T2 and current pointer, other prior marker K2 silent');}
   else {near(sourceU[0][0][0]/m,0,'original old Q0 silent given earlier u marker');near(sourceX[0][0][0]/n,.5,'same second marker and current pointer, earlier x gives Q0 half');}
   if(eta1===.5&&eta2===.5){near(m,5/8064,'actual earlier u token joint weight');near(n,198/8064,'actual earlier x token joint weight');near(m/(m+n),5/203,'actual earlier u conditional branch weight');
    if(p===2)near(targetMix[2][2][0]/(3*(m+n)),5/1827,'actual T2 alone predicts mixed K2 rate');
    else near(targetMix[0][0][0]/(m+n),99/203,'actual T2 alone predicts mixed Q0 rate');
    results[p===2?"laterU":"laterZ"]={weight:m+n,priorU:m/(m+n),readIfSourceU:p===2?sourceU[2][2][0]/(3*m):sourceU[0][0][0]/m,readIfSourceX:p===2?sourceX[2][2][0]/(3*n):sourceX[0][0][0]/n,readWithoutFirst:p===2?targetMix[2][2][0]/(3*(m+n)):targetMix[0][0][0]/(m+n)};
   }
  }
 }
 function prv(v){return out(v,v)}
 counts.originalTwoRoundPredictiveRecord=results;
}


// §102: actual original writer-range relation can't remain intact after a second intact writer.
// Old compressed guard is blind to the real predictive source component of §101.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 mulR=(A,B)=>A.map(r=>Array.from({length:B[0].length},(_,j)=>r.reduce((s,v,k)=>add(s,mul(v,B[k][j])),C()))),
 adj=A=>Array.from({length:A[0].length},(_,i)=>A.map(r=>conj(r[i]))),act=(A,r)=>mulR(mulR(A,r),adj(A)),
 kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),
 I3=id(3),I9=id(9),I27=id(27),z=[C(1),C(),C()],x=[C(),C(1),C()],u=[C(),C(),C(1)],
 vecI=Array.from({length:9},(_,i)=>C(i%4===0?1/Math.sqrt(3):0)),A=kron(out(vecI,vecI),I3),
 n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=Array(3).fill(C(1/Math.sqrt(3))),
 transport=(v,w)=>{let c=v.reduce((s,a,i)=>s+mul(conj(a),w[i])[0],0),s=Math.sqrt(1-c*c),e=w.map((a,i)=>sc(add(a,sc(v[i],-c)),1/s));return mAdd(mAdd(I3,mSc(mAdd(out(v,v),out(e,e)),c-1)),mSc(mSub(out(e,v),out(v,e)),s));},
 Az=transport(n1,z),Ax=transport(n2,z),blocks=[Az,Ax,I3],
 cov=[[C(9/14),C(-Math.sqrt(12)/14)],[C(-Math.sqrt(12)/14),C(5/14)]],
 matV=(A,v)=>A.map(r=>r.reduce((s,a,i)=>add(s,mul(a,v[i])),C())),
 writer=eta=>{let kap=(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,h=Math.sqrt(kap),k=(Math.sqrt(3-8*kap)-h)/3;return {kap,h,k,V:Array.from({length:27},(_,row)=>Array.from({length:3},(_,d)=>{let i=Math.floor(row/9),j=Math.floor(row/3)%3,c=row%3;return C(h*(i===d&&j===c?1:0)+k*(i===j&&c===d?1:0));}))};},
 focus={};
 for(let eta1 of [.25,.5,.75,1]){
  let {kap:k1,h,k,V}=writer(eta1),p=1-8*k1/3,q=1-p,S=mulR(V,adj(V)),
   U=mSc(mSub(mulR(A,V),mSc(V,p)),1/Math.sqrt(p*q)),Q=mulR(U,adj(U)),D=mSub(mSub(I27,S),Q);
  nearM(mulR(adj(U),U),I3,'old compressed face isometry');
  nearM(mulR(adj(V),U),mSc(I3,0),'old range and compressed alternative orthogonal');
  nearM(mMul(mMul(mSub(I27,S),A),mSub(I27,S)),mSc(Q,q),'actual PR343 compressed guard from inherited A,S');
  nearM(mMul(A,D),mSc(I27,0),'old common complement killed by scalar sector');
  nearM(mMul(S,D),mSc(I27,0),'common complement killed by first range');
  for(let eta2 of [.25,.5,.75,1]){
   let {kap:k2,V:V2}=writer(eta2),alpha=1-3*k2,beta=3*k2*(1-3*k1),gamma=k1*k2,
    all=Array.from({length:9},(_,t)=>kron(I9,V2.slice(3*t,3*t+3))),
    H=all.map(M=>mMul(mMul(dag(M),S),M)).reduce(mAdd),formula=mAdd(mAdd(mSc(S,alpha),mSc(A,beta)),mSc(I27,gamma)),
    max=gamma+(alpha+beta+Math.sqrt((alpha-beta)**2+4*alpha*beta*p))/2,
    min=gamma+(alpha+beta-Math.sqrt((alpha-beta)**2+4*alpha*beta*p))/2,
    h11=gamma+alpha+beta*p,h22=gamma+beta*q,h12=beta*Math.sqrt(p*q);
   nearM(H,formula,'actual second intact writer pullback of first range exact');
   nearM(mulR(mulR(adj(V),H),V),mSc(I3,h11),'exact previous first range retention on intact code');
   nearM(mulR(mulR(adj(U),H),U),mSc(I3,h22),'old alternative range block');
   nearM(mulR(mulR(adj(V),H),U),mSc(I3,h12),'actual two-code overlap offdiagonal block');
   nearM(mMul(H,D),mSc(D,gamma),'old common complement pulls back with exact scalar eigenvalue');
   let e=[h12,max-h11],norm=Math.hypot(...e);e=e.map(x=>x/norm);
   let maxV=mAdd(mSc(V,e[0]),mSc(U,e[1]));
   nearM(mulR(adj(maxV),maxV),I3,'sharp maximal common-range witness normalized');
   nearM(mulR(H,maxV),mSc(maxV,max),'sharp maximal overlap eigenvalue attained');
   test(max<1-8*k1*k2+1e-12,'strict disjointness of intact first/second writer support');
   test(min>=gamma-1e-12,'full exact spectrum ordered');
   near(1-h11,k1*k2*(16-24*k1),'exact minimum first range loss if old scalar probability retained');
   if(eta1===.5&&eta2===.5)Object.assign(focus,{jointMax:max,jointGap:1-max,firstIntactAfter2:h11,firstRangeLoss:1-h11});
   // The actual conditional §101 earlier u branch stays in the common complement, not the compressed guard.
   let D_x=Array.from({length:9},(_,i)=>C((i%4===0?k:0)+(i===4?h:0))),a_t=Array.from({length:9},(_,i)=>C(+(i===7))),
    normX=1-2*k1,m=k1*k2*cov[1][1][0],n=k2*normX*cov[0][0][0],
    probS=(1-3*k1)**2/normX,probQ=p*(3*k1)**2/(q*normX),probD=1-probS-probQ,r=matV(Ax,z);
   for(let pointer of [0,2]){
    let e=I3[pointer],fX=D_x.flatMap(v=>e.map(w=>sc(mul(v,w),1/Math.sqrt(normX)))),fU=a_t.flatMap(v=>e.map(w=>mul(v,w))),
     pred=(E,f)=>tr(act(E,out(f,f)))[0];
    near(pred(S,fX),probS,'earlier x branch first range probability exact');near(pred(Q,fX),probQ,'earlier x branch compressed face probability exact');near(pred(D,fX),probD,'earlier x branch common complement probability exact');
    near(pred(S,fU),0,'consequential earlier u branch outside first writer range');near(pred(Q,fU),0,'old compressed guard blind to consequential earlier u branch');near(pred(D,fU),1,'consequential earlier u branch wholly in old common complement');
    let sX=matV(blocks[pointer],z),sU=matV(blocks[pointer],r),
     F=Array.from({length:81},(_,i)=>[sc(mul(fX[Math.floor(i/3)],sX[i%3]),Math.sqrt(k2*normX)),sc(mul(fU[Math.floor(i/3)],sU[i%3]),Math.sqrt(k1*k2))]);
    for(let [name,E,w] of [['S',S,probS],['Q',Q,probQ],['D',D,probD]]){
     let G=mulR(kron(E,I3),F),J=act(G,cov),mass=tr(J)[0],targetHit=Array.from({length:27},(_,i)=>J[3*i+(pointer===2?2:0)][3*i+(pointer===2?2:0)][0]).reduce((s,v)=>s+v,0)/(pointer===2?3:1),
     expectedMass=n*w+(name==='D'?m:0),expectedHit=pointer===2?(name==='D'?m/9:0):n*w/2;
     near(mass,expectedMass,'actual old prior range/face outcome probability conditional on same later marker');
     near(targetHit,expectedHit,'exact old receiver read joint with inherited face');
     if(eta1===.5&&eta2===.5&&pointer===2){
      if(name==='D'){near(targetHit/mass,8/153,'old common-complement conditioning gives 8/153 active K2');focus.DconditionalK2=targetHit/mass;}
      if(name==='Q')near(targetHit,0,'old Q guard falsely treats only earlier silent source component as positive');
      if(name==='S')near(targetHit,0,'old first range also carries only the locally K2-silent source');
     }
    }
    if(eta1===.5&&eta2===.5){near(probS,147/176,'exact stock prior x branch S probability');near(probQ,3/22,'exact stock prior x branch Q probability');near(probD,5/176,'exact stock prior x branch common complement probability');Object.assign(focus,{priorX_S:probS,priorX_Q:probQ,priorX_D:probD});}
   }
  }
 }
 // Source-specific earliest departure in the unmodified PR367 two-round loop.
 {
  let {kap:k1,V}=writer(.5),S=mulR(V,adj(V)),p=1-8*k1/3,q=1-p,
   Ualt=mSc(mSub(mulR(A,V),mSc(V,p)),1/Math.sqrt(p*q)),Q=mulR(Ualt,adj(Ualt)),D=mSub(mSub(I27,S),Q),
   raw=Array.from({length:9},(_,i)=>[Math.floor(i/3)===1?n2[i%3]:C(),Math.floor(i/3)===2?z[i%3]:C()]),
   execute=F=>F.map((_,row)=>{let s=row%3,p=Math.floor(row/3)%3,b=row-s;return [0,1].map(c=>blocks[p][s].reduce((v,a,j)=>add(v,mul(a,F[b+j][c])),C()));}),
   F0=Array.from({length:81},(_,row)=>{let t=Math.floor(row/9),p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>[0,1,2].reduce((v,j)=>add(v,mul(V[t*3+p][j],raw[j*3+s][c])),C()));}),
   F1=execute(F0),F2=Array.from({length:729},(_,row)=>{let a=Math.floor(row/81),b=Math.floor(row/9)%9,p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>[0,1,2].reduce((v,j)=>add(v,mul(V[b*3+p][j],F1[9*a+3*j+s][c])),C()));}),
   F3=execute(F2),
   reduceFirst=F=>Array.from({length:27},(_,i)=>Array.from({length:27},(_,j)=>{let w=C(),a=Math.floor(i/3),b=Math.floor(j/3),pi=i%3,pj=j%3,has2=F.length===729;
     for(let t=0;t<(has2?9:1);t++)for(let s=0;s<3;s++){
      let i0=has2?81*a+9*t+3*pi+s:9*a+3*pi+s,j0=has2?81*b+9*t+3*pj+s:9*b+3*pj+s;
      for(let k=0;k<2;k++)for(let l=0;l<2;l++)w=add(w,mul(mul(F[i0][k],cov[k][l]),conj(F[j0][l])));
     }return w;})),
   vals=[F0,F1,F2,F3].map(F=>{let J=reduceFirst(F),rs=tr(mMul(S,J))[0],rq=tr(mMul(Q,J))[0],rd=tr(mMul(D,J))[0];near(rs+rq+rd,1,'actual old first record support decomposition complete');near(tr(mMul(A,J))[0],p,'first scalar token weight preserved by all actual P,S actions');return {S:rs,Q:rq,D:rd};});
  near(vals[0].S,1,'fresh original first writer intact');
  test(vals[1].S<1-1e-5,'actual original first target coupling already moves first relation out of code');
  near(vals[2].S,(1-3*k1)*vals[1].S+k1*(3*p*p+k1*q),'actual second original writer first-range departure exact');
  focus.actualSourceStages=vals;
 }
 counts.firstWriterIncompatibility={...focus};
}


// §103: actual inherited unselected menu has derived coordinate-phase covariance.
// Prior record populations predict, prior source coherence stays inaccessible under this menu.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 mulR=(A,B)=>A.map(r=>Array.from({length:B[0].length},(_,j)=>r.reduce((s,v,k)=>add(s,mul(v,B[k][j])),C()))),
 adj=A=>Array.from({length:A[0].length},(_,i)=>A.map(r=>conj(r[i]))),
 kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),
 I3=id(3),I27=id(27),I81=id(81),z=[C(1),C(),C()],x=[C(),C(1),C()],u=[C(),C(),C(1)],
 vecI=Array.from({length:9},(_,i)=>C(i%4===0?1/Math.sqrt(3):0)),A=kron(out(vecI,vecI),I3),
 n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=Array(3).fill(C(1/Math.sqrt(3))),
 pr=v=>out(v,v),Q0=pr(z),Q1=pr(n1),Q2=pr(n2),P0=mSub(I3,Q0),P1=mSub(I3,Q1),P2=mSub(I3,Q2),
 K=[Q0,mMul(Q1,P0),mMul(mMul(Q2,P1),P0),mMul(mMul(mMul(Q0,P2),P1),P0),mMul(mMul(mMul(P0,P2),P1),P0)],
 transport=(v,w)=>{let c=v.reduce((s,a,i)=>s+mul(conj(a),w[i])[0],0),s=Math.sqrt(1-c*c),e=w.map((a,i)=>sc(add(a,sc(v[i],-c)),1/s));return mAdd(mAdd(I3,mSc(mAdd(out(v,v),out(e,e)),c-1)),mSc(mSub(out(e,v),out(v,e)),s));},
 Az=transport(n1,z),Ax=transport(n2,z),blocks=[Az,Ax,I3],U=Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>Math.floor(i/3)===Math.floor(j/3)?blocks[Math.floor(i/3)][i%3][j%3]:C())),
 matV=(A,v)=>A.map(r=>r.reduce((s,a,i)=>add(s,mul(a,v[i])),C())),
 inner=(v,w)=>v.reduce((s,a,i)=>add(s,mul(conj(a),w[i])),C()),
 writer=eta=>{let kap=(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,h=Math.sqrt(kap),k=(Math.sqrt(3-8*kap)-h)/3;return {kap,h,k,V:Array.from({length:27},(_,row)=>Array.from({length:3},(_,d)=>{let i=Math.floor(row/9),j=Math.floor(row/3)%3,c=row%3;return C(h*(i===d&&j===c?1:0)+k*(i===j&&c===d?1:0));}))};},
 R=I27.map((_,i)=>I27[i===21?5:i===5?21:i]), // a=|u,x,z> =21, b=|z,x,u>=5
 codeCharge=(i,l)=>+(Math.floor(i/9)===l)-+(Math.floor(i/3)%3===l)+ +(i%3===l),
 charges=l=>Array.from({length:27},(_,i)=>codeCharge(i,l)),
 q81=l=>Array.from({length:81},(_,i)=>codeCharge(Math.floor(i/3),l)),
 checkCharge=(M,ch,delta,msg)=>M.forEach((r,i)=>r.forEach((v,j)=>{if(ch[i]-ch[j]!==delta)near(mul(v,conj(v))[0],0,msg)})),
 results={};
 for(let eta of [.25,.5,.75,1]){
  let {kap:k1,h,k,V}=writer(eta),p=1-8*k1/3,q=1-p,S=mulR(V,adj(V)),
   alt=mSc(mSub(mulR(A,V),mSc(V,p)),1/Math.sqrt(p*q)),Q=mulR(alt,adj(alt)),D=mSub(mSub(I27,S),Q),
   D_x=Array.from({length:9},(_,i)=>C((i%4===0?k:0)+(i===4?h:0))),a_t=Array.from({length:9},(_,i)=>C(+(i===7))),
   dx=D_x.map(a=>sc(a,1/Math.sqrt(1-2*k1))),
   ops=[S,mSub(I27,S),A,mSub(I27,A),Q,mSub(I27,Q),D,R].map(M=>kron(M,I3));
  ops.push(kron(id(9),U),...K.map(L=>kron(I27,L)));
  let L=Array.from({length:9},(_,t)=>V.slice(3*t,3*t+3));
  for(let l=0;l<3;l++){
   let ch=charges(l);
   V.forEach((row,i)=>row.forEach((amp,d)=>{if(ch[i]!==+(d===l))near(mul(amp,conj(amp))[0],0,'raw writer intertwines all three coordinate phases')}));
   for(let M of ops)checkCharge(M,q81(l),0,'all original range/face/exchange/receiver and controlled transport conserve coordinate charge');
   L.forEach((M,t)=>checkCharge(M,[+(l===0),+(l===1),+(l===2)],+(t%3===l)-+(Math.floor(t/3)===l),'each original weak writer coordinate Kraus shifts by its own definite charge'));
  }
  let all=ops.concat(L.map(M=>kron(id(9),kron(M,I3))));
  for(let pIndex of [0,2]){
   let receiverX=matV(blocks[pIndex],z),receiverU=matV(blocks[pIndex],matV(Ax,z)),
    v0=dx.flatMap(v=>I3[pIndex].flatMap(w=>receiverX.map(a=>mul(mul(v,w),a)))),
    v1=a_t.flatMap(v=>I3[pIndex].flatMap(w=>receiverU.map(a=>mul(mul(v,w),a))));
   near(inner(v0,v0)[0],1,'actual conditional earlier x column normalized');near(inner(v1,v1)[0],1,'actual conditional earlier u column normalized');
   let ch=q81(2),q0=pIndex===2?1:0,q1=q0+1;
   for(let i=0;i<81;i++){if(ch[i]!==q0)near(mul(v0[i],conj(v0[i]))[0],0,'earlier x conditional sector');if(ch[i]!==q1)near(mul(v1[i],conj(v1[i]))[0],0,'earlier u conditional distinct sector');}
   let seed=1729;
   for(let trial=0;trial<24;trial++){
    let f=v0,g=v1;
    for(let j=0;j<1+trial%6;j++){seed=(Math.imul(seed,1664525)+1013904223)>>>0;let M=all[seed%all.length];f=matV(M,f);g=matV(M,g);}
    near(Math.hypot(...inner(f,g)),0,'old adaptive branch word cannot expose raw earlier phase');
    near(Math.hypot(...inner(f,matV(kron(I27,pr(u)),g))),0,'old receiver active contrast blind to source phase for sampled word');
   }
   let wX=(1-2*k1)*9/14,wU=k1*5/14,total=wX+wU,coh=Math.sqrt((1-2*k1)*k1)*Math.sqrt(12)/14/total,
    priorX=wX/total,priorU=wU/total,J=mAdd(mAdd(mSc(out(v0,v0),priorX),mSc(out(v1,v1),priorU)),mSc(mAdd(out(v0,v1),out(v1,v0)),-coh)),
    Jclass=mAdd(mSc(out(v0,v0),priorX),mSc(out(v1,v1),priorU)),dif=mSub(J,Jclass),F=Array.from({length:81},(_,i)=>[v0[i],v1[i]]);
   nearM(mulR(mulR(adj(F),dif),F),[[C(),C(-coh)],[C(-coh),C()]],'actual conditional source phase difference exactly two-dimensional');
   let targetMarginal=J=>Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>Array.from({length:27},(_,k)=>J[3*k+i][3*k+j]).reduce(add,C())));
   nearM(targetMarginal(J),targetMarginal(Jclass),'binary dephasing preserves old target density exactly');
   let localFirst=Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>Array.from({length:9},(_,k)=>dif[9*i+k][9*j+k]).reduce(add,C())));
   let d0=dx.reduce((s,v,i)=>s+mul(conj(v),matV(localFirst,a_t)[i])[0],0);
   near(Math.abs(d0),coh/Math.sqrt(3),'actual old first-token coherence remains at reduced level');
   if(eta===.5){near(coh,2*Math.sqrt(66)/203,'exact complete conditional coherence trace distance');near(Math.abs(d0),2*Math.sqrt(22)/203,'exact first-token-only coherence trace distance');
    results[pIndex===2?'laterU':'laterZ']={priorU,globalCoherenceDistance:coh,localFirstCoherenceDistance:Math.abs(d0),traceDistanceWithoutEarlierToken:Math.sqrt(2/3)};}
  }
 }
 // A supplied selected noncoordinate weak ray on the *pointer* is outside the invariant menu.
 let mixed=[C(),C(Math.SQRT1_2),C(Math.SQRT1_2)],Kmix=mSc(mAdd(I3,pr(mixed)),Math.SQRT1_2);
 test(Math.abs(Kmix[1][2][0])>.1,'adverse selected weak ray breaks pointer coordinate-charge restriction');
 counts.conditionalPredictivePhaseBoundary=results;
}


 // §104: old relative exchange port on both actual unselected PR367 records; no external phase.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 mulR=(A,B)=>A.map(r=>Array.from({length:B[0].length},(_,j)=>r.reduce((s,v,k)=>add(s,mul(v,B[k][j])),C()))),
 adj=A=>Array.from({length:A[0].length},(_,i)=>A.map(r=>conj(r[i]))),
 I3=id(3),z=[C(1),C(),C()],x=[C(),C(1),C()],u=[C(),C(),C(1)],n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=Array(3).fill(C(1/Math.sqrt(3))),
 transport=(v,w)=>{let c=v.reduce((s,a,i)=>s+mul(conj(a),w[i])[0],0),s=Math.sqrt(1-c*c),e=w.map((a,i)=>sc(add(a,sc(v[i],-c)),1/s));return mAdd(mAdd(I3,mSc(mAdd(out(v,v),out(e,e)),c-1)),mSc(mSub(out(e,v),out(v,e)),s));},
 blocks=[transport(n1,z),transport(n2,z),I3],
 cov=[[C(9/14),C(-Math.sqrt(12)/14)],[C(-Math.sqrt(12)/14),C(5/14)]],diagcov=[[C(9/14),C()],[C(),C(5/14)]],
 raw=Array.from({length:9},(_,i)=>[Math.floor(i/3)===1?n2[i%3]:C(),Math.floor(i/3)===2?z[i%3]:C()]),
 idx=(a,b,p,s)=>81*a+9*b+3*p+s,
 writer=eta=>{let kap=(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,h=Math.sqrt(kap),k=(Math.sqrt(3-8*kap)-h)/3;return {kap,h,k,V:Array.from({length:27},(_,row)=>Array.from({length:3},(_,d)=>{let i=Math.floor(row/9),j=Math.floor(row/3)%3,c=row%3;return C(h*(i===d&&j===c?1:0)+k*(i===j&&c===d?1:0));}))};},
 execute=F=>F.map((_,row)=>{let s=row%3,p=Math.floor(row/3)%3,b=row-s;return [0,1].map(c=>blocks[p][s].reduce((v,a,j)=>add(v,mul(a,F[b+j][c])),C()));}),
 weight=(v,rho)=>v.reduce((s,a,i)=>s+v.reduce((t,b,j)=>t+mul(mul(a,rho[i][j]),conj(b))[0],0),0),
 results={};
 for(let eta of [.25,.5,.75,1]){
  let {kap,h,k,V}=writer(eta),
   F1=execute(Array.from({length:81},(_,row)=>{let t=Math.floor(row/9),p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>[0,1,2].reduce((v,j)=>add(v,mul(V[t*3+p][j],raw[j*3+s][c])),C()));})),
   F2=execute(Array.from({length:729},(_,row)=>{let a=Math.floor(row/81),b=Math.floor(row/9)%9,p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>[0,1,2].reduce((v,j)=>add(v,mul(V[b*3+p][j],F1[9*a+3*j+s][c])),C()));})),
   total=0,deph=0,totalDiag=0,before=0,pairs=[];
  nearM(mulR(adj(F2),F2),I,'actual unselected two-round source isometry');
  for(let a=0;a<9;a++)for(let b=a+1;b<9;b++)for(let p=0;p<3;p++){
   let f=F2[idx(a,b,p,2)],g=F2[idx(b,a,p,2)],v=f.map((x,j)=>sc(add(x,sc(g[j],-1)),Math.SQRT1_2/Math.sqrt(3))),
    coherent=weight(v,cov),incoherent=(weight(f,cov)+weight(g,cov))/6;
   total+=coherent;deph+=incoherent;totalDiag+=weight(v,diagcov);
   pairs.push({a,b,p,coherent,incoherent});
   // Shared arbitrary per-token phase cancels from the swap-port probability.
   let phi=.43*(a+1)-.71*(b+1),common=C(Math.cos(phi),Math.sin(phi));near(weight(v.map(x=>mul(common,x)),cov),coherent,'common token-label phase cancels in swapped alternatives');
  }
  for(let a=0;a<9;a++)for(let b=0;b<9;b++)for(let p=0;p<3;p++)before+=weight(F2[idx(a,b,p,2)],cov)/3;
  near(total,totalDiag,'invariant swap port cannot see raw cross-charge source coherence');
  let d0=pairs.find(v=>v.a===0&&v.b===7&&v.p===1),m=(5/14)*h*h*k*k,
   expected=m/2*(1/3-2/(3*Math.sqrt(3)))**2,
   dephExpected=m/2*(1/9+4/27);
  near(d0.coherent,expected,'actual u-return same-multiset history has exact antisymmetric old K2 rate');
  near(d0.incoherent,dephExpected,'same source and same labels dephased control');
  test(Math.abs(d0.coherent-d0.incoherent)>1e-10,'same-source histories have observable phase interference without absolute reference');
  if(eta===.5)Object.assign(results,{beforeK2:before,totalAnti:total,totalDeph:deph,totalContrast:total-deph,actualPair:d0});
 }
 // Exact field Q(sqrt(2),sqrt(3)) replay of the entire stock two-record port, no numerical rank or cancellation assumption.
 {
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a||1n},
   rat=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]},
   ra=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),rm=(a,b)=>rat(a[0]*b[0],a[1]*b[1]),
   zero=()=>Array.from({length:4},()=>rat(0)),basis=(i,n,d=1)=>zero().map((x,j)=>i===j?rat(n,d):x),
   fa=(a,b)=>a.map((v,i)=>ra(v,b[i])),fs=(a,n,d=1)=>a.map(v=>rm(v,rat(n,d))),
   fm=(a,b)=>{let o=zero();for(let i=0;i<4;i++)for(let j=0;j<4;j++){let f=((i&j)&1?2:1)*((i&j)&2?3:1);o[i^j]=ra(o[i^j],rm(rm(a[i],b[j]),rat(f)));}return o;},
   num=a=>a.reduce((s,[n,d],i)=>s+Number(n)/Number(d)*[1,Math.SQRT2,Math.sqrt(3),Math.sqrt(6)][i],0),
   fmt=a=>a.map(([n,d])=>n.toString()+'/'+d.toString()),
   one=basis(0,1),zz=zero(),s3=basis(2,1,3),s2=basis(1,1,2),
   exBlocks=[[[s2,s2,zz],[fs(s2,-1),s2,zz],[zz,zz,one]],
    [[s3,s3,s3],[fs(s3,-1),fs(fa(one,s3),1,2),fs(fa(s3,fs(one,-1)),1,2)],[fs(s3,-1),fs(fa(s3,fs(one,-1)),1,2),fs(fa(one,s3),1,2)]],
    Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>i===j?one:zz))],
   V=Array.from({length:27},(_,row)=>Array.from({length:3},(_,d)=>{let i=Math.floor(row/9),j=Math.floor(row/3)%3,c=row%3;return basis(3,3*(i===d&&j===c?1:0)+7*(i===j&&c===d?1:0),36)})),
   raw=Array.from({length:9},(_,i)=>[Math.floor(i/3)===1?s3:zz,Math.floor(i/3)===2&&i%3===0?one:zz]),
   execute=F=>F.map((_,row)=>{let s=row%3,p=Math.floor(row/3)%3,b=row-s;return [0,1].map(c=>exBlocks[p][s].reduce((v,a,j)=>fa(v,fm(a,F[b+j][c])),zero()));}),
   F1=execute(Array.from({length:81},(_,row)=>{let t=Math.floor(row/9),p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>[0,1,2].reduce((v,j)=>fa(v,fm(V[t*3+p][j],raw[j*3+s][c])),zero()));})),
   F2=execute(Array.from({length:729},(_,row)=>{let a=Math.floor(row/81),b=Math.floor(row/9)%9,p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>[0,1,2].reduce((v,j)=>fa(v,fm(V[b*3+p][j],F1[9*a+3*j+s][c])),zero()));})),
   cov=[[basis(0,9,14),basis(2,-1,7)],[basis(2,-1,7),basis(0,5,14)]],
   weight=v=>v.reduce((s,a,i)=>v.reduce((t,b,j)=>fa(t,fm(fm(a,cov[i][j]),b)),s),zero());
  let coherent=zero(),dephased=zero(),base=zero();
  for(let a=0;a<9;a++)for(let b=0;b<9;b++)for(let p=0;p<3;p++){
   let f=F2[idx(a,b,p,2)];base=fa(base,fs(weight(f),1,3));
   if(a<b){let g=F2[idx(b,a,p,2)],v=f.map((x,j)=>fa(x,fs(g[j],-1)));coherent=fa(coherent,fs(weight(v),1,6));dephased=fa(dephased,fs(fa(weight(f),weight(g)),1,6));}
  }
  near(num(base),results.beforeK2,'exact radical replay original K2');
  near(num(coherent),results.totalAnti,'exact radical replay total coherent port');
  near(num(dephased),results.totalDeph,'exact radical replay total dephased port');
  results.exact={basis:['1','sqrt2','sqrt3','sqrt6'],original:fmt(base),coherent:fmt(coherent),dephased:fmt(dephased),difference:fmt(fa(coherent,fs(dephased,-1)))};
 }
 counts.twoRecordSameSourcePort=results;
}


 // §105: exact local matched-basis statistic for the original correlated two-record port.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),
 I3=id(3),I9=id(9),z=[C(1),C(),C()],n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=Array(3).fill(C(1/Math.sqrt(3))),
 transport=(v,w)=>{let c=v.reduce((s,a,i)=>s+mul(conj(a),w[i])[0],0),s=Math.sqrt(1-c*c),e=w.map((a,i)=>sc(add(a,sc(v[i],-c)),1/s));return mAdd(mAdd(I3,mSc(mAdd(out(v,v),out(e,e)),c-1)),mSc(mSub(out(e,v),out(v,e)),s));},
 blocks=[transport(n1,z),transport(n2,z),I3],
 cov=[[C(9/14),C(-Math.sqrt(12)/14)],[C(-Math.sqrt(12)/14),C(5/14)]],
 raw=Array.from({length:9},(_,i)=>[Math.floor(i/3)===1?n2[i%3]:C(),Math.floor(i/3)===2&&i%3===0?C(1):C()]),
 idx=(a,b,p,s)=>81*a+9*b+3*p+s,
 kap=1/24,h=Math.sqrt(kap),k=(Math.sqrt(3-8*kap)-h)/3,
 V=Array.from({length:27},(_,row)=>Array.from({length:3},(_,d)=>{let i=Math.floor(row/9),j=Math.floor(row/3)%3,c=row%3;return C(h*(i===d&&j===c?1:0)+k*(i===j&&c===d?1:0));})),
 execute=F=>F.map((_,row)=>{let s=row%3,p=Math.floor(row/3)%3,b=row-s;return [0,1].map(c=>blocks[p][s].reduce((v,a,j)=>add(v,mul(a,F[b+j][c])),C()));}),
 F1=execute(Array.from({length:81},(_,row)=>{let t=Math.floor(row/9),p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>[0,1,2].reduce((v,j)=>add(v,mul(V[t*3+p][j],raw[j*3+s][c])),C()));})),
 F2=execute(Array.from({length:729},(_,row)=>{let a=Math.floor(row/81),b=Math.floor(row/9)%9,p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>[0,1,2].reduce((v,j)=>add(v,mul(V[b*3+p][j],F1[9*a+3*j+s][c])),C()));})),
 weight=(v,w)=>v.reduce((s,a,i)=>s+w.reduce((t,b,j)=>t+mul(mul(a,cov[i][j]),conj(b))[0],0),0)/3,
 basis=[I3,...[0,1,2].map(a=>[0,1,2].map(b=>[0,1,2].map(j=>C(Math.cos(2*Math.PI*(a*j*j+b*j)/3)/Math.sqrt(3),Math.sin(2*Math.PI*(a*j*j+b*j)/3)/Math.sqrt(3)))))],
 pr=v=>out(v,v),swap=I9.map((_,i)=>I9[(i%3)*3+Math.floor(i/3)]),
 D=mSc(basis.map(B=>B.map(v=>kron(pr(v),pr(v))).reduce(mAdd)).reduce(mAdd),1/4);
 nearM(D,mSc(mAdd(I9,swap),1/4),'exact matched-basis coincidence effect on two qutrits');
 let independent=I9.map(r=>r.map(v=>sc(v,1/3)));
 for(let B of basis)for(let Cb of basis){let s=B.map((v,i)=>kron(pr(v),pr(Cb[i]))).reduce(mAdd);if(B===basis[0]&&Cb===basis[0])near(tr(s)[0],3,'single setting coincidence not scaled identity');}
 let averages=basis.flatMap(B=>basis.map(Cb=>B.map((v,i)=>kron(pr(v),pr(Cb[i]))).reduce(mAdd))).reduce(mAdd);
 let fixedIndependent=mSc(averages,1/16);
 // Independently sampling only the four fixed labelled bases does NOT average a given label to I/3.
 let randomLabels=basis.flatMap(B=>basis.map(Cb=>B.flatMap(v=>Cb.map(w=>kron(pr(v),pr(w)))).reduce(mAdd))).reduce(mAdd);
 nearM(mSc(randomLabels,1/48),independent,'independent uniform label permutation washes out swap score');
 test(Math.abs(fixedIndependent[0][0][0]-1/3)>.01,'fixed labels with independent four-basis selections are not an isotropic randomization');
 let T=0,SA=0,SB=0,SAB=0,DA=0,DB=0,DAB=0;
 for(let a=0;a<9;a++)for(let b=0;b<9;b++)for(let p=0;p<3;p++){
  let i=Math.floor(a/3),j=a%3,l=Math.floor(b/3),m=b%3,v=F2[idx(a,b,p,2)],pa=3*l+j,pb=3*i+m,qa=3*i+m,qb=3*l+j,w=weight(v,v);
  T+=w;SA+=weight(v,F2[idx(pa,pb,p,2)]);SB+=weight(v,F2[idx(qa,qb,p,2)]);SAB+=weight(v,F2[idx(b,a,p,2)]);
  if(i===l)DA+=w;if(j===m)DB+=w;if(a===b)DAB+=w;
 }
 let results={};for(let [name,a,b,ab] of [['coherent',SA,SB,SAB],['dephased',DA,DB,DAB]]){
  let p11=(T+a+b+ab)/16,pA=(T+a)/4,pB=(T+b)/4,px=pA+pB-2*p11,p00=T-p11-px,
   mu=-4*p11+2*px,m2=16*p11+4*px,variance=m2-mu*mu;
  for(let v of [p11,px,p00,T-p11-px-p00])test(v>=-1e-12,'all joint matched-local-score category probabilities nonnegative');
  near(mu,(T-ab)/2,'same-occurrence local signed score equals full swap/K2 mean for correlated records');
  near(m2,2.5*T+1.5*(a+b)+.5*ab,'exact second moment of signed score');
  results[name]={mean:mu,variance,secondMoment:m2,scoreMinus4:p11,scorePlus2:px,scoreZero:1-p11-px};
 }
 near(T,.06941245649297528,'actual K2 rate');
 near(results.coherent.mean,.00302573391599513,'actual original full-history coherent statistic');
 near(results.dephased.mean,.02337557715889209,'actual original dephased history statistic');
 let gap=results.dephased.mean-results.coherent.mean;
 results.samplePerArmFiveSE=25*(results.coherent.variance+results.dephased.variance)/(gap*gap);
 results.independentRandomLabelMean=4*T/9;
 let O=mSub(mSc(fixedIndependent,4),I9),fixedC=0,fixedD=0;
 for(let a=0;a<9;a++)for(let b=0;b<9;b++)for(let c=0;c<9;c++)for(let d=0;d<9;d++){
  let rowA=3*Math.floor(a/3)+Math.floor(b/3),rowB=3*(a%3)+(b%3),
   colA=3*Math.floor(c/3)+Math.floor(d/3),colB=3*(c%3)+(d%3),
   E=((a===c&&b===d?1:0)-mul(O[rowA][colA],O[rowB][colB])[0])/2;
  for(let p=0;p<3;p++){let w=weight(F2[idx(a,b,p,2)],F2[idx(c,d,p,2)]);fixedC+=E*w;if(a===c&&b===d)fixedD+=E*w;}
 }
 results.independentFixedLabel={coherent:fixedC,dephased:fixedD,contrast:fixedC-fixedD};
 // Partial transposition of the full token antisymmetric effect on the maximally entangled vector: (1−9)/2.
 near((1-9)/2,-4,'negative partial-transpose eigenvalue prohibits separable positive click');
 counts.localSignedPortStatistic=results;
}


 // §106: original two local writer-range tests on the existing shared carrier, no swap port.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I3=id(3),z=[C(1),C(),C()],n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=Array(3).fill(C(1/Math.sqrt(3))),
 transport=(v,w)=>{let c=v.reduce((s,a,i)=>s+mul(conj(a),w[i])[0],0),s=Math.sqrt(1-c*c),e=w.map((a,i)=>sc(add(a,sc(v[i],-c)),1/s));return mAdd(mAdd(I3,mSc(mAdd(out(v,v),out(e,e)),c-1)),mSc(mSub(out(e,v),out(v,e)),s));},
 blocks=[transport(n1,z),transport(n2,z),I3],
 cov=[[C(9/14),C(-Math.sqrt(12)/14)],[C(-Math.sqrt(12)/14),C(5/14)]],
 raw=Array.from({length:9},(_,i)=>[Math.floor(i/3)===1?n2[i%3]:C(),Math.floor(i/3)===2&&i%3===0?C(1):C()]),
 idx=(a,b,p,s)=>81*a+9*b+3*p+s,
 kap=1/24,h=Math.sqrt(kap),k=(Math.sqrt(3-8*kap)-h)/3,
 V=Array.from({length:27},(_,row)=>Array.from({length:3},(_,d)=>{let i=Math.floor(row/9),j=Math.floor(row/3)%3,c=row%3;return C(h*(i===d&&j===c?1:0)+k*(i===j&&c===d?1:0));})),
 execute=F=>F.map((_,row)=>{let s=row%3,p=Math.floor(row/3)%3,b=row-s;return [0,1].map(c=>blocks[p][s].reduce((v,a,j)=>add(v,mul(a,F[b+j][c])),C()));}),
 F1=execute(Array.from({length:81},(_,row)=>{let t=Math.floor(row/9),p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>[0,1,2].reduce((v,j)=>add(v,mul(V[t*3+p][j],raw[j*3+s][c])),C()));})),
 F2=execute(Array.from({length:729},(_,row)=>{let a=Math.floor(row/81),b=Math.floor(row/9)%9,p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>[0,1,2].reduce((v,j)=>add(v,mul(V[b*3+p][j],F1[9*a+3*j+s][c])),C()));})),
 // C=u is the exact K2 effect row; range tests act only on T1,T2,P, commuting with C read.
 F=Array.from({length:243},(_,i)=>F2[3*i+2].map(v=>v[0])),
 v=V.map(r=>r.map(z=>z[0])),S=v.map(r=>v.map(t=>r.reduce((a,x,j)=>a+x*t[j],0))),
 A=Array.from({length:27},(_,i)=>Array.from({length:27},(_,j)=>Math.floor(i/3)%4===0&&Math.floor(j/3)%4===0&&i%3===j%3?1/3:0)),
 p1=8/9,q1=1/9,alt=v.map((r,i)=>r.map((x,j)=>(A[i].reduce((s,y,l)=>s+y*v[l][j],0)-p1*x)/Math.sqrt(p1*q1))),
 Q=alt.map(r=>alt.map(t=>r.reduce((a,x,j)=>a+x*t[j],0))),
 faces={S,Q,A},
 apply=(F,E,slot,yes)=>{let O=Array.from({length:243},()=>[0,0]);for(let b=0;b<9;b++)for(let i=0;i<27;i++){
   let pos=slot===1?27*Math.floor(i/3)+3*b+i%3:27*b+i;
   for(let j=0;j<27;j++){let old=slot===1?27*Math.floor(j/3)+3*b+j%3:27*b+j,x=E[i][j];if(x!==0)for(let c=0;c<2;c++)O[pos][c]+=x*F[old][c];}
   if(!yes)for(let c=0;c<2;c++)O[pos][c]=F[pos][c]-O[pos][c];
  }return O;},
 weight=F=>F.reduce((s,r)=>s+(9*r[0]*r[0]-2*Math.sqrt(12)*r[0]*r[1]+5*r[1]*r[1])/42,0),
 cross=(F,G)=>F.reduce((s,r,i)=>s+r[0]*G[i][0],0),
 basis=(a,b,p)=>Array.from({length:243},(_,i)=>[+(i===27*a+3*b+p),0]),
 d=basis(0,7,1),a=basis(7,0,1),
 results={};
 let best=[];
 for(let fa of ['S','Q','A'])for(let fb of ['S','Q','A'])for(let order of [1,2]){
  let rows=[];
  for(let s of [true,false])for(let t of [true,false]){
   let run=X=>apply(apply(X,faces[fa],order,s),faces[fb],3-order,t),rd=run(d),ra=run(a),
     samePair=cross(rd,ra),coherent=weight(run(F)),deph=0;
   for(let i=0;i<81;i++){
    let part=Array.from({length:243},(_,j)=>Math.floor(j/3)===i?F[j]:[0,0]);deph+=weight(run(part));
   }
   rows.push({s,t,samePair,coherent,deph,gap:coherent-deph});best.push({fa,fb,order,s,t,samePair,coherent,deph,gap:coherent-deph});
  }
  near(rows.reduce((s,r)=>s+r.coherent,0),weight(F),'all old face outcomes retained, total original K2 unchanged');
  near(rows.reduce((s,r)=>s+r.deph,0),weight(F),'all dephased old outcomes retained, identical K2 total');
  if(fa==='S'&&fb==='S'&&order===1)results.rangeFirstThenSecond=rows;
 }
 for(let slot of [1,2])for(let E of [S,Q,A])near(cross(apply(d,E,slot,true),apply(a,E,slot,true)),0,'one local range/face alone cannot interfere swapped histories on other token');
 // Exact rational matrix for the actual stock range projects: V=√6 N/36, S=N N^T/216.
 let N=Array.from({length:27},(_,row)=>Array.from({length:3},(_,d)=>{let i=Math.floor(row/9),j=Math.floor(row/3)%3,c=row%3;return BigInt(3*(i===d&&j===c?1:0)+7*(i===j&&c===d?1:0));})),
  Snum=N.map(r=>N.map(t=>r.reduce((s,x,j)=>s+x*t[j],0n))),
  exactApply=(v,slot,yes)=>{let O=Array(243).fill(0n);for(let b=0;b<9;b++)for(let i=0;i<27;i++){
   let pos=slot===1?27*Math.floor(i/3)+3*b+i%3:27*b+i;
   for(let j=0;j<27;j++){let old=slot===1?27*Math.floor(j/3)+3*b+j%3:27*b+j;O[pos]+=Snum[i][j]*v[old];}
   if(!yes)O[pos]=216n*v[pos]-O[pos];
  }return O;},
  ed=d.map(r=>BigInt(r[0])),ea=a.map(r=>BigInt(r[0])),den=216n**4n,exact=[];
 for(let s of [true,false])for(let t of [true,false]){
  let v=exactApply(exactApply(ed,1,s),2,t),w=exactApply(exactApply(ea,1,s),2,t),num=v.reduce((sum,a,i)=>sum+a*w[i],0n);
  let want=s?(t?343n:-343n):(t?-49n:49n);
  test(num*41472n===want*den,'exact original two-range branch cross coefficient rational');
  exact.push(want.toString()+'/41472');
 }
 results.exactSwapPairCross=exact;
 results.exactPositiveJointPairIncrement=(4/(9*Math.sqrt(3)))*(5/14)*h*h*k*k*(343/41472);
 results.largest=best.sort((a,b)=>Math.abs(b.samePair)-Math.abs(a.samePair)).slice(0,4);
 counts.oldFaceRelativePhase=results;
}

// §107: unread first range and exact source-conditioned flag capacity.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I3=id(3),z=[C(1),C(),C()],n1=[C(Math.SQRT1_2),C(Math.SQRT1_2),C()],n2=Array(3).fill(C(1/Math.sqrt(3))),
 transport=(v,w)=>{let c=v.reduce((s,a,i)=>s+mul(conj(a),w[i])[0],0),s=Math.sqrt(1-c*c),e=w.map((a,i)=>sc(add(a,sc(v[i],-c)),1/s));return mAdd(mAdd(I3,mSc(mAdd(out(v,v),out(e,e)),c-1)),mSc(mSub(out(e,v),out(v,e)),s));},
 blocks=[transport(n1,z),transport(n2,z),I3],
 cov=[[C(9/14),C(-Math.sqrt(12)/14)],[C(-Math.sqrt(12)/14),C(5/14)]],
 raw=Array.from({length:9},(_,i)=>[Math.floor(i/3)===1?n2[i%3]:C(),Math.floor(i/3)===2&&i%3===0?C(1):C()]),
 idx=(a,b,p,s)=>81*a+9*b+3*p+s,
 kap=1/24,h=Math.sqrt(kap),k=(Math.sqrt(3-8*kap)-h)/3,
 V=Array.from({length:27},(_,row)=>Array.from({length:3},(_,d)=>{let i=Math.floor(row/9),j=Math.floor(row/3)%3,c=row%3;return C(h*(i===d&&j===c?1:0)+k*(i===j&&c===d?1:0));})),
 execute=F=>F.map((_,row)=>{let s=row%3,p=Math.floor(row/3)%3,b=row-s;return [0,1].map(c=>blocks[p][s].reduce((v,a,j)=>add(v,mul(a,F[b+j][c])),C()));}),
 F1=execute(Array.from({length:81},(_,row)=>{let t=Math.floor(row/9),p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>[0,1,2].reduce((v,j)=>add(v,mul(V[t*3+p][j],raw[j*3+s][c])),C()));})),
 F2=execute(Array.from({length:729},(_,row)=>{let a=Math.floor(row/81),b=Math.floor(row/9)%9,p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>[0,1,2].reduce((v,j)=>add(v,mul(V[b*3+p][j],F1[9*a+3*j+s][c])),C()));})),
 // C=u is the exact K2 effect row; range tests act only on T1,T2,P, commuting with C read.
 F=Array.from({length:243},(_,i)=>F2[3*i+2].map(v=>v[0])),
 v=V.map(r=>r.map(z=>z[0])),S=v.map(r=>v.map(t=>r.reduce((a,x,j)=>a+x*t[j],0))),
 A=Array.from({length:27},(_,i)=>Array.from({length:27},(_,j)=>Math.floor(i/3)%4===0&&Math.floor(j/3)%4===0&&i%3===j%3?1/3:0)),
 p1=8/9,q1=1/9,alt=v.map((r,i)=>r.map((x,j)=>(A[i].reduce((s,y,l)=>s+y*v[l][j],0)-p1*x)/Math.sqrt(p1*q1))),
 Q=alt.map(r=>alt.map(t=>r.reduce((a,x,j)=>a+x*t[j],0))),
 faces={S,Q,A},
 apply=(F,E,slot,yes)=>{let O=Array.from({length:243},()=>[0,0]);for(let b=0;b<9;b++)for(let i=0;i<27;i++){
   let pos=slot===1?27*Math.floor(i/3)+3*b+i%3:27*b+i;
   for(let j=0;j<27;j++){let old=slot===1?27*Math.floor(j/3)+3*b+j%3:27*b+j,x=E[i][j];if(x!==0)for(let c=0;c<2;c++)O[pos][c]+=x*F[old][c];}
   if(!yes)for(let c=0;c<2;c++)O[pos][c]=F[pos][c]-O[pos][c];
  }return O;},
 weight=F=>F.reduce((s,r)=>s+(9*r[0]*r[0]-2*Math.sqrt(12)*r[0]*r[1]+5*r[1]*r[1])/42,0),
 cross=(F,G)=>F.reduce((s,r,i)=>s+r[0]*G[i][0],0),
 basis=(a,b,p)=>Array.from({length:243},(_,i)=>[+(i===27*a+3*b+p),0]),
 d=basis(0,7,1),a=basis(7,0,1),
 results={};

 // Evaluate one old second face, unread first face, and reverse order, all at the same terminal receiver.
 const run=(F,order,s,t)=>apply(apply(F,S,order,s),S,3-order,t),
 history=Array.from({length:81},(_,i)=>Array.from({length:243},(_,j)=>Math.floor(j/3)===i?F[j]:[0,0])),
 find=(order,t)=>{let out=[true,false].map(s=>run(F,order,s,t)),coherent=out.reduce((s,B)=>s+weight(B),0),
 dephased=history.reduce((s,X)=>s+[true,false].reduce((k,f)=>k+weight(run(X,order,f,t)),0),0),
 pair=[true,false].reduce((s,f)=>s+cross(run(d,order,f,t),run(a,order,f,t)),0);return {coherent,dephased,pair};},
 single=slot=>({coherent:weight(apply(F,S,slot,true)),dephased:history.reduce((s,X)=>s+weight(apply(X,S,slot,true)),0),pair:cross(apply(d,S,slot,true),apply(a,S,slot,true))});
 let single2=single(2),firstUnread=find(1,true),reverse=find(2,true);
 near(single2.pair,0,'single second range blind to explicit original swapped pair');
 near(firstUnread.pair,49/6912,'unread first range exposes same-source interference in second observed range');
 near(firstUnread.coherent,.06233662062733416,'actual original coherent source old second+ joint K2 with first unread');
 near(firstUnread.dephased,.023190659191279614,'actual source dephased counterpart first unread');
 near(firstUnread.coherent+find(1,false).coherent,weight(F),'both second range outcomes complete with first unread');
 near(firstUnread.dephased+find(1,false).dephased,weight(F),'total old K2 same with first unread in dephased control');
 // Coherent flag capacity on the actual raw two-dimensional input code (all original retained output factors).
 let B=[];
 for(let s of [true,false])for(let t of [true,false]){
  let slices=[0,1,2].map(c=>run(Array.from({length:243},(_,i)=>F2[3*i+c].map(v=>v[0])),1,s,t));
  B.push(Array.from({length:729},(_,i)=>slices[i%3][Math.floor(i/3)]).flat());
 }
 let gram=B.map(r=>B.map(t=>r.reduce((s,v,i)=>s+v*t[i],0)));
 for(let d=0;d<2;d++)for(let e=0;e<2;e++)near(B.reduce((s,b)=>s+Array.from({length:729},(_,i)=>b[2*i+d]*b[2*i+e]).reduce((a,x)=>a+x,0),0),+(d===e),'complete branch isometry on all raw inputs');
 near(gram.reduce((s,r,i)=>s+r[i],0),2,'complete four outcome Kraus maps preserve raw logical input norm');
 // Actual stock radical-field reduction modulo a prime splitting sqrt(2),sqrt(3): exact rank proof.
 const prime=1009,mod=x=>((x%prime)+prime)%prime,pow=(a,n)=>{let x=1;while(n){if(n%2)x=mod(x*a);a=mod(a*a);n=Math.floor(n/2);}return x},inv=x=>pow(mod(x),prime-2),
 rt=n=>Array.from({length:prime},(_,i)=>i).find(i=>mod(i*i)===n),r2=rt(2),r3=rt(3),r6=mod(r2*r3),
 s2=inv(r2),s3=inv(r3),
 vmod=Array.from({length:27},(_,i)=>Array.from({length:3},(_,d)=>{let a=Math.floor(i/9),b=Math.floor(i/3)%3,p=i%3;return mod(r6*inv(36)*(3*(a===d&&b===p?1:0)+7*(a===b&&p===d?1:0)));})),
 smod=vmod.map(r=>vmod.map(t=>mod(r.reduce((s,x,i)=>s+x*t[i],0)))),
 Umod=[[[s2,s2,0],[mod(-s2),s2,0],[0,0,1]],[[s3,s3,s3],[mod(-s3),mod((1+s3)*inv(2)),mod((s3-1)*inv(2))],[mod(-s3),mod((s3-1)*inv(2)),mod((1+s3)*inv(2))]],[[1,0,0],[0,1,0],[0,0,1]]],
 rawmod=Array.from({length:9},(_,i)=>[Math.floor(i/3)===1?s3:0,Math.floor(i/3)===2&&i%3===0?1:0]),
 umix=F=>F.map((_,row)=>{let s=row%3,p=Math.floor(row/3)%3,b=row-s;return [0,1].map(c=>mod(Umod[p][s].reduce((v,a,j)=>v+a*F[b+j][c],0)));}),
 f1=umix(Array.from({length:81},(_,row)=>{let t=Math.floor(row/9),p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>mod([0,1,2].reduce((v,j)=>v+vmod[t*3+p][j]*rawmod[j*3+s][c],0)));})),
 f2=umix(Array.from({length:729},(_,row)=>{let a=Math.floor(row/81),b=Math.floor(row/9)%9,p=Math.floor(row/3)%3,s=row%3;return [0,1].map(c=>mod([0,1,2].reduce((v,j)=>v+vmod[b*3+p][j]*f1[9*a+3*j+s][c],0)));})),
 applyMod=(F,E,slot,yes)=>{let O=Array.from({length:243},()=>[0,0]);for(let b=0;b<9;b++)for(let i=0;i<27;i++){
  let pos=slot===1?27*Math.floor(i/3)+3*b+i%3:27*b+i;
  for(let j=0;j<27;j++){let old=slot===1?27*Math.floor(j/3)+3*b+j%3:27*b+j;for(let c=0;c<2;c++)O[pos][c]=mod(O[pos][c]+E[i][j]*F[old][c]);}
  if(!yes)for(let c=0;c<2;c++)O[pos][c]=mod(F[pos][c]-O[pos][c]);}return O;},
 Bmod=[];
 for(let s of [true,false])for(let t of [true,false]){
  let slices=[0,1,2].map(c=>applyMod(applyMod(Array.from({length:243},(_,i)=>f2[3*i+c]),smod,1,s),smod,2,t));
  Bmod.push(Array.from({length:729},(_,i)=>slices[i%3][Math.floor(i/3)]).flat());
 }
 // Greedy exact independent rows of the four flattened branch-map columns.
 let piv=[],witness=[];
 for(let i=0;i<Bmod[0].length&&piv.length<4;i++){
  let r=Bmod.map(v=>v[i]);for(let [j,v] of piv){let f=r[j];r=r.map((x,k)=>mod(x-f*v[k]));}
  let j=r.findIndex(x=>x!==0);if(j>=0){let n=inv(r[j]);piv.push([j,r.map(x=>mod(x*n))]);witness.push(i);}
 }
 near(piv.length,4,'exact finite field rank four of original raw-code four branch maps');
 let det=M=>M.length===1?M[0][0]:mod(M[0].reduce((s,x,j)=>s+(j%2?-1:1)*x*det(M.slice(1).map(r=>r.filter((_,i)=>i!==j))),0));
 let minor=det(witness.map(i=>Bmod.map(b=>b[i])));
 test(minor!==0,'nonzero exact code map minor certifies Choi rank four');
 // Pullback second outcome after first pinching is nonprojective: explicit principal angle eigenvalues.
 let alpha=7/8,beta=7/64,gamma=1/576,p=8/9,
  lplus=gamma+(alpha+beta+Math.sqrt((alpha-beta)**2+4*alpha*beta*p))/2,
  lminus=gamma+(alpha+beta-Math.sqrt((alpha-beta)**2+4*alpha*beta*p))/2;
 test(lplus<1&&lminus>0&&gamma>0,'pulled back second range read cannot be replaced by any one sharp projector on full domain');
 // Actual old Julia reuse on the same binary flag encodes parity rather than the second test.
 let parity=[B[0].map((x,i)=>x+B[3][i]),B[1].map((x,i)=>x-B[2][i])],
  jointK2=b=>{let total=0;for(let i=0;i<729;i++)if(i%3===2)total+=(9*b[2*i]**2-2*Math.sqrt(12)*b[2*i]*b[2*i+1]+5*b[2*i+1]**2)/42;return total;};
 for(let d=0;d<2;d++)for(let e=0;e<2;e++)near(parity.reduce((s,b)=>s+Array.from({length:729},(_,i)=>b[2*i+d]*b[2*i+e]).reduce((a,x)=>a+x,0),0),+(d===e),'actual common flag Julia composition remains isometry on all raw source inputs');
 near(parity.reduce((s,b)=>s+b.reduce((t,x)=>t+x*x,0),0),2,'actual common flag Julia composition remains isometry on raw source');
 let parityK2=parity.map(jointK2);
 // Prove NO flag-only effect gives the intended second+ probabilities simultaneously
 // for arbitrary raw source and all three existing target effects I,Q0,K2.
 let parityMod=[Bmod[0].map((x,i)=>mod(x+Bmod[3][i])),Bmod[1].map((x,i)=>mod(x-Bmod[2][i]))],
  equations=[];
 for(let which of ['I','Q0','K2'])for(let [d,e] of [[0,0],[0,1],[1,1]]){
  let w=i=>which==='I'?1:which==='Q0'?+(i%3===0):i%3===2?inv(3):0,
   inner=(a,b)=>{let sum=0;for(let i=0;i<729;i++)sum=mod(sum+w(i)*a[2*i+d]*b[2*i+e]);return sum;};
  equations.push([inner(parityMod[0],parityMod[0]),inner(parityMod[1],parityMod[1]),mod(inner(parityMod[0],parityMod[1])+inner(parityMod[1],parityMod[0])),mod(inner(Bmod[0],Bmod[0])+inner(Bmod[2],Bmod[2]))]);
 }
 function rankRows(rows,n){let piv=[],picked=[];for(let i=0;i<rows.length;i++){
  let r=rows[i].slice(0,n);for(let [j,v] of piv){let f=r[j];r=r.map((x,k)=>mod(x-f*v[k]));}
  let j=r.findIndex(x=>x!==0);if(j>=0){let f=inv(r[j]);piv.push([j,r.map(x=>mod(x*f))]);picked.push(i);}
 }return {rank:piv.length,picked};}
 let rr=rankRows(equations,3),ra=rankRows(equations,4),parityMinor=ra.rank===4?det(ra.picked.map(i=>equations[i])):0;
 test(rr.rank===3&&ra.rank===4&&parityMinor!==0,'no flag-only Hermitian effect on reused Julia flag matches all original second+ target effects');
 // Imaginary offdiagonal flag effects cannot help real parts on the real raw source matrices.
 counts.unreadFirstRange={single2,firstUnread,reverse,gram,exactRankWitness:witness,exactRankMinor:minor,principal:[lplus,lminus,gamma],parityK2,parityRank:rr.rank,augmentedRank:ra.rank,parityRows:ra.picked,parityMinor};
}


// §108: original v16.54 M6 guard route and M9 lifted native caller; first action versus static compatibility.
{
 const bit=x=>1<<x,pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;},
 bits=(m,k)=>Array.from({length:k},(_,i)=>i).filter(i=>m&bit(i)),
 lex=(a,b)=>{for(let i=0;i<Math.min(a.length,b.length);i++)if(a[i]!==b[i])return a[i]-b[i];return a.length-b.length;},
 eq=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]),
 comb=(n,h,start=0,mask=0)=>h===0?[mask]:Array.from({length:n-start-h+1},(_,j)=>comb(n,h-1,start+j+1,mask|bit(start+j))).flat(),
 cache=new Map(),
 cover=(rows,k)=>{let key=[k,...[...new Set(rows)].sort((a,b)=>a-b)].join(',');if(cache.has(key))return cache.get(key);
  let win=null;for(let h=0;h<=k&&!win;h++)win=comb(k,h).find(m=>rows.every(r=>(m&r)!==0));if(win===undefined)throw Error('no cover');cache.set(key,win);return win;
 },
 tau=(rows,k)=>pop(cover(rows,k)),
 makePath=a=>[a.slice()],
 toggle=(path,i,x,add)=>{let a=path.at(-1);if(Boolean(a[i]&bit(x))===add)return;let b=a.slice();b[i]=add?a[i]|bit(x):a[i]&~bit(x);path.push(b);},
 replace=(path,i,row,k)=>{for(let x of bits(row&~path.at(-1)[i],k))toggle(path,i,x,true);for(let x of bits(path.at(-1)[i]&~row,k))toggle(path,i,x,false);},
 join=(path,target,k)=>{for(let i=0;i<target.length;i++)for(let x of bits(target[i]&~path.at(-1)[i],k))toggle(path,i,x,true);for(let i=0;i<target.length;i++)for(let x of bits(path.at(-1)[i]&~target[i],k))toggle(path,i,x,false);},
 reorder=(path,target,k)=>{for(let i=0;i<target.length;i++)if(path.at(-1)[i]!==target[i]){let j=path.at(-1).findIndex((x,j)=>j>i&&x===target[i]);test(j>=0,'original reorder finds exact target row');let next=path.at(-1).slice();[next[i],next[j]]=[next[j],next[i]];join(path,next,k);}},
 shadow=(rows,k)=>{let pair=bits(cover(rows,k),k).slice(0,2);return rows.map(r=>r&bit(pair[1])?r|bit(pair[0]):r);},
 clip=(path,q,k)=>{let layers=[];while(Math.max(...path.map(r=>tau(r,k)))>q){let peak=Math.max(...path.map(r=>tau(r,k)));test(tau(path[0],k)<peak&&tau(path.at(-1),k)<peak,'original clip endpoint precondition');let lowered=path.map(r=>tau(r,k)===peak?shadow(r,k):r),newpath=makePath(lowered[0]);for(let t of lowered.slice(1))join(newpath,t,k);layers.push(peak);path=newpath;}return {path,layers};},
 base=(h,q,r)=>{let N=comb(h+q-2,h).length,k=2*h+q-2,full=(1<<k)-1,rows=comb(h+q-2,h).concat([full^((1<<(h+q-2))-1)],Array(r-N-1).fill(full));return {N,k,rows};},
 target=(rows,k,shift,rev)=>rows.map((_,i)=>{let r=rows[(i-shift+rows.length)%rows.length];return rev?bits(r,k).reduce((m,x)=>m|bit(k-1-x),0):r;}),
 edits=(a,b,k)=>a.flatMap((row,i)=>bits(row^b[i],k).map(x=>[i,x,Boolean(b[i]&bit(x))])),
 guards=(h,q,r,shift,rev)=>{let {N,k,rows}=base(h,q,r),dest=target(rows,k,shift,rev);
  if(r<2*N)return {rows,dest,path:[rows],refused:true};
  let gs=Array.from({length:N},(_,i)=>(i+shift)%r).sort((i,j)=>lex(bits(dest[i],k),bits(dest[j],k))||i-j),rest=Array.from({length:r},(_,i)=>i).filter(i=>!gs.includes(i)),
   perm=rest.concat(gs).map(i=>dest[i]),path=makePath(rows);
  for(let j=r-N;j<r;j++)replace(path,j,perm[j],k);let guardEnd=path.length-1;
  for(let i=0;i<r-N;i++)replace(path,i,perm[i],k);let coexistEnd=path.length-1;reorder(path,dest,k);
  let preliminary=path.length-1,c=clip(path,q,k);
  return {rows,dest,path:c.path,preliminary,guardEnd,coexistEnd,layers:c.layers,refused:false};
 },
 results=[],countsM6={accepted:0,refused:0,identityAccepted:0,identityRefused:0,primitive:0};
 for(let h of [2,3])for(let q of [3,4]){
  let N=comb(h+q-2,h).length,k=2*h+q-2,r=2*N;
  let full=guards(h,q,r,0,0),ref=guards(h,q,r-1,0,0),native=guards(h,q,r,1,1);
  near(tau(full.rows,k),q,'original guard initial cover exactly the same compatible objective');
  test(eq(full.rows,full.dest),'actual prescribed M6 identity transformation has identical endpoints');
  let A=2*h+(N-1)*(k-h);
  near(full.preliminary,4*A,'exact unnecessary identity-route guard handover primitive edits');
  near(full.path.length-1,4*A,'identity route clipping not needed');
  test(ref.refused&&eq(ref.rows,ref.dest),'actual M6 refuses identical valid endpoint if constructed disjoint guard slots unavailable');
  let first=edits(native.path[0],native.path[1],k)[0],firstId=edits(full.path[0],full.path[1],k)[0];
  test(first[2]&&firstId[2],'actual native and identity routes start with additions, not clearance');
  test(first[1]!==firstId[1],'same compatible initial table but supplied target reversal changes first nominated label');
  // Lift actual M9 route, same star subtree initialization and native proper descendant clearance.
  let children=native.rows.map((row,i)=>bits(row,k).slice(0,h)),initial=children.map(a=>a.slice()),clearances=0,nestedEdits=0,firstClear=-1;
  for(let i=0;i<children.length;i++)test(children[i].length===h&&new Set(children[i]).size===h,'initial original native child exactly h singleton leaves, no incompatibility');
  let originalNestedOK=1;
  for(let n=1;n<native.path.length;n++){
   let before=native.path[n-1],after=native.path[n],edit=edits(before,after,k);near(edit.length,1,'actual original parent route primitive');
   let [i,x,add]=edit[0];if(!add&&children[i].includes(x)){
    let y=bits(before[i],k).find(t=>!children[i].includes(t));test(y!==undefined,'actual native pending clearance spare sibling holding');
    let leaf=children[i].indexOf(x);children[i][leaf]=y;clearances++;nestedEdits+=2;if(firstClear<0)firstClear=n;
   }nestedEdits++;
   for(let j=0;j<children.length;j++)test(children[j].every(x=>after[j]&bit(x))&&new Set(children[j]).size===h,'completed native original boundary restores exact child cover and ancestor closure');
   test(Math.abs(tau(after,k)-q)<=1,'old native route unit cover band');
  }
  let legalAdds=0,exactAdds=0,legalDeletes=0,exactDeletes=0;
  for(let i=0;i<r;i++)for(let x=0;x<k;x++){
   let a=full.rows.slice(),has=Boolean(a[i]&bit(x));if(has&&initial[i].includes(x))continue;
   a[i]=has?a[i]&~bit(x):a[i]|bit(x);if(pop(a[i])<h||Math.abs(tau(a,k)-q)>1)continue;
   if(has){legalDeletes++;if(tau(a,k)===q)exactDeletes++;}else{legalAdds++;if(tau(a,k)===q)exactAdds++;}
  }
  near(legalAdds,(N+1)*(k-h),'every initially absent root incidence admitted by unit band');
  near(exactAdds,0,'all initially absent incidences decrease current exact cover by one');
  near(exactDeletes,(N-1)*(k-h),'every initially available deletion in extra rows maintains exact cover');
  near(legalDeletes,exactDeletes,'all initially admissible root deletions exact');
  near(firstId[1],0,'identity target predetermined first ordered added row label');
  near(first[1],h,'reversed target predetermined distinct first ordered added row label');
  near(tau(full.path[1],k),q-1,'even identity endpoint route first addition breaks exact cover temporarily');
  near(tau(native.path[1],k),q-1,'actual original M9 first addition also temporarily breaks exact cover');
  test(legalAdds>1,'actual initial local legal additions nonunique even holding all subtree roles fixed');
  for(let slots of [r-1,r])for(let shift=0;shift<slots;shift++)for(let rev of [0,1]){
   let g=guards(h,q,slots,shift,rev);
   if(g.refused){countsM6.refused++;if(eq(g.rows,g.dest))countsM6.identityRefused++;continue;}
   countsM6.accepted++;if(eq(g.rows,g.dest))countsM6.identityAccepted++;
   test(eq(g.path[0],g.rows)&&eq(g.path.at(-1),g.dest),'original conditional route exact endpoints');
   for(let j=0;j<g.path.length;j++){let row=g.path[j];test(row.every(m=>pop(m)>=h)&&Math.abs(tau(row,k)-q)<=1,'original parent route floor and unit cover');if(j){near(edits(g.path[j-1],row,k).length,1,'parent route one edit');countsM6.primitive++;}}
  }
  results.push({h,q,N,r,k,identityMoves:full.path.length-1,nativeMoves:native.path.length-1,firstIdentity:firstId,firstNative:first,firstClear,clearances,nestedEdits,legalAdds,exactAdds,legalDeletes,exactDeletes});
 }
 counts.nativeFirstActionAudit={cases:countsM6,results};
}


 // §109: exact v16.43 endpoint-free packed normalizer, state-only equivariance and collective exception.
{
 const perms=a=>a.length===0?[[]]:a.flatMap((v,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[v,...p])),
 range=n=>Array.from({length:n},(_,i)=>i),bit=i=>1<<i,pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;},
 eq=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]),
 pack=p=>{let s=Array(p.length).fill(1);p.forEach((v,i)=>s[v]|=bit(i+1));return s;},
 tau=(s,n)=>{let full=(1<<(n+1))-1,q=n+1;for(let m=1;m<(1<<n);m++){let union=0;for(let i=0;i<n;i++)if(m&bit(i))union|=s[i];if(union===full)q=Math.min(q,pop(m));}return q;},
 cycleType=p=>{let seen=new Set(),lengths=[];for(let i=0;i<p.length;i++)if(!seen.has(i)){let j=i,l=0;do{seen.add(j);l++;j=p[j]}while(!seen.has(j));lengths.push(l);}return lengths.sort((a,b)=>a-b).join(',');},
 normalizePacked=p=>{let n=p.length,s=pack(p),path=[s.slice()],holder=i=>s.findIndex(m=>m&bit(i+1)),active=[];
  // Original normalize's support reduction and palette replacement are empty in packed m=k=q.
  for(let i=0;i<n;i++){let a=holder(i);if(a===i)continue;let j=range(n).find(j=>holder(j)===i),b=i;active.push([i,j,a,b]);
   for(let [v,c,add] of [[a,j,true],[b,i,true],[a,i,false],[b,j,false]]){s[v]=add?s[v]|bit(c+1):s[v]&~bit(c+1);path.push(s.slice());}
  }return {path,active};},
 actionSet=n=>range(n).flatMap(i=>range(n).filter(j=>j!==i).map(j=>[i,j])),
 tform=(matrix,g,p)=>{let n=p.length,inv=range(n).map(i=>p.indexOf(i)),out=Array(n).fill(1);
   for(let v=0;v<n;v++)for(let i=0;i<n;i++)if(matrix[v]&bit(i+1))out[p[g[inv[v]]]]|=bit(g[i]+1);return out;},
 report={};
 for(let n of [2,3,4,5]){
  let ps=perms(range(n)),actions=actionSet(n),packed=0,adds=0,hist={},fixedCollective=[],endpointClasses={},allPathEdits=0;
  for(let p of ps){
   let chart=pack(p),route=normalizePacked(p),ct=cycleType(p);
   near(tau(chart,n),n,'packed original exact q');
   test(eq(route.path.at(-1),pack(range(n))),'original internally constructed packed target');
   near(route.path.length-1,4*(n-ct.split(',').length),'original packed path length equals four times transposition distance');
   hist[route.path.length-1]=(hist[route.path.length-1]||0)+1;allPathEdits+=route.path.length-1;packed++;
   for(let i=0;i<route.path.length;i++){
    test(tau(route.path[i],n)>=n-1,'original packed swap stays in old unit band');
    if(i)near(route.path[i].reduce((s,v,j)=>s+pop(v^route.path[i-1][j]),0),1,'original packed path primitive');
   }
   for(let [i,j] of actions){
    let chart2=chart.slice();chart2[p[j]]|=bit(i+1);
    near(tau(chart2,n),n-1,'all legal initial additions lower packed cover exactly one');adds++;
   }
   // Every packed chart has all simultaneous paired permutations as a stabilizer, transitive on addition actions.
   for(let g of ps)test(eq(tform(chart,g,p),chart),'paired child/view permutation preserves actual packed chart');
   let orbit=new Set(ps.map(g=>[g[0],g[1]].join(',')));
   near(orbit.size,actions.length,'packed stabilizer transitive on all ordered first additions');
   for(let [i,j] of actions)test(ps.some(g=>g[i]!==i||g[j]!==j),'no individually invariant single first addition');
   // Any alternative packed endpoint under equivariance must commute with every g after identifying holders via p.
   let fixed=0;
   for(let t of ps){let end=pack(t),ok=ps.every(g=>eq(tform(end,g,p),end));if(ok)fixed++;}
   near(fixed,n===2?2:1,'exact deterministic equivariant packed endpoint count');
  }
  // Four simultaneous incidence masks invariant under full paired stabilizer (two orbits).
  let id=range(n),full=(1<<(n+1))-1;
  for(let diag of [false,true])for(let off of [false,true]){
   let a=range(n).map(i=>1|(diag?bit(i+1):0)|(off?full^1^bit(i+1):0));
   test(ps.every(g=>eq(tform(a,g,id),a)),'both incidence orbits generate invariant collective masks');
   let union=a.reduce((s,r)=>s|r,0),q=union===full?tau(a,n):null;
   if(q!==null&&Math.abs(q-n)<=1)fixedCollective.push({diag,off,q});
  }
  // Conjugacy classes classify every covariant packed endpoint distribution.
  for(let p of ps)endpointClasses[cycleType(p)]=(endpointClasses[cycleType(p)]||0)+1;
  report[n]={packed,adds,historyCounts:hist,totalOriginalPathEdits:allPathEdits,conditionalActionProbability:'a/'+actions.length,collectiveAllowed:fixedCollective,endpointClasses};
 }
 // Independent exhaustive full 3x3 membership matrix enumeration: exactly four invariant matrices.
 let invariant=0,allowed=0,ps=perms(range(3));
 for(let m=0;m<512;m++){
  let a=range(3).map(i=>1|(((m>>(3*i))&7)<<1));
  if(ps.every(g=>eq(tform(a,g,range(3)),a))){invariant++;if(a.reduce((s,r)=>s|r,0)===15&&Math.abs(tau(a,3)-3)<=1)allowed++;}
 }
 near(invariant,4,'exact complete 3x3 collective incidence symmetry enumeration');
 near(allowed,2,'only packed identity and simultaneous complement in unit band for n3');
 // A non-equivariantly chosen sequence reaches the compatible n=3 complement with exact minimum nine incidence edits.
 let cur=pack(range(3)),route=[cur.slice()];
 for(let [view,child,add] of [[1,0,true],[0,0,false],[0,2,true],[2,2,false],[2,1,true],[1,1,false],[0,1,true],[1,2,true],[2,0,true]]){
  cur=cur.slice();cur[view]=add?cur[view]|bit(child+1):cur[view]&~bit(child+1);route.push(cur);
  test(cur.reduce((a,b)=>a|b,0)===15&&tau(cur,3)>=2,'valid nonanonymous path to simultaneous complement');
 }
 test(eq(cur,[13,11,7]),'collective complement endpoint reachable through selected non-equivariant order');
 near(route.length-1,9,'minimum endpoint Hamming distance attained for collective complement');
 // Uniform add-then-undo maintains packed endpoint for any assigned a, including zero.
 for(let [i,j] of actionSet(3)){let x=pack(range(3));x[j]|=bit(i+1);near(tau(x,3),2,'first stochastic arm legal unit band');x[j]&=~bit(i+1);test(eq(x,pack(range(3))),'every covariant conditional add-undo arm returns exact packed endpoint');}
 report.collective3Path=route;
 counts.endpointFreeFirstChoice=report;
}


 // §110: R29 ring itself supplies phase-sensitive relational preparations/reads, conditional on inherited sharp face calls.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 tr=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I4=id(4),Z=mSc(I4,0),pr=i=>out(I4[i],I4[i]),
 E=(i,j)=>out(I4[i],I4[j]),times=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),
 Cmap=(sign)=>[[C(1),C(.5),C(1),C(.5)],[C(.5),C(1),C(.5),C(.25,sign*.75)],[C(1),C(.5),C(1),C(.5)],[C(.5),C(.25,-sign*.75),C(.5),C(1)]],
 chan=(rho,sign)=>rho.map((r,i)=>r.map((x,j)=>mul(x,Cmap(sign)[i][j]))),
 face=(X,P)=>mAdd(mMul(mMul(P,X),P),mMul(mMul(mSub(I4,P),X),mSub(I4,P))),
 expectation=(X,P)=>tr(mMul(X,P))[0],
 results={};
 for(let closing of [C(-1),C(0,1)]){
  let H=Array.from({length:4},(_,j)=>{let z=j===3?closing:C(1),M=times(E(j,(j+1)%4),z);return mAdd(M,dag(M));}),
   ops=H.flatMap((H,j)=>[1,-1].map(sign=>({j,sign,P:mSc(mAdd(mAdd(pr(j),pr((j+1)%4)),mSc(H,sign)),.5),rho:mSc(mAdd(I4,mSc(H,sign)),.25)}))),
   label=closing[1]?'imag':'real',max=0,pick=null;
  for(let o of ops){nearM(mMul(o.P,o.P),o.P,'existing ring face from unique spectral ray');nearM(chan(o.rho,1),chan(o.rho,-1),'two minimum-rank completions identical on original ring preparation');}
  for(let prep of ops)for(let pre of ops){
   let X=face(prep.rho,pre.P),a=chan(X,1),b=chan(X,-1);
   for(let read of ops){
    near(expectation(a,read.P),expectation(b,read.P),'one preparation-face then original ring read cannot access opposite-edge phase');
    for(let post of ops){
     let aa=expectation(face(a,post.P),read.P),bb=expectation(face(b,post.P),read.P),gap=aa-bb;
     if(Math.abs(gap)>max+1e-14){max=Math.abs(gap);pick={preparation:[prep.j,prep.sign],preFace:[pre.j,pre.sign],postFace:[post.j,post.sign],read:[read.j,read.sign],plus:aa,minus:bb,gap};}
     if(label==='real')near(gap,0,'real ring and all specified real face words have conjugation blindness');
    }
   }
  }
  results[label]={max,pick};if(label==='imag')test(max>0,'imaginary closing ring allows existing source-relative read after supplied faces');
 }
 // General strength and closing phase: the same witnessed four-edge route, no new preparation/read basis.
 let witnesses=[];
 for(let t of [.125,.25,.5,.75,.875])for(let j=0;j<16;j++){
  let theta=j*Math.PI/8,z=C(Math.cos(theta),Math.sin(theta)),H=Array.from({length:4},(_,j)=>{let M=times(E(j,(j+1)%4),j===3?z:C(1));return mAdd(M,dag(M));}),
   P=H.map((H,j)=>mSc(mAdd(mAdd(pr(j),pr((j+1)%4)),H),.5)),rho=mSc(mAdd(I4,H[0]),.25),
   C_t=sign=>[[C(1),C(t),C(1),C(t)],[C(t),C(1),C(t),C(t*t,sign*(1-t*t))],[C(1),C(t),C(1),C(t)],[C(t),C(t*t,-sign*(1-t*t)),C(t),C(1)]],
   pre=face(rho,P[3]),mapped=sign=>pre.map((r,i)=>r.map((v,j)=>mul(v,C_t(sign)[i][j]))),
   a=expectation(face(mapped(1),P[2]),P[1]),b=expectation(face(mapped(-1),P[2]),P[1]);
  near(a-b,(1-t*t)*Math.sin(theta)/8,'exact internal loop-phase weighted separation of the two equal-rank channels');
  near((a+b)/2,1/4+t*t*Math.cos(theta)/16,'exact witness central probability');
  near(pre[1][3][0],-Math.cos(theta)/8,'source-derived opposite-edge entry real part');near(pre[1][3][1],Math.sin(theta)/8,'source-derived opposite-edge entry imaginary part');
  witnesses.push([t,j,a,b]);
 }
 results.generalCases=witnesses.length;
 counts.ringIntrinsicPhaseControl=results;
}


 // §111: actual unordered ring symmetries select unique rank-two covariant map, not execution.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I4=id(4),E=(i,j)=>out(I4[i],I4[j]),times=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),act=(U,X)=>mMul(mMul(U,X),dag(U)),
 char=(i,j)=>i===j?0:(1<<i)|(1<<j),
 classes=Array.from({length:16},(_,i)=>[]);for(let i=0;i<4;i++)for(let j=0;j<4;j++)classes[char(i,j)].push([i,j]);
 const shiftChar=c=>((c<<1)&15)|(c>>3);
 let active=classes.map((v,i)=>i).filter(i=>classes[i].length),seen=new Set(),orbits=[];
 for(let c of active)if(!seen.has(c)){let orbit=[],j=c;while(!seen.has(j)){seen.add(j);orbit.push(j);j=shiftChar(j);}orbits.push(orbit);}
 near(orbits.length,3,'actual sign-character sectors fall into diagonal, adjacent and opposite orbits');
 near(orbits.filter(x=>x.length===1).length,1,'unique diagonal trivial orbit');
 near(orbits.filter(x=>x.length===4).length,1,'adjacent charge orbit requires rank at least four');
 near(orbits.filter(x=>x.length===2).length,1,'opposite charge orbit has two sectors');
 let possible=[];
 for(let diagonal=0;diagonal<=2;diagonal++)for(let adj=0;adj<=2;adj++)for(let opp=0;opp<=2;opp++)if(diagonal+4*adj+2*opp===2)possible.push([diagonal,adj,opp]);
 near(possible.length,2,'covariant Choi rank two only diagonal or opposite sectors');
 for(let i=0;i<4;i++){
  for(let c of orbits.find(v=>v.length===2))for(let [a,b] of classes[c])for(let [d,e] of classes[c]){
   let K=E(a,b),L=E(d,e),r=mMul(mMul(K,E(i,(i+1)%4)),dag(L));nearM(r,mSc(I4,0),'opposite-sector covariant Kraus operators cannot retain an adjacent coherence');
  }
 }
 let result={possible,orbits,tests:0};
 for(let phase of [C(-1),C(0,1)]){
  let H=Array.from({length:4},(_,j)=>{let z=j===3?phase:C(1),M=times(E(j,(j+1)%4),z);return mAdd(M,dag(M));}),
   W=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i===(j+1)%4?(j===3?conj(phase):C(1)):C())),
   ops=H.flatMap((H,j)=>[1,-1].map(sign=>({j,sign,rho:mSc(mAdd(I4,mSc(H,sign)),.25)})));
  nearM(mMul(dag(W),W),I4,'ring-derived cycle is unitary');
  for(let j=0;j<4;j++)nearM(act(W,H[j]),H[(j+1)%4],'same ring relational alphabet invariant under phase-corrected cycle');
  for(let mask=0;mask<16;mask++){
   let D=I4.map((r,i)=>r.map(v=>sc(v,mask&1<<i?-1:1)));
   for(let j=0;j<4;j++){let sign=+(!!(mask&1<<j)===!!(mask&1<<((j+1)%4)))*2-1;nearM(act(D,H[j]),mSc(H[j],sign),'independent diagonal signs permute given plus/minus ring preparations and outputs');}
  }
  for(let t of [.125,.25,.5,.75,.875]){
   let Cbase=(a,b)=>[[C(1),C(t),a,C(t)],[C(t),C(1),C(t),b],[conj(a),C(t),C(1),C(t)],[C(t),conj(b),C(t),C(1)]],
    good=Cbase(C(1),C(1)),p=Cbase(C(1),C(t*t,1-t*t)),n=Cbase(C(1),C(t*t,-(1-t*t))),
    turn=M=>M.map((r,i)=>r.map((v,j)=>M[(i+3)%4][(j+3)%4])),
    twice=turn(turn(p)),thrice=turn(twice),average=[p,turn(p),twice,thrice].reduce(mAdd).map(r=>r.map(v=>sc(v,.25))),
    chan=(X,M)=>X.map((r,i)=>r.map((v,j)=>mul(v,M[i][j])));
   nearM(turn(good),good,'unique rank-two symmetric channel respects actual cycle');
   test(Math.abs(turn(p)[0][2][0]-p[0][2][0])>.1,'two explicit rank-two candidates violate deterministic cycle covariance');
   nearM(turn(twice),thrice,'actual candidate orbit under cyclic symmetry');
   nearM(twice,n,'two rotations interchange the two conjugate minimum-rank completions');
   nearM(average,Cbase(C((1+t*t)/2),C((1+t*t)/2)),'uniform orbit mixture is symmetric but has larger averaged channel rank');
   nearM(turn(average),average,'covariant stochastic orbit mixture');
   let a=(1+t*t)/2;test(1-2*t+a>0&&1-a>0,'uniform covariance mixture full rank four for interior attenuation');
   for(let o of ops)for(let M of [good,p,n,turn(p),thrice,average])nearM(chan(o.rho,M),mSc(mAdd(I4,mSc(H[o.j],o.sign*t)),.25),'all symmetric and nonsymmetric completions agree actual earlier data');
   // More generally covariance forces opposite multiplier a=b real; rank two iff a=1.
   for(let j=0;j<=8;j++){
    let a=2*t-1+j*(2-2*t)/8,eigs=[1+2*t+a,1-2*t+a,1-a,1-a],rank=eigs.filter(v=>v>1e-10).length;
    test(eigs.every(v=>v>-1e-12),'cycle invariant correlation family PSD');near(rank,j===8?2:j===0?3:4,'exact unique minimum rank within all diagonal sign/cycle-covariant channels');
   }
   result.tests++;
  }
 }
 counts.ringSymmetryConditionalSelection=result;
}


 // §112: aggregate minimum coherent record forces identical compatible branches; marginal-only countercontrol.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I4=id(4),ev=[C(1/Math.sqrt(2)),C(),C(1/Math.sqrt(2)),C()],od=[C(),C(1/Math.sqrt(2)),C(),C(1/Math.sqrt(2))],
 P=mAdd(out(ev,ev),out(od,od)),Q=mSub(I4,P),tr=M=>M.reduce((a,r,i)=>add(a,r[i]),C()),
 leak=M=>tr(mMul(Q,M))[0]/4,
 rotate=M=>M.map((r,i)=>r.map((v,j)=>M[(i+3)%4][(j+3)%4])),
 Cbase=(t,a,b)=>[[C(1),C(t),a,C(t)],[C(t),C(1),C(t),b],[conj(a),C(t),C(1),C(t)],[C(t),conj(b),C(t),C(1)]],
 plusReturn=(M,i,j)=>(1+M[i][j][0])/2,
 ch=(X,M)=>X.map((r,i)=>r.map((v,j)=>mul(v,M[i][j]))),
 E=(i,j)=>out(I4[i],I4[j]),H=Array.from({length:4},(_,i)=>mAdd(E(i,(i+1)%4),E((i+1)%4,i))),
 data=H.flatMap(h=>[-1,1].map(s=>({h,s,rho:mSc(mAdd(I4,mSc(h,s)),.25)}))),
 gram=(v)=>v.map(x=>v.map(y=>x.reduce((s,z,k)=>add(s,mul(z,conj(y[k]))),C()))),
 report={orbitCases:0,mixtures:0,rankThreePairs:0,branchControls:0};
 nearM(mMul(P,P),P,'exact parity-block supported Choi projector');
 near(tr(P)[0],2,'unique covariant rank-two support dimension');
 for(let t of [.125,.25,.5,.75,.875]){
  let star=Cbase(t,C(1),C(1));nearM(mMul(mMul(P,star),P),star,'unique covariant rank-two map entirely in parity support');
  near(leak(star),0,'zero complement record leakage');
  // Branches inside this same support have equal parity rows; any matching branch thus equals star.
  for(let k=0;k<17;k++){
   let x=-1+k/8,im=Math.sqrt(Math.max(0,1-x*x))*.7;
   let M=gram([[C(1),C()],[C(x,im),C(Math.sqrt(Math.max(0,1-x*x-im*im)))],[C(1),C()],[C(x,im),C(Math.sqrt(Math.max(0,1-x*x-im*im)))]]);
   nearM(mMul(mMul(P,M),P),M,'arbitrary branch in same parity support');
   nearM(ch(E(0,1),M),E(0,1).map(r=>r.map(v=>mul(v,C(x,-im)))),'its adjacent multiplier completely identifies branch within this support');
   if(Math.abs(x-t)>1e-12||Math.abs(im)>1e-12)test(Math.hypot(M[0][1][0]-t,M[0][1][1])>1e-12,'distinct supported branch fails individual original input-output pair');
   report.branchControls++;
  }
  for(let k=0;k<16;k++){
   let theta=k*Math.PI/8,w=C(Math.cos(theta),Math.sin(theta)),b=add(C(t*t),sc(w,1-t*t)),M=Cbase(t,C(1),b);
   let g=gram([[C(1),C()],[C(t),C(Math.sqrt(1-t*t))],[C(1),C()],[C(t),sc(conj(w),Math.sqrt(1-t*t))]]);
   nearM(M,g,'rank-two Schur family explicit Gram realization');
   let orb=[M];for(let j=1;j<4;j++)orb.push(rotate(orb.at(-1)));
   let avg=mSc(orb.reduce(mAdd),.25),a=(1+b[0])/2,L=(1-t*t)*(1-w[0])/4;
   nearM(avg,Cbase(t,C(a),C(a)),'full original symmetry orbit averaged channel');
   for(let o of data)for(let F of orb)nearM(ch(o.rho,F),mSc(mAdd(I4,mSc(o.h,o.s*t)),.25),'every compatible stochastic branch matches all original ring data');
   near(leak(avg),L,'orbit normalized Choi mass outside minimal coherent record');
   near(1-plusReturn(avg,0,2),L,'same leak observable by opposite pair return');
   near(1-plusReturn(avg,1,3),L,'equal opposite return in symmetric average');
   for(let f of [0,.001,.1,.5,1]){
    let A=mAdd(mSc(star,1-f),mSc(avg,f)),r=1-f*(1-a);
    nearM(A,Cbase(t,C(r),C(r)),'arbitrary weight of entire nontrivial orbit');
    near(leak(A),f*L,'linear exact leakage versus stochastic weight');
    near(plusReturn(A,0,2),1-f*L,'observable return exactly quantifies leakage');
    let eigs=[1+2*t+r,1-2*t+r,1-r,1-r];
    near(eigs.reduce((a,b)=>a+b,0),4,'symmetric correlation trace');
    test(eigs[0]>0&&eigs[1]>0,'first two symmetric eigenvalues strictly positive for all rank-two orbit mixtures');
    near(eigs.filter(e=>e>1e-10).length,(f===0||k===0)?2:4,'no rank three intermediate for symmetrized rank-two Schur alternatives');
    report.mixtures++;
   }
   // Two nonidentical phase alternatives with same fixed opposite pair: rank-three mixture.
   if(k!==0){
    let N=mSc(mAdd(star,M),.5);
    let block=[0,1,3].map(i=>[0,1,3].map(j=>N[i][j])),det=C();for(let [p,s] of [[[0,1,2],1],[[1,2,0],1],[[2,0,1],1],[[0,2,1],-1],[[1,0,2],-1],[[2,1,0],-1]])det=add(det,sc(mul(mul(block[0][p[0]],block[1][p[1]]),block[2][p[2]]),s));
    near(det[0],(1-t*t)**2*(1-w[0])/2,'strict positive principal minor of two distinct same-side rank-two alternatives');
    test(det[0]>0,'rank at least three');
    for(let j=0;j<4;j++){near(N[0][j][0],N[2][j][0],'equal fixed opposite rows rank at most three');near(N[0][j][1],N[2][j][1],'equal fixed opposite rows imaginary');}
    report.rankThreePairs++;
   }
   report.orbitCases++;
  }
  // Distinct unitary branches with incompatible individual data can still realize the same full channel.
  let v=[C(1),C(-1),C(1),C(-1)],D=out(v,v),J=out([C(1),C(1),C(1),C(1)],[C(1),C(1),C(1),C(1)]),
  mixture=mAdd(mSc(J,(1+t)/2),mSc(D,(1-t)/2));
  nearM(mixture,star,'same unique full channel has a stochastic two-unitary representation');
  for(let o of data){nearM(ch(o.rho,mixture),mSc(mAdd(I4,mSc(o.h,o.s*t)),.25),'average of individually incompatible unitary branches meets data');test(Math.abs(J[0][1][0]-t)>0&&Math.abs(D[0][1][0]-t)>0,'neither unitary branch independently meets attenuation data');}
 }
 // Rank-three symmetric boundary exists but cannot be a convex average of compatible rank-two Schur alternatives.
 for(let t of [.125,.25,.5,.75,.875]){
  let a=2*t-1,eigs=[1+2*t+a,1-2*t+a,1-a,1-a];
  near(eigs[1],0,'symmetric lower boundary rank-three zero eigenvalue');
  near(eigs.filter(e=>e>1e-10).length,3,'rank-three symmetric completion is allowed separately');
  test(a<t*t,'rank-three symmetric boundary impossible in averaged compatible rank-two Schur orbit');
 }
 report.stock={alternativeOrbitLeak:3/16,alternativeOrbitOppositeReturn:13/16};
 counts.aggregateRecordSelection=report;
}


 // §113: even words of original ring generate the two corners; exact preservation replaces rank minimization.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I4=id(4),E=(i,j)=>out(I4[i],I4[j]),times=(X,z)=>X.map(r=>r.map(v=>mul(v,z))),act=(U,X)=>mMul(mMul(U,X),dag(U)),
 ch=(X,M)=>X.map((r,i)=>r.map((v,j)=>mul(v,M[i][j]))),
 cb=(t,a,b)=>[[C(1),C(t),a,C(t)],[C(t),C(1),C(t),b],[conj(a),C(t),C(1),C(t)],[C(t),conj(b),C(t),C(1)]],
 Pe=mAdd(E(0,0),E(2,2)),Po=mSub(I4,Pe),
 T=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i%2===j%2?C((i>=2&&j>=2?-1:1)/Math.sqrt(2)):C())),
 inv=T, // symmetric, real, self-adjoint parity +/- basis change
 A=(i,j)=>mAdd(E(i,j),E(j,i)),
 tr=M=>M.reduce((s,r,i)=>add(s,r[i]),C()),
 report={phaseStrengthCases:0,selectiveReturnControls:0,realCovarianceControls:0,nonrealOrbitSpans:0};
 nearM(mMul(T,T),I4,'parity Hadamard basis change unitary');
 for(let phase of [C(-1),C(0,1),C(1),C(Math.cos(.4),Math.sin(.4))]){
  let H=Array.from({length:4},(_,j)=>{let X=times(E(j,(j+1)%4),j===3?phase:C(1));return mAdd(X,dag(X))}),
   W=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i===(j+1)%4?(j===3?conj(phase):C(1)):C())),
   evenWords=[mMul(H[0],H[1]),mMul(H[1],H[2])];
  nearM(evenWords[0],E(0,2),'original consecutive even word E02');nearM(evenWords[1],E(1,3),'original consecutive even word E13');
  for(let j=0;j<2;j++){nearM(mMul(evenWords[j],dag(evenWords[j])),E(j,j),'even word generates its initial corner diagonal');nearM(mMul(dag(evenWords[j]),evenWords[j]),E(j+2,j+2),'even word generates opposite diagonal');}
  for(let i=0;i<4;i++)for(let j=0;j<4;j++){let x=E(i,j),par=+((i%2)===(j%2));nearM(act(mSub(Pe,Po),x),mSc(x,2*par-1),'derived parity eigenspaces exactly even and odd word sectors');}
  let X02=A(0,2),X13=A(1,3);
  nearM(act(W,X02),X13,'cycle moves first opposite Hermitian comparison to second');
  let second=act(W,X13),expected=mAdd(times(E(0,2),conj(phase)),times(E(2,0),phase));
  nearM(second,expected,'cycle squared selects phase rotated opposite comparison');
  if(Math.abs(phase[1])>1e-12){let y=mSc(mSub(second,mSc(X02,phase[0])),1/phase[1]);nearM(y,mAdd(times(E(0,2),C(0,-1)),times(E(2,0),C(0,1))),'derived second independent quadrature');let x=mSc(mAdd(X02,times(y,C(0,1))),.5);nearM(x,E(0,2),'single fixed real comparison plus actual nonreal cycle yields E02');nearM(act(W,x),E(1,3),'also yields E13');report.nonrealOrbitSpans++}
  for(let t of [.125,.25,.5,.75,.875]){
   let star=cb(t,C(1),C(1)),nontriv=cb(t,C(1),C(t*t,1-t*t)),
    alt=cb(t,C((1+t*t)/2),C((1+t*t)/2)),m=cb(t,C(t),C(t)),fixedOpp=X=>act(T,ch(act(inv,X),m));
   for(let i=0;i<4;i++)for(let j=0;j<4;j++){let x=E(i,j);nearM(ch(x,star),mAdd(mSc(x,t),mSc(mAdd(mMul(mMul(Pe,x),Pe),mMul(mMul(Po,x),Po)),1-t)),'unique completion equals partial pinching of derived two corners');}
   for(let h of H){nearM(ch(h,star),mSc(h,t),'conditional unique map matches source');nearM(ch(h,alt),mSc(h,t),'higher-rank symmetric alternative still matches source');nearM(fixedOpp(h),mSc(h,t),'fixed Hermitian comparisons counterexample meets full ring data for both closing phases');}
   for(let j=0;j<2;j++){
    nearM(ch(evenWords[j],star),evenWords[j],'full even product retention');nearM(mMul(ch(H[j],star),ch(H[j+1],star)),mSc(evenWords[j],t*t),'retained product is NOT product of attenuated factors');
   }
   nearM(ch(evenWords[0],nontriv),evenWords[0],'one retained full opposite word does not select channel');
   test(Math.hypot(ch(evenWords[1],nontriv)[1][3][0]-1,ch(evenWords[1],nontriv)[1][3][1])>0,'second original word not retained by one-sided completion');
   for(let j=0;j<2;j++){
    let x=A(j,j+2),p=mSc(mAdd(mAdd(E(j,j),E(j+2,j+2)),x),.5),pminus=mSc(mSub(mAdd(E(j,j),E(j+2,j+2)),x),.5);
    nearM(fixedOpp(p),p,'opposite plus state fixed exactly in counterexample');nearM(fixedOpp(pminus),pminus,'opposite minus state fixed exactly');
    nearM(fixedOpp(x),x,'both real opposite comparisons fixed');
    near(fixedOpp(E(j,j))[j+2][j+2][0],(1-t)/2,'unseen population transfer despite unit opposite plus returns');
    near(fixedOpp(evenWords[j])[j][j+2][0],(1+t)/2,'full complex opposite word nevertheless disturbed');
    report.selectiveReturnControls++;
   }
   // Complete covariance of the real-ring adverse channel: check all generators on every matrix unit.
   if(Math.abs(phase[1])<1e-12){
    for(let i=0;i<4;i++)for(let j=0;j<4;j++){
     let x=E(i,j);nearM(fixedOpp(act(W,x)),act(W,fixedOpp(x)),'real closing ring counterexample remains covariant under original cycle');
     for(let k=0;k<4;k++){let G=I4.map((r,l)=>r.map(v=>sc(v,l===k?-1:1)));nearM(fixedOpp(act(G,x)),act(G,fixedOpp(x)),'real ring fixed-return counterexample retains every sign covariance generator');}
    }
    report.realCovarianceControls++;
   }else{
    let x=E(0,0),diff=mSub(fixedOpp(act(W,x)),act(W,fixedOpp(x)));
    // Nonreal W^2 changes a fixed comparison: direct necessary covariance failure.
    let y=mSub(fixedOpp(second),second);test(y.flat().some(v=>Math.hypot(...v)>1e-10),'nonreal closing ring forces additional comparison incompatible with adverse channel');
   }
   report.phaseStrengthCases++;
  }
 }
 counts.ringEvenWordSelection=report;
}

 // §114: same local mixed qubit realizes every real symmetric Schur channel, with unchanged local marginal.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 tr=M=>M.reduce((s,r,i)=>add(s,r[i]),C()),
 I2=id(2),I4=id(4),I8=id(8),X=[[C(),C(1)],[C(1),C()]],Y=[[C(),C(0,-1)],[C(0,1),C()]],Z=[[C(1),C()],[C(),C(-1)]],
 tens=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(v=>s.map(w=>mul(v,w))))),
 E=(i,j)=>out(I4[i],I4[j]),times=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),
 ctrl=U=>I8.map((r,i)=>r.map((v,j)=>Math.floor(i/2)===Math.floor(j/2)?U[Math.floor(i/2)][i%2][j%2]:C())),
 ptrSys=M=>I4.map((r,i)=>r.map((v,j)=>add(M[2*i][2*j],M[2*i+1][2*j+1]))),
 ptrAnc=M=>I2.map((r,i)=>r.map((v,j)=>[0,1,2,3].reduce((s,k)=>add(s,M[2*k+i][2*k+j]),C()))),
 entropy=e=>-e.reduce((s,x)=>s+(x>1e-14?x*Math.log2(x):0),0),
 report={dilationCases:0,fullUnitControls:0,marginalControls:0,stock:{}};
 for(let t of [.125,.25,.5,.75,.875])for(let a of [2*t-1,t*t,(1+t*t)/2,1]){
  let lambda=[1+2*t+a,1-2*t+a,1-a,1-a],v=Array.from({length:4},(_,j)=>[Math.sqrt(Math.max(0,lambda[0]))/2,(-1)**j*Math.sqrt(Math.max(0,lambda[1]))/2,Math.sqrt(lambda[2]/2)*Math.cos(Math.PI*j/2),Math.sqrt(lambda[3]/2)*Math.sin(Math.PI*j/2)]),
   U=v.map(x=>mAdd(mSc(I2,x[0]),mAdd(times(X,C(0,x[1])),mAdd(times(Y,C(0,x[2])),times(Z,C(0,x[3])))))),
   R=ctrl(U),gram=v.map(x=>v.map(y=>C(dot(x,y)))),target=I4.map((r,i)=>r.map((_,j)=>C(i===j?1:(i+j)%2===1?t:a)));
  for(let j=0;j<4;j++){near(dot(v[j],v[j]),1,'quaternion norm');nearM(mMul(U[j],dag(U[j])),I2,'each quaternion block exactly unitary');}
  nearM(gram,target,'four quaternion Gram coefficients equal entire source compatible ring matrix');
  nearM(mMul(dag(R),R),I8,'single reversible controlled operation');
  for(let i=0;i<4;i++)for(let j=0;j<4;j++){
   let state=tens(E(i,j),mSc(I2,.5)),output=mMul(mMul(R,state),dag(R)),want=times(E(i,j),target[i][j]);
   nearM(ptrSys(output),want,'local mixed qubit implements full channel on every matrix unit');
   nearM(ptrAnc(output),mSc(I2,i===j?.5:0),'local environment remains maximally mixed for every input');
   nearM(mMul(mMul(dag(R),output),R),state,'global information restored on every matrix unit');
   let b=tr(mMul(U[i],dag(U[j])));near(b[0]/2,target[i][j][0],'normalized unitary trace equals original Schur coefficient');near(b[1],0,'overlap real');
   report.fullUnitControls++;report.marginalControls++;
  }
  // Explicit purifier: vectorized U_j / sqrt(2) has the same Gram, not a two-dimensional pure complement.
  let vectors=U.map(A=>A.flat().map(x=>sc(x,1/Math.sqrt(2)))),pg=vectors.map(x=>vectors.map(y=>x.reduce((s,r,k)=>add(s,mul(r,conj(y[k]))),C())));
  nearM(pg,target,'complete purified environment Gram');
  let rank=lambda.filter(x=>x>1e-12).length;near(rank,a===1?2:a===2*t-1?3:4,'complete minimal pure record rank remains exact');
  let psi=out([C(.5),C(.5),C(.5),C(.5)],[C(.5),C(.5),C(.5),C(.5)]),joint=mMul(mMul(R,tens(psi,mSc(I2,.5))),dag(R));
  nearM(ptrSys(joint),mSc(target,.25),'coherent source sees the entire hidden rank of correlations');nearM(ptrAnc(joint),mSc(I2,.5),'coherent input still leaves local ancillary marginal unchanged');
  let s=entropy(lambda.map(x=>x/4));test(s>0,'nonzero mutual information: joint entropy one and ancilla entropy one');
  if(t===.5&&(a===1||a===.625))report.stock[a]={pureComplementRank:rank,oppositePlusReturn:(1+a)/2,systemAncillaMutualInformationBits:s};
  report.dilationCases++;
 }
 counts.mixedLocalRecordCountermodel=report;
}


 // §115: strength-only preservation of the original even-word algebra; distinguishability versus HS retention.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I4=id(4),E=(i,j)=>out(I4[i],I4[j]),times=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),act=(U,X)=>mMul(mMul(U,X),dag(U)),norm2=X=>X.flat().reduce((s,z)=>s+dot(z,z),0),
 ch=(X,M)=>X.map((r,i)=>r.map((v,j)=>mul(v,M[i][j]))),
 cb=(t,a,b)=>[[C(1),C(t),a,C(t)],[C(t),C(1),C(t),b],[conj(a),C(t),C(1),C(t)],[C(t),conj(b),C(t),C(1)]],
 P=mAdd(E(0,0),E(2,2)),Q=mSub(I4,P),A=E(0,2),B=E(1,3),S=mAdd(A,B),
 Vphase=theta=>I4.map((r,i)=>r.map(v=>mul(v,i%2===0?C(Math.cos(theta),Math.sin(theta)):C(1)))),
 rotation=(i,j,a,b)=>I4.map((r,k)=>r.map((v,l)=>k===i&&l===i||k===j&&l===j?C(Math.cos(a)):k===i&&l===j?sc(C(Math.cos(b),Math.sin(b)),Math.sin(a)):k===j&&l===i?sc(C(Math.cos(b),-Math.sin(b)),-Math.sin(a)):v)),
 // Kraus map id(position) tensor qubit depolarization: sum parity trace and I_parity/2
 dep=(X,t)=>X.map((r,i)=>r.map((v,j)=>add(sc(v,t),i%2===j%2?sc(add(X[i-i%2][j-j%2],X[i-i%2+1][j-j%2+1]),(1-t)/2):C()))),
 report={sourceCases:0,phaseUndoCases:0,twistedCases:0,traceDistanceControls:0,weightedWordControls:0,stock:{}};
 for(let phase of [C(-1),C(0,1),C(Math.cos(.47),Math.sin(.47))]){
  let H=Array.from({length:4},(_,j)=>{let x=times(E(j,(j+1)%4),j===3?phase:C(1));return mAdd(x,dag(x))}),sq=H.map(h=>mMul(h,h));
  nearM(mMul(sq[0],sq[1]),E(1,1),'first two squared source edges distinguish site1');nearM(mMul(sq[1],sq[2]),E(2,2),'next two squared edges distinguish site2');
  nearM(mSub(sq[0],E(1,1)),E(0,0),'site0 algebraic projector');nearM(mSub(sq[2],E(2,2)),E(3,3),'site3 algebraic projector');
  for(let j=0;j<3;j++){let x=mMul(mMul(E(j,j),H[j]),E(j+1,j+1));nearM(x,E(j,j+1),'original first three edges generate adjacent units');}
  // Weighted single comparison generates both corner algebras if singular values differ.
  for(let w of [C(.5),C(2),C(0,2),C(.25,.3)]){
   let X=mAdd(A,times(B,w)),d=dot(w,w),L=mMul(X,dag(X)),R=mMul(dag(X),X);
   let E00=mSc(mSub(mSc(L,d),mMul(L,L)),1/(d-1)),E11=mSc(mSub(L,E00),1/d);
   let E22=mSc(mSub(mSc(R,d),mMul(R,R)),1/(d-1)),E33=mSc(mSub(R,E22),1/d);
   nearM(E00,E(0,0),'distinct singular values resolve first source projector');nearM(E11,E(1,1),'distinct singular values resolve second source projector');
   nearM(E22,E(2,2),'distinct singular values resolve third source projector');nearM(E33,E(3,3),'distinct singular values resolve fourth source projector');
   nearM(mMul(mMul(E00,X),E22),A,'recover first comparison from single weighted word');
   nearM(times(mMul(mMul(E11,X),E33),sc(conj(w),1/d)),B,'recover second comparison from single weighted word');
   report.weightedWordControls++;
  }
  for(let t of [.125,.25,.5,.75,.875]){
   let star=cb(t,C(1),C(1)),one=cb(t,C(1),C(t*t,1-t*t)),bar=cb(t,C((1+t*t)/2),C((1+t*t)/2));
   near(norm2(ch(A,star))+norm2(ch(B,star)),2,'unique completion saturates total separate comparison strength');
   near(norm2(ch(A,one)),1,'preserving one comparison strength not enough');test(norm2(ch(B,one))<1,'original alternative loses other strength');
   near(norm2(ch(A,bar))+norm2(ch(B,bar)),2*((1+t*t)/2)**2,'original symmetric higher-rank candidate loses separate strength');
   for(let k=0;k<8;k++){
    let theta=k*Math.PI/4+.13,D=Vphase(theta),
       U=mMul(rotation(0,1,.19+.035*k,.31),mMul(rotation(2,3,.24,.7),rotation(1,2,.43,.21))),
       // all maps that are multiplicative on both corners are an output twist of a phased block scalar channel.
       F=X=>act(U,act(D,ch(X,star))),R=mMul(U,D);
    nearM(mMul(dag(R),R),I4,'norm-retaining twist unitary');
    for(let x of [A,B])near(norm2(F(x)),1,'twisted completion preserves both strengths without fixing their matrices');
    for(let h of H){nearM(F(h),mSc(act(R,h),t),'full twisted edge law');near(norm2(F(h)),t*t*norm2(h),'edge norm attenuation ignores the twist');}
    test(norm2(mSub(F(H[0]),mSc(H[0],t)))>1e-10,'strengths and attenuated edge lengths alone do not identify the channel');
    // Choosing U=D† removes the phase, but only actual edge output condition enforces this total cancellation.
    let G=X=>act(dag(D),act(D,ch(X,star)));
    for(let i=0;i<4;i++)for(let j=0;j<4;j++)nearM(G(E(i,j)),ch(E(i,j),star),'cancelling total twist recovers unique completion on complete matrix-unit basis');
    report.twistedCases++;report.phaseUndoCases++;
   }
   // Equal-weight sum survives exactly under an incompatible CPTP map, and each A/B trace norm is one.
   nearM(dep(S,t),S,'equal-weight source comparison fixed even though its individual constituents not');
   nearM(dep(dag(S),t),dag(S),'adjoint equal-weight comparison fixed');
   let alpha=(1+t)/2,beta=(1-t)/2;
   nearM(dep(A,t),mAdd(mSc(A,alpha),mSc(B,beta)),'one source comparison mixed into other, with same trace norm');
   nearM(dep(B,t),mAdd(mSc(B,alpha),mSc(A,beta)),'reciprocal source comparison mixed with first');
   near(norm2(dep(A,t)),(1+t*t)/2,'Hilbert-Schmidt loss despite trace norm retention');
   near(norm2(dep(B,t)),(1+t*t)/2,'both separate comparison strengths lose equally');
   for(let x of [A,B]){
    let M=dep(x,t),N=mMul(dag(M),M),idx=x===A?[2,3]:[3,2];
    near(N[idx[0]][idx[0]][0],alpha*alpha,'first singular value squared');near(N[idx[1]][idx[1]][0],beta*beta,'second singular value squared');near(Math.sqrt(N[idx[0]][idx[0]][0])+Math.sqrt(N[idx[1]][idx[1]][0]),1,'exact retained trace norm');
    let plus=mSc(mAdd(mMul(x,dag(x)),mAdd(mMul(dag(x),x),mAdd(x,dag(x)))),.5),minus=mSc(mSub(mAdd(mMul(x,dag(x)),mMul(dag(x),x)),mAdd(x,dag(x))),.5);
    nearM(mMul(dep(plus,t),dep(minus,t)),mSc(I4,0),'opposite plus and minus remain perfectly distinguishable after depolarizing parity');
    near(norm2(dep(plus,t)),(1+t*t)/2,'but retained distinguishable state is mixed');
    report.traceDistanceControls++;
   }
   nearM(dep(mSub(A,B),t),mSc(mSub(A,B),t),'joint comparison difference loses trace norm by t');
   for(let h of H)nearM(dep(h,t),mSc(h,t),'depolarization of logical parity matches every original ring data pair');
   near(dep(E(0,0),t)[1][1][0],beta,'counterexample moves original vertex populations');
   if(phase[1]===0&&phase[0]===-1&&t===.5)report.stock={separateHSStrength:1.25,traceNormEach:1,combinedWordPreserved:true,populationTransfer:beta,crossRelationTraceNorm:2*t};
   report.sourceCases++;
  }
 }
 counts.strengthOnlyRingSelection=report;
}


 // §116: exact complementary-record loss accounting, private/correctable code controls.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I2=id(2),I4=id(4),E=(i,j)=>out(I4[i],I4[j]),times=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),
 tr=M=>M.reduce((s,r,i)=>add(s,r[i]),C()),norm2=X=>X.flat().reduce((s,z)=>s+dot(z,z),0),
 tens=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(v=>s.map(w=>mul(v,w))))),
 P=mAdd(E(0,0),E(2,2)),Q=mSub(I4,P),
 chan=(K,X)=>K.map(k=>mMul(mMul(k,X),dag(k))).reduce(mAdd),
 comp=(K,X)=>K.map(k=>K.map(l=>tr(mMul(mMul(k,X),dag(l))))),
 ptrParity=M=>I2.map((r,i)=>r.map((v,j)=>add(M[2*i][2*j],M[2*i+1][2*j+1]))),
 paulis=[I2,[[C(),C(1)],[C(1),C()]],[[C(),C(0,-1)],[C(0,1),C()]],[[C(1),C()],[C(),C(-1)]]],
 report={schurCases:0,privateCases:0,completeOverlapChecks:0,recoveryChecks:0,stock:{}};
 function audit(K,label){
  nearM(K.map(k=>mMul(dag(k),k)).reduce(mAdd),I4,'Kraus TP '+label);nearM(chan(K,I4),I4,'unital '+label);
  let sys=I4.map((_,i)=>chan(K,E(i,i))),env=I4.map((_,i)=>comp(K,E(i,i))),p=env.map(norm2);
  for(let i=0;i<4;i++){
   near(tr(env[i])[0],1,'complete record trace one');near(p[i],norm2(sys[i]),'pure global source equal reduced purities');
   for(let j=0;j<4;j++){
    near(norm2(chan(K,E(i,j))),tr(mMul(env[i],env[j]))[0],'complete environment overlap exactly retained matrix-unit HS strength');
    report.completeOverlapChecks++;
   }
  }
  let R=norm2(chan(K,E(0,2)))+norm2(chan(K,E(1,3))),ent=.5*p.reduce((s,x)=>s+1-x,0),which=.5*(norm2(mSub(env[0],env[2]))+norm2(mSub(env[1],env[3])));
  near(2-R,ent+which,'exact nonnegative entanglement impurity plus which-comparison separation deficit');
  test(ent>=-1e-12&&which>=-1e-12,'both loss mechanisms positive');
  return {sys,env,p,R,ent,which};
 }
 for(let t of [.125,.25,.5,.75,.875]){
  for(let a of [2*t-1,t*t,(1+t*t)/2,1]){
   let lambda=[1+2*t+a,1-2*t+a,1-a,1-a],v=Array.from({length:4},(_,j)=>[Math.sqrt(Math.max(0,lambda[0]))/2,(-1)**j*Math.sqrt(Math.max(0,lambda[1]))/2,Math.sqrt(lambda[2]/2)*Math.cos(Math.PI*j/2),Math.sqrt(lambda[3]/2)*Math.sin(Math.PI*j/2)]),
   K=Array.from({length:4},(_,k)=>I4.map((r,i)=>r.map(z=>sc(z,v[i][k])))),o=audit(K,'Schur');
   near(o.R,2*a*a,'Schur both opposite overlap strengths');near(o.ent,0,'diagonal pure record for each vertex');near(o.which,2*(1-a*a),'Schur deficit purely record separation');
   if(t===.5&&(a===.625||a===1))report.stock['schur'+a]={R:o.R,ent:o.ent,which:o.which};
   report.schurCases++;
  }
  // One pure source pair and equality of the complete record on the other basis pair are insufficient.
  let Kweak=[mAdd(P,mSc(Q,t)),mSc(mAdd(E(1,3),E(3,1)),Math.sqrt(1-t*t))],weak=audit(Kweak,'basis-only privacy');
  nearM(weak.env[0],weak.env[2],'even basis equality');nearM(weak.env[1],weak.env[3],'odd basis equality');
  near(weak.p[0],1,'one pure vertex and even pair');near(weak.R,1+t**4+(1-t*t)**2,'basis-only privacy does not enforce full strength');
  test(norm2(comp(Kweak,E(1,3)))>0,'odd coherent matrix unit leaks to record despite basis equality');
  for(let phase of [C(-1),C(0,1)])for(let j=0;j<4;j++){let x=times(E(j,(j+1)%4),j===3?phase:C(1)),h=mAdd(x,dag(x));nearM(chan(Kweak,h),mSc(h,t),'basis-only privacy counterexample matches original ring');}
  if(t===.5)report.stock.basisOnly={R:weak.R,evenPurity:weak.p[0],oddPurity:weak.p[1],oddCoherenceLeakNormSquared:norm2(comp(Kweak,E(1,3)))};
  for(let s of [...new Set([2*t-1,t,1,...(2*t-1<=0?[0]:[])])]){
   let w=[(1+2*t+s)/4,(1-s)/4,(1-s)/4,(1-2*t+s)/4];test(w.every(x=>x>=-1e-12),'CP region of parity Pauli family');
   let K=paulis.map((M,k)=>mSc(tens(I2,M),Math.sqrt(Math.max(0,w[k])))),o=audit(K,'private Pauli');
   nearM(o.env[0],o.env[2],'complete environment exactly identical for all even vertices');nearM(o.env[1],o.env[3],'complete environment exactly identical for all odd vertices');
   nearM(comp(K,E(0,2)),mSc(I4,0),'full complex even logical relation completely private in complement');
   nearM(comp(K,E(1,3)),mSc(I4,0),'full complex odd logical relation completely private in complement');
   near(o.R,1+s*s,'private code strength only record purity');near(o.ent,1-s*s,'private code deficit wholly individual output impurity');near(o.which,0,'no which-comparison separation in complete complement');
   for(let p of [0,1])for(let i of [0,1])for(let j of [0,1]){
    let x=E(2*i+p,2*j+p),want=out(I2[i],I2[j]);
    nearM(ptrParity(chan(K,x)),want,'full logical code exactly recovered by tracing parity on every matrix unit');
    nearM(comp(K,x),mSc(o.env[p],+(i===j)),'complement constant on entire logical code, not merely basis pair');
    report.recoveryChecks++;
   }
   for(let z of [C(-1),C(0,1),C(Math.cos(.4),Math.sin(.4))])for(let j=0;j<4;j++){
    let x=times(E(j,(j+1)%4),j===3?z:C(1)),h=mAdd(x,dag(x));nearM(chan(K,h),mSc(h,t),'private channel still satisfies exact original D');
   }
   let spec=[(1+s)/2,(1-s)/2];near(norm2(o.env[0]),spec.reduce((a,x)=>a+x*x,0),'rank-two record spectrum purity');nearM(mAdd(chan(K,P),chan(K,Q)),I4,'two corrected logical-code effects sum to I');
   if(t===.5)report.stock['private'+s]={R:o.R,ent:o.ent,which:o.which,recordSpectrum:spec};
   report.privateCases++;
  }
 }
 counts.completeRecordStrength=report;
}


 // §117: original PR365 raw pair through the actual PR367 writer/transport, complete record loss and pointer phase return.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I3=id(3),I9=id(9),E=(i,j)=>out(I3[i],I3[j]),times=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),
 tr=M=>M.reduce((s,r,i)=>add(s,r[i]),C()),norm2=X=>X.flat().reduce((s,z)=>s+dot(z,z),0),
 tens=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(v=>s.map(w=>mul(v,w))))),
 tk=(a,b)=>a.flatMap(x=>b.map(y=>mul(x,y))),mv=(A,v)=>A.map(r=>r.reduce((s,x,j)=>add(s,mul(x,v[j])),C())),
 inner=(a,b)=>a.reduce((s,v,i)=>add(s,mul(conj(v),b[i])),C()),act=(U,X)=>mMul(mMul(U,X),dag(U)),
 ptrP=M=>I3.map((r,i)=>r.map((v,j)=>[0,1,2].reduce((s,k)=>add(s,M[3*k+i][3*k+j]),C()))),
 ptrS=M=>I3.map((r,i)=>r.map((v,j)=>[0,1,2].reduce((s,k)=>add(s,M[3*i+k][3*j+k]),C()))),
 sq=(M)=>tr(mMul(M,M))[0],
 z=I3[0],x=I3[1],u=I3[2],n2=[C(1/Math.sqrt(3)),C(1/Math.sqrt(3)),C(1/Math.sqrt(3))],
 s2=1/Math.sqrt(2),s3=1/Math.sqrt(3),
 Az=[[s2,s2,0],[-s2,s2,0],[0,0,1]].map(r=>r.map(v=>C(v))),
 Ax=[[s3,s3,s3],[-s3,(1+s3)/2,(s3-1)/2],[-s3,(s3-1)/2,(1+s3)/2]].map(r=>r.map(v=>C(v))),
 blocks=[Az,Ax,I3],
 U=blocks.map((v,j)=>tens(E(j,j),v)).reduce(mAdd),
 F=[mSc(I3,1/Math.sqrt(3)),[[1,0,0],[0,-1,0],[0,0,0]].map(r=>r.map(v=>C(v/Math.sqrt(2)))),[[1,0,0],[0,1,0],[0,0,-2]].map(r=>r.map(v=>C(v/Math.sqrt(6))))],
 rawA=tk(x,n2),rawB=tk(u,z),O=out(rawA,rawB),coef=-Math.sqrt(12)/14,
 rawDiag=mAdd(mSc(out(rawA,rawA),9/14),mSc(out(rawB,rawB),5/14)),raw=mAdd(rawDiag,mSc(mAdd(O,dag(O)),coef)),
 q=I3[1].map((v,j)=>sc(add(v,I3[2][j]),s2)),Q=out(q,q),effect=mAdd(mSc(I3,.5),mSc(Q,1.5)),
 K2=mSc(E(2,2),1/3),report={actualRounds:[],strengthVariants:0,completeRecordTests:0,stock:{}};
 for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let H=E(i,j);F.push(mSc(mAdd(H,dag(H)),s2));F.push(times(mSub(H,dag(H)),C(0,s2)))}
 const kap=eta=>(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,
 kraus=eta=>{let k=kap(eta),l=1-3*k;return F.map((f,j)=>mMul(U,tens(mSc(f,Math.sqrt(j===0?3*l+k:k)),I3)))},
 W=(X,eta)=>{let k=kap(eta),l=1-3*k;return act(U,mAdd(mSc(X,l),mSc(tens(I3,ptrP(X)),k)))},
 evolve=(amp,K)=>amp.flatMap(v=>K.map(k=>mv(k,v))),
 rd=(a,b)=>a.map((v,i)=>out(v,b[i])).reduce(mAdd),
 env=amp=>amp.map(a=>amp.map(b=>inner(b,a))),
 normTraceOp=(a,b)=>{let c=inner(a,b);return Math.hypot(...c);};
 nearM(mMul(dag(U),U),I9,'original controlled transport unitary');
 nearM(out(mv(Ax,n2),mv(Ax,n2)),E(0,0),'original controlled transport aligns x-associated n2 with z');
 near(sq(raw),65/98,'raw pair density purity');
 for(let i=0;i<9;i++)for(let j=0;j<9;j++)near(tr(mMul(dag(F[i]),F[j]))[0],+(i===j),'actual original writer operator basis orthonormal');
 for(let eta of [.25,.5,.75]){
  let k=kap(eta),l=1-3*k,K=kraus(eta),ap=[rawA],bp=[rawB],J=raw,Ocur=O,Jdiag=rawDiag;
  nearM(K.map(k=>mMul(dag(k),k)).reduce(mAdd),I9,'original stacked writer/transport TP');
  nearM(K.map(k=>mMul(k,dag(k))).reduce(mAdd),I9,'original unread writer/transport unital');
  for(let i=0;i<9;i++)for(let j=0;j<9;j++){let e=out(I9[i],I9[j]);nearM(K.map(k=>act(k,e)).reduce(mAdd),W(e,eta),'stock Hermitian-basis writer matches original unread formula on all matrix units');}
  let rA=n2,rB=z;
  for(let n=0;n<=2;n++){
   let aa=rd(ap,ap),bb=rd(bp,bp),ab=rd(ap,bp),d=env(ap),e=env(bp),sqa=norm2(d),sqb=norm2(e),hs=norm2(ab);
   nearM(ab,Ocur,'complete actual writer lift reproduces reduced offdiagonal');nearM(J,mAdd(mAdd(mSc(aa,9/14),mSc(bb,5/14)),mSc(mAdd(ab,dag(ab)),coef)),'raw source covariance coherent lift matches original reduced recurrence');
   let loss=1-hs,imp=1-(sqa+sqb)/2,sep=norm2(mSub(d,e))/2;
   near(hs,l**(2*n),'raw original source joint comparison squared HS law');near(hs,tr(mMul(d,e))[0],'complete record overlap equals joint strength');
   near(sqa,sq(aa),'source x vertex complementary/system purity');near(sqb,sq(bb),'source u vertex complementary/system purity');near(loss,imp+sep,'two mechanisms exactly account for archived source');
   nearM(ptrP(ab),mSc(I3,0),'old distinct receiver alone blind to raw cross-label phase');
   let overlap=inner(rB,rA);
   nearM(ab,mSc(tens(E(1,2),out(rA,rB)),l**n),'original repeated transport offdiagonal remains rank one');
   nearM(ptrS(ab),times(E(1,2),sc(overlap,l**n)),'source pointer reads retained cross-label coherence times existing receiver overlap');
   let gap=mSub(J,Jdiag),ptr=ptrS(gap),deltap=Math.hypot(...ptr[1][2]),deltaj=Math.abs(coef)*l**n;
   nearM(ptrP(gap),mSc(I3,0),'matched raw-vs-dephased old receiver contrast exactly zero');near(norm2(gap),2*deltaj*deltaj,'joint trace-distance formula from orthogonal raw labels');
   near(deltap,Math.abs(coef)*l**n*Math.hypot(...overlap),'pointer matched phase trace distance');
   near(tr(mMul(effect,ptr))[0],1.5*ptr[1][2][0],'existing q=(x+u)/sqrt2 weak outcome density discriminates matched source phase');
   if(n===1){near(sqa,(1+2*l*l)/3,'first stock writer joint pure-input purity');near(imp,2*(1-l*l)/3,'first step impurity');near(sep,(1-l*l)/3,'first step separation');}
   if(eta===.5){
    report.actualRounds.push({n,hs,sqa,sqb,imp,sep,ptrGap:deltap,jointGap:deltaj,receiverGap:0,weakDensityGap:tr(mMul(effect,ptr))[0]});
    near(deltap,[1/7,Math.sqrt(3)/8,7/64][n],'exact historic raw comparison pointer contrast nonmonotone');
   }
   if(n===2)break;
   ap=evolve(ap,K);bp=evolve(bp,K);J=W(J,eta);Jdiag=W(Jdiag,eta);Ocur=W(Ocur,eta);
   rA=mv(Ax,rA);rB=mv(I3,rB);
   report.completeRecordTests++;
  }
  // For any pure joint input the writer purity bound depends only on the pure-state reduced S purity.
  for(let j=0;j<=4;j++){
   let v=tk(z,z).map((a,i)=>add(sc(a,Math.sqrt(j/4)),sc(tk(x,x)[i],Math.sqrt(1-j/4)))),rho=out(v,v),p=sq(W(rho,eta)),expected=l*l+(1-l*l)*sq(ptrP(rho))/3;
   near(p,expected,'arbitrary Schmidt family purity loss exact');test(p<1,'no pure system/old receiver output at nonzero writer strength');
  }
  report.strengthVariants++;
 }
 counts.archivedRecordStrength=report;
}


 // §118: actual old writer complement records T1/T2 and full two-record trace distance.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I3=id(3),I9=id(9),E=(i,j)=>out(I3[i],I3[j]),times=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),
 norm2=X=>X.flat().reduce((s,z)=>s+dot(z,z),0),
 tens=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(v=>s.map(w=>mul(v,w))))),
 tk=(a,b)=>a.flatMap(x=>b.map(y=>mul(x,y))),mv=(A,v)=>A.map(r=>r.reduce((s,x,j)=>add(s,mul(x,v[j])),C())),
 inner=(a,b)=>a.reduce((s,v,i)=>add(s,mul(conj(v),b[i])),C()),act=(U,X)=>mMul(mMul(U,X),dag(U)),
 z=I3[0],x=I3[1],u=I3[2],n2=[C(1/Math.sqrt(3)),C(1/Math.sqrt(3)),C(1/Math.sqrt(3))],
 s2=1/Math.sqrt(2),s3=1/Math.sqrt(3),
 Az=[[s2,s2,0],[-s2,s2,0],[0,0,1]].map(r=>r.map(v=>C(v))),
 Ax=[[s3,s3,s3],[-s3,(1+s3)/2,(s3-1)/2],[-s3,(s3-1)/2,(1+s3)/2]].map(r=>r.map(v=>C(v))),
 blocks=[Az,Ax,I3],U=blocks.map((v,j)=>tens(E(j,j),v)).reduce(mAdd),
 rawA=tk(x,n2),rawB=tk(u,z),coef=-Math.sqrt(12)/14,
 kap=eta=>(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,
 evolve=(amp,K)=>amp.flatMap(v=>K.map(k=>mv(k,v))),
 rd=(a,b)=>a.map((v,i)=>out(v,b[i])).reduce(mAdd),
 envCross=(a,b)=>a.map(v=>b.map(w=>inner(w,v))),
 tr=M=>M.reduce((s,r,i)=>add(s,r[i]),C()),
 ptrP=M=>I3.map((r,i)=>r.map((v,j)=>[0,1,2].reduce((s,k)=>add(s,M[3*k+i][3*k+j]),C()))),
 ptrS=M=>I3.map((r,i)=>r.map((v,j)=>[0,1,2].reduce((s,k)=>add(s,M[3*i+k][3*j+k]),C()))),
 W=(X,eta)=>act(U,mAdd(mSc(X,1-3*kap(eta)),mSc(tens(I3,ptrP(X)),kap(eta)))),
 vecK=eta=>{let k=kap(eta),h=Math.sqrt(k),b=(Math.sqrt(3-8*k)-h)/3;return Array.from({length:9},(_,j)=>mMul(U,tens(mAdd(mSc(E(j%3,Math.floor(j/3)),h),mSc(I3,j%4===0?b:0)),I3)))},
 trTok=(M,which)=>I9.map((r,i)=>r.map((v,j)=>Array.from({length:9},(_,k)=>k).reduce((s,k)=>add(s,which===1?M[9*i+k][9*j+k]:M[9*k+i][9*k+j]),C()))),
 herm=M=>mAdd(M,dag(M)), 
 // Real symmetric Jacobi spectrum with residual and reconstruction checks; used only on exact real archived matrices.
 eig=M=>{let n=M.length,A=M.map(r=>r.map(v=>v[0])),V=id(n).map(r=>r.map(v=>v[0])),it=0;
  for(let i=0;i<n;i++)for(let j=0;j<n;j++){near(M[i][j][1],0,'real sector matrix');near(A[i][j],A[j][i],'symmetric sector matrix')}
  for(let sweep=0;sweep<80;sweep++){let max=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){let apq=A[p][q];max=Math.max(max,Math.abs(apq));if(Math.abs(apq)<1e-15)continue;let theta=.5*Math.atan2(2*apq,A[q][q]-A[p][p]),c=Math.cos(theta),s=Math.sin(theta),app=A[p][p],aqq=A[q][q];for(let k=0;k<n;k++)if(k!==p&&k!==q){let a=A[k][p],b=A[k][q];A[k][p]=A[p][k]=c*a-s*b;A[k][q]=A[q][k]=s*a+c*b}A[p][p]=c*c*app-2*c*s*apq+s*s*aqq;A[q][q]=s*s*app+2*c*s*apq+c*c*aqq;A[p][q]=A[q][p]=0;for(let k=0;k<n;k++){let a=V[k][p],b=V[k][q];V[k][p]=c*a-s*b;V[k][q]=s*a+c*b}it++}if(max<1e-14)break;}
  let d=A.map((r,i)=>r[i]);for(let i=0;i<n;i++)for(let j=0;j<n;j++){let rec=0,orth=0;for(let k=0;k<n;k++){rec+=V[i][k]*d[k]*V[j][k];orth+=V[k][i]*V[k][j]}near(rec,M[i][j][0],'Jacobi spectral reconstruction');near(orth,+(i===j),'Jacobi orthogonality');}return d.sort((a,b)=>a-b);
 },
 td=M=>eig(M).reduce((s,v)=>s+Math.abs(v),0)/2,
 charge=(j)=>{let a=[0,0,0];a[Math.floor(j/3)]++;a[j%3]--;return a},
 addq=(a,b)=>a.map((v,j)=>v+b[j]),key=a=>a.join(','),vectorCharge=(i,p)=>{let a=[0,0,0];a[i]++;a[p]--;return key(a)},
 report={strengthCases:0,stock:{},controls:0};
 for(let eta of [.25,.5,.75]){
  let k=kap(eta),l=1-3*k,K=vecK(eta),A1=evolve([rawA],K),B1=evolve([rawB],K),A2=evolve(A1,K),B2=evolve(B1,K),
    D1=mSc(herm(envCross(A1,B1)),coef),D12=mSc(herm(envCross(A2,B2)),coef),D1after=trTok(D12,1),D2=trTok(D12,2);
  for(let i=0;i<9;i++)for(let j=0;j<9;j++){let e=out(I9[i],I9[j]);nearM(K.map(k=>act(k,e)).reduce(mAdd),W(e,eta),'original vectorized basis matches exact old depol/transport on all units');}
  nearM(D1after,D1,'later TP action leaves original first retained record marginal unchanged');
  let f=2*k+Math.sqrt(k*k+2*l*k),d1=td(D1),d2=td(D2);
  near(d1,f/7,'original T1 phase distinction from existing §6 complement trace law');
  near(d2,Math.abs(coef)*l*f,'original T2 phase distinction from previously aligned pointer');
  near(d2/d1,l*Math.sqrt(3),'record transfer boost exactly tracks actual pointer localization');
  // Independent joint contrast spectrum with charge sectors. For each current pointer p the original
  // T1,T2 charge is input minus p, unaffected by old S transport.
  let charges=Array.from({length:81},(_,j)=>key(addq(charge(Math.floor(j/9)),charge(j%9))));
  for(let i=0;i<81;i++)for(let p=0;p<3;p++)for(let s=0;s<3;s++){
   if(charges[i]!==vectorCharge(1,p))near(Math.hypot(...A2[i][3*p+s]),0,'raw a amplitude charge support');
   if(charges[i]!==vectorCharge(2,p))near(Math.hypot(...B2[i][3*p+s]),0,'raw b amplitude charge support');
  }
  let isolate=[vectorCharge(1,0),vectorCharge(2,0)],central=[vectorCharge(1,1),vectorCharge(2,1),vectorCharge(1,2)],
   ix0=charges.map((v,i)=>isolate.includes(v)?i:-1).filter(i=>i>=0),ix1=charges.map((v,i)=>central.includes(v)?i:-1).filter(i=>i>=0),
   select=ix=>ix.map(i=>ix.map(j=>D12[i][j])),
   group=i=>ix0.includes(i)?0:ix1.includes(i)?1:2;
  for(let i=0;i<81;i++)for(let j=0;j<81;j++)if(group(i)!==group(j)||group(i)===2)near(Math.hypot(...D12[i][j]),0,'joint raw cross-label phase splits into isolated edge and central chain charge sectors');
  let ev0=eig(select(ix0)),ev1=eig(select(ix1)),dtotal=[...ev0,...ev1].reduce((s,v)=>s+Math.abs(v),0)/2;
  near(dtotal,td(D12),'charge blocks exhaust joint trace distance');
  test(dtotal>=d1-1e-12&&dtotal>=d2-1e-12,'joint record retains at least each marginal');test(dtotal<=Math.abs(coef)+1e-12,'joint record obeys source distance data processing');
  if(eta===.5){
   let den=49*576**2,lo0=2200/den,lo1=150634/(2*den);
   near(Math.sqrt(3)*f/8,d2,'stock closed form second record distance');
   test(norm2(select(ix0))/2>=lo0-1e-12&&norm2(select(ix1))/2>=lo1-1e-12,'isolated and central squared Frobenius bounds from three explicit source overlaps');
   test(lo0>(.0116)**2&&lo1>(.068)**2,'rational lower bound exceeds .0796');
   test(d2<.078,'exact single second record bound below .078');
   test(dtotal>=Math.sqrt(lo0)+Math.sqrt(lo1)-1e-12,'certified joint distance bound using only positive explicit contributions');
  }
  if(eta===.5)report.stock={d1,d2,dtotal,ratio:d2/d1,relativeJoint:dtotal/Math.abs(coef),isolated:ev0.filter(v=>Math.abs(v)>1e-10),central:ev1.filter(v=>Math.abs(v)>1e-10),sizes:[ix0.length,ix1.length,81-ix0.length-ix1.length],additiveMarginals:d1+d2};
  report.strengthCases++;
 }
 counts.originalRecordVisibility=report;
}


 // §119: original PR348 absorber boundary forces coherent factorization, not occurrence; PR365 writer gives rank-six reset obstruction.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I2=id(2),I3=id(3),I9=id(9),E=(i,j)=>out(I3[i],I3[j]),times=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),
 tr=M=>M.reduce((s,r,i)=>add(s,r[i]),C()),norm2=X=>X.flat().reduce((s,z)=>s+dot(z,z),0),
 tens=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(v=>s.map(w=>mul(v,w))))),
 tk=(a,b)=>a.flatMap(x=>b.map(y=>mul(x,y))),mv=(A,v)=>A.map(r=>r.reduce((s,x,j)=>add(s,mul(x,v[j])),C())),
 inner=(a,b)=>a.reduce((s,v,i)=>add(s,mul(conj(v),b[i])),C()),act=(U,X)=>mMul(mMul(U,X),dag(U)),
 adj=A=>A[0].map((_,j)=>A.map(r=>conj(r[j]))),mulR=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,v,k)=>add(s,mul(v,B[k][j])),C()))),
 ptrP=M=>I3.map((r,i)=>r.map((v,j)=>[0,1,2].reduce((s,k)=>add(s,M[3*k+i][3*k+j]),C()))),
 ptrS=M=>I3.map((r,i)=>r.map((v,j)=>[0,1,2].reduce((s,k)=>add(s,M[3*i+k][3*j+k]),C()))),
 z=I3[0],x=I3[1],u=I3[2],s2=1/Math.sqrt(2),s3=1/Math.sqrt(3),n1=[C(s2),C(s2),C()],n2=[C(s3),C(s3),C(s3)],
 Az=[[s2,s2,0],[-s2,s2,0],[0,0,1]].map(r=>r.map(v=>C(v))),
 Ax=[[s3,s3,s3],[-s3,(1+s3)/2,(s3-1)/2],[-s3,(s3-1)/2,(1+s3)/2]].map(r=>r.map(v=>C(v))),
 blocks=[Az,Ax,I3],U=blocks.map((v,j)=>tens(E(j,j),v)).reduce(mAdd),T=[[s2,0],[0,s3],[-.5,-1/3]].map(r=>r.map(v=>C(v))),
 M=[[.5,-1/3],[0,2/3]].map(r=>r.map(v=>C(v))),
 H=mulR(adj(T),T),det=H[0][0][0]*H[1][1][0]-H[0][1][0]*H[1][0][0],rt=Math.sqrt(det),
 sqrtH=mSc(mAdd(H,mSc(I2,rt)),1/Math.sqrt(tr(H)[0]+2*rt)),
 inv2=A=>{let d=A[0][0][0]*A[1][1][0]-A[0][1][0]*A[1][0][0];return mSc([[A[1][1],sc(A[0][1],-1)],[sc(A[1][0],-1),A[0][0]]],1/d)},R=mulR(T,inv2(sqrtH)),
 lift=(R,rays)=>R.flatMap((r,k)=>rays[k].map(v=>r.map(w=>mul(v,w)))),
 raw=lift(R,[n1,n2,z]),settled=lift(R,[z,z,z]),phaseDiag=a=>I3.map((r,i)=>r.map(v=>mul(v,C(Math.cos(a[i]),Math.sin(a[i]))))),
 report={closureControls:0,phaseControls:0,rankControls:0,stock:{}};
 nearM(H,mSub(I2,mMul(dag(M),M)),'original PR348 defect exact');
 nearM(mMul(sqrtH,sqrtH),H,'positive square root of actual defect');
 nearM(mulR(adj(R),R),I2,'actual normalized defect pointer encoding isometry');
 nearM(mulR(adj(raw),raw),I2,'raw loss pointer-carrier coherent encoding already isometry');
 nearM(mulR(U,raw),settled,'archived canonical controlled transport settles original rays exactly');
 let chi=[C(Math.sqrt(3/11)),C(Math.sqrt(2/11)),C(Math.sqrt(6/11))];
 nearM(mulR(R,adj(R)),mSub(I3,out(chi,chi)),'no externally prescribed pointer two-plane');
 for(let step=0;step<12;step++){let D=phaseDiag([step*.2,step*.37,-step*.11]),r=mulR(D,R),V=lift(r,[z,z,z]);
  nearM(mulR(adj(V),V),I2,'same exact absorber with arbitrary relative output record phases');
  for(let i=0;i<2;i++)for(let j=0;j<2;j++){
   let e=out(I2[i],I2[j]),a=mulR(mulR(raw,e),adj(raw)),b=mulR(mulR(V,e),adj(V)),w=mulR(mulR(r,e),adj(r));
   nearM(ptrP(b),mSc(E(0,0),+(i===j)),'entire loss effect in old anchor output when settled');
   nearM(ptrS(b),w,'coherent original logical defect entirely in old pointer when settled');
   for(let p=0;p<3;p++)near(ptrS(a)[p][p][0],w[p][p][0],'all label effects preserved independent of record phases');
   report.closureControls++;
  }
  if(step>0)test(norm2(mSub(mulR(r,adj(r)),mulR(R,adj(R))))>1e-7,'arbitrary phase does change actual pointer output support in supplied coordinates');
  report.phaseControls++;
 }
 // Source label probabilities alone do not require alignment: identity preserves all, yet raw carrier isn't anchor.
 let rhoLogical=mSc(I2,.5),rawC=mulR(mulR(raw,rhoLogical),adj(raw)),settledC=mulR(mulR(settled,rhoLogical),adj(settled));
 near(tr(rawC)[0],1,'raw defect global state normalized');near(tr(settledC)[0],1,'settled defect global state normalized');
 test(ptrP(rawC)[0][0][0]<1,'global preservation and all label weights allow unaligned raw state');
 // Actual PR365 selected x,u raw pair.
 let a=tk(x,n2),b=tk(u,z),O=out(a,b),co=-Math.sqrt(12)/14,
 rho=mAdd(mAdd(mSc(out(a,a),9/14),mSc(out(b,b),5/14)),mSc(mAdd(O,dag(O)),co)),
 src=ptrP(rho),p0=(1-Math.sqrt(19)/7)/2;
 near(tr(src)[0],1,'old target density trace');
 near(norm2(src),34/49,'old target density purity from source Gram');
 const kap=eta=>(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12;
 for(let eta of [.25,.5,.75,1]){
  let k=kap(eta),l=1-3*k,after=mAdd(mSc(rho,l),mSc(tens(I3,src),k)),
      orig=act(U,after),mu=(1+Math.sqrt(19)/7)/2,gap=3*k*p0,
      pAnchor=ptrP(orig)[0][0][0];
  near(tr(after)[0],1,'actual unread write preserves trace');
  // Spectrum of src on the n2,z plane is (mu,1-mu); support derived by Gram projection.
  let plane=mAdd(E(0,0),out([C(),C(s2),C(s2)],[C(),C(s2),C(s2)])),S6=tens(I3,plane);
  nearM(mMul(mMul(S6,after),S6),after,'old weak writer output support contained in exactly six-dimensional product space');
  near(norm2(src),mu*mu+p0*p0,'exact two target-support eigenvalues');
  // Positivity: lower bound k*p0 times support; check PSD by shifted source matrix on its 2D plane.
  let srcLo=mSub(src,mSc(plane,p0)),v=[C(),C(s2),C(s2)],B=[[inner(z,mv(srcLo,z)),inner(z,mv(srcLo,v))],[inner(v,mv(srcLo,z)),inner(v,mv(srcLo,v))]];
  test(B[0][0][0]>=-1e-12&&B[1][1][0]>=-1e-12,'source spectral lower bound nonnegative');
  near(B[0][0][0]*B[1][1][0]-dot(B[0][1],B[0][1]),0,'source lower bound exact minimum eigenvalue');
  test(k*p0>0,'rank six strict bound for every nonzero strength');
  test(pAnchor<=1-gap+1e-12,'actual controlled unitary cannot reset complete post-writer carrier');
  // Original offdiagonal residuals under arbitrary controlled target overlap theta; exact increase condition.
  for(let theta of [0,.1,.4,Math.acos(s3),1.2,Math.PI/2]){
   let r=[C(Math.cos(theta)),C(Math.sin(theta)),C()],v=mSc(tens(E(1,2),out(r,z)),l);
   let old=1/7,now=Math.abs(co)*Math.hypot(...ptrS(v)[1][2]);
   near(now,Math.abs(co)*l*Math.cos(theta),'pointer contrast depends only on actual relative target overlap');
   test((now>old+1e-12)===(l*Math.cos(theta)>s3+1e-12),'sharp alignment threshold');
  }
  let opt=0;
  for(let p=0;p<3;p++){
   let a=9/14*(k+(p===1?l:0)),b=5/14*(k+(p===2?l:0)),bp=I3.map((r,i)=>r.map((v,j)=>after[3*p+i][3*p+j])),ev=(a+b+Math.sqrt((a-b)**2+4*a*b/3))/2,small=a+b-ev;
   nearM(bp,mAdd(mSc(out(n2,n2),a),mSc(E(0,0),b)),'actual pointer block equals two known target rays');
   near(ev+small,tr(bp)[0],'two-block eigenvalues sum to trace');near(ev*ev+small*small,norm2(bp),'two-block eigenvalues squared sum');
   opt+=ev;
  }
  test(pAnchor<=opt+1e-12&&opt<=1-gap+1e-12,'controlled reset bound tight over arbitrary target rotations and respects global rank bound');
  if(eta===.5){near(pAnchor,1927/2016,'original controlled anchor weight exact rational');report.stock={rank:6,carrierAnchorWeight:pAnchor,controlledMaximum:opt,controlledMiss:1-opt,guaranteedMiss:gap,witnessThreshold:s3/l,initialTargetOverlap:s3};}
  report.rankControls++;
 }
 counts.archivedResetCompatibility=report;
}


 // §120: original coherent writer contains exact source association collectively, with omitted-factor reset lower bounds.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I2=id(2),I3=id(3),I27=id(27),E=(i,j)=>out(I3[i],I3[j]),times=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),
 adj=A=>A[0].map((_,j)=>A.map(r=>conj(r[j]))),mulR=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,v,k)=>add(s,mul(v,B[k][j])),C()))),
 tk=(a,b)=>a.flatMap(x=>b.map(y=>mul(x,y))),tens=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(v=>s.map(w=>mul(v,w))))),
 mv=(A,v)=>A.map(r=>r.reduce((s,x,j)=>add(s,mul(x,v[j])),C())),
 inner=(a,b)=>a.reduce((s,v,i)=>add(s,mul(conj(v),b[i])),C()),norm2=M=>M.flat().reduce((s,v)=>s+dot(v,v),0),tr=M=>M.reduce((s,r,i)=>add(s,r[i]),C()),
 z=I3[0],x=I3[1],u=I3[2],s3=1/Math.sqrt(3),s2=1/Math.sqrt(2),n1=[C(s2),C(s2),C()],Az=[[s2,s2,0],[-s2,s2,0],[0,0,1]].map(r=>r.map(v=>C(v))),n2=[C(s3),C(s3),C(s3)],
 Ax=[[s3,s3,s3],[-s3,(1+s3)/2,(s3-1)/2],[-s3,(s3-1)/2,(1+s3)/2]].map(r=>r.map(v=>C(v))),
 coeff=-Math.sqrt(12)/14,kap=eta=>(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,
 dec=n=>[Math.floor(n/9),Math.floor(n/3)%3,n%3],
 ix=(a)=>9*a[0]+3*a[1]+a[2],
 reduceV=(v,w,keep)=>I3.map((r,i)=>r.map((_,j)=>Array.from({length:27},(_,p)=>p).filter(p=>dec(p)[keep]===i).reduce((s,p)=>{let q=dec(p);q[keep]=j;return add(s,mul(v[p],conj(w[ix(q)])))},C()))),
 reduceOther=(v,w,drop)=>id(9).map((r,i)=>r.map((_,j)=>[0,1,2].reduce((s,k)=>{let a=[Math.floor(i/3),i%3],b=[Math.floor(j/3),j%3];a.splice(drop,0,k);b.splice(drop,0,k);return add(s,mul(v[ix(a)],conj(w[ix(b)])))},C()))),
 report={strengthCases:0,projectionControls:0,subsetControls:0,historyControls:0,stock:{}};
 for(let eta of [.125,.25,.5,.75,1]){
  let k=kap(eta),l=1-3*k,h=Math.sqrt(k),b=(Math.sqrt(3-8*k)-h)/3,
   V=I27.map((r,v)=>{let [i,j,p]=dec(v);return I3[0].map((_,d)=>C(h*+(i===d&&j===p)+b*+(i===j&&p===d)))}),
   psi=adj(V).map(r=>r.map(conj)),Pi=mulR(V,adj(V)),a=psi[1],c=psi[2],
   coeffs=[3*h*h+2*h*b,2*h*b,l],Dideal=[];
  nearM(mulR(adj(V),V),I3,'original intact writer isometry');
  nearM(mMul(Pi,Pi),Pi,'original full writer range projector');
  for(let i=0;i<3;i++){
   let Q=tens(id(9),E(i,i)),Cpi=mMul(mMul(Pi,Q),Pi),source=out(psi[i],psi[i]),
    extracted=mSc(mSub(Cpi,mSc(Pi,k)),1/l);
   nearM(Cpi,mAdd(mSc(Pi,k),mSc(source,l)),'source label exact compression of current pointer effect');
   nearM(extracted,source,'derived sharp source projector from two existing projectors');
   nearM(mMul(extracted,extracted),extracted,'extracted source effect is sharp on complete code');
   for(let j=0;j<3;j++)near(norm2(out(psi[j],mv(extracted,psi[j]))),+(j===i),'source projector recognizes old code label');
   report.projectionControls++;
  }
  for(let omit=0;omit<3;omit++){
   let cross=reduceV(a,c,omit),r=coeffs[omit],want=mSc(omit===1?E(2,1):E(1,2),r),
     A=reduceOther(a,a,omit),B=reduceOther(c,c,omit);
   nearM(cross,want,'original cross coherence retained in omitted factor');
   near(tr(mMul(A,B))[0],r*r,'any two accessible factors have nonorthogonal source reduced supports');
   test(r>0&&(r*r)>0,'proper subset imperfect source discrimination');
   for(let phase of [0,.17,Math.PI/2,Math.PI,5.1]){
    let w=C(Math.cos(phase),Math.sin(phase)),err=mul(C(coeff),add(w,C(-s3))),
     gap=mAdd(times(cross,err),times(dag(cross),conj(err)));
    near(norm2(gap),2*coeff*coeff*r*r*dot(add(w,C(-s3)),add(w,C(-s3))),'unchanged omitted marginal cannot reach pure anchor and unchanged encoded controls');
    near(Math.sqrt(norm2(gap)/2),Math.abs(coeff)*r*Math.hypot(...add(w,C(-s3))),'exact omitted marginal trace-distance obstruction');
    test(Math.sqrt(norm2(gap)/2)>=Math.abs(coeff)*r*(1-s3)-1e-12,'gauge-free reset lower bound');
   }
   Dideal.push(Math.abs(coeff)*r*(1-s3));report.subsetControls++;
  }
  // Source-defined control using full V-range source projectors; keeps old writer code, changes target only.
  let Px=out(a,a),Pu=out(c,c),Pz=out(psi[0],psi[0]),Qother=mSub(I27,mAdd(Pz,mAdd(Px,Pu))),U=mAdd(mAdd(tens(Pz,Az),mAdd(tens(Px,Ax),tens(Pu,I3))),tens(Qother,I3)),I81=id(81),
   ra=tk(a,n2),rb=tk(c,z);
  nearM(mMul(dag(U),U),I81,'full old record+pointer conditional reset isometry extends to unitary');
  // Actual archived P-controlled U first; then token-only S correction from the off-diagonal charge label.
  let oldBlocks=[Az,Ax,I3],oldPS=oldBlocks.map((m,i)=>tens(E(i,i),m)).reduce(mAdd),oldFull=tens(id(9),oldPS),
      tokenF=Array.from({length:9},(_,k)=>{let i=Math.floor(k/3),p=k%3;let M=i===p?I3:mMul(oldBlocks[i],dag(oldBlocks[p]));return tens(tens(out(id(9)[k],id(9)[k]),I3),M)}).reduce(mAdd);
  nearM(mMul(dag(tokenF),tokenF),I81,'token-charge controlled correction unitary');
  for(let d=0;d<3;d++){
   let before=tk(psi[d],[n1,n2,z][d]),post=mv(oldFull,before),final=mv(tokenF,post),want=tk(psi[d],z);
   for(let j=0;j<81;j++){near(final[j][0],want[j][0],'actual post-U token correction exact amplitude');near(final[j][1],want[j][1],'token correction preserves full raw phase and all original loss columns');}
  }
  // If access only one token index after actual old U, appropriate omitted two-coordinate
  // marginals change even on the actual raw diagonal terms, irrespective of relative source phases.
  let postA=mv(oldFull,tk(a,n2)),postB=mv(oldFull,tk(c,z)),finalA=tk(a,z),finalB=tk(c,z);
  let rho=(a,b,phase)=>mAdd(mAdd(mSc(out(a,a),9/14),mSc(out(b,b),5/14)),mAdd(times(out(a,b),sc(phase,coeff)),times(out(b,a),sc(conj(phase),coeff))));
  let rawPost=rho(postA,postB,C(1));
  const ix4=a=>27*a[0]+9*a[1]+3*a[2]+a[3];
  let reduceExcept=(rho,access)=>id(9).map((r,i)=>r.map((_,j)=>{let a=[Math.floor(i/3),i%3],b=[Math.floor(j/3),j%3];return [0,1,2].reduce((s,k)=>[0,1,2].reduce((t,q)=>{let x=a.slice(),y=b.slice();x.splice(access,0,k);y.splice(access,0,k);x.push(q);y.push(q);return add(t,rho[ix4(x)][ix4(y)])},s),C())}));
  // keep B=(token j,P) (access i) and B=(token i,P) (access j).
  let before0=reduceExcept(rawPost,0),before1=reduceExcept(rawPost,1),bound0=(9/14)*(h+b)*h*(1-Math.sqrt(2/3))+(5/14)*h*h*(1-Math.sqrt(2/3)),bound1=(9/14)*h*b*(1-Math.sqrt(2/3));
  for(let theta of [0,.17,Math.PI/2,Math.PI]){
   let tar=rho(finalA,finalB,C(Math.cos(theta),Math.sin(theta))),m0=reduceExcept(tar,0),m1=reduceExcept(tar,1);
   // B=(j,P), compare z,z to x,x. B=(i,P), compare z,x to x,z.
   near(m0[0][4][0]-before0[0][4][0],bound0,'omitting second token index prevents full settlement with first alone after archived U');
   near(m1[1][3][0]-before1[1][3][0],bound1,'omitting first token index prevents full settlement with second alone after archived U');
  }
  if(eta===.5)report.stockPost={singleCoordinateBounds:[bound0,bound1],bothTokenEnough:true};

  nearM(out(mv(U,ra),mv(U,ra)),out(tk(a,z),tk(a,z)),'full encoded source x controls original anchor transport');
  nearM(out(mv(U,rb),mv(U,rb)),out(tk(c,z),tk(c,z)),'source u already at anchor');
  nearM(mMul(mMul(U,out(ra,rb)),dag(U)),out(tk(a,z),tk(c,z)),'full existing joint source code preserves raw relative phase under proposed controlled settlement');
  for(let d=0;d<3;d++){let v=mv(U,tk(psi[d],[n1,n2,z][d])),want=tk(psi[d],z);for(let j=0;j<81;j++){near(v[j][0],want[j][0],'complete three-label code exact settlement');near(v[j][1],want[j][1],'complete code settlement retains phase');}}
  // Alternating binary sharp tests of existing Pi and Q_x alone: same support for every finite outcome string.
  for(let d of [1,2]){
   let alpha=k+l*+(d===1),Q=[[C(alpha),C(Math.sqrt(alpha*(1-alpha)))],[C(Math.sqrt(alpha*(1-alpha))),C(1-alpha)]],Pe=[[C(1),C()],[C(),C()]],
    ops=[Pe,mSub(I2,Pe),Q,mSub(I2,Q)],v=[C(1),C()];
   function recur(depth,lastO,state,prob){
    if(!depth)return;
    for(let choice=0;choice<4;choice++){
      let y=mv(ops[choice],state),p=dot(y[0],y[0])+dot(y[1],y[1]);
      let allowed=lastO===-1?(choice!==1):Math.floor(lastO/2)!==Math.floor(choice/2)||lastO===choice;
      test((p>1e-10)===allowed,'finite histories of Pi and Q_x have identical support across source labels');
      report.historyControls++;
      if(allowed){recur(depth-1,choice,y.map(v=>sc(v,1/Math.sqrt(p))),prob*p)}
    }
   }
   recur(5,-1,v,1);
  }
  if(eta===.5)report.stock={coeffs,gaugeFreeBounds:Dideal,compressedSourceX:[k+l,k],sourceCrossSquared:coeffs.map(v=>v*v)};
  report.strengthCases++;
 }
 counts.archivedCollectiveControl=report;
}


 // §121: exact original-projector direct rotation bridges the existing T,P and P,S interfaces conditionally.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 nearV=(a,b,msg)=>a.forEach((v,j)=>{near(v[0],b[j][0],msg);near(v[1],b[j][1],msg)}),
 I3=id(3),I9=id(9),I27=id(27),I81=id(81),E=(i,j)=>out(I3[i],I3[j]),
 adj=A=>A[0].map((_,j)=>A.map(r=>conj(r[j]))),mulR=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,v,k)=>add(s,mul(v,B[k][j])),C()))),
 tk=(a,b)=>a.flatMap(x=>b.map(y=>mul(x,y))),tens=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(v=>s.map(w=>mul(v,w))))),
 mv=(A,v)=>A.map(r=>r.reduce((s,x,j)=>add(s,mul(x,v[j])),C())),norm2=M=>M.flat().reduce((s,v)=>s+dot(v,v),0),
 z=I3[0],x=I3[1],u=I3[2],s2=1/Math.sqrt(2),s3=1/Math.sqrt(3),n1=[C(s2),C(s2),C()],n2=[C(s3),C(s3),C(s3)],
 Az=[[s2,s2,0],[-s2,s2,0],[0,0,1]].map(r=>r.map(v=>C(v))),
 Ax=[[s3,s3,s3],[-s3,(1+s3)/2,(s3-1)/2],[-s3,(s3-1)/2,(1+s3)/2]].map(r=>r.map(v=>C(v))),
 blocks=[Az,Ax,I3],oldPS=blocks.map((m,i)=>tens(E(i,i),m)).reduce(mAdd),U=tens(I9,oldPS),
 Zs=mSub(I3,mSc(E(0,0),2)),Z=tens(I27,Zs),rawRays=[n1,n2,z],
 scalar=Array.from({length:9},(_,i)=>C(i%4===0?s3:0)),A=tens(out(scalar,scalar),I3),
 kap=eta=>(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,
 dec=n=>[Math.floor(n/9),Math.floor(n/3)%3,n%3],
 report={strengthCases:0,fullColumnControls:0,stock:{}};
 nearM(mMul(mMul(Z,U),Z),dag(U),'original anchor phase sign conjugates actual forward receiver rotations to inverse on complete space');
 for(let eta of [.125,.25,.5,.75,1]){
  let k=kap(eta),h=Math.sqrt(k),b=(Math.sqrt(3-8*k)-h)/3,p=1-8*k/3,q=1-p,
   V=I27.map((r,v)=>{let [i,j,p]=dec(v);return I3[0].map((_,d)=>C(h*+(i===d&&j===p)+b*+(i===j&&p===d)))}),
   psi=adj(V).map(r=>r.map(conj)),Pi=mulR(V,adj(V)),B=mSc(mulR(A,V),1/Math.sqrt(p)),Ciso=mSc(mulR(mSub(I27,A),V),1/Math.sqrt(q)),
   Sp=mAdd(A,mulR(Ciso,adj(Ciso))),metric=mSub(I27,mMul(mSub(Pi,A),mSub(Pi,A))),
   sqrtInv=mAdd(I27,mSc(Sp,1/Math.sqrt(p)-1)),inter=mAdd(mMul(A,Pi),mMul(mSub(I27,A),mSub(I27,Pi))),W=mMul(inter,sqrtInv),
   JPi=mSub(I27,mSc(Pi,2)),JA=mSub(I27,mSc(A,2));
  nearM(mulR(adj(V),V),I3,'intact writer isometry original');
  nearM(mulR(adj(B),B),I3,'derived scalar component isometry');nearM(mulR(adj(Ciso),Ciso),I3,'derived traceless component isometry');
  nearM(mulR(adj(B),Ciso),mSc(I3,0),'old orthogonal scalar and non-scalar encodings');
  nearM(mulR(V,adj(V)),Pi,'old intact Pi');nearM(mulR(B,adj(B)),A,'B spans existing scalar record');
  nearM(mMul(Sp,Sp),Sp,'derived six-dimensional common sector projector');
  nearM(metric,mSub(I27,mSc(Sp,q)),'exact positive metric for original Kato direct rotation formula');
  nearM(mMul(mMul(sqrtInv,metric),sqrtInv),I27,'closed-form positive inverse square root matches archived helper');
  nearM(mMul(dag(W),W),I27,'old direct rotation full-space unitary');
  nearM(mulR(W,V),B,'full Kato rotation takes intact source to scalar record without source phase');
  nearM(mMul(mMul(W,Pi),dag(W)),A,'intertwines original rank-three projections');
  nearM(mMul(mMul(JPi,W),JPi),dag(W),'same original range sign returns inverse direct rotation');
  nearM(mMul(mMul(JA,W),JA),dag(W),'same original scalar-sector sign returns inverse direct rotation');
  nearM(mMul(mMul(JA,JPi),I27),mMul(W,W),'two original reflections give the double-angle rotation');
  let Wp=tens(W,I3),G=mMul(mMul(dag(Wp),U),Wp),post=mMul(G,dag(U)),JR=tens(JPi,I3),forwardOnly=mMul(mMul(mMul(mMul(mMul(mMul(JR,Wp),JR),U),Wp),Z),mMul(U,Z));
  nearM(forwardOnly,post,'inverse-free circuit identity with old forward operations and coherent signs');
  const tkF=Array.from({length:9},(_,n)=>{let i=Math.floor(n/3),j=n%3,M=i===j?I3:mMul(blocks[i],dag(blocks[j]));return tens(tens(out(I9[n],I9[n]),I3),M)}).reduce(mAdd);
  nearM(mMul(dag(tkF),tkF),I81,'previous conditional direct token-to-target completion unitary');
  let wrongOrder=mMul(mMul(dag(Wp),U),mMul(Wp,U));
  let mismatch=0,w1=0,w2=0,w3=0;
  for(let d=0;d<3;d++){
   let before=tk(psi[d],rawRays[d]),want=tk(psi[d],z),fullOld=mv(U,before),mid=mv(Wp,before);
   nearV(mid,tk(tk(scalar,I3[d]),rawRays[d]),'previously hidden source label reappears on existing pointer while scalar token derived');
   nearV(mv(G,before),want,'conditional substitute before old rotation exactly settles all source labels');
   nearV(mv(post,fullOld),want,'only existing two interfaces route corrects after actual old rotation');
   nearV(mv(post,fullOld),mv(tkF,fullOld),'route equals direct token-to-target correction on original occupied input');
   nearV(mv(forwardOnly,fullOld),want,'inverse-free route exact on same occupied source');
   mismatch+=norm2(out(mv(U,before).map((v,i)=>add(v,sc(want[i],-1))),[C(1)]));
   w1+=norm2(out(mv(G,fullOld).map((v,i)=>add(v,sc(want[i],-1))),[C(1)]));
   w2+=norm2(out(mv(wrongOrder,fullOld).map((v,i)=>add(v,sc(want[i],-1))),[C(1)]));
   w3+=norm2(out(mv(mMul(U,Wp),before).map((v,i)=>add(v,sc(want[i],-1))),[C(1)]));
   report.fullColumnControls++;
  }
  test(mismatch>1e-7,'actual old U alone not full anchor settlement');
  test(w1>1e-7,'after actual U omitting its inverse does not implement correction');
  test(w2>1e-7,'substituting forward U for its inverse not valid alone');
  test(w3>1e-7,'omitting original encoding restoration fails full code retention');
  let off=norm2(mSub(post,tkF));test(off>1e-6,'equality on physical source code not same full-space gate');
  if(eta===.5){
   near(p,8/9,'actual scalar overlap');near(q,1/9,'actual complement overlap');
   report.stock={p,q,theta:Math.acos(Math.sqrt(p)),offCodeSquaredDifference:off,oldOnlyErrorSquared:mismatch,omitUndoErrorSquared:w1,replaceUndoErrorSquared:w2,omitReencodeErrorSquared:w3};
  }
  report.strengthCases++;
 }
 counts.archivedRangeMediatedControl=report;
}


// §122: source-overlap matched projector phases perform conditional coherent range mediation,
// without an independent phase sign or a separate choice of numerical angle.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 nearV=(a,b,msg)=>a.forEach((v,j)=>{near(v[0],b[j][0],msg);near(v[1],b[j][1],msg)}),
 I3=id(3),I9=id(9),I27=id(27),E=(i,j)=>out(I3[i],I3[j]),times=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),
 adj=A=>A[0].map((_,j)=>A.map(r=>conj(r[j]))),mulR=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,v,k)=>add(s,mul(v,B[k][j])),C()))),
 tk=(a,b)=>a.flatMap(x=>b.map(y=>mul(x,y))),tens=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(v=>s.map(w=>mul(v,w))))),
 mv=(A,v)=>A.map(r=>r.reduce((s,x,j)=>add(s,mul(x,v[j])),C())),norm2=M=>M.flat().reduce((s,v)=>s+dot(v,v),0),
 z=I3[0],s2=1/Math.sqrt(2),s3=1/Math.sqrt(3),n1=[C(s2),C(s2),C()],n2=[C(s3),C(s3),C(s3)],
 Az=[[s2,s2,0],[-s2,s2,0],[0,0,1]].map(r=>r.map(v=>C(v))),
 Ax=[[s3,s3,s3],[-s3,(1+s3)/2,(s3-1)/2],[-s3,(s3-1)/2,(1+s3)/2]].map(r=>r.map(v=>C(v))),
 blocks=[Az,Ax,I3],oldPS=blocks.map((m,i)=>tens(E(i,i),m)).reduce(mAdd),U=tens(I9,oldPS),
 Z=tens(I27,mSub(I3,mSc(E(0,0),2))),rawRays=[n1,n2,z],
 scalar=Array.from({length:9},(_,i)=>C(i%4===0?s3:0)),A=tens(out(scalar,scalar),I3),
 kap=eta=>(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,
 phase=(P,w)=>mAdd(I27,times(P,add(w,C(-1)))),
 dec=n=>[Math.floor(n/9),Math.floor(n/3)%3,n%3],
 report={strengthCases:0,phasePairControls:0,sourceColumnControls:0,wrongRootControls:0,stock:{}};
 for(let eta of [.125,.25,.5,.75,1]){
  let k=kap(eta),h=Math.sqrt(k),b=(Math.sqrt(3-8*k)-h)/3,p=1-8*k/3,q=1-p,
   V=I27.map((r,v)=>{let [i,j,p]=dec(v);return I3[0].map((_,d)=>C(h*+(i===d&&j===p)+b*+(i===j&&p===d)))}),
   psi=adj(V).map(r=>r.map(conj)),Pi=mulR(V,adj(V)),B=mSc(mulR(A,V),1/Math.sqrt(p)),Ci=mSc(mulR(mSub(I27,A),V),1/Math.sqrt(q)),
   zr=1-1/(2*p),zi=Math.sqrt(1-zr*zr),roots=[C(zr,zi),C(zr,-zi)],
   Ls=roots.map(w=>mMul(phase(Pi,w),phase(A,w))),alphas=roots.map(w=>sc(add(w,C(-1)),Math.sqrt(p)));
  for(let i=0;i<2;i++){
   let w=roots[i],alpha=alphas[i],L=Ls[i],m=add(sc(w,p),C(q));
   near(dot(w,w),1,'derived phase unit modulus');
   nearV([add(add(sc(mul(w,w),p),sc(w,1-2*p)),C(p))],[C()],'exact phase polynomial');
   nearV([add(C(1),mul(add(w,C(-1)),m))],[C()],'non-scalar sector cancellation');
   near(m[0],.5,'unique real part condition for second unit phase');
   near(dot(alpha,alpha),1,'common source-independent output phase');
   nearM(mMul(dag(L),L),I27,'two coherent phases full unitary');
   nearM(mulR(L,V),times(B,alpha),'exact complete source exposure');
   nearM(mulR(dag(L),B),times(V,conj(alpha)),'exact complete source restoration');
   nearM(mMul(mMul(L,Pi),dag(L)),A,'range association exactly transported');
   near(norm2(mulR(adj(Ci),mulR(phase(A,w),V))),3*q,'one scalar-sector phase leaves discarded component norm unchanged');
   near(norm2(mulR(adj(Ci),mulR(phase(Pi,w),V))),3*q,'one intact-range phase leaves discarded component norm unchanged');
   near(norm2(mulR(adj(Ci),mulR(mMul(phase(A,w),phase(Pi,w)),V))),3*q,'reverse order cannot give exact transport');
   let mixed=mMul(phase(Pi,roots[1-i]),phase(A,w));
   test(norm2(mulR(adj(Ci),mulR(mixed,V)))>1e-12,'opposite phase roots in a single two-phase transport fail');
   report.wrongRootControls++;
   for(let j=0;j<2;j++){
    let phaseOverall=mul(alpha,conj(alphas[j])),Lp=tens(L,I3),back=tens(dag(Ls[j]),I3);
    for(let d=0;d<3;d++){
     let input=tk(psi[d],rawRays[d]),wanted=tk(psi[d],z).map(v=>mul(v,phaseOverall)),old=mv(U,input);
     nearV(mv(back,mv(U,mv(Lp,input))),wanted,'both independent phase roots realize same conditional whole-source closure');
     nearV(mv(back,mv(U,mv(Lp,mv(Z,mv(U,mv(Z,old)))))),wanted,'same conditional post-U closure with old anchor sign inversion');
     report.sourceColumnControls++;
    }
    report.phasePairControls++;
   }
  }
  // Any first phase a requires |1-1/(p*a+q)|=1.  Its two solutions are exactly roots above.
  for(let j=0;j<64;j++){
   let a=C(Math.cos(j*Math.PI/32),Math.sin(j*Math.PI/32)),m=add(sc(a,p),C(q));
   near(2*m[0]-1,2*p*(a[0]-zr),'phase compatibility condition from existing overlap only');
   if(dot(m,m)>1e-12){
    let b=add(C(1),sc(conj(m),-1/dot(m,m)));
    near(dot(b,b)-1,(1-2*m[0])/dot(m,m),'second unit modulus iff first phase satisfies overlap equation');
   }
  }
  if(eta===.5){
   near(zr,7/16,'stock root real');near(zi,3*Math.sqrt(23)/16,'stock root imaginary');
   report.stock={p,phaseRoots:roots,alpha:alphas};
  }
  report.strengthCases++;
 }
 counts.archivedMatchedProjectorPhases=report;
}


// §123: original fixed quarter-phase pair improves the actual one-receiver-call
// full-code anchor overlap, but one or two old receiver calls cannot settle exactly.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 nearV=(a,b,msg)=>a.forEach((v,j)=>{near(v[0],b[j][0],msg);near(v[1],b[j][1],msg)}),
 I3=id(3),I9=id(9),I27=id(27),E=(i,j)=>out(I3[i],I3[j]),times=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),
 adj=A=>A[0].map((_,j)=>A.map(r=>conj(r[j]))),mulR=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,v,k)=>add(s,mul(v,B[k][j])),C()))),
 tk=(a,b)=>a.flatMap(x=>b.map(y=>mul(x,y))),tens=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(v=>s.map(w=>mul(v,w))))),
 mv=(A,v)=>A.map(r=>r.reduce((s,x,j)=>add(s,mul(x,v[j])),C())),norm=v=>v.reduce((s,x)=>s+dot(x,x),0),
 inner=(a,b)=>a.reduce((s,x,j)=>add(s,mul(conj(x),b[j])),C()),norm2=M=>M.flat().reduce((s,v)=>s+dot(v,v),0),
 z=I3[0],s2=1/Math.sqrt(2),s3=1/Math.sqrt(3),n1=[C(s2),C(s2),C()],n2=[C(s3),C(s3),C(s3)],
 Az=[[s2,s2,0],[-s2,s2,0],[0,0,1]].map(r=>r.map(v=>C(v))),
 Ax=[[s3,s3,s3],[-s3,(1+s3)/2,(s3-1)/2],[-s3,(s3-1)/2,(1+s3)/2]].map(r=>r.map(v=>C(v))),
 blocks=[Az,Ax,I3],oldPS=blocks.map((m,i)=>tens(E(i,i),m)).reduce(mAdd),U=tens(I9,oldPS),
 Z=tens(I27,mSub(I3,mSc(E(0,0),2))),rawRays=[n1,n2,z],
 scalar=Array.from({length:9},(_,i)=>C(i%4===0?s3:0)),A=tens(out(scalar,scalar),I3),
 kap=eta=>(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,
 phase=(P,w)=>mAdd(I27,times(P,add(w,C(-1)))),
 dec=n=>[Math.floor(n/9),Math.floor(n/3)%3,n%3],ix=(i,j,p)=>9*i+3*j+p,
 plus=(a,b)=>a.map((v,i)=>add(v,b[i])),minus=(a,b)=>a.map((v,i)=>add(v,sc(b[i],-1))),
 subspaceRead=(v,d)=>I3.map((_,j)=>d.reduce((s,x,k)=>add(s,mul(conj(x),v[k*3+j])),C())),
 anchor=v=>v.filter((_,i)=>i%3===0).reduce((s,x)=>s+dot(x,x),0),
 report={strengthCases:0,oneCallControls:0,intertwinerControls:0,orientationControls:0,stock:{}};
 nearM(mMul(mMul(Z,U),Z),dag(U),'old anchor reverses receiver orientation');
 for(let eta of [.125,.25,.5,.75,1]){
  let k=kap(eta),h=Math.sqrt(k),b=(Math.sqrt(3-8*k)-h)/3,p=1-8*k/3,q=1-p,
   V=I27.map((r,v)=>{let [i,j,p]=dec(v);return I3[0].map((_,d)=>C(h*+(i===d&&j===p)+b*+(i===j&&p===d)))}),
   psi=adj(V).map(r=>r.map(conj)),Pi=mulR(V,adj(V)),B=mSc(mulR(A,V),1/Math.sqrt(p)),Ci=mSc(mulR(mSub(I27,A),V),1/Math.sqrt(q)),
   Bv=adj(B).map(r=>r.map(conj)),Cv=adj(Ci).map(r=>r.map(conj)),
   wanted=psi.map(v=>tk(v,z)),input=psi.map((v,d)=>tk(v,rawRays[d])),
   hit=(a,b)=>dot(inner(a,b),inner(a,b));
  near(k/q,3/8,'source offdiagonal intensity per wrong pointer coordinate');
  let table=[];
  for(let root of [C(1),C(0,1),C(-1),C(0,-1)]){
   let L=mMul(phase(Pi,root),phase(A,root)),Lp=tens(L,I3),back=dag(Lp),leak=q*(1-2*p*(1-root[0]))**2,w=3*leak/8;
   let marg=[],joint=[],ampl=[];
   for(let d=0;d<3;d++){
    let first=mv(Lp,input[d]),result=mv(back,mv(U,first)),
      c=inner(Cv[d],mv(L,psi[d])),
      expectedAnchor=1-w*[5/6,1,7/6][d],
      expectedAmp=1-w*[2-Math.sqrt(2/3)-s2,2-Math.sqrt(2/3)-s3,2-s2-s3][d];
    near(dot(c,c),leak,'exact deviation of equal two-pulse sequence from scalar range');
    near(anchor(result),expectedAnchor,'one-call exact S anchor probability');
    nearV([inner(wanted[d],result)],[C(expectedAmp)],'one-call exact returned old code and anchor amplitude');
    near(norm(result),1,'coherent whole-source norm remains one');
    for(let j=0;j<3;j++)if(j!==d)nearV([inner(wanted[j],result)],[C()],'no incorrect returned source labels');
    marg.push(anchor(result));joint.push(hit(wanted[d],result));ampl.push(expectedAmp);
    report.oneCallControls++;
   }
   const weighted=v=>9/14*v[1]+5/14*v[2],jointRaw=weighted(joint),anchorRaw=weighted(marg);
   near(anchorRaw,1-89*leak/224,'old raw x/u mixture exact anchor weight');
   table.push({phase:root,leak,anchorRaw,jointRaw,crossAmplitude:ampl[1]*ampl[2]});
  }
  // Difference witnesses in the joint orthogonal complement of BOTH old ranges.
  // Each witness has only two equal-amplitude wrong-pointer coordinates in one old source label sector.
  for(let d of [1,2]){
   let wrong=[0,1,2].filter(j=>j!==d),w=I27[0].map((_,i)=>C(i===ix(d,wrong[0],wrong[0])?s2:i===ix(d,wrong[1],wrong[1])?-s2:0));
   near(norm(w),1,'old dark coordinate-difference witness normalized');
   near(norm(mv(A,w)),0,'dark witness orthogonal scalar range');near(norm(mv(Pi,w)),0,'dark witness orthogonal intact range');
   for(let root of [C(1),C(0,1),C(-1),C(0,-1)]){
    nearV(mv(phase(A,root),w),w,'all fixed scalar phases leave dark witness unchanged');
    nearV(mv(phase(Pi,root),w),w,'all fixed intact phases leave dark witness unchanged');
   }
   for(let sigma of [1,-1]){
    let bb= sigma===1?blocks:blocks.map(dag),us=sigma===1?U:dag(U),
      f=minus(mv(bb[wrong[0]],rawRays[d]),mv(bb[wrong[1]],rawRays[d])),
      fB=subspaceRead(mv(us,tk(Bv[d],rawRays[d])),w),
      fC=subspaceRead(mv(us,tk(Cv[d],rawRays[d])),w),factor=h/Math.sqrt(2*q);
    nearV(fB,[C(),C(),C()],'scalar sector carries no wrong-coordinate difference');
    nearV(fC,f.map(v=>sc(v,factor)),'first receiver call creates exact dark witness coefficient');
    for(let tau of [1,-1]){
     let ub=tau===1?dag(U):U,invb=tau===1?blocks.map(dag):blocks,
      g=minus(mv(invb[wrong[0]],z),mv(invb[wrong[1]],z)),
      gB=subspaceRead(mv(ub,tk(Bv[d],z)),w),
      gC=subspaceRead(mv(ub,tk(Cv[d],z)),w);
     nearV(gB,[C(),C(),C()],'inverse last call scalar sector has zero witness');
     nearV(gC,g.map(v=>sc(v,factor)),'inverse last receiver call exact dark witness coefficient');
     let det=mul(f[0],g[1]);det=add(det,sc(mul(f[1],g[0]),-1));
     if(d===2&&sigma===tau){near(det[0],2*sigma*(s2-s3)**2,'same orientations incompatible dark witness on u source');test(Math.abs(det[0])>1e-4,'same orientations cannot cancel without exact scalar exposure');report.orientationControls++;}
     if(d===1&&sigma===-tau){near(det[0],-2*s3*(1-s2),'opposite orientations incompatible dark witness on x source');test(Math.abs(det[0])>1e-4,'opposite orientations cannot cancel without exact scalar exposure');report.orientationControls++;}
     // Intervening arbitrary complex phases cannot alter projection on dark witness.
     let y=mv(us,tk(Cv[d],rawRays[d])),mid=tens(mMul(phase(Pi,C(0,1)),phase(A,C(-1))),I3);
     nearV(subspaceRead(mv(mid,y),w),subspaceRead(y,w),'intervening range phases leave exact target-valued dark witness unchanged');
     report.intertwinerControls++;
    }
   }
  }
  if(eta===.5){
   near(table[0].anchorRaw,1927/2016,'unchanged one-call original anchor');
   near(table[1].leak,49/729,'exact stock quarter phase residual');
   near(table[1].anchorRaw,1-89*49/(224*729),'quarter phase anchor exact stock');
   near(table[1].anchorRaw,table[3].anchorRaw,'both quarter roots same anchor');
   test(table[1].jointRaw>table[0].jointRaw,'actual original full-code target improves using old fixed phase type');
   report.stock=table;
  }
  report.strengthCases++;
 }
 counts.archivedTwoCallDarkWitness=report;
}


// §124: complete three-receiver-call obstruction via two dark witnesses per original label,
// plus exact modular minors at the historical PR367 split prime.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearV=(a,b,msg)=>a.forEach((v,j)=>{near(v[0],b[j][0],msg);near(v[1],b[j][1],msg)}),
 I3=id(3),I9=id(9),I27=id(27),E=(i,j)=>out(I3[i],I3[j]),times=(A,z)=>A.map(r=>r.map(v=>mul(v,z))),
 adj=A=>A[0].map((_,j)=>A.map(r=>conj(r[j]))),mulR=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,v,k)=>add(s,mul(v,B[k][j])),C()))),
 tk=(a,b)=>a.flatMap(x=>b.map(y=>mul(x,y))),tens=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(v=>s.map(w=>mul(v,w))))),
 mv=(A,v)=>A.map(r=>r.reduce((s,x,j)=>add(s,mul(x,v[j])),C())),norm=v=>v.reduce((s,x)=>s+dot(x,x),0),
 inner=(a,b)=>a.reduce((s,x,j)=>add(s,mul(conj(x),b[j])),C()),vecScale=(a,c)=>a.map(v=>mul(v,c)),plus=(a,b)=>a.map((v,i)=>add(v,b[i])),
 z=I3[0],s2=1/Math.sqrt(2),s3=1/Math.sqrt(3),n1=[C(s2),C(s2),C()],n2=[C(s3),C(s3),C(s3)],
 Az=[[s2,s2,0],[-s2,s2,0],[0,0,1]].map(r=>r.map(v=>C(v))),
 Ax=[[s3,s3,s3],[-s3,(1+s3)/2,(s3-1)/2],[-s3,(s3-1)/2,(1+s3)/2]].map(r=>r.map(v=>C(v))),
 blocks=[Az,Ax,I3],oldPS=blocks.map((m,i)=>tens(E(i,i),m)).reduce(mAdd),U=tens(I9,oldPS),rawRays=[n1,n2,z],
 pow=(M,e)=>e===0?I3:e===1?M:e===-1?dag(M):e===2?mMul(M,M):mMul(dag(M),dag(M)),
 W=(w,e)=>blocks.map((m,i)=>mSc(pow(m,e),w[i])).reduce(mAdd),
 scalar=Array.from({length:9},(_,i)=>C(i%4===0?s3:0)),A=tens(out(scalar,scalar),I3),
 kap=eta=>(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,
 phase=(P,w)=>mAdd(I27,times(P,add(w,C(-1)))),
 dec=n=>[Math.floor(n/9),Math.floor(n/3)%3,n%3],ix=(i,j,p)=>9*i+3*j+p,
 read=(v,d)=>I3.map((_,j)=>d.reduce((s,x,k)=>add(s,mul(conj(x),v[k*3+j])),C())),
 report={strengthCases:0,fullVectorControls:0,exactDependencies:0,modularMinors:[]};
 for(let eta of [.125,.25,.5,.75,1]){
  let k=kap(eta),h=Math.sqrt(k),b=(Math.sqrt(3-8*k)-h)/3,p=1-8*k/3,q=1-p,
   V=I27.map((r,v)=>{let [i,j,p]=dec(v);return I3[0].map((_,d)=>C(h*+(i===d&&j===p)+b*+(i===j&&p===d)))}),
   psi=adj(V).map(r=>r.map(conj)),Pi=mulR(V,adj(V)),B=mSc(mulR(A,V),1/Math.sqrt(p)),Ci=mSc(mulR(mSub(I27,A),V),1/Math.sqrt(q)),
   Bv=adj(B).map(r=>r.map(conj)),Cv=adj(Ci).map(r=>r.map(conj));
  for(let d of [1,2]){
   let wrong=[0,1,2].filter(j=>j!==d),D1=I27[0].map((_,i)=>C(i===ix(d,wrong[0],wrong[0])?s2:i===ix(d,wrong[1],wrong[1])?-s2:0)),
    cDiag=Cv[d].map((v,i)=>dec(i)[2]===d?v:C()),cOff=Cv[d].map((v,i)=>dec(i)[2]!==d?v:C()),
    D2=cDiag.map((v,i)=>add(sc(v,3),sc(cOff[i],-1))),weights=[[0,1,2].map(i=>i===wrong[0]?1:i===wrong[1]?-1:0),[0,1,2].map(i=>i===d?2:-1)],
    factors=[h/Math.sqrt(2*q),3/8],Ds=[D1,D2];
   near(norm(cDiag),1/4,'original C correct-pointer population');near(norm(cOff),3/4,'original C wrong-pointer population');
   near(norm(D1),1,'first dark witness normalized');near(norm(D2),3,'second dark witness squared norm');
   nearV([inner(D1,D2)],[C()],'independent old dark witnesses');
   for(let dvec of Ds){near(norm(mv(A,dvec)),0,'dark witness in scalar null');near(norm(mv(Pi,dvec)),0,'dark witness in intact null');}
   for(let sigma of [1,-1]){
    let Us=sigma===1?U:dag(U),Md=W([0,1,2].map(i=>i===d?1/4:3/8),sigma);
    for(let ray of I3){
     nearV(read(mv(Us,tk(Bv[d],ray)),Bv[d]),mv(pow(blocks[d],sigma),ray),'scalar compressed receiver');
     nearV(read(mv(Us,tk(Cv[d],ray)),Cv[d]),mv(Md,ray),'non-scalar compressed receiver');
     nearV(read(mv(Us,tk(Cv[d],ray)),Bv[d]),[C(),C(),C()],'cross compressed B-C receiver zero');
     nearV(read(mv(Us,tk(Bv[d],ray)),Cv[d]),[C(),C(),C()],'cross compressed C-B receiver zero');
     for(let k=0;k<2;k++){
      nearV(read(mv(Us,tk(Bv[d],ray)),Ds[k]),[C(),C(),C()],'B correction invisible to dark witnesses');
      nearV(read(mv(Us,tk(Cv[d],ray)),Ds[k]),mv(W(weights[k],sigma),ray).map(v=>sc(v,factors[k])),'dark weighted receiver exact on all target inputs');
     }
    }
    for(let tau of [1,-1]){
     let Ut=tau===1?U:dag(U),n=rawRays[d];
     for(let phase0 of [C(1),C(0,1),C(-1),C(0,-1)]){
      let F0=mMul(phase(Pi,phase0),phase(A,phase0)),v0=mv(F0,psi[d]),XX=inner(Bv[d],v0),YY=inner(Cv[d],v0);
      for(let phase1 of [C(1),C(0,1),C(-1),C(0,-1)]){
       let F1=mMul(phase(Pi,phase1),phase(A,conj(phase1))),ac=mul(XX,inner(Cv[d],mv(F1,Bv[d]))),bc=mul(YY,add(inner(Cv[d],mv(F1,Cv[d])),C(-1))),
        y=mv(Ut,mv(tens(F1,I3),mv(Us,tk(v0,n))));
       for(let k=0;k<2;k++){
        let w=weights[k],rhs=plus(plus(vecScale(mv(W(w,sigma+tau),n),YY),vecScale(mv(W(w,tau),mv(pow(blocks[d],sigma),n)),ac)),vecScale(mv(W(w,tau),mv(Md,n)),bc));
        nearV(read(y,Ds[k]),rhs.map(v=>sc(v,factors[k])),'exact two-receiver dark witness including all intermediate coherent source amplitude changes');report.fullVectorControls++;
       }
      }
     }
    }
   }
  }
  report.strengthCases++;
 }
 // Exact modular nonzero minor certificates. PR367 uses prime 1009 splitting sqrt(2), sqrt(3), i.
 const prime=1009,mod=x=>((x%prime)+prime)%prime,
 minv=x=>{let v=1,b=mod(x),e=prime-2;while(e){if(e&1)v=mod(v*b);b=mod(b*b);e>>=1}return v},
 rt=x=>Array.from({length:prime},(_,i)=>i).find(i=>mod(i*i)===x),
 s=minv(rt(2)),t=minv(rt(3)),half=minv(2),i3=[[1,0,0],[0,1,0],[0,0,1]],
 mU=[[[s,s,0],[mod(-s),s,0],[0,0,1]],[[t,t,t],[mod(-t),mod((1+t)*half),mod((t-1)*half)],[mod(-t),mod((t-1)*half),mod((1+t)*half)]],i3],
 mt=A=>A[0].map((_,j)=>A.map(r=>r[j])),mm=(A,B)=>A.map(r=>B[0].map((_,j)=>mod(r.reduce((z,v,k)=>z+v*B[k][j],0)))),
 ms=(A,s)=>A.map(r=>r.map(x=>mod(x*s))),ma=(A,B)=>A.map((r,i)=>r.map((v,j)=>mod(v+B[i][j]))),
 mV=(A,v)=>mm(A,v.map(x=>[x])).map(r=>r[0]),mp=(A,e)=>e===0?i3:e===1?A:e===-1?mt(A):e===2?mm(A,A):mm(mt(A),mt(A)),
 mS=(w,e)=>mU.map((A,i)=>ms(mp(A,e),w[i])).reduce(ma);
 near(mod(2*s*s),1,'exact residue inverse sqrt two');near(mod(3*t*t),1,'exact residue inverse sqrt three');
 for(let A of mU)mm(mt(A),A).forEach((r,i)=>r.forEach((v,j)=>near(v,+(i===j),'modular original receiver orthogonal')));
 for(let sigma of [1,-1])for(let tau of [1,-1])for(let upsilon of [1,-1]){
  let rows=[],realRows=[];
  for(let d of [1,2]){
   let n=d===1?[t,t,t]:[1,0,0],wrong=[0,1,2].filter(i=>i!==d),weights=[[0,1,2].map(i=>i===wrong[0]?1:i===wrong[1]?-1:0),[0,1,2].map(i=>i===d?2:-1)],
    Md=mS([0,1,2].map(i=>i===d?minv(4):mod(3*minv(8))),sigma),MR=W([0,1,2].map(i=>i===d?1/4:3/8),sigma),nr=rawRays[d];
   for(let w of weights){
    let v0=mV(mS(w,sigma+tau),n),v1=mV(mm(mS(w,tau),mp(mU[d],sigma)),n),v2=mV(mm(mS(w,tau),Md),n),v3=mV(mS(w,-upsilon),[1,0,0]).map(x=>mod(-x)),
     a0=mv(W(w,sigma+tau),nr),a1=mv(W(w,tau),mv(pow(blocks[d],sigma),nr)),a2=mv(W(w,tau),mv(MR,nr)),a3=mv(W(w,-upsilon),z).map(v=>sc(v,-1));
    for(let j=0;j<3;j++){
     rows.push([v0[j],v1[j],v2[j],d===1?v3[j]:0,d===2?v3[j]:0]);
     realRows.push([a0[j][0],a1[j][0],a2[j][0],d===1?a3[j][0]:0,d===2?a3[j][0]:0]);
    }
   }
  }
  let cancel=sigma+tau===0,dependency=sigma===1&&tau===-upsilon;
  if(cancel){for(let i=0;i<rows.length;i++){near(rows[i][0],0,'exact cancellation of Y column');near(realRows[i][0],0,'actual cancellation Y column');}report.exactDependencies++;}
  if(dependency){for(let i=0;i<rows.length;i++){near(mod(rows[i][1]+rows[i][3]+rows[i][4]),0,'exact modular alpha-gamma dependence');near(realRows[i][1]+realRows[i][3]+realRows[i][4],0,'actual alpha-gamma dependence');}report.exactDependencies++;}
  let cols=[0,1,2,3,4].filter(j=>!(cancel&&j===0)&&!(dependency&&j===1));
  // Exhibit a nonzero original minor, including its original row indices.
  let a=rows.map(r=>cols.map(j=>r[j])),indices=rows.map((_,i)=>i),det=1;
  for(let j=0;j<cols.length;j++){
   let k=a.findIndex((r,i)=>i>=j&&r[j]!==0);test(k>=0,'exact full column independence after exact dependencies removed');
   if(k!==j){[a[j],a[k]]=[a[k],a[j]];[indices[j],indices[k]]=[indices[k],indices[j]];det=mod(-det);}
   let pivot=a[j][j];det=mod(det*pivot);a[j]=a[j].map(x=>mod(x*minv(pivot)));
   for(let k=j+1;k<a.length;k++){let b=a[k][j];a[k]=a[k].map((x,i)=>mod(x-b*a[j][i]));}
  }
  let selected=indices.slice(0,cols.length).sort((a,b)=>a-b),mtx=selected.map(i=>cols.map(j=>rows[i][j]));
  // Direct determinant expansion on the certificate minor.
  function determinant(A){if(A.length===1)return A[0][0];return mod(A[0].reduce((sum,v,j)=>sum+(j%2?-1:1)*v*determinant(A.slice(1).map(r=>r.filter((_,k)=>k!==j))),0))}
  let witness=determinant(mtx);test(witness!==0,'nonzero exact original minor');
  report.modularMinors.push({orientations:[sigma,tau,upsilon],columns:cols,rows:selected,determinant:witness});
 }

 // Exact one-receiver adverse regression: enumerate reduced alternating outward words,
 // with common Gaussian-integer numerator and denominator increased by each Pi pulse.
 const gi=(a,b=0n)=>[BigInt(a),BigInt(b)],gadd=(a,b)=>[a[0]+b[0],a[1]+b[1]],
 gmul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],
 gscale=(a,b)=>[a[0]*b,a[1]*b],gnorm=a=>a[0]*a[0]+a[1]*a[1],
 ph=[gi(1),gi(0,1),gi(-1),gi(0,-1)];
 let bestN=1n,bestD=9n,bestWords=[''],enumerated=0,recordWord;
 function walk(word,f,g,den){
  if(word.length%2===0){
   enumerated++;
   let rn=gnorm(g),rd=9n*den*den;
   if(rn*bestD<bestN*rd){bestN=rn;bestD=rd;bestWords=[word];}
   else if(rn*bestD===bestN*rd&&word.length)bestWords.push(word);
   if(word==='2123113212')recordWord={f:f.map(String),g:g.map(String),den:String(den)};
  }
  if(word.length===10)return;
  for(let k of [1,2,3]){
   if(word.length%2===0)walk(word+k,gmul(ph[k],f),g,den);
   else{
    let delta=gmul(gadd(ph[k],gi(-1)),gadd(gscale(f,8n),g));
    walk(word+k,gadd(gscale(f,9n),delta),gadd(gscale(g,9n),delta),9n*den);
   }
  }
 }
 walk('',gi(1),gi(1),1n);
 near(enumerated,66430,'exact count all reduced alternating words through ten pulses');
 test(bestN*31381059609n===49n*bestD,'minimum exact residual for bounded outward word enumeration');
 test(bestWords.length===2&&bestWords.includes('2123113212'),'two conjugate minimizing words');
 test(JSON.stringify(recordWord)===JSON.stringify({f:['3483','62534'],g:['0','-7'],den:'59049'}),'exact Gaussian-coordinate certificate');
 let k=1/24,p=8/9,q=1/9,h=Math.sqrt(k),b=(Math.sqrt(3-8*k)-h)/3,
 V=I27.map((r,v)=>{let [i,j,p]=dec(v);return I3[0].map((_,d)=>C(h*+(i===d&&j===p)+b*+(i===j&&p===d)))}),
 Pi=mulR(V,adj(V)),psi=adj(V).map(r=>r.map(conj)),Ci=mSc(mulR(mSub(I27,A),V),1/Math.sqrt(q)),Cv=adj(Ci).map(r=>r.map(conj)),L=I27;
 for(let [j,c] of '2123113212'.split('').entries())L=mMul(phase(j%2===0?A:Pi,ph[+c].map(Number)),L);
 let r=49/31381059609,w=3*r/8,lp=tens(L,I3),back=dag(lp),g=[],err=[];
 for(let d=0;d<3;d++){
  let actual=mv(back,mv(U,mv(lp,tk(psi[d],rawRays[d])))),wanted=tk(psi[d],z),coeff=inner(wanted,actual),
   l=[2-Math.sqrt(2/3)-s2,2-Math.sqrt(2/3)-s3,2-s2-s3][d],e=norm(actual.map((v,j)=>add(v,sc(wanted[j],-1))));
  near(dot(inner(Cv[d],mv(L,psi[d])),inner(Cv[d],mv(L,psi[d]))),r,'exact residual of ten-pulse word matches full complex matrix');
  nearV([coeff],[C(1-w*l)],'high-accuracy but inexact full target amplitude');
  near(e,2*w*l,'strict nonzero source-column deviation');
  test(e>1e-10,'rounded near-perfect outcome not exact');
  g.push(coeff[0]);err.push(e);
 }
 report.nearPerfectControl={enumerated,bestWords,exactResidual:[String(bestN),String(bestD)],recordWord,jointRaw:(9*g[1]**2+5*g[2]**2)/14,sourceErrorSquared:err};

 counts.archivedThreeCallDarkWitness=report;
}


// §125: source-bound mirror of the old S event on its existing T,P Schmidt support.
// Exact commutant certificate at stock and joint two-branch contraction bound.
{
 const I=[[1,0,0],[0,1,0],[0,0,1]],s=1/Math.sqrt(2),t=1/Math.sqrt(3),Z=[1,0,0],n=[[s,s,0],[t,t,t],Z],
 U=[[[s,s,0],[-s,s,0],[0,0,1]],[[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]],I],
 tr=A=>A[0].map((_,j)=>A.map(r=>r[j])),
 mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((z,v,k)=>z+v*B[k][j],0))),
 mv=(A,v)=>mm(A,v.map(x=>[x])).map(r=>r[0]),dotR=(v,w)=>v.reduce((z,x,i)=>z+x*w[i],0),
 addR=(A,B)=>A.map((r,i)=>r.map((x,j)=>x+B[i][j])),scR=(A,k)=>A.map(r=>r.map(x=>x*k)),subR=(A,B)=>addR(A,scR(B,-1)),
 outer=v=>v.map(x=>v.map(y=>x*y)),norm2=A=>A.flat().reduce((z,x)=>z+x*x,0),
 det=A=>A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])-A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])+A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]),
 invR=A=>A[0].map((_,i)=>A.map((_,j)=>{let m=A.filter((_,k)=>k!==j).map(r=>r.filter((_,k)=>k!==i));return ((i+j)%2?-1:1)*(m[0][0]*m[1][1]-m[0][1]*m[1][0])/det(A)})),
 checkR=(A,B,msg)=>A.forEach((r,i)=>r.forEach((x,j)=>near(x,B[i][j],msg))),
 Q=[Z,n[0],n[1]],kap=eta=>(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,
 coords=[[[0,1,0],[-s/t,1,s/t],[0,0,1]],[[0,0,1],[-1,0,2*s],[0,-1,2*t]]],
 report={strengthCases:0,mirrorControls:0,commonCommutant:{},stock:{},nearAnchor:[]};
 function pair(d,w){
  let rays=U.map(A=>mv(A,n[d])),R=tr(rays),mass=I[0].map((_,i)=>i===d?1-2*w:w),
   T=rays.map((v,i)=>v.map(x=>x*Math.sqrt(mass[i]))),rho=mm(tr(T),T);
  return{rays,R,mass,T,rho};
 }
 for(let eta of [.125,.25,.5,.75,1]){
  let k=kap(eta),p=1-8*k/3,q=1-p;
  for(let kind of ['original','quarter','small']){
   let w=kind==='original'?k:kind==='quarter'?3/8*q*(1-2*p)**2:k/100,results=[];
   for(let d of [1,2]){
    let {rays,R,mass,T,rho}=pair(d,w),ix=d-1,Ti=invR(T);
    if(w>1e-8){near(det(rho),(1-2*w)*w*w/(d===1?9:6),'full Schmidt rank exact source determinant');}
    // Work from exact ray decomposition: mirror M=ab^T where a=T v, b=T^{-T}v.
    // Construct inverse vector from known original ray decomposition to avoid cancellation.
    let vals=[];
    for(let j=0;j<3;j++){
     let v=Q[j],qj=outer(v),pj=subR(I,qj),c=coords[ix][j],a=mv(T,v),b=c.map((x,k)=>x/Math.sqrt(mass[k])),
      B=a.map(x=>b.map(y=>x*y)),D=subR(I,B),m=dotR(a,a)*dotR(b,b),success=1/(m+Math.sqrt(Math.max(0,m*(m-1)))),
      K=addR(mm(tr(B),B),mm(tr(D),D)),pr=dotR(a,a);
     mv(R,c).forEach((x,k)=>near(x,v[k],'exact target ray decomposition into old receiver rays'));
     checkR(mm(B,T),mm(T,qj),'exact old target sharp branch mirrored on existing record amplitudes');
     checkR(mm(D,T),mm(T,pj),'exact complementary branch mirrored as well');
     checkR(mm(B,B),B,'unique source mirror idempotent');
     near(dotR(a,b),1,'source-bound mirror idempotent trace');
     // Obliquity and common success scale via two-dimensional rank-one reduction:
     // tr K=2m+1, tr K^2=4m^2-2m+1 and det K=m, eigenvalues 1,m±sqrt(m(m−1)).
     near(K.reduce((z,r,i)=>z+r[i],0)/(2*m+1),1,'complete mirror trace invariant');
     near(norm2(K)/(4*m*m-2*m+1),1,'complete mirror squared trace invariant');
     test(Math.abs(det(K)/m-1)<1e-6,'complete mirror determinant invariant (oblique numerical conditioning)');
     let Cmax=1/success;near((Cmax-m)**2/(m*m),1-1/m,'exact maximal eigenvalue formula');
     // Success complement is positive by analytic spectrum; maximal scale makes one eigenvalue zero.
     test(success<=1+1e-12&&success>0,'valid common two-branch success scale');
     if(kind!=='small'){test(norm2(subR(mm(qj,rho),mm(rho,qj)))>1e-10,'old sharp target event not Hermitian mirror on actual support');}
     vals.push({p:pr,m,success});
     report.mirrorControls++;
    }
    results.push(vals);
   }
   let common=Q.map((_,j)=>Math.min(results[0][j].success,results[1][j].success));
   if(eta===.5){
    if(kind==='original'){near(results[0][0].m,23/22,'actual anchor mirror norm squared x');near(results[1][0].m,137/132,'actual anchor mirror norm squared u');near(results[0][1].m,402/11,'actual Q1 mirror norm squared x');near(results[1][1].m,12,'actual Q1 mirror norm squared u');}
    report.stock[kind]={w,results,common};
   }
  }
  report.strengthCases++;
 }
 for(let w of [1/24,1e-3,1e-5,1e-7]){
  let results=[1,2].map(d=>Q.map((v,j)=>{let {rho,mass}=pair(d,w),c=coords[d-1][j],m=dotR(v,mv(rho,v))*c.reduce((z,x,k)=>z+x*x/mass[k],0);return 1/(m+Math.sqrt(Math.max(0,m*(m-1))))})),c=Q.map((_,j)=>Math.min(results[0][j],results[1][j]));
  report.nearAnchor.push({w,common:c,ratio:[c[1]/w,c[2]/w]});
 }
 test(Math.abs(report.nearAnchor[3].ratio[0]-1/3)<1e-6&&Math.abs(report.nearAnchor[3].ratio[1]-1.5)<1e-5,'small leakage asymptotic convergence');
 // Exact common commutant certificate, using original PR367 prime 1009 and s,t residues.
 const prime=1009,mod=x=>((x%prime)+prime)%prime,
 mi=x=>{let v=1,b=mod(x),e=prime-2;while(e){if(e&1)v=mod(v*b);b=mod(b*b);e>>=1}return v},
 ss=724,tt=386,half=mi(2),mU=[[[ss,ss,0],[mod(-ss),ss,0],[0,0,1]],[[tt,tt,tt],[mod(-tt),mod((1+tt)*half),mod((tt-1)*half)],[mod(-tt),mod((tt-1)*half),mod((1+tt)*half)]],I],
 mN=[[ss,ss,0],[tt,tt,tt],Z],mV=(A,v)=>A.map(r=>mod(r.reduce((z,x,i)=>z+x*v[i],0))),
 mR=[1,2].map(d=>I.map((r,i)=>r.map((_,j)=>mod(mU.reduce((z,A,k)=>{let v=mV(A,mN[d]);return z+(k===d?mod(11*mi(12)):mi(24))*v[i]*v[j]},0))))),
 rows=mR.flatMap(A=>Array.from({length:9},(_,m)=>Array.from({length:8},(_,q)=>{let i=Math.floor(m/3),j=m%3,a=Math.floor(q/3),b=q%3;return mod((i===a?A[b][j]:0)-(b===j?A[i][a]:0))}))),
 chosen=[1,0,2,3,5,4,10,11],a=chosen.map(i=>rows[i].slice());
 let de=1;
 for(let j=0;j<8;j++){
  let k=a.findIndex((r,i)=>i>=j&&r[j]);test(k>=0,'exact original commutant minor nonzero');
  if(k!==j){[a[j],a[k]]=[a[k],a[j]];de=mod(-de);}
  let v=a[j][j];de=mod(de*v);a[j]=a[j].map(x=>mod(x*mi(v)));
  for(let k=j+1;k<a.length;k++){let b=a[k][j];a[k]=a[k].map((x,l)=>mod(x-b*a[j][l]));}
 }
 near(de,504,'exact common commutant determinant');
 report.commonCommutant={prime,rows:chosen,determinant:de,matrices:mR};
 counts.archivedActualSourceMirror=report;
}


// §126: exact original five-leg read supplies one existing outcome distinction
// that preserves an otherwise-cancelled cross-source phase in the old token.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I3=id(3),I9=id(9),I27=id(27),E=(i,j)=>out(I3[i],I3[j]),adj=A=>A[0].map((_,j)=>A.map(r=>conj(r[j]))),
 tk=(a,b)=>a.flatMap(x=>b.map(y=>mul(x,y))),tens=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(v=>s.map(w=>mul(v,w))))),
 mv=(A,v)=>A.map(r=>r.reduce((s,x,j)=>add(s,mul(x,v[j])),C())),
 inner=(a,b)=>a.reduce((s,x,j)=>add(s,mul(conj(x),b[j])),C()),norm=v=>v.reduce((s,x)=>s+dot(x,x),0),
 z=I3[0],x=I3[1],u=I3[2],s=1/Math.sqrt(2),t=1/Math.sqrt(3),n1=[C(s),C(s),C()],n2=[C(t),C(t),C(t)],
 Az=[[s,s,0],[-s,s,0],[0,0,1]].map(r=>r.map(v=>C(v))),
 Ax=[[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]].map(r=>r.map(v=>C(v))),
 blocks=[Az,Ax,I3],U=tens(I9,blocks.map((m,i)=>tens(E(i,i),m)).reduce(mAdd)),
 Q=[out(z,z),out(n1,n1),out(n2,n2)],P=Q.map(A=>mSub(I3,A)),
 K=[Q[0],mMul(Q[1],P[0]),mMul(mMul(Q[2],P[1]),P[0]),mMul(mMul(mMul(Q[0],P[2]),P[1]),P[0]),mMul(mMul(mMul(P[0],P[2]),P[1]),P[0])],
 effects=K.map(A=>mMul(dag(A),A)),kap=eta=>(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,
 gamma=-Math.sqrt(12)/14,absGamma=Math.abs(gamma),dec=n=>[Math.floor(n/9),Math.floor(n/3)%3,n%3],
 redT=(a,b)=>I9.map((r,i)=>r.map((_,j)=>Array.from({length:9},(_,p)=>p).reduce((sum,k)=>add(sum,mul(a[9*i+k],conj(b[9*j+k]))),C()))),
 redP=(a,b)=>I3.map((r,i)=>r.map((_,j)=>Array.from({length:27},(_,p)=>p).reduce((sum,k)=>{let t=Math.floor(k/3),s=k%3;return add(sum,mul(a[9*t+3*i+s],conj(b[9*t+3*j+s])))},C()))),
 herm=A=>mSc(mAdd(A,dag(A)),gamma),
 aTable=[[t,t,t],[0,0,0],[0,0,0],[-s*t/6,0,0],[s*t/6,0,0]],
 // Real symmetric numerical eigensolver for independent trace-norm controls.
 dist=A=>{let M=A.map(r=>r.map(v=>v[0]));for(let it=0;it<500;it++){
  let i=0,j=1;for(let k=0;k<M.length;k++)for(let l=k+1;l<M.length;l++)if(Math.abs(M[k][l])>Math.abs(M[i][j])){i=k;j=l;}
  if(Math.abs(M[i][j])<1e-15)break;
  let phi=.5*Math.atan2(2*M[i][j],M[j][j]-M[i][i]),c=Math.cos(phi),s=Math.sin(phi),a=M[i][i],b=M[j][j],x=M[i][j];
  for(let k=0;k<M.length;k++)if(k!==i&&k!==j){let u=M[k][i],v=M[k][j];M[k][i]=M[i][k]=c*u-s*v;M[k][j]=M[j][k]=s*u+c*v;}
  M[i][i]=c*c*a-2*s*c*x+s*s*b;M[j][j]=s*s*a+2*s*c*x+c*c*b;M[i][j]=M[j][i]=0;
 }return M.reduce((s,r,i)=>s+Math.abs(r[i]),0)/2},
 report={strengthCases:0,effectControls:0,coarseControls:0,stock:{}};
 nearM(effects.reduce(mAdd),I3,'original five-leg instrument complete');
 let Eexact=[[[1,0,0],[0,0,0],[0,0,0]],[[0,0,0],[0,1/2,0],[0,0,0]],[[0,0,0],[0,0,0],[0,0,1/3]],[[0,0,0],[0,1/4,1/6],[0,1/6,1/9]],[[0,0,0],[0,1/4,-1/6],[0,-1/6,5/9]]];
 for(let l=0;l<5;l++){
  nearM(effects[l],Eexact[l].map(r=>r.map(v=>C(v))),'exact original S outcome effect');
  for(let p=0;p<3;p++)near(inner(mv(blocks[p],z),mv(effects[l],mv(blocks[p],n2)))[0],aTable[l][p],'exact original outcome cross amplitude');
 }
 for(let eta of [.125,.25,.5,.75,1]){
  let k=kap(eta),h=Math.sqrt(k),b=(Math.sqrt(3-8*k)-h)/3,lam=1-3*k,
   V=I27.map((r,v)=>{let [i,j,p]=dec(v);return I3[0].map((_,d)=>C(h*+(i===d&&j===p)+b*+(i===j&&p===d)))}),
   psi=adj(V).map(r=>r.map(conj)),a=mv(U,tk(psi[1],n2)),bb=mv(U,tk(psi[2],z)),
   da=I9[0].map((_,i)=>C(i%4===0?b+h*+(i===4):0)),db=I9[0].map((_,i)=>C(i%4===0?b+h*+(i===8):0)),
   A0=mSc(out(I9[3],I9[6]),k),A1=mSc(out(da,I9[7]),h),A2=mSc(out(I9[5],db),h),
   blocksT=[A0,A1,A2],
   unT=herm(redT(a,bb)),unP=herm(redP(a,bb)),
   D=(v)=>absGamma*(k*Math.abs(v[0])+h*Math.sqrt((1-2*k)*(v[1]**2+v[2]**2)+2*Math.abs(v[1]*v[2])*Math.sqrt(k*(2-5*k)))),
   df0=D([t,t,t]),delta=absGamma*k*s*t/6,ft=[],fp=[],probs=[],ds=[];
  near(norm(da),1-2*k,'actual diagonal token vector norm');
  near(norm(db),1-2*k,'actual diagonal token vector norm');
  near(inner(da,db)[0],lam,'old diagonal token vectors overlap');
  near(dist(unT),df0,'independently diagonalized actual token phase contrast');
  near(dist(unP),absGamma*lam,'actual written pointer cross contrast');
  for(let l=0;l<5;l++){
   let S=tens(I27,K[l]),aa=mv(S,a),b1=mv(S,bb),T=herm(redT(aa,b1)),R=herm(redP(aa,b1)),prob=9/14*norm(aa)+5/14*norm(b1),expected=herm(blocksT.map((m,i)=>mSc(m,aTable[l][i])).reduce(mAdd));
   near(inner(aa,b1)[0],0,'old S outcome probability blind to original relative phase');
   nearM(T,expected,'exact original token phase difference conditioned on this receiver leg');
   nearM(R,l===0?unP:mSc(unP,0),'old pointer phase contrast entirely in native anchor flag');
   near(dist(T),D(aTable[l]),'independent trace norm on actual token outcome');
   ft.push(T);fp.push(R);probs.push(prob);ds.push(D(aTable[l]));report.effectControls++;
  }
  near(probs.reduce((x,y)=>x+y),1,'all original outcomes retained, no selected branch');
  nearM(ft.reduce(mAdd),unT,'ignoring original receiver result cancels signed phase gains');
  nearM(fp.reduce(mAdd),unP,'unread receiver cannot alter pointer marginal');
  nearM(ft[3],mSc(ft[4],-1),'two final original outcomes carry exactly opposite difference');
  nearM(ft[0],unT,'original anchor flag carries all original unflagged token difference');
  let total=ds.reduce((a,b)=>a+b);near(total,df0+2*delta,'all-outcome token trace distance exact improvement');
  near(fp.map(dist).reduce((a,b)=>a+b),dist(unP),'flag alone cannot improve old pointer phase access');
  // Every binary deterministic coarse outcome map, including trivial all/none.
  let optimal=[];
  for(let mask=0;mask<32;mask++){
   let g0=mSc(unT,0),g1=mSc(unT,0);
   for(let l=0;l<5;l++){if(mask&(1<<l))g1=mAdd(g1,ft[l]);else g0=mAdd(g0,ft[l]);}
   let optimum=(((mask>>3)&1)!==(mask&1))&&(((mask>>3)&1)!==((mask>>4)&1)),d=dist(g0)+dist(g1);
   near(d,optimum?total:df0,'binary retention flag exactly separates opposite phase contribution');
   if(optimum)optimal.push(mask);
   report.coarseControls++;
  }
  near(optimal.length,8,'eight binary partitions retain all enhancement including label complements');
  near(probs.map(p=>p*df0).reduce((a,b)=>a+b),df0,'independent shuffled flag cannot improve token distinguishability');
  // Matched omitted original U, same full writer and same complete event.
  let nA=tk(psi[1],n2),nB=tk(psi[2],z),om=[];
  for(let l=0;l<5;l++){let S=tens(I27,K[l]),aa=mv(S,nA),bb=mv(S,nB);om.push(herm(redT(aa,bb)));}
  nearM(om[0],unT,'without old receiver U original anchor flag gives base token distinction');
  for(let l=1;l<5;l++)nearM(om[l],mSc(unT,0),'without old receiver U complementary flags carry no original cross phase');
  if(eta===.5){
   near(df0,(2+Math.sqrt(43))/168,'earlier original token contrast');
   near(2*delta,Math.sqrt(2)/1008,'exact additional native outcome-record contrast');
   near(dist(unP),Math.sqrt(3)/8,'earlier original pointer contrast');
   report.stock={probs,perOutcome:ds,conditional:ds.map((x,i)=>x/probs[i]),unflagged:df0,flagged:total,gain:2*delta,relativeGain:2*delta/df0,binaryMasks:optimal,pointer:dist(unP)};
  }
  report.strengthCases++;
 }
 counts.archivedOutcomePhaseRetention=report;
}


// §127: old weak-ray outcome and old five-leg receiver already give a classical
// joint probability contrast; no new token read is needed in the conditional law.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I3=id(3),I9=id(9),I27=id(27),E=(i,j)=>out(I3[i],I3[j]),
 tk=(a,b)=>a.flatMap(x=>b.map(y=>mul(x,y))),tens=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(v=>s.map(w=>mul(v,w))))),
 mv=(A,v)=>A.map(r=>r.reduce((s,x,j)=>add(s,mul(x,v[j])),C())),
 inner=(a,b)=>a.reduce((s,x,j)=>add(s,mul(conj(x),b[j])),C()),norm=v=>v.reduce((s,x)=>s+dot(x,x),0),
 z=I3[0],x=I3[1],u=I3[2],s=1/Math.sqrt(2),t=1/Math.sqrt(3),n1=[C(s),C(s),C()],n2=[C(t),C(t),C(t)],
 Az=[[s,s,0],[-s,s,0],[0,0,1]].map(r=>r.map(v=>C(v))),
 Ax=[[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]].map(r=>r.map(v=>C(v))),
 blocks=[Az,Ax,I3],U=blocks.map((m,i)=>tens(E(i,i),m)).reduce(mAdd),
 Q=[out(z,z),out(n1,n1),out(n2,n2)],P=Q.map(A=>mSub(I3,A)),
 K=[Q[0],mMul(Q[1],P[0]),mMul(mMul(Q[2],P[1]),P[0]),mMul(mMul(mMul(Q[0],P[2]),P[1]),P[0]),mMul(mMul(mMul(P[0],P[2]),P[1]),P[0])],
 effects=K.map(A=>mMul(dag(A),A)),kap=eta=>(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,
 absGamma=Math.sqrt(12)/14,dec=n=>[Math.floor(n/9),Math.floor(n/3)%3,n%3],
 token=q=>mSc(mSub(mSc(out(q,q),2),mSc(I3,1/3)),t).flat(),
 unit=a=>a.map(v=>sc(v,1/Math.sqrt(norm(a)))),
 // Haar exact degree-two design via 4-node Gauss-Legendre simplex and four relative phases.
 nodes=[-.8611363115940526,-.3399810435848563,.3399810435848563,.8611363115940526].map(v=>(v+1)/2),
 weights=[.3478548451374538,.6521451548625461,.6521451548625461,.3478548451374538].map(v=>v/2),
 phases=[C(1),C(0,1),C(-1),C(0,-1)],rays=[];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let a=0;a<4;a++)for(let b=0;b<4;b++){
  let pz=nodes[i],px=(1-pz)*nodes[j],pu=(1-pz)*(1-nodes[j]);
  rays.push({q:[C(Math.sqrt(pz)),sc(phases[a],Math.sqrt(px)),sc(phases[b],Math.sqrt(pu))],w:2*(1-pz)*weights[i]*weights[j]/16});
 }
 let meanF=mSc(I9,0);
 for(let {q,w} of rays){let v=token(q);near(norm(v),1,'original PR358 token ray normalized');meanF=mAdd(meanF,mSc(out(v,v),9*w));}
 nearM(meanF,I9,'full original Haar token outcome POVM resolution');
 near(rays.reduce((z,q)=>z+q.w,0),1,'complete normalized Haar measure');
 const report={strengthCases:0,jointControls:0,coarseControls:0,stock:{}};
 for(let eta of [.125,.25,.5,.75,1]){
  let k=kap(eta),h=Math.sqrt(k),b=(Math.sqrt(3-8*k)-h)/3,lam=1-3*k,
   V=I27.map((r,v)=>{let [i,j,p]=dec(v);return I3[0].map((_,d)=>C(h*+(i===d&&j===p)+b*+(i===j&&p===d)))}),
   psi=V[0].map((_,d)=>V.map(r=>r[d])),
   ox=tk(psi[1],n2),ou=tk(psi[2],z),outX=mv(tens(I9,U),ox),outU=mv(tens(I9,U),ou),
   baseDensity=0,allDiff=[0,0,0,0,0],jointIntegral=[0,0,0,0,0];
  // Token contractions from the full original 81D vectors, expressed on existing P,S.
  const contract=(v,q)=>I9[0].map((_,p)=>sc(v.reduce((sum,x,j)=>add(sum,mul(conj(x),q[9*j+p])),C()),3));
  for(let {q,w} of rays){
   let v=token(q),weak=mAdd(mSc(I3,Math.sqrt(1-eta)),mSc(out(q,q),Math.sqrt(1+2*eta)-Math.sqrt(1-eta))),
    a=mv(U,tk(mv(weak,x),n2)),bb=mv(U,tk(mv(weak,u),z)),a2=contract(v,outX),b2=contract(v,outU),
    pa=9/14*norm(a)+5/14*norm(bb);
   a.forEach((r,i)=>{near(r[0],a2[i][0],'old pair token contraction equals original weak branch before/after U');near(r[1],a2[i][1],'same exact complex amplitude');});
   bb.forEach((r,i)=>{near(r[0],b2[i][0],'old pair token contraction equals original weak branch');near(r[1],b2[i][1],'same complex amplitude');});
   let aD=0;let dz=dot(q[0],q[0]);
   for(let l=0;l<5;l++){
    let A=tens(I3,K[l]),aa=mv(A,a),b1=mv(A,bb),cross=inner(b1,aa),prob=9/14*norm(aa)+5/14*norm(b1);
    jointIntegral[l]+=w*prob;aD+=prob;
    for(let theta of [0,.37,Math.PI/2,Math.PI]){
     let gam=C(absGamma*Math.cos(theta),absGamma*Math.sin(theta)),
      R=mul(gam,mul(conj(q[1]),q[2]))[0],
      known=[6*eta*t*R,0,0,-4*k*s*t*dz*R,4*k*s*t*dz*R][l],
      actual=2*mul(gam,cross)[0];
     near(actual,known,'actual original weak ray plus target receiver joint signed density');
     if(Math.abs(actual)>1e-12)test(Math.sign(actual)===Math.sign(R)*(l===3?-1:1),'single existing q-sign/outcome parity preserves optimal binary decision');
     report.jointControls++;
     if(theta===0)allDiff[l]+=w*actual;
    }
   }
   near(aD,pa,'complete receiver outcome density sums to original weak-ray density');baseDensity+=pa*w;
  }
  near(baseDensity,1,'full old q,receiver law normalizes');
  near(jointIntegral.reduce((a,b)=>a+b),1,'all old target flags retained');
  for(let l=0;l<5;l++)near(allDiff[l],0,'forget q erases phase distinction in every target outcome');
  // Exact Haar absolute moments separately derived via simplex and phase integration.
  const bare=eta*absGamma*t/2,delta=absGamma*k*s*t/6,flagged=bare+delta;
  // Coarse partitions independent of q: at all nonzero R, the signs differ only at leg3.
  for(let mask=0;mask<32;mask++){
   // Integrate coefficient of |Re| analytically; either K3 separate or loses all its increment.
   let opt=(((mask>>3)&1)!==(mask&1))&&(((mask>>3)&1)!==((mask>>4)&1)),
    // q_z values spanning interval; signs fixed, test actual density grouping.
    dzs=[0,.03,.2,.6,.99,1];
   for(let dz of dzs){
    let a=[6*eta*t,0,0,-4*k*s*t*dz,4*k*s*t*dz],g=[0,0];
    for(let i=0;i<5;i++)g[(mask>>i)&1]+=a[i];
    near(Math.abs(g[0])+Math.abs(g[1]),6*eta*t+(opt?8*k*s*t*dz:0),'exact one-bit coarse joint probability gain');report.coarseControls++;
   }
  }
  // Omitted U on same original weak branch: cross density only K0.
  for(let {q} of rays.slice(0,12)){
   let weak=mAdd(mSc(I3,Math.sqrt(1-eta)),mSc(out(q,q),Math.sqrt(1+2*eta)-Math.sqrt(1-eta))),
    aa=tk(mv(weak,x),n2),bb=tk(mv(weak,u),z);
   for(let l=1;l<5;l++){let A=tens(I3,K[l]);near(dot(inner(mv(A,bb),mv(A,aa)),inner(mv(A,bb),mv(A,aa))),0,'omitting U removes complementary leg contrast');}
  }
  if(eta===.5){near(bare,1/28,'stock actual original weak-ray outcome TV');near(delta,Math.sqrt(2)/2016,'stock native classical joint flag gain');report.stock={bare,delta,flagged,relativeGain:delta/bare,jointIntegral};}
  report.strengthCases++;
 }
 // Independent numerical checks of analytic absolute moments, via substitution t=(1−cos phi)/2.
 let integral=0,phase=0,N=20000;
 for(let i=0;i<N;i++){let p=Math.PI*(i+.5)/N;integral+=Math.sin(p)**2/4*Math.PI/N;phase+=Math.abs(Math.cos(2*p))/N;}
 near(integral,Math.PI/8,'Dirichlet square-root beta integral');
 test(Math.abs(phase-2/Math.PI)<1e-8,'uniform relative phase mean absolute cosine');
 near(2/3*integral*2/Math.PI,1/6,'exact first absolute Haar moment');
 near(1/6*integral*2/Math.PI,1/24,'exact z-weighted absolute Haar moment');

 // §127 supplement to §125: exact all-weight common commutant certificate.
 // Construct the two original target densities as Z+wX and Z+wY, reduce coefficients
 // in the old PR367 split-prime field, and certify the two resultant polynomials.
 const prime=1009,mod=x=>((x%prime)+prime)%prime,mi=x=>{let a=1,b=mod(x),e=prime-2;while(e){if(e&1)a=mod(a*b);b=mod(b*b);e>>=1}return a},
 ss=724,tt=386,zz=[1,0,0],nn=[tt,tt,tt],I=[[1,0,0],[0,1,0],[0,0,1]],
 uR=[[[ss,ss,0],[mod(-ss),ss,0],[0,0,1]],[[tt,tt,tt],[mod(-tt),mod((1+tt)*mi(2)),mod((tt-1)*mi(2))],[mod(-tt),mod((tt-1)*mi(2)),mod((1+tt)*mi(2))]],I],
 oR=v=>v.map(x=>v.map(y=>mod(x*y))),aR=(A,B)=>A.map((r,i)=>r.map((v,j)=>mod(v+B[i][j]))),nR=A=>A.map(r=>r.map(v=>mod(-v))),
 mR=(A,B)=>A.map(r=>B[0].map((_,j)=>mod(r.reduce((z,v,k)=>z+v*B[k][j],0)))),vR=(A,v)=>mR(A,v.map(x=>[x])).map(r=>r[0]),
 comm=(A,B)=>aR(mR(A,B),nR(mR(B,A))),vs=(a,b)=>a.map((v,i)=>mod(v+b[i])),cross=(a,b)=>[mod(a[1]*b[2]-a[2]*b[1]),mod(a[2]*b[0]-a[0]*b[2]),mod(a[0]*b[1]-a[1]*b[0])],
 ax=A=>[A[2][1],A[0][2],A[1][0]],
 Z=oR(zz),X=aR(aR(oR(vR(uR[0],nn)),oR(nn)),nR(aR(Z,Z))),Y=aR(aR(oR(vR(uR[0],zz)),oR(vR(uR[1],zz))),nR(aR(Z,Z))),
 c0=ax(aR(comm(Z,Y),comm(X,Z))),c1=ax(comm(X,Y)),
 r0=vR(Z,c0),r1=vs(vR(Z,c1),vR(X,c0)),r2=vR(X,c1),
 f0=vs(cross(c0,r1),cross(c1,r0)),f1=vs(cross(c0,r2),cross(c1,r1)),f2=cross(c1,r2),
 pa=[f2[0],f1[0],f0[0]],pb=[f2[1],f1[1],f0[1]],S=[[...pa,0],[0,...pa],[...pb,0],[0,...pb]];
 near(mod(2*ss*ss),1,'original split prime sqrt2 residue');near(mod(3*tt*tt),1,'original split prime sqrt3 residue');
 for(let v of cross(c0,r0))near(v,0,'constant coefficient of commutator-axis wedge vanishes');
 let det=1;for(let j=0;j<4;j++){let k=S.findIndex((r,i)=>i>=j&&r[j]);test(k>=0,'Sylvester minor nonzero');if(k!==j){[S[j],S[k]]=[S[k],S[j]];det=mod(-det)}let v=S[j][j];det=mod(det*v);S[j]=S[j].map(x=>mod(x*mi(v)));for(let k=j+1;k<4;k++){let b=S[k][j];S[k]=S[k].map((x,l)=>mod(x-b*S[j][l]))}}
 near(det,195,'all nonzero weights common commutant exclusion exact resultant');
 report.allWeightMirror={prime,X,Y,c0,c1,pa,pb,det};
 // Outcome-only replica of each target probability on same logical source rays:
 // diagonal amplitudes sqrt(P_d), sqrt(1-P_d); maximal phase retention is their fidelity.
 let w=1/24,pp=[[1-w,1-7*w/6],[.5,(1-2*w)/2],[1/3+(6+2*Math.sqrt(2))*w/9,1/3-5*w/9]];
 report.outcomeOnlyReplicaRetention=pp.map(([a,b])=>Math.sqrt(a*b)+Math.sqrt((1-a)*(1-b)));
 for(let f of report.outcomeOnlyReplicaRetention)test(f>0&&f<1,'different old outcome probabilities make logical-ray-preserving replica strictly disturb phase');

 counts.archivedJointOutcomePhase=report;
}


 
// §128: actual repeated original receiver, no independence or reset of S.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I3=id(3),z=I3[0],x=I3[1],u=I3[2],s=1/Math.sqrt(2),t=1/Math.sqrt(3),n1=[C(s),C(s),C()],n2=[C(t),C(t),C(t)],
 Az=[[s,s,0],[-s,s,0],[0,0,1]].map(r=>r.map(v=>C(v))),
 Ax=[[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]].map(r=>r.map(v=>C(v))),
 blocks=[Az,Ax,I3],mv=(A,v)=>A.map(r=>r.reduce((s,x,j)=>add(s,mul(x,v[j])),C())),
 Q=[out(z,z),out(n1,n1),out(n2,n2)],P=Q.map(A=>mSub(I3,A)),
 K=[Q[0],mMul(Q[1],P[0]),mMul(mMul(Q[2],P[1]),P[0]),mMul(mMul(mMul(Q[0],P[2]),P[1]),P[0]),mMul(mMul(mMul(P[0],P[2]),P[1]),P[0])],
 apply=(A,B)=>mMul(mMul(A,B),dag(A)),tr=A=>A.reduce((z,r,i)=>z+r[i][0],0),all=A=>K.map(k=>apply(k,A)),sum=A=>A.reduce(mAdd),
 kap=eta=>(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12,absGamma=Math.sqrt(3)/7,
 M=[[0,0,0],[0,.5,-1/3],[0,0,2/3]].map(r=>r.map(v=>C(v))),
 raw=(q,eta,gam)=>{let W=mAdd(mSc(I3,Math.sqrt(1-eta)),mSc(out(q,q),Math.sqrt(1+2*eta)-Math.sqrt(1-eta))),
 a=mv(W,x),b=mv(W,u),v=blocks.map(B=>mv(B,n2)),w=blocks.map(B=>mv(B,z)),
 D=sum(v.map((r,p)=>mAdd(mSc(out(r,r),9/14*dot(a[p],a[p])),mSc(out(w[p],w[p]),5/14*dot(b[p],b[p]))))),
 T=sum(v.map((r,p)=>{let c=mul(gam,mul(a[p],conj(b[p]))),B=out(r,w[p]).map(row=>row.map(e=>mul(c,e)));return mAdd(B,dag(B));}));
 return [D,T];},
 report={cases:0,depthControls:0,stock:{}};
 nearM(K[4],M,'old survivor matrix on original target');
 let fixed=[z,n1,n2,z];
 for(let l=0;l<4;l++)for(let j=0;j<3;j++){
  let v=mv(K[l],I3[j]),B=out(v,v);nearM(B,mSc(out(fixed[l],fixed[l]),tr(B)),'first four outcomes reset to their original pure ray');
 }
 let phases=[0,.42,Math.PI/2,2.3,Math.PI],etas=[.125,.25,.5,.75,1],qList=[n2,x,u,z,n1,[C(),C(s),C(s)]];
 for(let i=1;i<=8;i++)for(let j=1;j<=8;j++)for(let theta of [0,.7,Math.PI/2,2.4]){
  let p=i/9,px=(1-p)*j/9,pu=1-p-px;
  qList.push([C(Math.sqrt(p)),C(Math.sqrt(px)*Math.cos(theta),Math.sqrt(px)*Math.sin(theta)),C(Math.sqrt(pu))]);
 }
 for(let eta of etas)for(let q of qList)for(let theta of phases){
  let gam=C(-absGamma*Math.cos(theta),-absGamma*Math.sin(theta)),[D,T]=raw(q,eta,gam),
   R=mul(gam,mul(conj(q[1]),q[2]))[0],pz=dot(q[0],q[0]),delta=4*kap(eta)*s*t*pz*R,base=6*eta*t*R,
   dt=all(T),d0=all(D),f=dt.map(tr);
  [base,0,0,-delta,delta].forEach((v,i)=>near(f[i],v,'first law from actual weak branch and original receiver'));
  nearM(dt[0],mSc(out(z,z),base),'first anchor resets source distinction to weight');
  nearM(dt[3],mSc(out(z,z),-delta),'first third failure resets target');
  let H=dt[4],G=d0[4],B=H[1][2],im=B[1];
  near(H[1][1][0],delta,'surviving population contrast');near(H[2][2][0],0,'surviving u population is phase blind');
  near(B[0],-delta,'surviving real cross contrast is minus population difference');
  let sTV=0,neg=0;
  for(let j=0;j<16;j++){
   let d=delta*(4*(1/3)**j-3*(1/4)**j),h=-delta*(1/3)**j,dh=all(H).map(tr);
   near(H[1][1][0],d,'all-survivor population contrast recurrence');
   near(H[1][2][0],h,'all-survivor real cross contrast recurrence');
   near(H[1][2][1],im*(1/3)**j,'imaginary contrast retained but invisible to real S effects');
   let expected=[0,d/2,0,d/4+h/3,d/4-h/3];
   expected.forEach((v,k)=>near(dh[k],v,'complete next original receiver contrast'));
   near(dh.reduce((a,b)=>a+b),tr(H),'conditional state trace balance');
   if(Math.abs(delta)>1e-9&&j<6){
    test(Math.sign(dh[3])===Math.sign(delta)*(j===0?-1:1),'only the first survivor has opposite later K3 sign');
   }
   for(let l=0;l<4;l++)sTV+=Math.abs(dh[l]);
   H=apply(K[4],H);G=apply(K[4],G);report.depthControls++;
  }
  near(sTV+Math.abs(tr(H)),7*Math.abs(delta)/6,'all 16 later outcomes preserve exactly one extra opposite sign split');
  // Original first-hit K2 stopping process, no reset and all other branches summed.
  let Ht=T,Dt=D;for(let j=0;j<16;j++){
   let hs=all(Ht),ds=all(Dt);near(tr(hs[2]),0,'old first-hit K2 joint phase difference exactly zero');
   near(tr(ds[2]),D[2][2][0]/3*(4/9)**j,'actual original first-hit formula');
   Ht=sum(hs.filter((_,i)=>i!==2));Dt=sum(ds.filter((_,i)=>i!==2));
  }
  if(eta===.5&&q===n2&&theta===0){
   let A=d0[4],B=mAdd(A,dt[4]),pA=all(A).map(k=>tr(k)/tr(A)),pB=all(B).map(k=>tr(k)/tr(B));
   report.stock={p4Deph:tr(A),p4Raw:tr(B),delta,conditionalNextDeph:pA,conditionalNextRaw:pB,conditionalTV:pA.reduce((z,v,i)=>z+Math.abs(v-pB[i]),0)/2};
   test(pA[0]===0&&pA[2]>0,'survivor predicts next law different from first anchor despite same K3 bit');
   test(Math.abs(pA[2]-pB[2])>1e-5,'phase makes actual old conditional next probability differ');
  }
  report.cases++;
 }
 // Complete word TV: analytic Haar moments from §127. All later refinements after
 // the second observation have no sign reversal and no further gain.
 let bare=1/28,inc=Math.sqrt(2)/2016;report.stock.bareTV=bare;report.stock.firstTV=bare+inc;
 report.stock.secondAndAllLaterTV=bare+13*inc/12;
 report.stock.additionalTV=inc/12;
 // Dreamer positive control: two *independent* preparations with shared unknown
 // phase origin, not the actual old sequential state. The uniform angular mean
 // of cos(t1+theta)cos(t2+theta) gives cos(t1-t2)/2.
 for(let a of [0,.4,2.1])for(let b of [0,.7,2.6]){
   let common=0,independent=0,meanA=0,meanB=0;
   for(let k=0;k<128;k++){let phi=2*Math.PI*k/128;common+=Math.cos(a+phi)*Math.cos(b+phi)/128;meanA+=Math.cos(a+phi)/128;meanB+=Math.cos(b+phi)/128;}
   near(common,Math.cos(a-b)/2,'independent preparations sharing unknown frame exact quadratic correlation');
   near(meanA*meanB,0,'independently averaged frames erase pair contrast');
 }
 report.sharedFrameIndependentControl={pairTV:Math.PI/2*(bare+inc)**2,qOnlyTV:Math.PI/2*bare**2};
 counts.archivedRepeatedOutcomePhase=report;
}


 
// §129: actual unprojected old three-label loss encoding and its cyclic phase certificate.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I3=id(3),z=I3[0],x=I3[1],u=I3[2],s=1/Math.sqrt(2),t=1/Math.sqrt(3),n1=[C(s),C(s),C()],n2=[C(t),C(t),C(t)],rays=[n1,n2,z],
 Az=[[s,s,0],[-s,s,0],[0,0,1]].map(r=>r.map(v=>C(v))),Ax=[[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]].map(r=>r.map(v=>C(v))),
 blocks=[Az,Ax,I3],mv=(A,v)=>A.map(r=>r.reduce((s,x,j)=>add(s,mul(x,v[j])),C())),
 inner=(a,b)=>a.reduce((s,x,j)=>add(s,mul(conj(x),b[j])),C()),
 Q=[out(z,z),out(n1,n1),out(n2,n2)],P=Q.map(A=>mSub(I3,A)),
 K=[Q[0],mMul(Q[1],P[0]),mMul(mMul(Q[2],P[1]),P[0]),mMul(mMul(mMul(Q[0],P[2]),P[1]),P[0]),mMul(mMul(mMul(P[0],P[2]),P[1]),P[0])],
 E=K.map(k=>mMul(dag(k),k)),v=[3,2,6].map(n=>C(Math.sqrt(n/11))),S=mSc(mSub(I3,out(v,v)),.5),
 // Original normalized row Gram: exact route from actual loss rows, not a prescribed triangle.
 L=[mMul(Q[1],P[0]),mMul(mMul(Q[2],P[1]),P[0]),mMul(mMul(mMul(Q[0],P[2]),P[1]),P[0])],
 rows=L.map((l,i)=>[1,2].map(j=>inner(rays[i],mv(l,I3[j])))),
 col1=rows.map(r=>r[0]),col2=rows.map(r=>r[1]),a=inner(col1,col1)[0],b=inner(col1,col2)[0],d=inner(col2,col2)[0],det=a*d-b*b,
 exactGram=rows.map((r,i)=>rows.map((v,j)=>C((d*r[0][0]*v[0][0]-b*(r[0][0]*v[1][0]+r[1][0]*v[0][0])+a*r[1][0]*v[1][0])/det))),
 edges=[[0,1],[1,2],[2,0]],prod=(A)=>edges.reduce((acc,[i,j])=>mul(acc,A[i][j]),C(1)),
 determinant=A=>A[0][0][0]*A[1][1][0]*A[2][2][0]-edges.reduce((acc,[i,j])=>acc+A[3-i-j][3-i-j][0]*dot(A[i][j],A[i][j]),0)+2*prod(A)[0],
 flip=S.map((r,i)=>r.map((e,j)=>i+j===3&&i!==j?sc(e,-1):e)),omega=prod(S)[0],ov=edges.map(([i,j])=>inner(rays[j],rays[i])[0]),ovProd=ov.reduce((a,b)=>a*b),
 report={cases:0,phaseChecks:0,stock:{}};
 nearM(exactGram,mSc(S,2),'actual PR348 raw loss row projector before selective p0');
 // Crucial premise control: before coherent polar whitening, actual loss rows
 // do NOT have all three edges. A mere trace normalization cannot generate them.
 let unscaled=rows.map(r=>rows.map(s=>inner(s,r))),untrace=unscaled.reduce((a,r,i)=>a+r[i][0],0),rawLoss=mSc(unscaled,1/untrace);
 nearM(rawLoss,[[C(18/43),C(),C(-9*Math.sqrt(2)/43)],[C(),C(12/43),C(-4*Math.sqrt(3)/43)],[C(-9*Math.sqrt(2)/43),C(-4*Math.sqrt(3)/43),C(13/43)]],'actual raw loss row density without isometric polar preconditioner');
 near(prod(rawLoss)[0],0,'trace normalization alone does not force a cyclic phase');
 near(determinant(rawLoss),0,'unwhitened same two-dimensional retained support');
 nearM(mMul(mSc(S,2),rawLoss),rawLoss,'same support as whitened full loss code');
 // Any prior unitary on the logical input of the whitened isometry cancels
 // for I/2: the output is the same subspace projector. All isometric
 // preconditioners have A A†=H^-1 regardless of their unitary factor.
 near(a,3/4,'original loss Gram diagonal A');near(b,1/6,'original loss Gram cross');near(d,4/9,'original loss Gram diagonal D');
 report.unwhitened={rawLoss:rawLoss.map(r=>r.map(e=>e[0])),cycle:prod(rawLoss)[0],lossGram:[[a,b],[b,d]],trace:untrace};
 nearM(mMul(S,S),mSc(S,.5),'unprojected actual source two equal nonzero eigenvalues');
 near(determinant(S),0,'actual third-label rank-two closure');near(determinant(flip),-4*omega,'matched pair strengths sign-flip changes determinant');
 for(let [i,j] of edges)test(S[i][i][0]*S[j][j][0]>dot(S[i][j],S[i][j]),'positive matched 2x2 principal minors');
 test(determinant(flip)>0,'matched-magnitude positive rank-three alternative');
 near(omega,-9/2662,'actual negative triangle closure exact');
 nearM(S.map((r,i)=>r.map((v,j)=>i===j?C():v)),S.map((r,i)=>r.map((v,j)=>i===j?C():sc(mul(S[i][3-i-j],S[3-i-j][j]),-2/(1-2*S[3-i-j][3-i-j][0])))),'each original cross amplitude determined by other two and diagonal');
 near(ovProd,1/3,'old target rays geometry overlap triangle');
 near(S[1][1][0]+S[2][2][0],7/11,'actual old projection probability');
 // Exact-degree Haar moments: 4-node Gauss-Legendre simplex with at least five phases.
 const nodes=[-.8611363115940526,-.3399810435848563,.3399810435848563,.8611363115940526].map(v=>(v+1)/2),
 weights=[.3478548451374538,.6521451548625461,.6521451548625461,.3478548451374538].map(v=>v/2),
 phases=Array.from({length:5},(_,i)=>C(Math.cos(2*Math.PI*i/5),Math.sin(2*Math.PI*i/5))),qs=[];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let a=0;a<5;a++)for(let b=0;b<5;b++){
  let pz=nodes[i],px=(1-pz)*nodes[j],pu=(1-pz)*(1-nodes[j]);qs.push({q:[C(Math.sqrt(pz)),sc(phases[a],Math.sqrt(px)),sc(phases[b],Math.sqrt(pu))],w:2*(1-pz)*weights[i]*weights[j]/25});
 }
 const c=edges.map(([i,j])=>E.map(e=>blocks.map(B=>inner(mv(B,rays[j]),mv(e,mv(B,rays[i])))[0]))),
 f=(q,A,eta)=>{let W=mAdd(mSc(I3,Math.sqrt(1-eta)),mSc(out(q,q),Math.sqrt(1+2*eta)-Math.sqrt(1-eta))),a=I3.map(r=>mv(W,r)),targets=rays.map(v=>blocks.map(B=>mv(B,v)));
  return E.map(e=>{let r=C();for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let p=0;p<3;p++)r=add(r,mul(A[i][j],mul(mul(a[i][p],conj(a[j][p])),inner(targets[j][p],mv(e,targets[i][p])))));near(r[1],0,'old actual complete joint density real');return r[0]});
 };
 const diag=A=>A.map((r,i)=>r.map((v,j)=>i===j?v:C())),
 gauge=(A,theta)=>A.map((r,i)=>r.map((v,j)=>mul(v,C(Math.cos(theta[i]-theta[j]),Math.sin(theta[i]-theta[j]))))),
 perm=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
 for(let eta of [.125,.25,.5,.75,1]){
  let aa=Math.sqrt(1-eta),bb=Math.sqrt(1+2*eta)-aa,
    M=edges.map(([i,j],k)=>c[k].map(a=>aa*bb*(a[i]+a[j])/12+bb*bb*((a[i]+a[j])/30+a[3-i-j]/60))),
    integrals=edges.map(()=>E.map(()=>C())),actual=edges.map(()=>E.map(()=>C())),norm=0,phaseTheta=[0,.73,-1.21],rotated=gauge(S,phaseTheta);
  for(let {q,w} of qs){
   let base=f(q,S,eta),other=f(q,rotated,eta);norm+=w*base.reduce((a,b)=>a+b);
   edges.forEach(([i,j],k)=>{let x=sc(mul(q[i],conj(q[j])),w);for(let l=0;l<5;l++){integrals[k][l]=add(integrals[k][l],sc(x,base[l]));actual[k][l]=add(actual[k][l],sc(x,other[l]));}});
   report.cases++;
  }
  near(norm,1,'all original unprojected outcomes complete');
  for(let k=0;k<3;k++){let [i,j]=edges[k],total=C();for(let l=0;l<5;l++){
   let exp=sc(S[i][j],M[k][l]),exp2=sc(rotated[i][j],M[k][l]);
   near(integrals[k][l][0],exp[0],'actual old joint harmonic exact');near(integrals[k][l][1],exp[1],'actual old joint harmonic imaginary');
   near(actual[k][l][0],exp2[0],'same-frame rotated harmonic');near(actual[k][l][1],exp2[1],'same-frame rotated imaginary');
   total=add(total,integrals[k][l]);}
   near(total[0],S[i][j][0]*eta*ov[k]/4,'old q-only harmonic coefficient');near(total[1],0,'old q-only imaginary');
  }
  let bare=edges.map(([i,j],k)=>Math.abs(S[i][j][0])*eta*ov[k]/4),
    enhanced=M.map((r,k)=>r.reduce((a,x)=>a+Math.abs(x),0)*Math.abs(S[edges[k][0]][edges[k][1]][0])),
    bprod=bare.reduce((a,b)=>a*b,1),eprod=enhanced.reduce((a,b)=>a*b,1);
  for(let k=0;k<3;k++)test(enhanced[k]>=bare[k]-1e-14,'flag cannot lose harmonic magnitude');
  // Direct exact phase twirl of full q-only laws for all 6 ray triples,
  // matched magnitudes and opposite source closure phase.
  const pDensity=(q,A)=>1-eta+3*eta*A.reduce((sum,r,i)=>sum+r.reduce((s,v,j)=>s+mul(mul(conj(q[i]),v),sc(q[j],inner(rays[j],rays[i])[0]))[0],0),0),
   qsets=[[n1,[C(),C(s),C(s)],[C(s),C(),C(s)]],[n2,n1,n2],[n2,n2,n2],[qs[137].q,qs[222].q,qs[333].q],[qs[199].q,qs[88].q,qs[322].q]],
   N=5;
  for(let qq of qsets){
   let dif=[0,0,0];for(let p=0;p<N;p++)for(let r=0;r<N;r++){
    let theta=[0,2*Math.PI*p/N,2*Math.PI*r/N],A=gauge(S,theta),B=gauge(flip,theta),ap=1,bp=1;
    qq.forEach((q,k)=>{ap*=pDensity(q,A);bp*=pDensity(q,B);dif[k]+=(ap-bp)/(N*N)});
   }
   near(dif[0],0,'single common unknown gauge cannot detect triangle');near(dif[1],0,'two trials cannot distinguish matched pair magnitudes');
   let X=perm.reduce((a,p)=>add(a,edges.reduce((z,[i,j],k)=>mul(z,mul(conj(qq[p[k]][i]),qq[p[k]][j])),C(1))),C()),
    expected=2*(3*eta)**3*ovProd*(omega-prod(flip)[0])*X[0];
   near(dif[2],expected,'exact third-order shared-frame difference of original outcome laws');
   report.phaseChecks+=3;
  }
  if(eta===.5){
   // One common coarse outcome alphabet for all three pair-role moments.
   // A three-way map {K1},{K3},{K0,K2,K4} achieves all, no binary map does.
   const factor=labels=>M.map((r,k)=>{let g={};r.forEach((v,i)=>g[labels[i]]=(g[labels[i]]||0)+v);return Object.values(g).reduce((a,b)=>a+Math.abs(b),0)*Math.abs(S[edges[k][0]][edges[k][1]][0])}).reduce((a,b)=>a*b,1);
   let three=factor([0,1,0,2,0]),bestBinary=0,masks=[];
   near(three,eprod,'three common retained labels suffice for entire triangle witness');
   for(let m=0;m<32;m++){let f=factor(Array.from({length:5},(_,i)=>(m>>i)&1));test(f<eprod-1e-10,'no common single binary alphabet retains full triangle witness');if(f>bestBinary+1e-15){bestBinary=f;masks=[m]}else if(Math.abs(f-bestBinary)<1e-15)masks.push(m);}
   report.coarse={three,bestBinary,masks,ratio:bestBinary/eprod};
   report.stock={rowGram:exactGram.map(r=>r.map(v=>v[0])),sourceProduct:omega,flipDet:determinant(flip),overlapProduct:ovProd,harmonicM:M,bare,enhanced,bareTriangleMoment:bprod,flaggedTriangleMoment:eprod,bareTVlower:8*bprod,flaggedTVlower:8*eprod,enhancement:eprod/bprod,threeRayDensityDifference:(3*eta)**3*ovProd*omega/2};}
 }
 counts.archivedThreeLabelClosure=report;
}


 
// §130: full original stopped stack and unwhitened existing outcome word effects.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I3=id(3),I2=id(2),z=I3[0],x=I3[1],u=I3[2],s=1/Math.sqrt(2),t=1/Math.sqrt(3),n1=[C(s),C(s),C()],n2=[C(t),C(t),C(t)],
 Q=[out(z,z),out(n1,n1),out(n2,n2)],P=Q.map(A=>mSub(I3,A)),
 K=[Q[0],mMul(Q[1],P[0]),mMul(mMul(Q[2],P[1]),P[0]),mMul(mMul(mMul(Q[0],P[2]),P[1]),P[0]),mMul(mMul(mMul(P[0],P[2]),P[1]),P[0])],
 E=K.map(k=>mMul(dag(k),k)),active=A=>A.slice(1).map(r=>r.slice(1)),M=active(K[4]),
 tr=A=>A.reduce((s,r,i)=>s+r[i][0],0),trC=A=>A.reduce((s,r,i)=>add(s,r[i]),C()),apply=(A,B)=>mMul(mMul(A,B),dag(A)),sum=A=>A.reduce(mAdd),
 gram=(v,w)=>v.reduce((a,x,j)=>add(a,mul(x,conj(w[j]))),C()),project=v=>mSc(out(v,v),1/gram(v,v)[0]),
 mv=(A,v)=>A.map(r=>r.reduce((s,x,j)=>add(s,mul(x,v[j])),C())),
 rows=[[C(s),C()],[C(),C(t)],[C(-.5),C(-1/3)],...M],
 H=rows.map(r=>out(r.map(conj),r.map(conj))).reduce(mAdd),G=rows.map(r=>rows.map(w=>sc(gram(r,w),.5)));
 nearM(M,[[C(.5),C(-1/3)],[C(),C(2/3)]],'original active survivor matrix');
 nearM(H,I2,'complete actual stopped loss/survivor stack is isometric without whitening');
 nearM(mMul(G,G),mSc(G,.5),'actual full retained rank-two uniform-prior covariance');
 const cyc=(A,i,j,k)=>mul(mul(A[i][j],A[j][k]),A[k][i]),
 quad=(A,i,j,k,l)=>mul(mul(A[i][j],A[j][k]),mul(A[k][l],A[l][i]));
 near(cyc(G,2,3,4)[0],-5/5832,'unwhitened cycle through actual survivor coordinates');
 near(cyc(G,1,3,4)[0],1/486,'positive dependent survivor triangle');
 // The real four-row cycle is present without a separate coherent stack read:
 // actual first three loss effects and original K4 then K1, K2 effect.
 const A=active(E[1]),B=active(E[2]),C3=active(E[3]),D=active(mMul(mMul(dag(K[4]),E[1]),K[4])),F=active(mMul(mMul(dag(K[4]),E[2]),K[4])),
 fa=mSc(A,1/tr(A)),fb=mSc(B,1/tr(B)),fc=mSc(C3,1/tr(C3)),fd=mSc(D,1/tr(D)),ff=mSc(F,1/tr(F));
 nearM(A,[[C(.5),C()],[C(),C()]],'actual first loss effect A');
 nearM(B,[[C(),C()],[C(),C(1/3)]],'actual first loss effect B');
 nearM(C3,[[C(1/4),C(1/6)],[C(1/6),C(1/9)]],'actual third loss effect C');
 nearM(D,[[C(1/8),C(-1/12)],[C(-1/12),C(1/18)]],'actual K4 then K1 original word effect D');
 nearM(F,[[C(),C()],[C(),C(4/27)]],'actual K4 then K2 original word effect E');
 nearM(ff,fb,'fifth coordinate same normalized effect as B');
 nearM(mAdd(fa,fb),I2,'first two normalized effect rays are orthogonal complete plane');
 for(let v of [fc,fd]){near(tr(mMul(fa,v)),9/13,'effect ray squared x component');near(tr(mMul(fb,v)),4/13,'effect ray squared u component');}
 near(tr(mMul(fc,fd)),25/169,'matched pair overlap exactly extremal difference');
 near(tr(mMul(mMul(fb,fc),fd)),-20/169,'negative invariant triangle of actual old word effects');
 near(tr(mMul(mMul(fa,fc),fd)),45/169,'positive invariant triangle of actual old word effects');
 near(tr(mMul(mMul(mMul(fa,fc),fb),fd)),-36/169,'negative invariant quadrilateral of actual old word effects');
 near(tr(mMul(mMul(B,C3),D)),-5/1944,'actual unnormalized word effect triangle');
 near(tr(mMul(mMul(mMul(A,C3),B),D)),-1/432,'actual unnormalized word effect quad');
 nearM(mAdd(C3,mSc(D,2)),[[C(.5),C()],[C(),C(2/9)]],'opposite phase roles cancel in weighted total');
 nearM(mSub(C3,mSc(D,2)),[[C(),C(1/3)],[C(1/3),C()]],'existing word probability difference exactly isolates original coherence');
 // Complete two-call word outcomes, not heralded conditioning on first survivor.
 const all=A=>K.map(k=>apply(k,A)),p=A=>all(A).map(tr),
 report={densityCases:0,depthControls:0,phaseGauge:0,sourceCycles:[cyc(G,2,3,4)[0],cyc(G,1,3,4)[0]],triangle:[-20/169,45/169],quad:-36/169,stock:{}};
 const first=[1,2,3].map(i=>active(E[i])),second=E.map(e=>active(mMul(mMul(dag(K[4]),e),K[4])));nearM(sum([...first,...second]),I2,'complete first exit or two receiver outcomes on original active plane');
 for(let i=0;i<=16;i++)for(let j=0;j<20;j++)for(let q of [0,.35,1]){
  let px=i/16,phase=2*Math.PI*j/20,b=q*Math.sqrt(px*(1-px))*Math.cos(phase),im=q*Math.sqrt(px*(1-px))*Math.sin(phase),
    initial=[[C(),C(),C()],[C(),C(px),C(b,im)],[C(),C(b,-im),C(1-px)]],ref=[[C(),C(),C()],[C(),C(px),C()],[C(),C(),C(1-px)]],
    a=all(initial),r=all(ref),rawP=a.map(tr),refP=r.map(tr),aa=all(a[4]),rr=all(r[4]),dif=p(a[4]).map((v,k)=>v-p(r[4])[k]);
  near(rawP[3],px/4+(1-px)/9+b/3,'original K3 word probability');
  near(tr(aa[1]),px/8+(1-px)/18-b/6,'original K4 then K1 probability');
  near(rawP[3]-2*tr(aa[1]),2*b/3,'original unconditional two-word comparison recovers Re coherence');
  near(rawP[1]+rawP[2]*1.5, .5,'first two loss outcomes fix populations as control');
  near(rawP[3]-refP[3],b/3,'first third-loss signed difference');
  near(rawP[4]-refP[4],-b/3,'survivor signed difference');
  dif.forEach((v,k)=>near(v,[0,-b/6,0,b/36,-7*b/36][k],'complete actual second survivor-word contrast'));
  let dlt=mSub(initial,ref),tv=0;
  for(let m=0;m<16;m++){
   let d=-4*b*((1/3)**m-(1/4)**m),h=b*(1/3)**m;
   near(dlt[1][1][0],d,'unwhitened survivor recurrence population difference');near(dlt[1][2][0],h,'unwhitened survivor recurrence real phase');
   near(dlt[1][2][1],im*(1/3)**m,'unwhitened imaginary phase silent in same old read');
   let probs=p(dlt);near(probs[3],d/4+h/3,'all depth K3 first exit signed weight');near(probs[1],d/2,'all depth K1 first exit');near(probs[2],0,'all depth K2 first hit phase blind');
   near(probs.reduce((a,b)=>a+b),tr(dlt),'complete original outcome balance');
   tv+=probs.slice(0,4).reduce((a,b)=>a+Math.abs(b),0)/2;dlt=apply(K[4],dlt);report.depthControls++;
  }
  near(tv+Math.abs(tr(dlt))/2,13*Math.abs(b)/36,'exact all-depth original word TV saturates after two');
  if(i===8&&j===0&&q===1)report.stock.plus={first:rawP,afterK4:aa.map(tr),jointTV:13*Math.abs(b)/36};
  if(i===8&&j===10&&q===1)report.stock.minus={first:rawP,afterK4:aa.map(tr),jointTV:13*Math.abs(b)/36};
  report.densityCases++;
 }
 // Arbitrary rephasings of the five coherent row coordinates cannot change
 // cycles, and the nonzero four-edge phase persists for any nondegenerate
 // diagonal source prior without whitening. Coherent output remains conditional.
 for(let j=1;j<20;j++){
  let px=j/20,prior=[px,1-px],g=rows.map((r,i)=>rows.map((w,k)=>{let val=r.reduce((s,v,l)=>add(s,sc(mul(v,conj(w[l])),prior[l])),C());return mul(val,C(Math.cos((i-k)*.73),Math.sin((i-k)*.73)))}));
  let q=quad(g,0,2,1,3);near(q[0],-px*px*(1-px)**2/216,'unwhitened negative quadrilateral independent of nondegenerate diagonal input weighting');near(q[1],0,'quadrilateral gauge invariant');report.phaseGauge++;
 }
 // Pairwise geometry forces the phase: any PSD Gram representation with
 // matching A,B orthogonality, C,D overlaps to A,B saturates Bessel.
 // With C,D component moduli fixed, |9+4e^{i theta}|=5 iff theta=pi.
 for(let j=0;j<256;j++){let ph=2*Math.PI*j/256,mag=dot(add(C(9),sc(C(Math.cos(ph),Math.sin(ph)),4)),add(C(9),sc(C(Math.cos(ph),Math.sin(ph)),4)));
  near(mag,97+72*Math.cos(ph),'exact mutual overlap phase formula');if(j===128)near(mag,25,'unique saturated lower overlap');else test(mag>25,'other relative phases increase pair overlap');
 }
 counts.archivedUnwhitenedEffectCycle=report;
}


 
// §131: inherited minimal-face continuation and actual covariant repeat on occupied support.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I3=id(3),I2=id(2),z=I3[0],x=I3[1],u=I3[2],s=1/Math.sqrt(2),t=1/Math.sqrt(3),n1=[C(s),C(s),C()],n2=[C(t),C(t),C(t)],
 Q=[out(z,z),out(n1,n1),out(n2,n2)],P=Q.map(A=>mSub(I3,A)),
 K=[Q[0],mMul(Q[1],P[0]),mMul(mMul(Q[2],P[1]),P[0]),mMul(mMul(mMul(Q[0],P[2]),P[1]),P[0]),mMul(mMul(mMul(P[0],P[2]),P[1]),P[0])],
 E=K.map(k=>mMul(dag(k),k)),active=A=>A.slice(1).map(r=>r.slice(1)),M=active(K[4]),
 tr=A=>A.reduce((s,r,i)=>s+r[i][0],0),apply=(A,B)=>mMul(mMul(A,B),dag(A)),sum=A=>A.reduce(mAdd),
 inner=(a,b)=>a.reduce((s,x,j)=>add(s,mul(conj(x),b[j])),C()),norm=A=>Math.sqrt(A.flat().reduce((s,v)=>s+dot(v,v),0)),
 choi=A=>out(A.flat(),A.flat()),mv=(A,v)=>A.map(r=>r.reduce((s,x,j)=>add(s,mul(x,v[j])),C())),
 D=active(mMul(mMul(dag(K[4]),E[1]),K[4])),S=active(mMul(dag(K[4]),K[4])),
 report={pathCases:0,ambientCases:0,mixtureControls:0,stock:{}};
 nearM(D,[[C(1/8),C(-1/12)],[C(-1/12),C(1/18)]],'old actual K4→K1 word effect');
 for(let i=0;i<=128;i++){
  let strength=i/128,a=1-strength,b=2*strength-strength**2,
   keep=mAdd(P[1],mSc(Q[1],a)),fail=mSc(Q[1],Math.sqrt(b)),
   eff=active(mMul(mMul(dag(K[4]),mMul(dag(fail),fail)),K[4])),
   errK=norm(mSub(choi(mMul(keep,keep)),choi(keep))),errJ=norm(mSub(choi(mMul(fail,fail)),choi(fail))),
   restricted=active(mMul(mMul(dag(keep),keep),P[0]));
  nearM(mAdd(mMul(dag(keep),keep),mMul(dag(fail),fail)),I3,'old inherited minimal-face path complete');
  nearM(eff,mSc(D,b),'same old word signed effect scales by inherited strength');
  near(errK**2,4*a*a*(1-a)**2+a**4*(1-a*a)**2,'exact CP repeatability error for old corank-one branch');
  near(errJ,b*(1-b),'exact failure map repeatability error');
  if(i===0||i===128){near(errK,0,'old stable endpoint');near(errJ,0,'old complementary stable endpoint');}else test(errK>0&&errJ>0,'interior path not exactly atomic-repeatable');
  nearM(restricted,[[C(1-strength+strength*strength/2),C()],[C(),C(1)]],'actual nonhit branch remains full rank on occupied active plane');
  test(restricted[0][0][0]>=.5,'actual nonhit branch cannot reduce occupied rank');
  // Relative survivor conditional probability: Q1 restricted to x,u is 1/2 |x><x|.
  nearM(active(mMul(dag(fail),fail)),[[C(b/2),C()],[C(),C()]],'actual conditional failure max b/2, min zero on survivor plane');
  if(i>0)nearM(mSc(eff,1/tr(eff)),mSc(D,1/tr(D)),'all positive strengths preserve normalized old word geometry');
  report.pathCases++;
 }
 // Inherited d=3 covariant corank-one event applied to previous rank-two support.
 // Fix P=P0; n(V) = sqrt(t)z + sqrt(1-t)v in that support.
 // Q restricted to P has eigenvalues 1,t, and intersection R=P-|v><v|.
 const ray=(p,ph)=>[C(),C(Math.sqrt(p)),C(Math.sqrt(1-p)*Math.cos(ph),Math.sqrt(1-p)*Math.sin(ph))],
 coeff=3/2;
 for(let i=1;i<=32;i++)for(let j=1;j<=16;j++)for(let theta of [0,.71,Math.PI/2,2.17]){
  let t0=i/33,p=j/17,v=ray(p,theta),n=[C(Math.sqrt(t0)),sc(v[1],Math.sqrt(1-t0)),sc(v[2],Math.sqrt(1-t0))],
    Qn=mSub(I3,out(n,n)),R=mSub(P[0],out(v,v)),B=active(mMul(mMul(P[0],Qn),P[0])),
    exp=mAdd(active(R),mSc(active(out(v,v)),t0)),N=apply(Qn,mSc(P[0],.5)),q=tr(N),post=mSc(N,1/q);
  nearM(B,exp,'ambient original effect on occupied plane full rank 1,t');
  nearM(mMul(Qn,R),R,'derived intersection line lies in both existing faces');
  nearM(mMul(R,R),R,'intersection is rank-one projector');near(tr(R),1,'intersection rank');
  near(q,(1+t0)/2,'second original ambient branch density on first uniform rank2 state');
  near(tr(mMul(post,post)),(1+t0*t0)/(1+t0)**2,'old ambient poststate purity');
  near(tr(mMul(post,R)),1/(1+t0),'intersection eigenvalue in actual quantum output');
  near(tr(mMul(post,post))<1?1:0,1,'actual poststate not rank-one for t>0');
  for(let b of [.0,.2,.5,.9,1]){
   let rho=mAdd(mSc(R,b),mSc(out(v,v),1-b)),density=coeff*tr(apply(Qn,rho));
   near(density,coeff*(t0+(1-t0)*b),'ambient law density depends on intersection Born weight and residual');
  }
  report.ambientCases++;
 }
 // Normalized t Haar density for C^3 is 2(1-t).
 const N=50000;let a0=0,a1=0,mass=0,mean=0,purity=0;
 for(let i=0;i<N;i++){let t0=(i+.5)/N,w=2*(1-t0)/N;
  a0+=coeff*t0*w;a1+=coeff*(1-t0)*w;let born=coeff*(1+t0)/2*w;mass+=born;mean+=born*t0;purity+=born*(1+t0*t0)/(1+t0)**2;
 }
 test(Math.abs(a0-.5)<1e-9&&Math.abs(a1-1)<1e-9,'intersection marginal exact .5*I+R coefficients');
 test(Math.abs(mass-1)<1e-9&&Math.abs(mean-3/8)<1e-9,'actual second ambient overlap law normalized and mean');
 test(Math.abs(purity-(6*Math.log(2)-3.5))<1e-9,'mean second ambient purity exact integral');
 // Relative support-only Haar mean has a different map on rank2 than the full qutrit.
 const rel=(rho,S)=>mAdd(mSc(rho,1/3),mSc(S,1/3)),amb=rho=>mAdd(mSc(rho,5/8),mSc(I3,1/8)),
  rho0=mSc(P[2],.5),r0=mSc(P[0],.5),r1=mSc(mSub(I3,out(u,u)),.5),mix=mSc(mAdd(r0,r1),.5),premix=mSc(mAdd(rel(r0,P[0]),rel(r1,mSub(I3,out(u,u)))),.5),postmix=amb(mix),
  diff=mSub(postmix,premix);
 nearM(rel(r0,P[0]),r0,'uniform first support locally unchanged by relative mean');nearM(premix,mix,'mixture of rank2 uniform relative operations unchanged');
 nearM(diff,[[C(1/32),C(),C()],[C(),C(-1/16),C()],[C(),C(),C(1/32)]],'state-support adaptive law fails convex linearity exact witness');
 near(diff.reduce((s,r,i)=>s+Math.abs(r[i][0]),0)/2,1/16,'adaptive mixture trace distance');
 // Unified CP channel fixing all uniform rank2 states must fix I and all ray projections.
 for(let ph of [0,.4,Math.PI/2,2.5])for(let i=0;i<=8;i++){
  let v=ray(i/8,ph),R=out(v,v),comp=mSub(I3,R);nearM(mSub(I3,mSc(mSc(comp,.5),2)),R,'rank-two uniform states span all rank-one ray projectors with I');
  let skew=mAdd(mSc(R,.8),mSc(mSub(P[0],R),.2)),e=rel(skew,P[0]);
  test(norm(mSub(e,skew))>.1,'relative Haar law is not identity on a nonuniform rank2 source');
  report.mixtureControls++;
 }
 // In a rotationally covariant postselection diagnostic, selecting only t≤epsilon
 // approaches sharp relative Born but its total acceptance goes to zero.
 for(let eps of [.01,.05,.1,.25,.5,.75,1]){
  let acc=1.5*eps-.5*eps**3,floor=(1.5*eps**2-eps**3)/acc,coeffR=2*(1-floor);
  let accN=0,zeroN=0,oneN=0,N2=10000;
  for(let i=0;i<N2;i++){let t=(i+.5)*eps/N2,w=2*(1-t)*eps/N2;accN+=1.5*(1+t)/2*w;zeroN+=1.5*t*w;oneN+=1.5*w;}
  test(Math.abs(accN-acc)<1e-8,'exact threshold acceptance with original Haar density');
  test(Math.abs(zeroN/acc-floor)<1e-8,'conditioned intersection floor from original law');
  test(Math.abs(oneN/acc-(floor+coeffR))<1e-8,'conditional relative effect normalization');
  test(floor>0,'nonzero threshold never attains proper sharp relative outcome');
 }
 report.stock={maxSharpFailureOnSurvivor:.5,ambientMeanNormalOverlap:3/8,ambientMeanPurity:6*Math.log(2)-3.5,relativePurePurity:1,mixtureTV:1/16,
 intersectionCoefficients:[.5,1],relativeCoefficients:[0,2],coarseIntersectionDensityAtOrthogonalInput:.5};
 counts.archivedPrimitiveContinuationBoundary=report;
}


 
// §132: actual original discrete coordinate instrument, extremal support loss,
// exact predictive record compression, and continuous classical-output boundary.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I3=id(3),I9=id(9),Q=I3.map(x=>out(x,x)),P=Q.map(q=>mSub(I3,q)),K=P.map(q=>mSc(q,1/Math.sqrt(2))),
 tr=A=>A.reduce((s,r,i)=>s+r[i][0],0),apply=(A,B)=>mMul(mMul(A,B),dag(A)),sum=A=>A.reduce(mAdd),
 inner=(a,b)=>a.reduce((s,x,j)=>add(s,mul(conj(x),b[j])),C()),
 norm=v=>v.reduce((s,x)=>s+dot(x,x),0),
 rectMul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((a,v,k)=>add(a,mul(v,B[k][j])),C()))),
 rectDag=A=>A[0].map((_,j)=>A.map(r=>conj(r[j]))),
 pos2=(A,tol=1e-12)=>{let a=A[0][0][0],b=A[1][1][0];return a>=-tol&&b>=-tol&&a*b-dot(A[0][1],A[0][1])>=-tol},
 report={frameCases:0,wordCases:0,depthChecks:0,compressionCases:0,stock:{}};
 nearM(sum(K.map(k=>mMul(dag(k),k))),I3,'actual original coordinate-plane CP instrument complete');
 const basis=I3, tet=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]].map(r=>r.map(v=>C(v/Math.sqrt(3)))),
 rot=theta=>[[C(Math.cos(theta)),C(-Math.sin(theta)),C()],[C(Math.sin(theta)),C(Math.cos(theta)),C()],[C(),C(),C(1)]],
 mv=(A,v)=>A.map(r=>r.reduce((s,x,j)=>add(s,mul(x,v[j])),C())),
 frames=[{r:basis,w:[1/3,1/3,1/3],type:'original'},{r:tet,w:[.25,.25,.25,.25],type:'tetraDiagnostic'},
 ...[.1,.23,.49,.7,.99].map(p=>({r:[...basis,...tet],w:[...basis.map(()=>p/3),...tet.map(()=>(1-p)/4)],type:'mixture'}))];
 for(let f of frames)for(let theta of [0,.13,.7,1.2]){
  let r=f.r.map(v=>mv(rot(theta),v)),W=f.w;
  nearM(sum(r.map((x,k)=>mSc(out(x,x),W[k]))),mSc(I3,1/3),'finite isotropic normal frame resolution');
  for(let ni of r){
   let pi=mSub(I3,out(ni,ni)),contained=r.map((v,j)=>({v,w:W[j]})).filter(({v})=>dot(inner(ni,v),inner(ni,v))<1e-20),
    S=contained.length?sum(contained.map(({v,w})=>mSc(out(v,v),w))):mSc(I3,0),mass=contained.reduce((s,v)=>s+v.w,0),
    drop=mSc(mSub(mSc(pi,mass),S),1.5),limit=mSub(mSc(pi,.5),drop),
    niCheck=mv(limit,ni);
   near(norm(niCheck),0,'rank-loss bound supported on present plane');
   // Pick actual orthonormal basis of support for 2×2 PSD.
   let best=I3.map(x=>mv(pi,x)).sort((a,b)=>norm(b)-norm(a))[0],u=best.map(v=>sc(v,1/Math.sqrt(norm(best)))),
    other=I3.map(x=>mv(pi,x).map((v,k)=>add(v,sc(mul(u[k],inner(u,x)),-1)))).sort((a,b)=>norm(b)-norm(a))[0],
    v=other.map(q=>sc(q,1/Math.sqrt(norm(other)))),B=[u,v],compress=A=>B.map(x=>B.map(y=>inner(x,mv(A,y))));
   test(pos2(compress(drop))&&pos2(compress(limit)),'exact bound 0≤rank-drop effect≤P/2');
   near(tr(drop)/2,.75*mass,'uniform support rankloss probability .75 times mass');
   if(f.type==='original'){nearM(drop,mSc(pi,.5),'original coordinate instrument saturates all-state sharp upper bound');}
   if(f.type==='tetraDiagnostic'){nearM(drop,mSc(pi,0),'nonorthogonal finite tight frame never ranks down');}
   report.frameCases++;
  }
 }
 // Direct words of actual original coordinate instrument on uniform pin.
 const initial=mSc(I3,1/3),maskProj=mask=>I3.map((r,i)=>r.map((v,j)=>i===j?C(+( !(mask&(1<<i)))):C())),
 masks=[1,2,4,3,5,6],bits=m=>[0,1,2].filter(i=>m&(1<<i)).length,p=A=>K.map(k=>tr(apply(k,A))),
 pred=masks.map(m=>p(mSc(maskProj(m),1/(3-bits(m)))));
 for(let i=0;i<pred.length;i++)for(let j=i+1;j<pred.length;j++)test(pred[i].some((x,k)=>Math.abs(x-pred[j][k])>1e-10),'six distinct predictive classes for actual uniform pin');
 let frontier=[{mask:0,A:initial}];
 for(let n=1;n<=8;n++){
  let next=[],classMass=Array(8).fill(0);
  for(let {mask,A} of frontier)for(let i=0;i<3;i++){
   let m=mask|(1<<i),B=apply(K[i],A),expected=mSc(maskProj(m),1/(3*2**n));
   nearM(B,expected,'actual complete coordinate word state depends on excluded-label set not order');
   classMass[m]+=tr(B);report.wordCases++;if(tr(B)>0)next.push({mask:m,A:B});
  }
  near(classMass.reduce((a,b)=>a+b),1,'all viable words complete');
  for(let m of masks)near(classMass[m],bits(m)===1?2/(3*2**n):(2**n-2)/(3*2**n),'exact class mass');
  near(classMass[1]+classMass[2]+classMass[4],2**(1-n),'original exact probability rank2 remains');
  frontier=next;report.depthChecks++;
 }
 // Same unchanged coordinate instrument on any prior rank-two state: rank-drop
 // total exactly one half and relative conditional Kraus effects are sharp.
 for(let i=0;i<3;i++){
  let survivors=[0,1,2].filter(j=>j!==i);
  for(let j of survivors){let k=survivors.find(x=>x!==j);nearM(mMul(P[i],mMul(mMul(dag(K[j]),K[j]),P[i])),mSc(Q[k],.5),'old different-label branch is one half sharp relative ray effect');}
 }
 // Original 9D carrier/pointer coordinates partition into singleton and pair
 // classes. Compression onto these classes is an isometry on the old input,
 // but plain pointer trace is NOT the full-history unread map.
 const classProjectors=[...P.map((pi,i)=>I9.map((r,j)=>r.map((_,k)=>C(j===k&&Math.floor(j/3)===i&&j%3!==i?1:0)))),
 ...Q.map((q,i)=>out(I9[i*3+i],I9[i*3+i]))],
 compV=n=>{let a=2**(-n/2),b=Math.sqrt(1-2**(1-n));return I9.map((_,j)=>I3[0].map((_,i)=>C(j%3===i?(Math.floor(j/3)===i?b:a):0)));},
 reduceCarrier=A=>I3.map((r,i)=>r.map((_,j)=>[0,1,2].reduce((s,k)=>add(s,A[3*k+i][3*k+j]),C())));
 nearM(sum(classProjectors),I9,'six sufficient joint class projectors partition original 9D coordinates exactly');
 for(let n=1;n<=16;n++){
  let V=compV(n),a=2**(-n/2),b=Math.sqrt(1-2**(1-n)),rho=[[C(.4),C(.1,.06),C(.05)],[C(.1,-.06),C(.35),C(-.08,.02)],[C(.05),C(-.08,-.02),C(.25)]],
   O=rectMul(rectMul(V,rho),rectDag(V)),fullClass=[];nearM(rectMul(rectDag(V),V),I3,'compressed old coordinate word code remains isometric');
  for(let i=0;i<6;i++){
   let actual=reduceCarrier(apply(classProjectors[i],O)),mat=i<3?P[i]:Q[i-3],weight=i<3?a*a:b*b;
   nearM(actual,mSc(apply(mat,rho),weight),'compressed six classes reproduce original grouped CP maps');fullClass.push(actual);
  }
  let expected=rho.map((r,i)=>r.map((x,j)=>sc(x,i===j?1:2**(-n))));
  nearM(sum(fullClass),expected,'class dephasing reproduces full old unread law');
  let ordinary=reduceCarrier(O);
  nearM(ordinary,rho.map((r,i)=>r.map((x,j)=>sc(x,i===j?1:a*a+2*a*b))),'plain pointer trace differs by singleton-pair cross coherence');
  if(n===2)report.stock.compressedPlainCoherenceFactor=a*a+2*a*b;
  report.compressionCases++;
 }
 // Existing first coordinate writer on each source basis yields nonorthogonal
 // pure pointer states; stock Fourier read is source-blind. Record labels alone
 // identify surviving coordinate only once they differ.
 const pointer=I3.map((_,k)=>I3[0].map((_,i)=>C(i===k?0:1/Math.sqrt(2)))),piMat=pointer.map(a=>pointer.map(b=>inner(a,b)));
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)near(piMat[i][j][0],i===j?1:.5,'actual first coherent pointer state overlaps');
 const fourier=I3[0].map((_,j)=>I3[0].map((_,k)=>sc(C(Math.cos(2*Math.PI*j*k/3),Math.sin(2*Math.PI*j*k/3)),1/Math.sqrt(3))));
 for(let v of pointer)for(let j=0;j<3;j++)near(dot(inner(v,fourier[j]),inner(v,fourier[j])),j===0?2/3:1/6,'original stock Fourier outcome cannot locate surviving coordinate');
 // Haar plane incidence band probability, showing approximate finite trace
 // bound D(2epsilon-epsilon^2) for output labels. Exact theorem is by Fubini.
 for(let eps of [0,.001,.01,.05,.2,.5,1]){
  let m=0,N=2000;for(let i=0;i<N;i++){let q=eps*(i+.5)/N;m+=2*(1-q)*eps/N;}near(m,2*eps-eps*eps,'Haar incidence band exact probability');
 }
 report.stock.historyPredictiveVectors=pred;report.stock.uniformRank2AfterN='2^(1-n)';report.stock.approxIncidenceBoundD9ForOne=1-Math.sqrt(1-1/9);
 counts.archivedCoordinateContinuationAndRecord=report;
}


 
// §133: actual nonorthogonal closure geometry versus isotropic support transition.
{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),
 conj=z=>C(z[0],-z[1]),out=(v,w)=>v.map(x=>w.map(y=>mul(x,conj(y)))),
 nearM=(A,B,msg)=>A.forEach((r,i)=>r.forEach((v,j)=>{near(v[0],B[i][j][0],msg);near(v[1],B[i][j][1],msg)})),
 I3=id(3),z=I3[0],x=I3[1],u=I3[2],s=1/Math.sqrt(2),t=1/Math.sqrt(3),n1=[C(s),C(s),C()],n2=[C(t),C(t),C(t)],old=[z,n1,n2],
 Q=old.map(v=>out(v,v)),P=Q.map(q=>mSub(I3,q)),sum=A=>A.reduce(mAdd),
 tr=A=>A.reduce((s,r,i)=>s+r[i][0],0),apply=(A,B)=>mMul(mMul(A,B),dag(A)),
 inner=(a,b)=>a.reduce((s,x,j)=>add(s,mul(conj(x),b[j])),C()),norm=A=>A.flat().reduce((s,v)=>s+dot(v,v),0),
 mv=(A,v)=>A.map(r=>r.reduce((s,x,j)=>add(s,mul(x,v[j])),C())),
 report={frames:{},pairControls:0,oldCompletion:{}};
 const mubs=[...I3];for(let a=0;a<3;a++)for(let b=0;b<3;b++)mubs.push([0,1,2].map(k=>sc(C(Math.cos(2*Math.PI*(a*k*k+b*k)/3),Math.sin(2*Math.PI*(a*k*k+b*k)/3)),t)));
 const tet=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]].map(r=>r.map(v=>C(v*t))),
 S=sum(Q),pS=l=>l**3-3*l*l+1.5*l-1/6,
 bisect=(a,b)=>{let fa=pS(a);for(let k=0;k<80;k++){let m=(a+b)/2;if(fa*pS(m)<=0)b=m;else{a=m;fa=pS(a)}}return(a+b)/2},
 eig=[bisect(0,.2),bisect(.2,1),bisect(2,3)],
 realCross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],
 realNorm=a=>Math.sqrt(a.reduce((s,v)=>s+v*v,0)),ev=eig.map(l=>{let A=S.map((r,i)=>r.map((v,j)=>v[0]-(i===j?l:0))),r=[[0,1],[0,2],[1,2]].map(([i,j])=>realCross(A[i],A[j])).sort((a,b)=>realNorm(b)-realNorm(a))[0];return r.map(v=>C(v/realNorm(r)))});
 near(tr(S),3,'exact old normal frame trace');near(tr(mMul(S,S)),6,'exact old normal frame second trace');
 near(eig.reduce((a,b)=>a+b),3,'old Gram eigenvalue sum');near(eig.reduce((a,b)=>a*b),1/6,'old Gram determinant');
 for(let i=0;i<3;i++){
  near(pS(eig[i]),0,'exact characteristic root');mv(S,ev[i]).forEach((v,j)=>near(v[0],eig[i]*ev[i][j][0],'derived normal completion eigenvector'));
  for(let j=0;j<3;j++)near(inner(ev[i],ev[j])[0],+(i===j),'orthonormal eigendirections');
 }
 const w=1/(3*eig[2]),rema=eig.slice(0,2).map(l=>1/3-w*l),comp={r:[...old,...ev.slice(0,2)],w:[w,w,w,...rema],name:'oldFiveAtomDiagnostic'};
 const Z=S.map(r=>r.map(v=>Math.round(6*v[0]))); // exact integer Krylov determinant below
 let krylov= [[1,0,0],[1,1,0],[1,1,1]].map(v=>{let mulv=v=>Z.map(r=>r.reduce((s,x,j)=>s+x*v[j],0)),a=mulv(v),b=mulv(a);return v.reduce((s,x,i)=>s+x*realCross(a,b)[i],0)});
 for(let k of krylov)test(k!==0,'old normal overlaps every completion eigenray');
 nearM(sum(comp.r.map((v,i)=>mSc(out(v,v),comp.w[i]))),mSc(I3,1/3),'actual old normal equal-weight residual rank-two diagnostic completion');
 report.oldCompletion={eig,w,rema,oldTotal:3*w,krylov};
 let frames=[{r:I3,w:I3.map(()=>1/3),name:'originalCoordinate'},{r:tet,w:tet.map(()=>1/4),name:'tetraDiagnostic'},
 {r:mubs,w:mubs.map(()=>1/12),name:'fourMUBDiagnostic'},comp];
 for(let f of frames){
  nearM(sum(f.r.map((v,i)=>mSc(out(v,v),f.w[i]))),mSc(I3,1/3),'isotropic frame control');
  let ex=0,ex2=0,c=0,p0=0,p1=0,delta=0,pc=0,loss=0,same=0,rotate=0,normChange=0,planeChange=0,purity=0;
  for(let i=0;i<f.r.length;i++)for(let j=0;j<f.r.length;j++){
   let qi=out(f.r[i],f.r[i]),qj=out(f.r[j],f.r[j]),p=mSub(I3,qi),q=mSub(I3,qj),X=dot(inner(f.r[i],f.r[j]),inner(f.r[i],f.r[j])),base=f.w[i]*f.w[j],
    rho=mSc(p,.5),U=apply(q,rho),z0=tr(U),actual=base*1.5*z0,post=mSc(U,1/z0);
   near(z0,(1+X)/2,'exact conditional repeat face probability');
   let co=norm(mSub(mMul(qi,qj),mMul(qj,qi)));near(co,2*X*(1-X),'pairwise noncommutativity exact');
   near(tr(mMul(post,post)),(1+X*X)/(1+X)**2,'actual output purity from overlap');
   ex+=base*X;ex2+=base*X*X;c+=base*co;pc+=actual;purity+=actual*tr(mMul(post,post));planeChange+=actual*norm(mSub(p,q));
   if(X<1e-18){p0+=base;loss+=actual;let R=mMul(p,q);nearM(post,R,'orthogonal normals give exact rank-one intersection physical output');normChange+=actual*norm(mSub(p,R));}
   else{delta+=base*(1-X);if(1-X<1e-12){p1+=base;same+=actual;nearM(post,rho,'same plane repeat leaves uniform prior unchanged');}else rotate+=actual;normChange+=actual*norm(mSub(p,q));}
   report.pairControls++;
  }
  near(ex,1/3,'first-moment isotropy fixes mean overlap');near(pc,1,'actual joint mass normalized');near(c,2*(1/3-ex2),'commutator mean determined by second overlap moment');
  near(loss,.75*p0,'rank loss probes atom at exact orthogonality');near(same,1.5*p1,'same support probes atom at exact equality');near(loss+same+rotate,1,'three outcomes exhaustive');
  near(.5-loss,.75*delta,'exact rank loss deficit from nonorthogonal pair residue');
  test(loss<=.5-3*c/8+1e-12,'linear noncommuting tradeoff');
  test(loss<=.75*(1-1/(3-4.5*c))+1e-12,'second-moment Cauchy bound on orthogonal atom');
  near(planeChange,1+3*c/4,'mean face projector change determined by commutator mean');
  near(normChange,1+3*c/4-loss,'mean actual occupied support change includes rank drop correction');
  test(purity<=.75-3*c/16+1e-12&&purity>=.75-3*c/8-1e-12,'purity gain and commutator tradeoff');
  test(c>=-1e-12&&c<=1/3+1e-12,'universal complex qutrit commutator bounds');
  report.frames[f.name]={ex2,c,loss,same,rotate,planeChange,normChange,purity};
 }
 // Same complete unread CPTP map for the 2-design versus original Haar,
 // despite different conditional support loss. Check all matrix units and powers.
 const mP=mubs.map(v=>mSub(I3,out(v,v))),mChannel=A=>sum(mP.map(q=>mSc(apply(q,A),1/8))),
   haarChannel=A=>mAdd(mSc(A,5/8),mSc(I3,tr(A)/8));
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){
   const A=out(I3[i],I3[j]);nearM(mChannel(A),haarChannel(A),'MUB complete unread channel equals original Haar on every matrix unit');
   let state=A;for(let n=1;n<=8;n++){state=mChannel(state);nearM(state,mAdd(mSc(A,(5/8)**n),mSc(I3,(1-(5/8)**n)*tr(A)/3)),'identical original unread repeat law at every tested depth');}
 }
 report.sameUnreadChannelMUBHaar=true;
 let m=report.frames.fourMUBDiagnostic;near(m.ex2,1/6,'finite four-MUB second moment equals Haar');near(m.loss,1/8,'finite second-design nonzero support loss');near(m.purity,21/32,'exact MUB mean purity');
 near(report.frames.originalCoordinate.loss,.5,'original commuting maximal loss');near(report.frames.originalCoordinate.c,0,'old coordinate phase commutator zero');
 let c=report.frames.oldFiveAtomDiagnostic;let w0=w,w1=w,w2=w;
 test(c.c>=w0*w1+(8/9)*(w0*w2+w1*w2)-1e-12,'inhabited old noncommuting ray weights force positive average commutator');
 test(c.loss<=.5-.75*w0*w1-w0*w2-.5*w1*w2+1e-12,'actual old nonorthogonal pairs force rank-drop deficit in any completion');
 near(c.loss,1.5*rema[0]*rema[1],'diagnostic completion only two extra eigenrays orthogonal');
 // Actual original old M closure still phase-sensitive; old coordinate repeated
 // effects are diagonal and invariant to changes of input coherence.
 let K=mMul(mMul(mMul(P[0],P[2]),P[1]),P[0]),K1=mMul(Q[1],P[0]),K3=mMul(mMul(mMul(Q[0],P[2]),P[1]),P[0]),
  pplus=[C(),C(s),C(s)],pminus=[C(),C(s),C(-s)],diff=mSub(out(pplus,pplus),out(pminus,pminus));
 near(tr(apply(K3,diff)),1/3,'actual old third loss distinguishes aligned phase');
 near(tr(apply(K,diff)),-1/3,'actual old survivor opposite distinction');
 near(tr(apply(K1,diff)),0,'actual old first coordinate-population branch phase blind');
 for(let a of I3)for(let b of I3){let Ka=mSc(mSub(I3,out(a,a)),s),Kb=mSc(mSub(I3,out(b,b)),s);near(tr(apply(mMul(Kb,Ka),diff)),0,'old commuting coordinate words phase blind on actual active pair');}
 // Exact Haar moment check. Haar nonorthogonal almost surely, unlike MUB,
 // despite the same first and second moment and mean face shift.
 let haar={ex2:1/6,c:1/3,loss:0,same:0,rotate:1,planeChange:1.25,normChange:1.25,purity:6*Math.log(2)-3.5};
 let N=20000,pur=0,e2=0;for(let i=0;i<N;i++){let q=(i+.5)/N,w=2*(1-q)/N;e2+=w*q*q;pur+=w*.75*(1+q*q)/(1+q);}
 test(Math.abs(e2-haar.ex2)<1e-8,'Haar second moment');test(Math.abs(pur-haar.purity)<1e-8,'Haar actual mean purity');
 report.frames.Haar=haar;
 counts.archivedGeometryPruningTradeoff=report;
}


{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),zero=n=>mSc(id(n),0),I=id(3),tr=M=>M.reduce((a,r,k)=>add(a,r[k]),C()),norm=v=>Math.sqrt(v.reduce((a,z)=>a+z[0]**2+z[1]**2,0)),conj=z=>C(z[0],-z[1]),outer=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),unit=v=>v.map(z=>sc(z,1/norm(v))),mv=(M,v)=>M.map(r=>r.reduce((a,z,j)=>add(a,mul(z,v[j])),C())),scalar=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),pr=v=>outer(v,v),mn=(a,b,tag)=>{for(let i=0;i<a.length;i++)for(let j=0;j<a[i].length;j++)for(let k=0;k<2;k++)near(a[i][j][k],b[i][j][k],tag)},kron=(a,b)=>a.flatMap(r=>b.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),F=[mSc(I,1/Math.sqrt(3)),[[C(1),C(),C()],[C(),C(-1),C()],[C(),C(),C()]].map(r=>r.map(z=>sc(z,1/Math.sqrt(2)))),[[C(1),C(),C()],[C(),C(1),C()],[C(),C(),C(-2)]].map(r=>r.map(z=>sc(z,1/Math.sqrt(6))))];
 for(let [i,j] of [[0,1],[0,2],[1,2]]){let E=outer(I[i],I[j]);F.push(mSc(mAdd(E,dag(E)),1/Math.sqrt(2)),scalar(mSub(E,dag(E)),C(0,1/Math.sqrt(2))))}
 const op=M=>F.map(f=>tr(mMul(dag(f),M))),kap=(Math.sqrt(1+2*5/6)-Math.sqrt(1-5/6))**2/12,blocks=F.map((f,j)=>mSc(f,Math.sqrt(j?kap:3*(1-3*kap)+kap))),read=(v)=>blocks.reduce((a,b,j)=>mAdd(a,scalar(b,sc(conj(v[j]),3))),zero(3)),token=(Q,th)=>op(mAdd(mSc(I,1/(3*Math.sqrt(3))),scalar(mSub(Q,mSc(I,1/3)),sc(C(Math.cos(th),Math.sin(th)),2/Math.sqrt(3))))),K=(Q,th)=>scalar(mAdd(scalar(I,add(C(2),sc(C(Math.cos(th),-Math.sin(th)),-1))),scalar(Q,sc(C(Math.cos(th),-Math.sin(th)),3))),C(1/Math.sqrt(6))),act=(k,r)=>mMul(mMul(k,r),dag(k));
 near(kap,1/8,'same strength');for(let i=0;i<9;i++)for(let j=0;j<9;j++)near(tr(mMul(F[i],F[j]))[0],+(i===j),'archived basis');mn(blocks.reduce((a,b)=>mAdd(a,mMul(dag(b),b)),zero(3)),I,'archived isometry');
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){let E=outer(I[i],I[j]);mn(blocks.reduce((a,b)=>mAdd(a,act(b,E)),zero(3)),mAdd(mSc(E,5/8),mSc(I,+(i===j)/8)),'unread exact units')}
 let phases=[0,Math.PI,Math.acos(-1/4),-Math.acos(-1/4),.3,1.2,2.8];let rays=I.slice();for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let phase of [C(1),C(0,1)])rays.push(unit(I[i].map((z,k)=>add(z,mul(phase,I[j][k])))));
 for(let j=1;j<=36;j++)rays.push(unit([C(Math.sin(j*.7),Math.cos(j*.6)),C(Math.cos(j*.4),Math.sin(j*.8)),C(Math.sin(j*.3),Math.cos(j*.9))]));
 let s=1/Math.sqrt(2),t=1/Math.sqrt(3),z=I[0],x=I[1],u=I[2],n1=unit([C(1),C(1),C()]),n2=unit([C(1),C(1),C(1)]),Uz=[[s,s,0],[-s,s,0],[0,0,1]].map(r=>r.map(v=>C(v))),Ux=[[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]].map(r=>r.map(v=>C(v))),U=[Uz,Ux,I].reduce((a,b,i)=>mAdd(a,kron(pr(I[i]),b)),zero(9)),P=[z,n1,n2].map(v=>mSub(I,pr(v))),[P0,P1,P2]=P,Q0=pr(z),Q1=pr(n1),Q2=pr(n2),legs=[Q0,mMul(Q1,P0),mMul(mMul(Q2,P1),P0),mMul(mMul(mMul(Q0,P2),P1),P0),mMul(mMul(mMul(P0,P2),P1),P0)],E=legs.map(k=>mMul(dag(k),k)),effects=E.map(e=>kron(I,e)),a=x.flatMap(v=>n2.map(w=>mul(v,w))),b=u.flatMap(v=>z.map(w=>mul(v,w))),rho=mAdd(mAdd(mSc(pr(a),9/14),mSc(pr(b),5/14)),mSc(mAdd(outer(a,b),outer(b,a)),-Math.sqrt(3)/7));
 const pOf=(k)=>{let out=act(U,act(kron(k,I),rho));return effects.map(e=>tr(mMul(e,out))[0])};
 let witnesses={};let qn=0;
 for(let ray of rays){let Q=pr(ray),p=ray.map(v=>v[0]**2+v[1]**2),v0=token(Q,0),vpi=token(Q,Math.PI);for(let j=0;j<9;j++)for(let l=0;l<2;l++)near(vpi[j][l],v0[j][l]*(j?-1:1),'scalar reflection');for(let th of phases){let v=token(Q,th),k=read(v),c=Math.cos(th),ef=mAdd(mSc(I,(5-4*c)/6),mSc(Q,(3+12*c)/6));near(norm(v),1,'token norm');mn(k,K(Q,th),'exact contraction');mn(mMul(dag(k),k),ef,'effect phase');near(tr(ef)[0],3,'uniform density');
 let po=pOf(k);near(po.reduce((a,b)=>a+b,0),(5-4*c)/6+(3+12*c)/6*((9*p[1]+5*p[2])/14-2/7*(ray[1][0]*ray[2][0]+ray[1][1]*ray[2][1])),'actual q mass');near(po[2],(9/14*p[0]*p[1]+p[1]*p[2])/6,'actual K2 phase blindness');let base=pOf(read(v0));for(let i=1;i<5;i++)near(po[i],base[i],'all nonzero-index ordered flags phase blind');
 if(qn===rays.length-36-1){} // diagnostic below uses exact n2 explicitly.
 }
 mn(read(v0),mAdd(mSc(I,1/Math.sqrt(6)),mSc(Q,Math.sqrt(3/2))),'positive weak original');mn(read(vpi),mSc(mSub(I,Q),Math.sqrt(3/2)),'sharp original');
 mn(mMul(dag(read(token(Q,Math.acos(-1/4)))),read(token(Q,Math.acos(-1/4)))),I,'unitary no information');
 let delta=mSc(mSub(act(read(v0),I),act(read(vpi),I)),1/3);mn(delta,mSc(mSub(Q,mSc(I,1/3)),4/3),'uniform conditional contrast');
 near(tr(mMul(E[2],delta))[0],4/9*(p[2]-1/3),'direct old K2 alternate routing');
 qn++;
 }
 let plus=pOf(read(token(pr(unit([C(1),C(1),C(0,1)])),0))),minus=pOf(read(token(pr(unit([C(1),C(1),C(0,1)])),Math.PI))),flat=pOf(read(token(pr(unit([C(1),C(1),C(0,1)])),Math.acos(-1/4))));near(plus.reduce((a,b)=>a+b),1,'matched original mass plus');near(minus.reduce((a,b)=>a+b),1,'matched original mass minus');near(plus[2],minus[2],'same native receiver bit');for(let i=0;i<5;i++)near(plus[i],minus[i],'matched q old flags');let rayW=unit([C(1),C(1),C(0,1)]),dout=mSub(act(U,act(kron(read(token(pr(rayW),0)),I),rho)),act(U,act(kron(read(token(pr(rayW),Math.PI)),I),rho))),red=I.map((r,i)=>r.map((_,j)=>[0,1,2].reduce((a,k)=>add(a,dout[3*k+i][3*k+j]),C())));witnesses.red=red;let expected=[[C(),C(0,4/21),C(0,4/21)],[C(0,-4/21),C(),C()],[C(0,-4/21),C(),C()]];mn(red,expected,'matched retained coherence witness');for(let k of legs)mn(act(k,red),zero(3),'all first old branches erase difference');near(tr(mMul(red,red))[0],4*(4/21)**2,'trace distance from rank-two coherence');witnesses.traceDistance=4*Math.sqrt(2)/21;witnesses={...witnesses,plus,minus,flat,tv:plus.reduce((a,p,i)=>a+Math.abs(p-minus[i]),0)/2};
 // Twirl's rank-one token moment: integrate with a 3x3 simplex quadrature and four phases.
 let nodes=[(1-Math.sqrt(3/5))/2,.5,(1+Math.sqrt(3/5))/2],weights=[5/18,4/9,5/18];
 for(let th of phases){let M=zero(9);for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let k=0;k<4;k++)for(let l=0;l<4;l++){let h=nodes[i],f=nodes[j],r=[C(Math.sqrt(h)),sc(C(Math.cos(k*Math.PI/2),Math.sin(k*Math.PI/2)),Math.sqrt((1-h)*f)),sc(C(Math.cos(l*Math.PI/2),Math.sin(l*Math.PI/2)),Math.sqrt((1-h)*(1-f)))]; M=mAdd(M,mSc(pr(token(pr(r),th)),9*2*(1-h)*weights[i]*weights[j]/16))}mn(M,id(9),'complete read orbit')}
 near(4/9*16/81,64/729,'direct joint TV');
 counts.originalWriterPhaseOrbit={rays:rays.length,phases:phases.length,actualReceiverWitness:witnesses};
}

{
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),zero=n=>mSc(id(n),0),I=id(3),tr=M=>M.reduce((a,r,k)=>add(a,r[k]),C()),norm=v=>Math.sqrt(v.reduce((a,z)=>a+z[0]**2+z[1]**2,0)),conj=z=>C(z[0],-z[1]),outer=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),unit=v=>v.map(z=>sc(z,1/norm(v))),mv=(M,v)=>M.map(r=>r.reduce((a,z,j)=>add(a,mul(z,v[j])),C())),scalar=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),pr=v=>outer(v,v),mn=(a,b,tag)=>{for(let i=0;i<a.length;i++)for(let j=0;j<a[i].length;j++)for(let k=0;k<2;k++)near(a[i][j][k],b[i][j][k],tag)},kron=(a,b)=>a.flatMap(r=>b.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),F=[mSc(I,1/Math.sqrt(3)),[[C(1),C(),C()],[C(),C(-1),C()],[C(),C(),C()]].map(r=>r.map(z=>sc(z,1/Math.sqrt(2)))),[[C(1),C(),C()],[C(),C(1),C()],[C(),C(),C(-2)]].map(r=>r.map(z=>sc(z,1/Math.sqrt(6))))];
 for(let [i,j] of [[0,1],[0,2],[1,2]]){let E=outer(I[i],I[j]);F.push(mSc(mAdd(E,dag(E)),1/Math.sqrt(2)),scalar(mSub(E,dag(E)),C(0,1/Math.sqrt(2))))}
 const op=M=>F.map(f=>tr(mMul(dag(f),M))),kap=(Math.sqrt(1+2*5/6)-Math.sqrt(1-5/6))**2/12,blocks=F.map((f,j)=>mSc(f,Math.sqrt(j?kap:3*(1-3*kap)+kap))),read=(v)=>blocks.reduce((a,b,j)=>mAdd(a,scalar(b,sc(conj(v[j]),3))),zero(3)),token=(Q,th)=>op(mAdd(mSc(I,1/(3*Math.sqrt(3))),scalar(mSub(Q,mSc(I,1/3)),sc(C(Math.cos(th),Math.sin(th)),2/Math.sqrt(3))))),K=(Q,th)=>scalar(mAdd(scalar(I,add(C(2),sc(C(Math.cos(th),-Math.sin(th)),-1))),scalar(Q,sc(C(Math.cos(th),-Math.sin(th)),3))),C(1/Math.sqrt(6))),act=(k,r)=>mMul(mMul(k,r),dag(k));
 near(kap,1/8,'same strength');for(let i=0;i<9;i++)for(let j=0;j<9;j++)near(tr(mMul(F[i],F[j]))[0],+(i===j),'archived basis');mn(blocks.reduce((a,b)=>mAdd(a,mMul(dag(b),b)),zero(3)),I,'archived isometry');
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){let E=outer(I[i],I[j]);mn(blocks.reduce((a,b)=>mAdd(a,act(b,E)),zero(3)),mAdd(mSc(E,5/8),mSc(I,+(i===j)/8)),'unread exact units')}
 let phases=[0,Math.PI,Math.acos(-1/4),-Math.acos(-1/4),.3,1.2,2.8];let rays=I.slice();for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let phase of [C(1),C(0,1)])rays.push(unit(I[i].map((z,k)=>add(z,mul(phase,I[j][k])))));
 for(let j=1;j<=36;j++)rays.push(unit([C(Math.sin(j*.7),Math.cos(j*.6)),C(Math.cos(j*.4),Math.sin(j*.8)),C(Math.sin(j*.3),Math.cos(j*.9))]));
 let s=1/Math.sqrt(2),t=1/Math.sqrt(3),z=I[0],x=I[1],u=I[2],n1=unit([C(1),C(1),C()]),n2=unit([C(1),C(1),C(1)]),Uz=[[s,s,0],[-s,s,0],[0,0,1]].map(r=>r.map(v=>C(v))),Ux=[[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]].map(r=>r.map(v=>C(v))),U=[Uz,Ux,I].reduce((a,b,i)=>mAdd(a,kron(pr(I[i]),b)),zero(9)),P=[z,n1,n2].map(v=>mSub(I,pr(v))),[P0,P1,P2]=P,Q0=pr(z),Q1=pr(n1),Q2=pr(n2),legs=[Q0,mMul(Q1,P0),mMul(mMul(Q2,P1),P0),mMul(mMul(mMul(Q0,P2),P1),P0),mMul(mMul(mMul(P0,P2),P1),P0)],E=legs.map(k=>mMul(dag(k),k)),effects=E.map(e=>kron(I,e)),a=x.flatMap(v=>n2.map(w=>mul(v,w))),b=u.flatMap(v=>z.map(w=>mul(v,w))),rho=mAdd(mAdd(mSc(pr(a),9/14),mSc(pr(b),5/14)),mSc(mAdd(outer(a,b),outer(b,a)),-Math.sqrt(3)/7));

 const qs=unit([C(1),C(1),C(0,1)]),rp=act(U,act(kron(K(pr(qs),0),I),rho)),rm=act(U,act(kron(K(pr(qs),Math.PI),I),rho)),D=mSub(rp,rm),red=A=>I.map((r,i)=>r.map((_,j)=>[0,1,2].reduce((a,k)=>add(a,A[3*k+i][3*k+j]),C()))),block=(A,i,j)=>I.map((r,k)=>r.map((_,l)=>A[3*i+k][3*j+l])),probs=A=>effects.map(e=>tr(mMul(e,A))[0]),depol=A=>mAdd(mSc(A,7/8),mSc(kron(I,red(A)),1/24)),round=A=>act(U,depol(A)),cut=mSub(I,pr(z)),isSkew=A=>{for(let i=0;i<3;i++)for(let j=0;j<3;j++){near(A[i][j][0],0,'pure imaginary');near(A[i][j][1],-A[j][i][1],'antisymmetric')}},A=Math.sqrt(6)/7,B=Math.sqrt(6)/21,G=Math.sqrt(3)/7;
 near(tr(rp)[0],1,'matched source plus');near(tr(rm)[0],1,'matched source minus');for(let i=0;i<3;i++)for(let j=0;j<3;j++)mn(mMul(mMul(cut,block(D,i,j)),cut),zero(3),'one common z reference per term');
 mn(block(D,0,1),[[C(A,B),C(),C()],[C(0,-B),C(),C()],[C(G),C(),C()]],'exact old source cross block');mn(block(D,0,0),zero(3),'zero z diagonal');for(let ii of [1,2])mn(block(D,ii,ii),[[C(),C(0,2/21),C(0,2/21)],[C(0,-2/21),C(),C()],[C(0,-2/21),C(),C()]],'old diagonal phase');
 let d0=D;for(let step=0;step<=16;step++){for(let ii=0;ii<3;ii++)isSkew(block(d0,ii,ii));probs(d0).forEach(p=>near(p,0,'all unread flags blind'));d0=round(d0)}
 for(let route of [D,act(U,D),depol(D),round(D)])probs(route).forEach(p=>near(p,0,'unread or no call control'));
 let gains=[];for(let q of rays.slice(0,9)){let k=kron(mSc(mAdd(I,pr(q)),1/Math.sqrt(2)),I),d=act(k,D);let pre=probs(d),post=probs(act(U,d));for(let ii=1;ii<5;ii++)near(pre[ii],0,'before original recontact non-K0 blind');near(pre[0],tr(d)[0],'before recontact only q mass');near(post.reduce((a,b)=>a+b,0),pre[0],'actual stock mass balance');gains.push({mass:pre[0],after:post})}
 const qM=unit([C(1),C(1/Math.sqrt(10),3/Math.sqrt(10)),C()]),kM=kron(mSc(mAdd(I,pr(qM)),1/Math.sqrt(2)),I),p2=act(kM,rp),m2=act(kM,rm),matched=mSub(p2,m2),out=act(U,matched),w=[C(),C(Math.sqrt(6)/(7*Math.sqrt(10))),C(Math.sqrt(3)/(7*Math.sqrt(10)))],H=mAdd(outer(w,z),outer(z,w)),exact=mSc(mAdd(act(Uz,H),act(Ux,H)),3/8),realPart=M=>M.map(r=>r.map(v=>C(v[0]))),g0=(5*Math.sqrt(6)+2*Math.sqrt(3))/(56*Math.sqrt(10)),g2=-((t-1)*Math.sqrt(2)+1+t)/(56*Math.sqrt(10)),mass=tr(p2)[0],gap=probs(out);
 near(tr(m2)[0],mass,'second q density matched');near(tr(matched)[0],0,'no label mass gap');probs(matched).forEach(p=>near(p,0,'all flags before recontact matched'));mn(realPart(red(out)),exact,'exact real recontact difference');near(gap[0],g0,'exact old K0 contrast');near(gap[2],g2,'exact old K2 contrast');near(gap.reduce((a,b)=>a+b,0),0,'zero matched mass');for(let k=1;k<5;k++)test(gap[k]<0,'all other old flags opposite sign');
 // Whole balanced z/x ray family: phase-linear trace and flag law analytically from shared source block.
 for(let j=0;j<64;j++){let theta=j*Math.PI/32,e=C(Math.cos(theta),Math.sin(theta)),ray=unit([C(1),e,C()]),kr=kron(mSc(mAdd(I,pr(ray)),1/Math.sqrt(2)),I),d=act(kr,D),trace=tr(d)[0],w=mv(scalar(block(D,0,1),e),z).map(v=>C(v[0])),H=mAdd(outer(w,z),outer(z,w)),exact=mSc(mAdd(act(Uz,H),act(Ux,H)),3/8);near(trace,1.5*(A*Math.cos(theta)-B*Math.sin(theta)),'second mass sinusoid');mn(realPart(red(act(U,d))),exact,'phase family exact real state')}
 const eps=g0/8,lower=g0/2*eps**4;test(lower>0,'whole Haar joint record strict TV gain');
 counts.originalRecontactMatchedHistory={gains,matched:{mass,gap,conditionalTV:g0/mass,unnormalizedGap:g0,K2:g2,HaarGainLower:lower},unreadDepth:16};
}

{
const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),zero=n=>mSc(id(n),0),I=id(3),tr=M=>M.reduce((a,r,k)=>add(a,r[k]),C()),norm=v=>Math.sqrt(v.reduce((a,z)=>a+z[0]**2+z[1]**2,0)),conj=z=>C(z[0],-z[1]),outer=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),unit=v=>v.map(z=>sc(z,1/norm(v))),mv=(M,v)=>M.map(r=>r.reduce((a,z,j)=>add(a,mul(z,v[j])),C())),scalar=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),pr=v=>outer(v,v),mn=(a,b,tag)=>{for(let i=0;i<a.length;i++)for(let j=0;j<a[i].length;j++)for(let k=0;k<2;k++)near(a[i][j][k],b[i][j][k],tag)},kron=(a,b)=>a.flatMap(r=>b.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),F=[mSc(I,1/Math.sqrt(3)),[[C(1),C(),C()],[C(),C(-1),C()],[C(),C(),C()]].map(r=>r.map(z=>sc(z,1/Math.sqrt(2)))),[[C(1),C(),C()],[C(),C(1),C()],[C(),C(),C(-2)]].map(r=>r.map(z=>sc(z,1/Math.sqrt(6))))];
 for(let [i,j] of [[0,1],[0,2],[1,2]]){let E=outer(I[i],I[j]);F.push(mSc(mAdd(E,dag(E)),1/Math.sqrt(2)),scalar(mSub(E,dag(E)),C(0,1/Math.sqrt(2))))}
 const op=M=>F.map(f=>tr(mMul(dag(f),M))),kap=(Math.sqrt(1+2*5/6)-Math.sqrt(1-5/6))**2/12,blocks=F.map((f,j)=>mSc(f,Math.sqrt(j?kap:3*(1-3*kap)+kap))),read=(v)=>blocks.reduce((a,b,j)=>mAdd(a,scalar(b,sc(conj(v[j]),3))),zero(3)),token=(Q,th)=>op(mAdd(mSc(I,1/(3*Math.sqrt(3))),scalar(mSub(Q,mSc(I,1/3)),sc(C(Math.cos(th),Math.sin(th)),2/Math.sqrt(3))))),K=(Q,th)=>scalar(mAdd(scalar(I,add(C(2),sc(C(Math.cos(th),-Math.sin(th)),-1))),scalar(Q,sc(C(Math.cos(th),-Math.sin(th)),3))),C(1/Math.sqrt(6))),act=(k,r)=>mMul(mMul(k,r),dag(k));
 near(kap,1/8,'same strength');for(let i=0;i<9;i++)for(let j=0;j<9;j++)near(tr(mMul(F[i],F[j]))[0],+(i===j),'archived basis');mn(blocks.reduce((a,b)=>mAdd(a,mMul(dag(b),b)),zero(3)),I,'archived isometry');
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){let E=outer(I[i],I[j]);mn(blocks.reduce((a,b)=>mAdd(a,act(b,E)),zero(3)),mAdd(mSc(E,5/8),mSc(I,+(i===j)/8)),'unread exact units')}
 let phases=[0,Math.PI,Math.acos(-1/4),-Math.acos(-1/4),.3,1.2,2.8];let rays=I.slice();for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let phase of [C(1),C(0,1)])rays.push(unit(I[i].map((z,k)=>add(z,mul(phase,I[j][k])))));
 for(let j=1;j<=36;j++)rays.push(unit([C(Math.sin(j*.7),Math.cos(j*.6)),C(Math.cos(j*.4),Math.sin(j*.8)),C(Math.sin(j*.3),Math.cos(j*.9))]));
 let s=1/Math.sqrt(2),t=1/Math.sqrt(3),z=I[0],x=I[1],u=I[2],n1=unit([C(1),C(1),C()]),n2=unit([C(1),C(1),C(1)]),Uz=[[s,s,0],[-s,s,0],[0,0,1]].map(r=>r.map(v=>C(v))),Ux=[[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]].map(r=>r.map(v=>C(v))),U=[Uz,Ux,I].reduce((a,b,i)=>mAdd(a,kron(pr(I[i]),b)),zero(9)),P=[z,n1,n2].map(v=>mSub(I,pr(v))),[P0,P1,P2]=P,Q0=pr(z),Q1=pr(n1),Q2=pr(n2),legs=[Q0,mMul(Q1,P0),mMul(mMul(Q2,P1),P0),mMul(mMul(mMul(Q0,P2),P1),P0),mMul(mMul(mMul(P0,P2),P1),P0)],E=legs.map(k=>mMul(dag(k),k)),effects=E.map(e=>kron(I,e)),a=x.flatMap(v=>n2.map(w=>mul(v,w))),b=u.flatMap(v=>z.map(w=>mul(v,w))),rho=mAdd(mAdd(mSc(pr(a),9/14),mSc(pr(b),5/14)),mSc(mAdd(outer(a,b),outer(b,a)),-Math.sqrt(3)/7));


 const qs=unit([C(1),C(1),C(0,1)]),rp=act(U,act(kron(K(pr(qs),0),I),rho)),rm=act(U,act(kron(K(pr(qs),Math.PI),I),rho)),D=mSub(rp,rm),B=F.map((f,j)=>kron(mSc(f,Math.sqrt(j?1/24:8/3)),I)),M=B.map(b=>mMul(U,b)),T=(state)=>effects.map(e=>M.map(a=>M.map(b=>tr(mMul(e,mMul(mMul(a,state),dag(b))))))),tp=T(rp),tm=T(rm),diff=tp.map((a,i)=>mSub(a,tm[i])),sum=(xs,n)=>xs.reduce((a,b)=>mAdd(a,b),zero(n)),tot=sum(diff,9),fourier=Array.from({length:9},(_,k)=>Array.from({length:9},(_,j)=>sc(C(Math.cos(2*Math.PI*j*k/9),Math.sin(2*Math.PI*j*k/9)),1/3))),expect=(e,v)=>tr(mMul(e,pr(v)))[0],
 readRows=mats=>{let rows=fourier.map(q=>mats.map(e=>expect(e,q))),mass=rows.map(r=>r.reduce((a,b)=>a+b,0)),TV=rows.flat().reduce((a,b)=>a+Math.abs(b),0)/2,TVq=mass.reduce((a,b)=>a+Math.abs(b),0)/2;return {rows,mass,TV,TVq}},
 plus=readRows(tp),minus=readRows(tm),res=readRows(diff),bp=readRows(diff.map(M=>M.map((r,i)=>r.map((v,j)=>(i===0)===(j===0)?v:C()))));
 for(let i=0;i<5;i++){mn(dag(diff[i]),diff[i],'Hermitian record operator');for(let j=0;j<9;j++)for(let p=0;p<2;p++)near(diff[i][j][j][p],0,'complete coordinate read blind')}
 near(tr(tot)[0],0,'whole second record difference traceless');mn(sum(fourier.map(pr),9),id(9),'original formula Fourier resolves token identity');for(let s of [plus,minus])near(s.mass.reduce((a,b)=>a+b),1,'full record law normalized');for(let k=0;k<9;k++)for(let l=0;l<5;l++)near(plus.rows[k][l]-minus.rows[k][l],res.rows[k][l],'full outcomes exact difference');
 near(res.TV,.08262112240332357,'complete Fourier+flag TV');near(res.TVq,.06907367930557083,'Fourier-only TV');test(res.TV>res.TVq,'retained Fourier flag strictly gains');near(bp.TV,.028617640408234356,'scalar sector dephased total TV');near(bp.TVq,.02602066099664069,'scalar sector dephased token TV');test(bp.TV>bp.TVq,'traceless coherence sufficient after first resolved record');
 // Exact actual two-writer stack, no intermediate token read. Late contraction in either token order and direct old amplitude.
 let A1=blocks.map(f=>kron(f,I)),W=M.map(b=>A1.map(a=>mMul(mMul(b,U),a))),prod=a=>sum(a.map(m=>mMul(dag(m),m)),9);mn(prod(W.flat()),id(9),'actual composed stack isometry');
 const combine=(arr,vs)=>sum(arr.map((m,i)=>scalar(m,conj(vs[i]))),9),vd=q=>token(pr(q),0),
 probes=[...fourier,vd(unit([C(1),C(1/Math.sqrt(10),3/Math.sqrt(10)),C()])).map(v=>sc(v,3)),vd(n2).map(v=>sc(v,3))];
 for(let q1 of [qs,n2,unit([C(1),C(0,1),C()])])for(let th of [0,Math.PI,Math.acos(-1/4)]){let v1=token(pr(q1),th).map(v=>sc(v,3)),k1=kron(K(pr(q1),th),I);for(let v2 of probes){let vLate=combine(W.map(r=>combine(r,v1)),v2),vReverse=combine(A1.map((_,i)=>combine(W.map(r=>r[i]),v2)),v1),direct=mMul(mMul(mMul(U,combine(B,v2)),U),k1);mn(vLate,vReverse,'late token read order');mn(vLate,direct,'same old carrier history without feedforward');let a=act(vLate,rho),b=act(direct,rho);mn(a,b,'same final conditional carrier');for(let e of effects)near(tr(mMul(e,a))[0],tr(mMul(e,b))[0],'old outcome law identical');}}
 // Scalar-sector dephasing of first token exactly erases weak-vs-sharp read effect, independent of everything downstream.
 const vPlus=token(pr(qs),0),vMinus=token(pr(qs),Math.PI),deblock=M=>M.map((r,i)=>r.map((v,j)=>(i===0)===(j===0)?v:C()));
 mn(deblock(pr(vPlus)),deblock(pr(vMinus)),'first scalar/traceless block dephasing identifies opposite readers');
 counts.deferredRecordCustody={fourierTotal:res.TV,fourierOnly:res.TVq,fourierGain:res.TV-res.TVq,scalarBlockDephasedTotal:bp.TV,scalarBlockDephasedOnly:bp.TVq,scalarBlockDephasedGain:bp.TV-bp.TVq,uniformColumn:res.rows[0],uniformColumnMass:res.mass[0],numberStackBlocks:W.flat().length};
}
{

const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a||1n};
const rat=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}let g=gcd(n,d);return [n/g,d/g]};
const ra=(a,b)=>rat(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),rm=(a,b)=>rat(a[0]*b[0],a[1]*b[1]),rsc=(a,n)=>rat(a[0]*BigInt(n),a[1]);
const el=(r=0,n=1,d=1)=>Array.from({length:8},(_,i)=>i===r?rat(n,d):rat(0)),addE=(a,b)=>a.map((v,i)=>ra(v,b[i])),mulE=(a,b)=>{let c=el(0,0);for(let j=0;j<8;j++)if(a[j][0])for(let k=0;k<8;k++)if(b[k][0]){let factor=((j&k&1)?2:1)*((j&k&2)?3:1)*((j&k&4)?-1:1);c[j^k]=ra(c[j^k],rsc(rm(a[j],b[k]),factor))}return c},scE=(a,n,d=1)=>a.map(v=>rm(v,rat(n,d))),conE=a=>a.map((v,i)=>rsc(v,i>=4?-1:1)),subE=(a,b)=>addE(a,scE(b,-1)),D=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>el(0,+(i===j)))),zM=n=>D(n).map(r=>r.map(v=>scE(v,0))),ma=(a,b)=>a.map((r,i)=>r.map((v,j)=>addE(v,b[i][j]))),ms=(a,n,d=1)=>a.map(r=>r.map(v=>scE(v,n,d))),mm=(a,b)=>a.map(r=>b[0].map((_,k)=>r.reduce((a,v,j)=>addE(a,mulE(v,b[j][k])),el(0,0)))),dg=a=>a[0].map((_,j)=>a.map(r=>conE(r[j]))),kr=(a,b)=>a.flatMap(r=>b.map(s=>r.flatMap(v=>s.map(w=>mulE(v,w))))),out=(a,b)=>a.map(v=>b.map(w=>mulE(v,conE(w)))),tr=a=>a.reduce((s,r,i)=>addE(s,r[i]),el(0,0)),act=(k,a)=>mm(mm(k,a),dg(k)),f=(a,n,d=1)=>a.map(r=>r.map(v=>mulE(v,el(n,1,d)))),de=a=>a.map(v=>v.map(String)),value=a=>a.reduce((u,r,i)=>u+(i<4?Number(r[0])/Number(r[1])*[1,Math.sqrt(2),Math.sqrt(3),Math.sqrt(6)][i]:0),0);
const I=D(3),[z,x,u]=I, n1=[el(1,1,2),el(1,1,2),el(0,0)],n2=Array(3).fill(el(2,1,3)),qs=[el(2,1,3),el(2,1,3),el(6,1,3)],a=x.flatMap(v=>n2.map(w=>mulE(v,w))),b=u.flatMap(v=>z.map(w=>mulE(v,w))),rho=ma(ma(ms(out(a,a),9,14),ms(out(b,b),5,14)),f(ma(out(a,b),out(b,a)),2,7).map(r=>r.map(v=>scE(v,-1)))),Q=out(qs,qs),kp=f(ma(I,ms(Q,3)),3,6),km=f(ms(ma(I,ms(Q,-1)),3),3,6),s=el(1,1,2),t=el(2,1,3),h1=scE(addE(el(),t),1,2),h2=scE(subE(t,el()),1,2),Uz=[[s,s,el(0,0)],[scE(s,-1),s,el(0,0)],[el(0,0),el(0,0),el()]],Ux=[[t,t,t],[scE(t,-1),h1,h2],[scE(t,-1),h2,h1]],U=[Uz,Ux,I].reduce((a,b,i)=>ma(a,kr(out(I[i],I[i]),b)),zM(9)),diff=act(U,ma(act(kr(kp,I),rho),ms(act(kr(km,I),rho),-1))),F=[f(I,2,3),[[el(1,1,2),el(0,0),el(0,0)],[el(0,0),el(1,-1,2),el(0,0)],[el(0,0),el(0,0),el(0,0)]],[[el(3,1,6),el(0,0),el(0,0)],[el(0,0),el(3,1,6),el(0,0)],[el(0,0),el(0,0),el(3,-1,3)]]];
for(let [i,j] of [[0,1],[0,2],[1,2]]){let e=out(I[i],I[j]);F.push(f(ma(e,dg(e)),1,2),f(ma(e,ms(dg(e),-1)),5,2))}
const B=F.map((f0,j)=>j?f(f0,3,12):f(I,1,3).map(r=>r.map(v=>scE(v,2)))),L=ms(B.reduce((a,b)=>ma(a,b),zM(3)),1,3),after=act(U,act(kr(L,I),diff)), Q0=out(z,z),Q1=out(n1,n1),Q2=out(n2,n2),P0=ma(I,ms(Q0,-1)),P1=ma(I,ms(Q1,-1)),P2=ma(I,ms(Q2,-1)),legs=[Q0,mm(Q1,P0),mm(mm(Q2,P1),P0),mm(mm(mm(Q0,P2),P1),P0),mm(mm(mm(P0,P2),P1),P0)],vals=legs.map(k=>tr(mm(kr(I,mm(dg(k),k)),after)));

const expected=[[rat(431,40824),rat(-853,81648),rat(-251,40824),rat(55,27216)],[rat(137,20412),rat(-277,163296),rat(-125,81648),rat(19,54432)],[rat(215,122472),rat(-241,244944),rat(-1,8748),rat(-29,81648)],[rat(3457,734832),rat(-6511,2939328),rat(-719,1469664),rat(-95,979776)],[rat(4055,734832),rat(-4259,2939328),rat(-1867,1469664),rat(-37,139968)]];
let lows=[rat(1),rat(14142,10000),rat(17320,10000),rat(24494,10000)],highs=[rat(1),rat(14143,10000),rat(17321,10000),rat(24495,10000)],lt=(a,b)=>a[0]*b[1]<b[0]*a[1],pos=a=>a[0]>0n;
for(let i=1;i<4;i++){test(lt(rm(lows[i],lows[i]),rat([1,2,3,6][i])),'exact rational root lower');test(lt(rat([1,2,3,6][i]),rm(highs[i],highs[i])),'exact rational root upper')}
for(let j=0;j<5;j++){let q=vals[j];for(let i=0;i<4;i++)test(q[i][0]===expected[j][i][0]&&q[i][1]===expected[j][i][1],'exact algebraic uniform Fourier coefficient');for(let i=4;i<8;i++)test(q[i][0]===0n,'exact imaginary cancellation');near(value(q),counts.deferredRecordCustody.uniformColumn[j],'exact vs numeric reconstructed flag');let lo=q.slice(0,4).reduce((a,c,i)=>ra(a,rm(c,pos(c)?lows[i]:highs[i])),rat(0)),hi=q.slice(0,4).reduce((a,c,i)=>ra(a,rm(c,pos(c)?highs[i]:lows[i])),rat(0));test(j===0||j===2?lt(hi,rat(0)):pos(lo),'exact signs at original Fourier column 0')}
}

{
const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),zero=n=>mSc(id(n),0),I=id(3),tr=M=>M.reduce((a,r,k)=>add(a,r[k]),C()),norm=v=>Math.sqrt(v.reduce((a,z)=>a+z[0]**2+z[1]**2,0)),conj=z=>C(z[0],-z[1]),outer=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),unit=v=>v.map(z=>sc(z,1/norm(v))),mv=(M,v)=>M.map(r=>r.reduce((a,z,j)=>add(a,mul(z,v[j])),C())),scalar=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),pr=v=>outer(v,v),mn=(a,b,tag)=>{for(let i=0;i<a.length;i++)for(let j=0;j<a[i].length;j++)for(let k=0;k<2;k++)near(a[i][j][k],b[i][j][k],tag)},kron=(a,b)=>a.flatMap(r=>b.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),F=[mSc(I,1/Math.sqrt(3)),[[C(1),C(),C()],[C(),C(-1),C()],[C(),C(),C()]].map(r=>r.map(z=>sc(z,1/Math.sqrt(2)))),[[C(1),C(),C()],[C(),C(1),C()],[C(),C(),C(-2)]].map(r=>r.map(z=>sc(z,1/Math.sqrt(6))))];
 for(let [i,j] of [[0,1],[0,2],[1,2]]){let E=outer(I[i],I[j]);F.push(mSc(mAdd(E,dag(E)),1/Math.sqrt(2)),scalar(mSub(E,dag(E)),C(0,1/Math.sqrt(2))))}
 const op=M=>F.map(f=>tr(mMul(dag(f),M))),kap=(Math.sqrt(1+2*5/6)-Math.sqrt(1-5/6))**2/12,blocks=F.map((f,j)=>mSc(f,Math.sqrt(j?kap:3*(1-3*kap)+kap))),read=(v)=>blocks.reduce((a,b,j)=>mAdd(a,scalar(b,sc(conj(v[j]),3))),zero(3)),token=(Q,th)=>op(mAdd(mSc(I,1/(3*Math.sqrt(3))),scalar(mSub(Q,mSc(I,1/3)),sc(C(Math.cos(th),Math.sin(th)),2/Math.sqrt(3))))),K=(Q,th)=>scalar(mAdd(scalar(I,add(C(2),sc(C(Math.cos(th),-Math.sin(th)),-1))),scalar(Q,sc(C(Math.cos(th),-Math.sin(th)),3))),C(1/Math.sqrt(6))),act=(k,r)=>mMul(mMul(k,r),dag(k));
 near(kap,1/8,'same strength');for(let i=0;i<9;i++)for(let j=0;j<9;j++)near(tr(mMul(F[i],F[j]))[0],+(i===j),'archived basis');mn(blocks.reduce((a,b)=>mAdd(a,mMul(dag(b),b)),zero(3)),I,'archived isometry');
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){let E=outer(I[i],I[j]);mn(blocks.reduce((a,b)=>mAdd(a,act(b,E)),zero(3)),mAdd(mSc(E,5/8),mSc(I,+(i===j)/8)),'unread exact units')}
 let phases=[0,Math.PI,Math.acos(-1/4),-Math.acos(-1/4),.3,1.2,2.8];let rays=I.slice();for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let phase of [C(1),C(0,1)])rays.push(unit(I[i].map((z,k)=>add(z,mul(phase,I[j][k])))));
 for(let j=1;j<=36;j++)rays.push(unit([C(Math.sin(j*.7),Math.cos(j*.6)),C(Math.cos(j*.4),Math.sin(j*.8)),C(Math.sin(j*.3),Math.cos(j*.9))]));
 let s=1/Math.sqrt(2),t=1/Math.sqrt(3),z=I[0],x=I[1],u=I[2],n1=unit([C(1),C(1),C()]),n2=unit([C(1),C(1),C(1)]),Uz=[[s,s,0],[-s,s,0],[0,0,1]].map(r=>r.map(v=>C(v))),Ux=[[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]].map(r=>r.map(v=>C(v))),U=[Uz,Ux,I].reduce((a,b,i)=>mAdd(a,kron(pr(I[i]),b)),zero(9)),P=[z,n1,n2].map(v=>mSub(I,pr(v))),[P0,P1,P2]=P,Q0=pr(z),Q1=pr(n1),Q2=pr(n2),legs=[Q0,mMul(Q1,P0),mMul(mMul(Q2,P1),P0),mMul(mMul(mMul(Q0,P2),P1),P0),mMul(mMul(mMul(P0,P2),P1),P0)],E=legs.map(k=>mMul(dag(k),k)),effects=E.map(e=>kron(I,e)),a=x.flatMap(v=>n2.map(w=>mul(v,w))),b=u.flatMap(v=>z.map(w=>mul(v,w))),rho=mAdd(mAdd(mSc(pr(a),9/14),mSc(pr(b),5/14)),mSc(mAdd(outer(a,b),outer(b,a)),-Math.sqrt(3)/7));



const vnorm=v=>Math.sqrt(v.reduce((a,x)=>a+x[0]**2+x[1]**2,0)),vdot=(a,b)=>a.reduce((s,v,j)=>add(s,mul(conj(v),b[j])),C()),orth=(cols,tol=1e-10)=>{let basis=[];for(let v of cols){let w=v.slice();for(let rep=0;rep<2;rep++)for(let b of basis){let c=vdot(b,w);w=w.map((x,i)=>add(x,sc(mul(c,b[i]),-1)))}let t=vnorm(w);if(t>tol)basis.push(w.map(v=>sc(v,1/t)))}return basis},flatten=M=>M.flat(),rank=Ms=>orth(Ms.map(flatten)).length,As=blocks.map(f=>kron(f,I)),Bs=F.map((f,j)=>kron(mSc(f,Math.sqrt(j?1/24:8/3)),I)),W=Bs.flatMap(b=>As.map(a=>mMul(mMul(mMul(U,b),U),a))),Cfull=Array.from({length:81},(_,k)=>W.map(w=>w[Math.floor(k/9)][k%9])),Csrc=[a,b].flatMap(v=>Array.from({length:9},(_,j)=>W.map(w=>mv(w,v)[j]))),full=orth(Cfull),src=orth(Csrc),colA=Array.from({length:9},(_,j)=>src.flatMap(v=>Array.from({length:9},(_,k)=>v[9*k+j]))),local1=orth(src.flatMap(v=>Array.from({length:9},(_,j)=>v.slice(9*j,9*j+9)))),local2=orth(src.flatMap(v=>Array.from({length:9},(_,j)=>Array.from({length:9},(_,k)=>v[9*k+j]))));
let words=[I],rr=[];for(let n=1;n<=5;n++){rr.push(rank(words));words=[Uz,Ux,I].flatMap(u=>words.map(w=>mMul(u,w)))}let wA=rank([Uz,Ux,I]),vspan=(v)=>orth([Uz,Ux,I].map(M=>mv(M,v))).length;
const cls=(basis,mask)=>basis.map(a=>basis.map(b=>vdot(a,b.map((x,j)=>sc(x,mask(j)?1:0))))),fnorm=M=>vnorm(flatten(M)),A=(j)=>j%9===0,B=(j)=>Math.floor(j/9)===0,C1=cls(src,A),C2=cls(src,B),ab=cls(src,j=>A(j)&&B(j)),comm=fnorm(mSub(mMul(C1,C2),mMul(C2,C1))),defect=fnorm(mSub(mMul(C1,C2),ab)),pure=orth(Array.from({length:9},(_,j)=>W.map(w=>mv(w,a)[j]))).length;
const allColumns=[...Cfull,...Csrc],project=(basis,v)=>basis.reduce((w,b)=>{let c=vdot(b,v);return w.map((x,i)=>add(x,mul(c,b[i])))},v.map(()=>C())),err=(a,b)=>vnorm(a.map((x,i)=>add(x,sc(b[i],-1))));
 for(let [basis,cols] of [[full,Cfull],[src,Csrc]]){for(let v of cols)near(err(project(basis,v),v),0,'exact occupied support reconstructs all actual amplitudes');for(let i=0;i<basis.length;i++)for(let j=0;j<basis.length;j++){let c=vdot(basis[i],basis[j]);near(c[0],+(i===j),'support isometry');near(c[1],0,'support isometry imaginary')}}
 test(full.length===27&&src.length===18&&local1.length===6&&local2.length===9&&pure===9,'actual rank profile');
 test(rr.join(',')==='1,3,7,9,9','rotation depth rank');
 const coeff=(fs,i,j)=>fs.map(f=>f[i][j]),Ab=blocks,Bb=F.map((f,j)=>mSc(f,Math.sqrt(j?1/24:8/3))),cp=[],cs=[];for(let a=0;a<3;a++)for(let k=0;k<3;k++)for(let b=0;b<3;b++){let v=coeff(Bb,a,k).flatMap(x=>coeff(Ab,k,b).map(y=>mul(x,y)));cp.push(v);if(b!==0)cs.push(v)}
 test(orth(cp).length===27&&orth(cs).length===18,'explicit original path support rank');for(let v of cp)near(err(project(full,v),v),0,'full path vector inside actual full support');for(let v of cs)near(err(project(src,v),v),0,'restricted path inside actual source support');
 const apply1=(v,P)=>v.map((_,i)=>v.slice(9*Math.floor(i/9),9*Math.floor(i/9)+9).reduce((a,w,j)=>add(a,mul(P[i%9][j],w)),C())),apply2=(v,P)=>v.map((_,i)=>Array.from({length:9},(_,j)=>v[9*j+i%9]).reduce((a,w,j)=>add(a,mul(P[Math.floor(i/9)][j],w)),C())),compress=f=>src.map(a=>src.map(b=>vdot(a,f(b)))),Qone=compress(v=>apply1(v,pr(token(pr(x),0)))),Qtwo=compress(v=>apply2(v,pr(token(pr(u),0)))),Qjoint=compress(v=>apply1(apply2(v,pr(token(pr(u),0))),pr(token(pr(x),0)))),qcomm=fnorm(mSub(mMul(Qone,Qtwo),mMul(Qtwo,Qone))),qdef=fnorm(mSub(mMul(Qone,Qtwo),Qjoint));
 near(qcomm,.12988274370180813,'compressed actual commuting token questions do not commute');near(qdef,.10985893679539788,'compressed product not product of marginals');
 // Direct amplitude reconstruction on source using old joint late read (both original token outcomes), for all receiver flags.
 for(let q1 of [x,u,n1,n2,unit([C(1),C(1),C(0,1)])])for(let theta of [0,Math.PI])for(let q2 of [z,u,n2]){let v1=token(pr(q1),theta),v2=token(pr(q2),0),v=v2.flatMap(x=>v1.map(y=>mul(x,y))),r=project(src,v);for(let c of Csrc){let a=vdot(v,c),b=vdot(r,c);near(a[0],b[0],'old joint record contraction real');near(a[1],b[1],'old joint record contraction imaginary')}}
 counts.capacity={qcomm,qdef,full:full.length,src:src.length,local1:local1.length,local2:local2.length,pure,rr,wA,vspan:[vspan(n2),vspan(z)],comm,defect};
}

{

const p=1009,mod=x=>((x%p)+p)%p,pow=(x,n)=>{let y=1;while(n){if(n&1)y=mod(y*x);x=mod(x*x);n>>=1}return y},inv=x=>{if(!mod(x))throw Error("modular division by zero");return pow(mod(x),p-2)},root=x=>Array.from({length:p},(_,k)=>k).find(k=>mod(k*k)===x),r2=root(2),r3=root(3),r6=mod(r2*r3),h=inv(2),s=inv(r2),t=inv(r3);
const c=(a=0,b=0)=>[mod(a),mod(b)],aa=(a,b)=>c(a[0]+b[0],a[1]+b[1]),mm=(a,b)=>c(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]),ss=(a,s)=>c(a[0]*s,a[1]*s),cc=a=>c(a[0],-a[1]),ci=a=>ss(cc(a),inv(mod(a[0]*a[0]+a[1]*a[1]))),nz=a=>a[0]||a[1],sub=(a,b)=>aa(a,ss(b,-1)),I=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>c(+(i===j)))),sc=(a,n)=>a.map(r=>r.map(z=>ss(z,n))),dg=a=>a[0].map((_,j)=>a.map(r=>cc(r[j]))),mat=(a,b)=>a.map(r=>b[0].map((_,j)=>r.reduce((s,z,k)=>aa(s,mm(z,b[k][j])),c()))),madd=(a,b)=>a.map((r,i)=>r.map((x,j)=>aa(x,b[i][j]))),msub=(a,b)=>a.map((r,i)=>r.map((x,j)=>sub(x,b[i][j]))),out=(a,b)=>a.map(x=>b.map(y=>mm(x,cc(y)))),vd=(a,b)=>a.reduce((s,z,j)=>aa(s,mm(cc(z),b[j])),c());
function rref(A,n=A[0].length){A=A.map(r=>r.slice());let k=0;for(let j=0;j<n;j++){let i=k;while(i<A.length&&!nz(A[i][j]))i++;if(i===A.length)continue;[A[k],A[i]]=[A[i],A[k]];let v=ci(A[k][j]);A[k]=A[k].map(z=>mm(z,v));for(let l=0;l<A.length;l++)if(l!==k&&nz(A[l][j])){let t=A[l][j];A[l]=A[l].map((z,i)=>sub(z,mm(t,A[k][i])))}k++;if(k===A.length)break}return [k,A]}
const M0=I(3),[z,x,u]=M0,Uz=[[s,s,0],[-s,s,0],[0,0,1]].map(r=>r.map(v=>c(v))),Ux=[[t,t,t],[-t,h*(1+t),h*(t-1)],[-t,h*(t-1),h*(1+t)]].map(r=>r.map(v=>c(v))),us=[Uz,Ux,M0],F=[sc(M0,t),[[s,0,0],[0,-s,0],[0,0,0]].map(r=>r.map(v=>c(v))),[[inv(r6),0,0],[0,inv(r6),0],[0,0,-2*inv(r6)]].map(r=>r.map(v=>c(v)))];
for(let [i,j] of [[0,1],[0,2],[1,2]]){let a=out(M0[i],M0[j]);F.push(sc(madd(a,dg(a)),s),sc(msub(a,dg(a)),s).map(r=>r.map(z=>mm(c(0,1),z))))}
const A=F.map((f,j)=>sc(f,j?inv(2*r2):r2)),B=F.map((f,j)=>sc(f,j?inv(2*r6):2*r2*t)),cols=[];for(let a=0;a<3;a++)for(let k=0;k<3;k++)for(let b of [1,2])cols.push(B.flatMap(f=>A.map(g=>mm(f[a][k],g[k][b]))));
const H=cols.map(a=>cols.map(b=>vd(a,b))),rh=rref(H.map((r,i)=>r.concat(I(18)[i])),18),Hinv=rh[1].map(r=>r.slice(18)),token=q=>{let Q=out(q,q),R=sc(msub(sc(Q,2),sc(M0,inv(3))),t);return F.map(f=>vd(f.flat(),R.flat()))},P1=out(token(x),token(x)),P2=out(token(u),token(u)),app1=v=>v.map((_,i)=>v.slice(9*Math.floor(i/9),9*Math.floor(i/9)+9).reduce((a,w,j)=>aa(a,mm(P1[i%9][j],w)),c())),app2=v=>v.map((_,i)=>Array.from({length:9},(_,j)=>v[9*j+i%9]).reduce((a,w,j)=>aa(a,mm(P2[Math.floor(i/9)][j],w)),c())),comp=f=>mat(Hinv,cols.map(a=>cols.map(b=>vd(a,f(b))))),Ca=comp(app1),Cb=comp(app2),Cab=comp(v=>app1(app2(v))),comm=msub(mat(Ca,Cb),mat(Cb,Ca)),def=msub(mat(Ca,Cb),Cab);
let word=[M0],ranks=[];for(let n=1;n<=4;n++){ranks.push(rref(word.map(m=>m.flat()))[0]);word=us.flatMap(u=>word.map(w=>mat(u,w)))}
let detRanks=[[c(t),c(t),c(t)],z].map(v=>rref(us.map(u=>mat(u,v.map(z=>[z])).flat()))[0]);

test(ranks.join(',')==='1,3,7,9','exact modular inherited rotation word span');test(rh[0]===18,'exact modular restricted support Gram invertible');test(detRanks.join(',')==='3,3','exact modular original source target span');test(comm.flat()[152][0]===105&&comm.flat()[152][1]===0,'exact algebraic compressed commutator nonzero');test(def.flat()[152][0]===523&&def.flat()[152][1]===0,'exact algebraic product defect nonzero');for(let i=0;i<18;i++)for(let j=0;j<18;j++){let a=mat(H,Hinv)[i][j];test(a[0]===+(i===j)&&a[1]===0,'exact modular Gram inverse')}
counts.capacity.exactModular={p,r2,r3,ranks,gramRank:rh[0],commutatorEntry:comm.flat()[152],productDefectEntry:def.flat()[152],detRanks};
}

{
const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),zero=n=>mSc(id(n),0),I=id(3),tr=M=>M.reduce((a,r,k)=>add(a,r[k]),C()),norm=v=>Math.sqrt(v.reduce((a,z)=>a+z[0]**2+z[1]**2,0)),conj=z=>C(z[0],-z[1]),outer=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),unit=v=>v.map(z=>sc(z,1/norm(v))),mv=(M,v)=>M.map(r=>r.reduce((a,z,j)=>add(a,mul(z,v[j])),C())),scalar=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),pr=v=>outer(v,v),mn=(a,b,tag)=>{for(let i=0;i<a.length;i++)for(let j=0;j<a[i].length;j++)for(let k=0;k<2;k++)near(a[i][j][k],b[i][j][k],tag)},kron=(a,b)=>a.flatMap(r=>b.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),F=[mSc(I,1/Math.sqrt(3)),[[C(1),C(),C()],[C(),C(-1),C()],[C(),C(),C()]].map(r=>r.map(z=>sc(z,1/Math.sqrt(2)))),[[C(1),C(),C()],[C(),C(1),C()],[C(),C(),C(-2)]].map(r=>r.map(z=>sc(z,1/Math.sqrt(6))))];
 for(let [i,j] of [[0,1],[0,2],[1,2]]){let E=outer(I[i],I[j]);F.push(mSc(mAdd(E,dag(E)),1/Math.sqrt(2)),scalar(mSub(E,dag(E)),C(0,1/Math.sqrt(2))))}
 const op=M=>F.map(f=>tr(mMul(dag(f),M))),kap=(Math.sqrt(1+2*5/6)-Math.sqrt(1-5/6))**2/12,blocks=F.map((f,j)=>mSc(f,Math.sqrt(j?kap:3*(1-3*kap)+kap))),read=(v)=>blocks.reduce((a,b,j)=>mAdd(a,scalar(b,sc(conj(v[j]),3))),zero(3)),token=(Q,th)=>op(mAdd(mSc(I,1/(3*Math.sqrt(3))),scalar(mSub(Q,mSc(I,1/3)),sc(C(Math.cos(th),Math.sin(th)),2/Math.sqrt(3))))),K=(Q,th)=>scalar(mAdd(scalar(I,add(C(2),sc(C(Math.cos(th),-Math.sin(th)),-1))),scalar(Q,sc(C(Math.cos(th),-Math.sin(th)),3))),C(1/Math.sqrt(6))),act=(k,r)=>mMul(mMul(k,r),dag(k));
 near(kap,1/8,'same strength');for(let i=0;i<9;i++)for(let j=0;j<9;j++)near(tr(mMul(F[i],F[j]))[0],+(i===j),'archived basis');mn(blocks.reduce((a,b)=>mAdd(a,mMul(dag(b),b)),zero(3)),I,'archived isometry');
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){let E=outer(I[i],I[j]);mn(blocks.reduce((a,b)=>mAdd(a,act(b,E)),zero(3)),mAdd(mSc(E,5/8),mSc(I,+(i===j)/8)),'unread exact units')}
 let phases=[0,Math.PI,Math.acos(-1/4),-Math.acos(-1/4),.3,1.2,2.8];let rays=I.slice();for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let phase of [C(1),C(0,1)])rays.push(unit(I[i].map((z,k)=>add(z,mul(phase,I[j][k])))));
 for(let j=1;j<=36;j++)rays.push(unit([C(Math.sin(j*.7),Math.cos(j*.6)),C(Math.cos(j*.4),Math.sin(j*.8)),C(Math.sin(j*.3),Math.cos(j*.9))]));
 let s=1/Math.sqrt(2),t=1/Math.sqrt(3),z=I[0],x=I[1],u=I[2],n1=unit([C(1),C(1),C()]),n2=unit([C(1),C(1),C(1)]),Uz=[[s,s,0],[-s,s,0],[0,0,1]].map(r=>r.map(v=>C(v))),Ux=[[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]].map(r=>r.map(v=>C(v))),U=[Uz,Ux,I].reduce((a,b,i)=>mAdd(a,kron(pr(I[i]),b)),zero(9)),P=[z,n1,n2].map(v=>mSub(I,pr(v))),[P0,P1,P2]=P,Q0=pr(z),Q1=pr(n1),Q2=pr(n2),legs=[Q0,mMul(Q1,P0),mMul(mMul(Q2,P1),P0),mMul(mMul(mMul(Q0,P2),P1),P0),mMul(mMul(mMul(P0,P2),P1),P0)],E=legs.map(k=>mMul(dag(k),k)),effects=E.map(e=>kron(I,e)),a=x.flatMap(v=>n2.map(w=>mul(v,w))),b=u.flatMap(v=>z.map(w=>mul(v,w))),rho=mAdd(mAdd(mSc(pr(a),9/14),mSc(pr(b),5/14)),mSc(mAdd(outer(a,b),outer(b,a)),-Math.sqrt(3)/7));




const vnorm=v=>Math.sqrt(v.reduce((a,z)=>a+z[0]**2+z[1]**2,0)),vd=(a,b)=>a.reduce((s,x,j)=>add(s,mul(conj(x),b[j])),C()),cp=(v,w)=>v.flatMap(x=>w.map(y=>mul(x,y))),As=blocks.map(f=>kron(f,I)),Bs=F.map((f,j)=>kron(mSc(f,Math.sqrt(j?1/24:8/3)),I)),W=Bs.flatMap(b=>As.map(a=>mMul(mMul(mMul(U,b),U),a))),wa=W.map(w=>mv(w,a)),wb=W.map(w=>mv(w,b)),make=(p,r,i)=>wa.map((v,j)=>wa.map((w,k)=>add(add(sc(vd(w,v),p),sc(vd(wb[k],wb[j]),1-p)),add(mul(C(r,i),vd(wb[k],v)),mul(C(r,-i),vd(w,wb[j])))))),sig=make(9/14,-Math.sqrt(3)/7,0),pt=M=>M.map((r,i)=>r.map((_,j)=>M[9*Math.floor(i/9)+j%9][9*Math.floor(j/9)+i%9])),dual=(weights,a,b)=>F.map((f,j)=>sc(f[a][b],1/weights[j])),wa0=F.map((f,j)=>Math.sqrt(j?1/8:2)),wb0=F.map((f,j)=>Math.sqrt(j?1/24:8/3)),psi=(a,k,l,b)=>cp(dual(wb0,a,k),dual(wa0,l,b).map(conj)),expect=(M,v)=>vd(v,mv(M,v))[0],coeff=(f,weights,a,b)=>f.map((m,i)=>sc(m[a][b],weights[i])),wits=[1,2].map(b=>{let w1=psi(0,0,1,b),w2=psi(0,1,0,b),n1=vnorm(w1),n2=vnorm(w2),w=unit(w1.map((z,j)=>add(sc(z,1/n1),sc(w2[j],-1/n2))));return {b,w1,w2,n1,n2,w}});
 for(let g of [wa0,wb0])for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c0=0;c0<3;c0++)for(let d=0;d<3;d++){let x=vd(dual(g,a,b),coeff(F,g,c0,d));near(x[0],+(a===c0&&b===d),'exact dual token coefficients');near(x[1],0,'dual imaginary zero')}
 const ref=[1419/16,129],g0=Math.sqrt(2/3),density=(M,q,theta,r)=>81*expect(M,cp(token(pr(r),0),token(pr(q),theta))),qFor=(b,s)=>unit(I[0].map((z,i)=>add(z,sc(I[b][i],s)))),realSum=(M,b)=>{let q=qFor(b,1),qminus=qFor(b,-1),v=[density(M,q,0,q),density(M,q,Math.PI,q),density(M,qminus,0,q),density(M,qminus,Math.PI,q)];return {vals:v,delta:v[0]-v[1]-v[2]+v[3]}};
 let diag={};for(let i=0;i<2;i++){let w=wits[i];near(w.n1*w.n1,ref[i],'exact dual witness norm');near(w.n2*w.n2,192,'other witness norm');near(vd(w.w1,w.w2)[0],0,'orthogonal mismatched k duals');near(vd(w.w1,w.w2)[1],0,'orthogonal imag')}
 near(vd(wits[0].w,wits[1].w)[0],0,'orthogonal normalized negative witness vectors');near(vd(wits[0].w,wits[1].w)[1],0,'orthogonal witness imag');
 for(let [p,r,i] of [[9/14,-Math.sqrt(3)/7,0],[0,0,0],[1,0,0],[.5,.3,.2],[.25,-.2,.1],[.8,0,.3]]){let M=make(p,r,i),PT=pt(M);near(tr(M)[0],1,'record normalized');for(let j=0;j<2;j++){let w=wits[j],prob=j?1-p:p;near(expect(PT,w.w1),0,'mismatch has zero diagonal 1');near(expect(PT,w.w2),0,'mismatch has zero diagonal 2');let c=vd(w.w1,mv(PT,w.w2));near(c[0],prob*g0,'cross-intermediate exact PT entry');near(c[1],0,'PT entry real');near(expect(PT,w.w),-prob*g0/Math.sqrt(ref[j]*192),'exact negative witness expectation');}
 near(realSum(M,1).delta,3*p*g0,'support-certified old x-ray contrast');near(realSum(M,2).delta,3*(1-p)/Math.sqrt(2),'support-certified old u-ray contrast');}
 const L=(b)=>{let q=qFor(b,1),r=qFor(b,-1);return mSc(mSub(mSub(pr(token(pr(q),0)),pr(token(pr(q),Math.PI))),mSub(pr(token(pr(r),0)),pr(token(pr(r),Math.PI)))),9)};
 // Pullback of old L1 on the actual first token coefficient basis: zero across every matched intermediate k block.
 for(let b of [1,2])for(let k=0;k<3;k++)for(let i of [1,2])for(let j of [1,2]){let x=vd(coeff(F,wa0,k,i),mv(L(b),coeff(F,wa0,k,j)));near(x[0],0,'entanglement witness zero on any fixed k sector');near(x[1],0,'zero imaginary on fixed sector')}
 const I9=id(9),red1=M=>I9.map((r,i)=>r.map((_,j)=>Array.from({length:9},(_,k)=>M[9*k+i][9*k+j]).reduce(add,C()))),red2=M=>I9.map((r,i)=>r.map((_,j)=>Array.from({length:9},(_,k)=>M[9*i+k][9*j+k]).reduce(add,C()))),s1=red1(sig),s2=red2(sig),prod=kron(s2,s1);mn(red1(prod),s1,'matched first marginal product control');mn(red2(prod),s2,'matched second marginal product control');
 let exact=density(sig,x,0,x),product=density(prod,x,0,x);near(exact,83/24,'old true joint x/x density');near(9*expect(s1,token(pr(x),0)),149/84,'first true marginal x');near(9*expect(s2,token(pr(x),0)),289/224,'second true marginal x');near(product,149/84*289/224,'product control exact');
 let particular=wits.map(({w,n1,n2,w1,w2,b})=>({b,n1sq:n1*n1,n2sq:n2*n2,c:vd(w1,mv(pt(sig),w2)),expectation:expect(pt(sig),w)})),negLower=-particular.reduce((s,x)=>s+x.expectation,0);
 counts.entangledRecordSupport={witnesses:particular,negativeWeightLower:negLower,universalNegativeWeightLower:g0/Math.sqrt(24768),oldReadWitnessX:realSum(sig,1),oldReadWitnessU:realSum(sig,2),oldJointVsProduct:[exact,product,exact-product]};
}

{
const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),zero=n=>mSc(id(n),0),I=id(3),tr=M=>M.reduce((a,r,k)=>add(a,r[k]),C()),norm=v=>Math.sqrt(v.reduce((a,z)=>a+z[0]**2+z[1]**2,0)),conj=z=>C(z[0],-z[1]),outer=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),unit=v=>v.map(z=>sc(z,1/norm(v))),mv=(M,v)=>M.map(r=>r.reduce((a,z,j)=>add(a,mul(z,v[j])),C())),scalar=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),pr=v=>outer(v,v),mn=(a,b,tag)=>{for(let i=0;i<a.length;i++)for(let j=0;j<a[i].length;j++)for(let k=0;k<2;k++)near(a[i][j][k],b[i][j][k],tag)},kron=(a,b)=>a.flatMap(r=>b.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),F=[mSc(I,1/Math.sqrt(3)),[[C(1),C(),C()],[C(),C(-1),C()],[C(),C(),C()]].map(r=>r.map(z=>sc(z,1/Math.sqrt(2)))),[[C(1),C(),C()],[C(),C(1),C()],[C(),C(),C(-2)]].map(r=>r.map(z=>sc(z,1/Math.sqrt(6))))];
 for(let [i,j] of [[0,1],[0,2],[1,2]]){let E=outer(I[i],I[j]);F.push(mSc(mAdd(E,dag(E)),1/Math.sqrt(2)),scalar(mSub(E,dag(E)),C(0,1/Math.sqrt(2))))}
 const op=M=>F.map(f=>tr(mMul(dag(f),M))),kap=(Math.sqrt(1+2*5/6)-Math.sqrt(1-5/6))**2/12,blocks=F.map((f,j)=>mSc(f,Math.sqrt(j?kap:3*(1-3*kap)+kap))),read=(v)=>blocks.reduce((a,b,j)=>mAdd(a,scalar(b,sc(conj(v[j]),3))),zero(3)),token=(Q,th)=>op(mAdd(mSc(I,1/(3*Math.sqrt(3))),scalar(mSub(Q,mSc(I,1/3)),sc(C(Math.cos(th),Math.sin(th)),2/Math.sqrt(3))))),K=(Q,th)=>scalar(mAdd(scalar(I,add(C(2),sc(C(Math.cos(th),-Math.sin(th)),-1))),scalar(Q,sc(C(Math.cos(th),-Math.sin(th)),3))),C(1/Math.sqrt(6))),act=(k,r)=>mMul(mMul(k,r),dag(k));
 near(kap,1/8,'same strength');for(let i=0;i<9;i++)for(let j=0;j<9;j++)near(tr(mMul(F[i],F[j]))[0],+(i===j),'archived basis');mn(blocks.reduce((a,b)=>mAdd(a,mMul(dag(b),b)),zero(3)),I,'archived isometry');
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){let E=outer(I[i],I[j]);mn(blocks.reduce((a,b)=>mAdd(a,act(b,E)),zero(3)),mAdd(mSc(E,5/8),mSc(I,+(i===j)/8)),'unread exact units')}
 let phases=[0,Math.PI,Math.acos(-1/4),-Math.acos(-1/4),.3,1.2,2.8];let rays=I.slice();for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let phase of [C(1),C(0,1)])rays.push(unit(I[i].map((z,k)=>add(z,mul(phase,I[j][k])))));
 for(let j=1;j<=36;j++)rays.push(unit([C(Math.sin(j*.7),Math.cos(j*.6)),C(Math.cos(j*.4),Math.sin(j*.8)),C(Math.sin(j*.3),Math.cos(j*.9))]));
 let s=1/Math.sqrt(2),t=1/Math.sqrt(3),z=I[0],x=I[1],u=I[2],n1=unit([C(1),C(1),C()]),n2=unit([C(1),C(1),C(1)]),Uz=[[s,s,0],[-s,s,0],[0,0,1]].map(r=>r.map(v=>C(v))),Ux=[[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]].map(r=>r.map(v=>C(v))),U=[Uz,Ux,I].reduce((a,b,i)=>mAdd(a,kron(pr(I[i]),b)),zero(9)),P=[z,n1,n2].map(v=>mSub(I,pr(v))),[P0,P1,P2]=P,Q0=pr(z),Q1=pr(n1),Q2=pr(n2),legs=[Q0,mMul(Q1,P0),mMul(mMul(Q2,P1),P0),mMul(mMul(mMul(Q0,P2),P1),P0),mMul(mMul(mMul(P0,P2),P1),P0)],E=legs.map(k=>mMul(dag(k),k)),effects=E.map(e=>kron(I,e)),a=x.flatMap(v=>n2.map(w=>mul(v,w))),b=u.flatMap(v=>z.map(w=>mul(v,w))),rho=mAdd(mAdd(mSc(pr(a),9/14),mSc(pr(b),5/14)),mSc(mAdd(outer(a,b),outer(b,a)),-Math.sqrt(3)/7));





const vd=(a,b)=>a.reduce((s,z,j)=>add(s,mul(conj(z),b[j])),C()),vnorm=v=>Math.sqrt(vd(v,v)[0]),cp=(v,w)=>v.flatMap(x=>w.map(y=>mul(x,y))),g=unit(cp(op(outer(u,x)),z).map((v,i)=>add(v,sc(cp(op(outer(z,x)),u)[i],-1)))),G=pr(g),gfull=kron(G,I),R=mSub(id(81),mSc(gfull,2)),source=(p,r,im)=>mAdd(mAdd(mSc(pr(a),p),mSc(pr(b),1-p)),mAdd(scalar(outer(a,b),C(r,im)),scalar(outer(b,a),C(r,-im)))),coherent=(ls,prior)=>{let b=ls.map(l=>ls.map(r=>mMul(mMul(l,prior),dag(r))));return Array.from({length:81},(_,i)=>Array.from({length:81},(_,j)=>b[Math.floor(i/9)][Math.floor(j/9)][i%9][j%9]))},partialP=M=>Array.from({length:27},(_,i)=>Array.from({length:27},(_,j)=>[0,1,2].reduce((a,k)=>add(a,M[Math.floor(i/3)*9+3*k+i%3][Math.floor(j/3)*9+3*k+j%3]),C()))),I_P=M=>Array.from({length:81},(_,i)=>Array.from({length:81},(_,j)=>Math.floor(i%9/3)===Math.floor(j%9/3)?M[Math.floor(i/9)*3+i%3][Math.floor(j/9)*3+j%3]:C())),redT=M=>Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>[0,1,2,3,4,5,6,7,8].reduce((a,k)=>add(a,M[k*9+i][k*9+j]),C()))),redP=M=>I.map((r,i)=>r.map((_,j)=>[0,1,2].reduce((a,k)=>add(a,M[3*k+i][3*k+j]),C()))),redToken=M=>Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>Array.from({length:9},(_,k)=>M[9*i+k][9*j+k]).reduce(add,C()))),prob=M=>effects.map(e=>tr(mMul(e,act(U,redT(M))))[0]),traceG=M=>tr(mMul(gfull,M))[0],mix=M=>mAdd(mSc(M,7/8),mSc(I_P(partialP(M)),1/24)),dephase=M=>M.map((r,i)=>r.map((v,j)=>Math.floor(i/9)===Math.floor(j/9)?v:C())),blockPin=M=>M.map((r,i)=>r.map((v,j)=>(Math.floor(i/9)===0)===(Math.floor(j/9)===0)?v:C())),kw=eta=>{let kap=(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12;return {kap,As:F.map((f,j)=>kron(mSc(f,Math.sqrt(j?kap:3*(1-3*kap)+kap)),I))}},
 v=mv(Ux,z),vp=mv(Uz,v),effectlaw=[1/3,-1/6,0,1/36-Math.sqrt(2)/9,-7/36+Math.sqrt(2)/9],Z=mSub(pr(u),pr(z));
 let report={};
 for(let et of [0,.5,5/6,1]){let {kap,As}=kw(et),Ls=As.map(a=>mMul(U,a));for(let [p,r,im] of [[9/14,-Math.sqrt(3)/7,0],[1,0,0],[0,0,0],[.5,.2,.1]]){let rho=source(p,r,im),om=coherent(Ls,rho);near(traceG(om),0,'intact original first plus controlled U dark');let wr=mix(om);near(traceG(wr),kap*(1-p)/48,'exact newly opened original exchange line');let before=prob(wr),after=prob(act(R,wr)),delta=after.map((v,i)=>v-before[i]),prediag=mSc(kron(Z,pr(v)),kap*(1-p)/24),actual=mSub(redT(act(R,wr)),redT(wr));mn(actual,prediag,'exact native reflection transfer before second controlled U');mn(redP(actual),zero(3),'no old S effect without second U');for(let i=0;i<5;i++)near(delta[i],kap*(1-p)/24*effectlaw[i],'exact old receiver flag change');for(let theta of [Math.PI/2,-Math.PI/2]){let phase= mAdd(id(81),scalar(gfull,add(C(Math.cos(theta),Math.sin(theta)),C(-1)))),out=prob(act(phase,wr));for(let i=0;i<5;i++)near(out[i]-before[i],delta[i]/2,'original quarter phase transfer half')}
 if(et===5/6&&p===9/14)report.raw={before,after,delta,flag:traceG(wr)};
 }}
 const kfinal=kw(5/6),Ls=kfinal.As.map(a=>mMul(U,a)),om=coherent(Ls,rho),prod=kron(redToken(om),redT(om)),mis=mix(prod),pin=dephase(om),bp=blockPin(om);
 mn(redToken(prod),redToken(om),'mispaired token marginal held fixed');mn(redT(prod),redT(om),'mispaired pointer/S marginal held fixed');near(traceG(prod),5/1792,'mispaired false early flag');near(traceG(mis),145/43008,'mispaired second flag');near(traceG(pin),0,'coordinate dephasing not early trigger');near(traceG(mix(pin)),23/10752,'coordinate dephasing wrong record-specific flag');near(traceG(bp),0,'scalar block dephase early dark');near(traceG(mix(bp)),5/5376,'scalar/traceless dephasing preserves true line activation');
 const quiet=coherent(Ls,pr(a)),quiet2=mix(dephase(quiet)),dq=prob(act(R,quiet2)).map((p,i)=>p-prob(quiet2)[i]);near(traceG(mix(quiet)),0,'original pure x truly quiet');near(traceG(quiet2),1/384,'classicalized first token false opening');let qs=[-1/576,1/1152,0,1/2304,1/2304];for(let i=0;i<5;i++)near(dq[i],qs[i],'quiet source false old flag shift after dephase');
 report.custody={mispairedBefore:traceG(prod),mispairedAfter:traceG(mis),dephasedAfter:traceG(mix(pin)),scalarBlockAfter:traceG(mix(bp)),quietFalseOpening:traceG(quiet2),quietFalseFlagDelta:dq};
 counts.originalExchangeRecontact=report;
}

{
const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),zero=n=>mSc(id(n),0),I=id(3),tr=M=>M.reduce((a,r,k)=>add(a,r[k]),C()),norm=v=>Math.sqrt(v.reduce((a,z)=>a+z[0]**2+z[1]**2,0)),conj=z=>C(z[0],-z[1]),outer=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),unit=v=>v.map(z=>sc(z,1/norm(v))),mv=(M,v)=>M.map(r=>r.reduce((a,z,j)=>add(a,mul(z,v[j])),C())),scalar=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),pr=v=>outer(v,v),mn=(a,b,tag)=>{for(let i=0;i<a.length;i++)for(let j=0;j<a[i].length;j++)for(let k=0;k<2;k++)near(a[i][j][k],b[i][j][k],tag)},kron=(a,b)=>a.flatMap(r=>b.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),F=[mSc(I,1/Math.sqrt(3)),[[C(1),C(),C()],[C(),C(-1),C()],[C(),C(),C()]].map(r=>r.map(z=>sc(z,1/Math.sqrt(2)))),[[C(1),C(),C()],[C(),C(1),C()],[C(),C(),C(-2)]].map(r=>r.map(z=>sc(z,1/Math.sqrt(6))))];
 for(let [i,j] of [[0,1],[0,2],[1,2]]){let E=outer(I[i],I[j]);F.push(mSc(mAdd(E,dag(E)),1/Math.sqrt(2)),scalar(mSub(E,dag(E)),C(0,1/Math.sqrt(2))))}
 const op=M=>F.map(f=>tr(mMul(dag(f),M))),kap=(Math.sqrt(1+2*5/6)-Math.sqrt(1-5/6))**2/12,blocks=F.map((f,j)=>mSc(f,Math.sqrt(j?kap:3*(1-3*kap)+kap))),read=(v)=>blocks.reduce((a,b,j)=>mAdd(a,scalar(b,sc(conj(v[j]),3))),zero(3)),token=(Q,th)=>op(mAdd(mSc(I,1/(3*Math.sqrt(3))),scalar(mSub(Q,mSc(I,1/3)),sc(C(Math.cos(th),Math.sin(th)),2/Math.sqrt(3))))),K=(Q,th)=>scalar(mAdd(scalar(I,add(C(2),sc(C(Math.cos(th),-Math.sin(th)),-1))),scalar(Q,sc(C(Math.cos(th),-Math.sin(th)),3))),C(1/Math.sqrt(6))),act=(k,r)=>mMul(mMul(k,r),dag(k));
 near(kap,1/8,'same strength');for(let i=0;i<9;i++)for(let j=0;j<9;j++)near(tr(mMul(F[i],F[j]))[0],+(i===j),'archived basis');mn(blocks.reduce((a,b)=>mAdd(a,mMul(dag(b),b)),zero(3)),I,'archived isometry');
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){let E=outer(I[i],I[j]);mn(blocks.reduce((a,b)=>mAdd(a,act(b,E)),zero(3)),mAdd(mSc(E,5/8),mSc(I,+(i===j)/8)),'unread exact units')}
 let phases=[0,Math.PI,Math.acos(-1/4),-Math.acos(-1/4),.3,1.2,2.8];let rays=I.slice();for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let phase of [C(1),C(0,1)])rays.push(unit(I[i].map((z,k)=>add(z,mul(phase,I[j][k])))));
 for(let j=1;j<=36;j++)rays.push(unit([C(Math.sin(j*.7),Math.cos(j*.6)),C(Math.cos(j*.4),Math.sin(j*.8)),C(Math.sin(j*.3),Math.cos(j*.9))]));
 let s=1/Math.sqrt(2),t=1/Math.sqrt(3),z=I[0],x=I[1],u=I[2],n1=unit([C(1),C(1),C()]),n2=unit([C(1),C(1),C(1)]),Uz=[[s,s,0],[-s,s,0],[0,0,1]].map(r=>r.map(v=>C(v))),Ux=[[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]].map(r=>r.map(v=>C(v))),U=[Uz,Ux,I].reduce((a,b,i)=>mAdd(a,kron(pr(I[i]),b)),zero(9)),P=[z,n1,n2].map(v=>mSub(I,pr(v))),[P0,P1,P2]=P,Q0=pr(z),Q1=pr(n1),Q2=pr(n2),legs=[Q0,mMul(Q1,P0),mMul(mMul(Q2,P1),P0),mMul(mMul(mMul(Q0,P2),P1),P0),mMul(mMul(mMul(P0,P2),P1),P0)],E=legs.map(k=>mMul(dag(k),k)),effects=E.map(e=>kron(I,e)),a=x.flatMap(v=>n2.map(w=>mul(v,w))),b=u.flatMap(v=>z.map(w=>mul(v,w))),rho=mAdd(mAdd(mSc(pr(a),9/14),mSc(pr(b),5/14)),mSc(mAdd(outer(a,b),outer(b,a)),-Math.sqrt(3)/7));





const vd=(a,b)=>a.reduce((s,z,j)=>add(s,mul(conj(z),b[j])),C()),vnorm=v=>Math.sqrt(vd(v,v)[0]),cp=(v,w)=>v.flatMap(x=>w.map(y=>mul(x,y))),g=unit(cp(op(outer(u,x)),z).map((v,i)=>add(v,sc(cp(op(outer(z,x)),u)[i],-1)))),G=pr(g),gfull=kron(G,I),R=mSub(id(81),mSc(gfull,2)),source=(p,r,im)=>mAdd(mAdd(mSc(pr(a),p),mSc(pr(b),1-p)),mAdd(scalar(outer(a,b),C(r,im)),scalar(outer(b,a),C(r,-im)))),coherent=(ls,prior)=>{let b=ls.map(l=>ls.map(r=>mMul(mMul(l,prior),dag(r))));return Array.from({length:81},(_,i)=>Array.from({length:81},(_,j)=>b[Math.floor(i/9)][Math.floor(j/9)][i%9][j%9]))},partialP=M=>Array.from({length:27},(_,i)=>Array.from({length:27},(_,j)=>[0,1,2].reduce((a,k)=>add(a,M[Math.floor(i/3)*9+3*k+i%3][Math.floor(j/3)*9+3*k+j%3]),C()))),I_P=M=>Array.from({length:81},(_,i)=>Array.from({length:81},(_,j)=>Math.floor(i%9/3)===Math.floor(j%9/3)?M[Math.floor(i/9)*3+i%3][Math.floor(j/9)*3+j%3]:C())),redT=M=>Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>[0,1,2,3,4,5,6,7,8].reduce((a,k)=>add(a,M[k*9+i][k*9+j]),C()))),redP=M=>I.map((r,i)=>r.map((_,j)=>[0,1,2].reduce((a,k)=>add(a,M[3*k+i][3*k+j]),C()))),redToken=M=>Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>Array.from({length:9},(_,k)=>M[9*i+k][9*j+k]).reduce(add,C()))),prob=M=>effects.map(e=>tr(mMul(e,act(U,redT(M))))[0]),traceG=M=>tr(mMul(gfull,M))[0],mix=M=>mAdd(mSc(M,7/8),mSc(I_P(partialP(M)),1/24)),dephase=M=>M.map((r,i)=>r.map((v,j)=>Math.floor(i/9)===Math.floor(j/9)?v:C())),blockPin=M=>M.map((r,i)=>r.map((v,j)=>(Math.floor(i/9)===0)===(Math.floor(j/9)===0)?v:C())),kw=eta=>{let kap=(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12;return {kap,As:F.map((f,j)=>kron(mSc(f,Math.sqrt(j?kap:3*(1-3*kap)+kap)),I))}},
 v=mv(Ux,z),vp=mv(Uz,v),effectlaw=[1/3,-1/6,0,1/36-Math.sqrt(2)/9,-7/36+Math.sqrt(2)/9],Z=mSub(pr(u),pr(z));
 
const alpha=op(outer(u,x)),beta=op(outer(z,x)),ag=cp(alpha,z),bg=cp(beta,u),h=unit(ag.map((v,i)=>add(v,bg[i]))),H=pr(h),Uall=kron(id(9),U),A=kron(pr(ag),I),B=kron(pr(bg),I),Q=mAdd(A,B),fH=kron(H,I),ex=(M,w)=>vd(w,mv(M,w)),trp=(M,P)=>tr(mMul(M,P))[0],phase=(theta)=>mAdd(id(81),scalar(gfull,add(C(Math.cos(theta),Math.sin(theta)),C(-1)))),flag3=M=>E.map(e=>trp(e,M)),dU=mSc(mSub(Uz,I),1/2),d0=mSc(mAdd(Uz,I),1/2),fs=(v,w)=>outer(v,w),compress=(M,L,R)=>I.map((r,i)=>r.map((_,j)=>vd(cp(L,I[i]),mv(M,cp(R,I[j]))))),qFrom=(pop,phi)=>pop.map((p,i)=>sc(C(Math.cos(phi[i]),Math.sin(phi[i])),Math.sqrt(p))),pops=[[.2,.3,.5],[.5,.5,0],[.6,.1,.3],[0,1,0],[1/3,1/3,1/3]],avg=(dr,pop,theta)=>{let res=0;for(let j=0;j<5;j++)for(let k=0;k<5;k++){let q=qFrom(pop,[0,2*Math.PI*j/5,2*Math.PI*k/5]);res+=9*ex(dr,token(pr(q),theta))[0]/25}return res};
mn(compress(Uall,g,g),d0,'actual U gg block');mn(compress(Uall,h,h),d0,'actual U hh block');mn(compress(Uall,g,h),dU,'actual U gh block');mn(compress(Uall,h,g),dU,'actual U hg block');near(vnorm(mv(dU,v))**2,(2-Math.sqrt(2))/6,'original U cross amplitude squared');mn(mMul(Uall,Q),mMul(Q,Uall),'old U preserves pair support');
let report={};
for(let et of [0,.5,5/6,1]){let {kap,As}=kw(et);for(let [px,r,im] of [[9/14,-Math.sqrt(3)/7,0],[1,0,0],[0,0,0],[.5,.2,.1]]){
 let om=coherent(As.map(a=>mMul(U,a)),source(px,r,im)),wr=mix(om),out=act(Uall,wr),c=kap*(1-px)/24,rt=redToken(wr),pair=act(Q,wr),after=act(Q,out);
 mn(compress(pair,ag,ag),mSc(pr(v),c),'actual pair a only');mn(compress(pair,bg,bg),zero(3),'actual pair b absent');mn(compress(pair,ag,bg),zero(3),'actual pair no ab cross');mn(compress(after,ag,ag),mSc(pr(vp),c),'actual pair old U rotates a');mn(compress(after,bg,bg),zero(3),'old U does not populate b');mn(compress(after,g,h),mSc(pr(vp),c/2),'old U retains perfect g h coherence');
 near(traceG(out),c/2,'actual g occupancy unchanged under U');near(trp(fH,out),c/2,'actual h occupancy unchanged under U');mn(redToken(out),rt,'old U leaves first token marginal intact');near(ex(rt,beta)[0],0,'first token beta absent');
 let contribution=flag3(redP(redT(after))).map((x,i)=>x-flag3(redP(redT(pair)))[i]);for(let j=0;j<5;j++)near(contribution[j],-c*effectlaw[j],'actual pair contributes old U receiver change');
 // Arbitrary sampled old phase; comparison with no inserted exchange.
 for(let th of [0,Math.PI/2,Math.PI,.63]){
 let refl=act(phase(th),wr),dr=mSub(redToken(refl),rt),w=c*Math.sin(th/2)**2;
 near(ex(dr,beta)[0],w,'exchange creates beta population');near(ex(dr,alpha)[0],-w,'exchange removes alpha population');
 for(let p of pops)for(let reader of [0,Math.PI])near(avg(dr,p,reader),12*w*p[1]*(p[0]-p[2]),'old complete first-ray density phase average');
 for(let reader of [0,Math.PI])near(9*ex(dr,token(pr(n1),reader))[0],3*w,'old n1 density exact');
 if(et===5/6&&px===9/14&&th===Math.PI)report={oldPairWeight:c,oldPairContribution:contribution,oldUTransitionWeight:(2-Math.sqrt(2))/6,firstTokenBeta:w,firstReadDensityAtN1:3*w,firstReadBinProbabilityDifference:w/2};
 }
}}
 // Integrate phase-averaged density over |q_z|²>|q_u|² in uniform Dirichlet(1,1,1) exactly by inner integral:
 // x fixed, z uniform in [0,1-x]; integral_{(1-x)/2}^{1-x} 2*(z-(1-x-z)) dz=(1-x)^2/2.
 // density shift =12*w * integral_0^1 x (1-x)^2/2 dx = w/2.
 near(6*(1/2-2/3+1/4),.5,'exact uniform Haar bin integral coefficient');
 // independent midpoint integration of same polynomial (not proof of derivation).
 let N=4096,bin=0;for(let j=0;j<N;j++){let p=(j+.5)/N;bin+=6*p*(1-p)**2/N}test(Math.abs(bin-.5)<1e-7,'Haar bin integral numeric control');
 counts.originalExchangeSelection=report;
}

{
const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),zero=n=>mSc(id(n),0),I=id(3),tr=M=>M.reduce((a,r,k)=>add(a,r[k]),C()),norm=v=>Math.sqrt(v.reduce((a,z)=>a+z[0]**2+z[1]**2,0)),conj=z=>C(z[0],-z[1]),outer=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),unit=v=>v.map(z=>sc(z,1/norm(v))),mv=(M,v)=>M.map(r=>r.reduce((a,z,j)=>add(a,mul(z,v[j])),C())),scalar=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),pr=v=>outer(v,v),mn=(a,b,tag)=>{for(let i=0;i<a.length;i++)for(let j=0;j<a[i].length;j++)for(let k=0;k<2;k++)near(a[i][j][k],b[i][j][k],tag)},kron=(a,b)=>a.flatMap(r=>b.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),F=[mSc(I,1/Math.sqrt(3)),[[C(1),C(),C()],[C(),C(-1),C()],[C(),C(),C()]].map(r=>r.map(z=>sc(z,1/Math.sqrt(2)))),[[C(1),C(),C()],[C(),C(1),C()],[C(),C(),C(-2)]].map(r=>r.map(z=>sc(z,1/Math.sqrt(6))))];
 for(let [i,j] of [[0,1],[0,2],[1,2]]){let E=outer(I[i],I[j]);F.push(mSc(mAdd(E,dag(E)),1/Math.sqrt(2)),scalar(mSub(E,dag(E)),C(0,1/Math.sqrt(2))))}
 const op=M=>F.map(f=>tr(mMul(dag(f),M))),kap=(Math.sqrt(1+2*5/6)-Math.sqrt(1-5/6))**2/12,blocks=F.map((f,j)=>mSc(f,Math.sqrt(j?kap:3*(1-3*kap)+kap))),read=(v)=>blocks.reduce((a,b,j)=>mAdd(a,scalar(b,sc(conj(v[j]),3))),zero(3)),token=(Q,th)=>op(mAdd(mSc(I,1/(3*Math.sqrt(3))),scalar(mSub(Q,mSc(I,1/3)),sc(C(Math.cos(th),Math.sin(th)),2/Math.sqrt(3))))),K=(Q,th)=>scalar(mAdd(scalar(I,add(C(2),sc(C(Math.cos(th),-Math.sin(th)),-1))),scalar(Q,sc(C(Math.cos(th),-Math.sin(th)),3))),C(1/Math.sqrt(6))),act=(k,r)=>mMul(mMul(k,r),dag(k));
 near(kap,1/8,'same strength');for(let i=0;i<9;i++)for(let j=0;j<9;j++)near(tr(mMul(F[i],F[j]))[0],+(i===j),'archived basis');mn(blocks.reduce((a,b)=>mAdd(a,mMul(dag(b),b)),zero(3)),I,'archived isometry');
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){let E=outer(I[i],I[j]);mn(blocks.reduce((a,b)=>mAdd(a,act(b,E)),zero(3)),mAdd(mSc(E,5/8),mSc(I,+(i===j)/8)),'unread exact units')}
 let phases=[0,Math.PI,Math.acos(-1/4),-Math.acos(-1/4),.3,1.2,2.8];let rays=I.slice();for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let phase of [C(1),C(0,1)])rays.push(unit(I[i].map((z,k)=>add(z,mul(phase,I[j][k])))));
 for(let j=1;j<=36;j++)rays.push(unit([C(Math.sin(j*.7),Math.cos(j*.6)),C(Math.cos(j*.4),Math.sin(j*.8)),C(Math.sin(j*.3),Math.cos(j*.9))]));
 let s=1/Math.sqrt(2),t=1/Math.sqrt(3),z=I[0],x=I[1],u=I[2],n1=unit([C(1),C(1),C()]),n2=unit([C(1),C(1),C(1)]),Uz=[[s,s,0],[-s,s,0],[0,0,1]].map(r=>r.map(v=>C(v))),Ux=[[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]].map(r=>r.map(v=>C(v))),U=[Uz,Ux,I].reduce((a,b,i)=>mAdd(a,kron(pr(I[i]),b)),zero(9)),P=[z,n1,n2].map(v=>mSub(I,pr(v))),[P0,P1,P2]=P,Q0=pr(z),Q1=pr(n1),Q2=pr(n2),legs=[Q0,mMul(Q1,P0),mMul(mMul(Q2,P1),P0),mMul(mMul(mMul(Q0,P2),P1),P0),mMul(mMul(mMul(P0,P2),P1),P0)],E=legs.map(k=>mMul(dag(k),k)),effects=E.map(e=>kron(I,e)),a=x.flatMap(v=>n2.map(w=>mul(v,w))),b=u.flatMap(v=>z.map(w=>mul(v,w))),rho=mAdd(mAdd(mSc(pr(a),9/14),mSc(pr(b),5/14)),mSc(mAdd(outer(a,b),outer(b,a)),-Math.sqrt(3)/7));





const vd=(a,b)=>a.reduce((s,z,j)=>add(s,mul(conj(z),b[j])),C()),vnorm=v=>Math.sqrt(vd(v,v)[0]),cp=(v,w)=>v.flatMap(x=>w.map(y=>mul(x,y))),g=unit(cp(op(outer(u,x)),z).map((v,i)=>add(v,sc(cp(op(outer(z,x)),u)[i],-1)))),G=pr(g),gfull=kron(G,I),R=mSub(id(81),mSc(gfull,2)),source=(p,r,im)=>mAdd(mAdd(mSc(pr(a),p),mSc(pr(b),1-p)),mAdd(scalar(outer(a,b),C(r,im)),scalar(outer(b,a),C(r,-im)))),coherent=(ls,prior)=>{let b=ls.map(l=>ls.map(r=>mMul(mMul(l,prior),dag(r))));return Array.from({length:81},(_,i)=>Array.from({length:81},(_,j)=>b[Math.floor(i/9)][Math.floor(j/9)][i%9][j%9]))},partialP=M=>Array.from({length:27},(_,i)=>Array.from({length:27},(_,j)=>[0,1,2].reduce((a,k)=>add(a,M[Math.floor(i/3)*9+3*k+i%3][Math.floor(j/3)*9+3*k+j%3]),C()))),I_P=M=>Array.from({length:81},(_,i)=>Array.from({length:81},(_,j)=>Math.floor(i%9/3)===Math.floor(j%9/3)?M[Math.floor(i/9)*3+i%3][Math.floor(j/9)*3+j%3]:C())),redT=M=>Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>[0,1,2,3,4,5,6,7,8].reduce((a,k)=>add(a,M[k*9+i][k*9+j]),C()))),redP=M=>I.map((r,i)=>r.map((_,j)=>[0,1,2].reduce((a,k)=>add(a,M[3*k+i][3*k+j]),C()))),redToken=M=>Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>Array.from({length:9},(_,k)=>M[9*i+k][9*j+k]).reduce(add,C()))),prob=M=>effects.map(e=>tr(mMul(e,act(U,redT(M))))[0]),traceG=M=>tr(mMul(gfull,M))[0],mix=M=>mAdd(mSc(M,7/8),mSc(I_P(partialP(M)),1/24)),dephase=M=>M.map((r,i)=>r.map((v,j)=>Math.floor(i/9)===Math.floor(j/9)?v:C())),blockPin=M=>M.map((r,i)=>r.map((v,j)=>(Math.floor(i/9)===0)===(Math.floor(j/9)===0)?v:C())),kw=eta=>{let kap=(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12;return {kap,As:F.map((f,j)=>kron(mSc(f,Math.sqrt(j?kap:3*(1-3*kap)+kap)),I))}},
 v=mv(Ux,z),vp=mv(Uz,v),effectlaw=[1/3,-1/6,0,1/36-Math.sqrt(2)/9,-7/36+Math.sqrt(2)/9],Z=mSub(pr(u),pr(z));
 

const alpha=op(outer(u,x)),beta=op(outer(z,x)),A=cp(alpha,z),B=cp(beta,u),Q=kron(mAdd(pr(A),pr(B)),I),bfull=kron(pr(beta),id(9)),betax=kron(pr(cp(beta,x)),I),betau=kron(pr(B),I),Sfor=As=>{let V=As.flat();return V.map(r=>V.map(s=>vd(s,r)))},unread=(S,M,str)=>{let N=mSub(id(81),S),k=mAdd(S,mSc(N,1-str)),j=mSc(N,Math.sqrt(2*str-str*str));return mAdd(act(k,M),act(j,M))},ex=(M,P)=>tr(mMul(M,P))[0],betaBlock=M=>I.map((r,i)=>r.map((_,j)=>vd(cp(cp(beta,x),I[i]),mv(M,cp(cp(beta,x),I[j]))))),Qcomp=M=>mMul(mMul(Q,M),Q),Uall=kron(id(9),U),scalarFace=kron(pr(id(9)[0]),id(9)),raw={};
for(let eta of [0,.5,5/6,1]){let {kap,As}=kw(eta),lambda=1-3*kap,p0=1-8*kap/3,S=Sfor(As);
 for(let [px,r,im] of [[9/14,-Math.sqrt(3)/7,0],[1,0,0],[0,0,0],[.5,.2,.1]]){
 let om=coherent(As.map(a=>mMul(U,a)),source(px,r,im)),wr=mix(om);
 near(ex(bfull,om),0,'original first beta absent');near(ex(bfull,wr),0,'original second beta absent');
 let early=unread(S,om,1);near(ex(bfull,early),0,'original range face does not create beta before second writer');
 let amp=2*kap*lambda*lambda/24;
 for(let strength of [0,.3,1]){
 let out=unread(S,wr,strength);near(ex(bfull,out),strength*amp,'exact old unread face beta population');near(ex(betax,out),strength*amp,'beta exclusively P=x');near(ex(betau,out),0,'old face cannot populate exchange B');mn(betaBlock(out),mSc(pr(z),strength*amp),'old face beta carries aligned old S=z');
 near(traceG(out),traceG(wr),'old range face leaves occupied exchange line weight unchanged');
 // Check both product directions and pair support: only compare full Q-restriction on actual two-factor basis.
 for(let i of [A,B])for(let j of [A,B])for(let t0=0;t0<3;t0++)for(let u0=0;u0<3;u0++){
 let vi=cp(i,I[t0]),vj=cp(j,I[u0]),g0=vd(vi,mv(wr,vj)),g1=vd(vi,mv(out,vj));near(g0[0],g1[0],'unchanged exchange pair block real');near(g0[1],g1[1],'unchanged exchange pair block imag')}
 let next=mix(act(Uall,out));near(ex(betau,next),strength*amp/24,'next original unread write scatters beta into B');let BB=I.map((r,i)=>r.map((_,j)=>vd(cp(B,I[i]),mv(next,cp(B,I[j])))));mn(BB,mSc(pr(v),strength*amp/24),'next B carries exact rotated old target v');if(px===1){near(ex(kron(pr(alpha),id(9)),out),strength*amp,'quiet alpha identical false weight');near(traceG(next),strength*amp/24,'quiet third-write false exchange line exact');near(ex(kron(pr(A),I),next),strength*amp/24,'quiet new A weight exact');}
 if(eta===5/6&&strength===1&&px===9/14)raw.raw={beta:ex(bfull,out),B:ex(betau,out),nextB:ex(betau,next),g:traceG(out),nextG:traceG(next),flags:prob(out).map((x,i)=>x-prob(wr)[i])};
 if(eta===5/6&&strength===1&&px===1)raw.quiet={beta:ex(bfull,out),B:ex(betau,out),nextB:ex(betau,next),g:traceG(out),nextG:traceG(next),flags:prob(out).map((x,i)=>x-prob(wr)[i])};
 }
 // Old scalar sector phase and old unread scalar face as genuine historical controls, not asserted new calls.
 for(let theta of [0,Math.PI/2,Math.PI]){
 let scalarPhase=mAdd(id(81),scalar(scalarFace,add(C(Math.cos(theta),Math.sin(theta)),C(-1)))),rot=act(scalarPhase,wr),o=unread(S,rot,1),v0=p0*p0+kap*kap/9-2*p0*kap*Math.cos(theta)/3;
 near(ex(bfull,o),2*kap*v0/24,'old scalar phase then range face beta exact');test(ex(bfull,o)+1e-12>=amp,'scalar phase cannot remove false activation')}
 let scalarPin=unread(scalarFace,wr,1),o=unread(S,scalarPin,1);near(ex(bfull,o),2*kap*(p0*p0+kap*kap/9)/24,'old scalar pinch then range face beta exact');
 }
}
counts.oldRangeFaceRecontact=raw;
}

{
const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),zero=n=>mSc(id(n),0),I=id(3),tr=M=>M.reduce((a,r,k)=>add(a,r[k]),C()),norm=v=>Math.sqrt(v.reduce((a,z)=>a+z[0]**2+z[1]**2,0)),conj=z=>C(z[0],-z[1]),outer=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),unit=v=>v.map(z=>sc(z,1/norm(v))),mv=(M,v)=>M.map(r=>r.reduce((a,z,j)=>add(a,mul(z,v[j])),C())),scalar=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),pr=v=>outer(v,v),mn=(a,b,tag)=>{for(let i=0;i<a.length;i++)for(let j=0;j<a[i].length;j++)for(let k=0;k<2;k++)near(a[i][j][k],b[i][j][k],tag)},kron=(a,b)=>a.flatMap(r=>b.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),F=[mSc(I,1/Math.sqrt(3)),[[C(1),C(),C()],[C(),C(-1),C()],[C(),C(),C()]].map(r=>r.map(z=>sc(z,1/Math.sqrt(2)))),[[C(1),C(),C()],[C(),C(1),C()],[C(),C(),C(-2)]].map(r=>r.map(z=>sc(z,1/Math.sqrt(6))))];
 for(let [i,j] of [[0,1],[0,2],[1,2]]){let E=outer(I[i],I[j]);F.push(mSc(mAdd(E,dag(E)),1/Math.sqrt(2)),scalar(mSub(E,dag(E)),C(0,1/Math.sqrt(2))))}
 const op=M=>F.map(f=>tr(mMul(dag(f),M))),kap=(Math.sqrt(1+2*5/6)-Math.sqrt(1-5/6))**2/12,blocks=F.map((f,j)=>mSc(f,Math.sqrt(j?kap:3*(1-3*kap)+kap))),read=(v)=>blocks.reduce((a,b,j)=>mAdd(a,scalar(b,sc(conj(v[j]),3))),zero(3)),token=(Q,th)=>op(mAdd(mSc(I,1/(3*Math.sqrt(3))),scalar(mSub(Q,mSc(I,1/3)),sc(C(Math.cos(th),Math.sin(th)),2/Math.sqrt(3))))),K=(Q,th)=>scalar(mAdd(scalar(I,add(C(2),sc(C(Math.cos(th),-Math.sin(th)),-1))),scalar(Q,sc(C(Math.cos(th),-Math.sin(th)),3))),C(1/Math.sqrt(6))),act=(k,r)=>mMul(mMul(k,r),dag(k));
 near(kap,1/8,'same strength');for(let i=0;i<9;i++)for(let j=0;j<9;j++)near(tr(mMul(F[i],F[j]))[0],+(i===j),'archived basis');mn(blocks.reduce((a,b)=>mAdd(a,mMul(dag(b),b)),zero(3)),I,'archived isometry');
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){let E=outer(I[i],I[j]);mn(blocks.reduce((a,b)=>mAdd(a,act(b,E)),zero(3)),mAdd(mSc(E,5/8),mSc(I,+(i===j)/8)),'unread exact units')}
 let phases=[0,Math.PI,Math.acos(-1/4),-Math.acos(-1/4),.3,1.2,2.8];let rays=I.slice();for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let phase of [C(1),C(0,1)])rays.push(unit(I[i].map((z,k)=>add(z,mul(phase,I[j][k])))));
 for(let j=1;j<=36;j++)rays.push(unit([C(Math.sin(j*.7),Math.cos(j*.6)),C(Math.cos(j*.4),Math.sin(j*.8)),C(Math.sin(j*.3),Math.cos(j*.9))]));
 let s=1/Math.sqrt(2),t=1/Math.sqrt(3),z=I[0],x=I[1],u=I[2],n1=unit([C(1),C(1),C()]),n2=unit([C(1),C(1),C(1)]),Uz=[[s,s,0],[-s,s,0],[0,0,1]].map(r=>r.map(v=>C(v))),Ux=[[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]].map(r=>r.map(v=>C(v))),U=[Uz,Ux,I].reduce((a,b,i)=>mAdd(a,kron(pr(I[i]),b)),zero(9)),P=[z,n1,n2].map(v=>mSub(I,pr(v))),[P0,P1,P2]=P,Q0=pr(z),Q1=pr(n1),Q2=pr(n2),legs=[Q0,mMul(Q1,P0),mMul(mMul(Q2,P1),P0),mMul(mMul(mMul(Q0,P2),P1),P0),mMul(mMul(mMul(P0,P2),P1),P0)],E=legs.map(k=>mMul(dag(k),k)),effects=E.map(e=>kron(I,e)),a=x.flatMap(v=>n2.map(w=>mul(v,w))),b=u.flatMap(v=>z.map(w=>mul(v,w))),rho=mAdd(mAdd(mSc(pr(a),9/14),mSc(pr(b),5/14)),mSc(mAdd(outer(a,b),outer(b,a)),-Math.sqrt(3)/7));





const vd=(a,b)=>a.reduce((s,z,j)=>add(s,mul(conj(z),b[j])),C()),vnorm=v=>Math.sqrt(vd(v,v)[0]),cp=(v,w)=>v.flatMap(x=>w.map(y=>mul(x,y))),g=unit(cp(op(outer(u,x)),z).map((v,i)=>add(v,sc(cp(op(outer(z,x)),u)[i],-1)))),G=pr(g),gfull=kron(G,I),R=mSub(id(81),mSc(gfull,2)),source=(p,r,im)=>mAdd(mAdd(mSc(pr(a),p),mSc(pr(b),1-p)),mAdd(scalar(outer(a,b),C(r,im)),scalar(outer(b,a),C(r,-im)))),coherent=(ls,prior)=>{let b=ls.map(l=>ls.map(r=>mMul(mMul(l,prior),dag(r))));return Array.from({length:81},(_,i)=>Array.from({length:81},(_,j)=>b[Math.floor(i/9)][Math.floor(j/9)][i%9][j%9]))},partialP=M=>Array.from({length:27},(_,i)=>Array.from({length:27},(_,j)=>[0,1,2].reduce((a,k)=>add(a,M[Math.floor(i/3)*9+3*k+i%3][Math.floor(j/3)*9+3*k+j%3]),C()))),I_P=M=>Array.from({length:81},(_,i)=>Array.from({length:81},(_,j)=>Math.floor(i%9/3)===Math.floor(j%9/3)?M[Math.floor(i/9)*3+i%3][Math.floor(j/9)*3+j%3]:C())),redT=M=>Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>[0,1,2,3,4,5,6,7,8].reduce((a,k)=>add(a,M[k*9+i][k*9+j]),C()))),redP=M=>I.map((r,i)=>r.map((_,j)=>[0,1,2].reduce((a,k)=>add(a,M[3*k+i][3*k+j]),C()))),redToken=M=>Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>Array.from({length:9},(_,k)=>M[9*i+k][9*j+k]).reduce(add,C()))),prob=M=>effects.map(e=>tr(mMul(e,act(U,redT(M))))[0]),traceG=M=>tr(mMul(gfull,M))[0],mix=M=>mAdd(mSc(M,7/8),mSc(I_P(partialP(M)),1/24)),dephase=M=>M.map((r,i)=>r.map((v,j)=>Math.floor(i/9)===Math.floor(j/9)?v:C())),blockPin=M=>M.map((r,i)=>r.map((v,j)=>(Math.floor(i/9)===0)===(Math.floor(j/9)===0)?v:C())),kw=eta=>{let kap=(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12;return {kap,As:F.map((f,j)=>kron(mSc(f,Math.sqrt(j?kap:3*(1-3*kap)+kap)),I))}},
 v=mv(Ux,z),vp=mv(Uz,v),effectlaw=[1/3,-1/6,0,1/36-Math.sqrt(2)/9,-7/36+Math.sqrt(2)/9],Z=mSub(pr(u),pr(z));
 


const beta=op(outer(z,x)), e=[op(outer(x,z)),op(outer(u,z))],t3=op(outer(x,u)),w2=kw(.5),vecAdd=(a,b)=>a.map((z,i)=>add(z,b[i])),vecSc=(a,c)=>a.map(z=>sc(z,c)),vecZero=n=>Array.from({length:n},()=>C()),vn=(a,b,tag)=>{for(let i=0;i<a.length;i++)for(let j=0;j<2;j++)near(a[i][j],b[i][j],tag)},seg=(a,j)=>a.slice(9*j,9*j+9),lift=(q,M)=>As0=>As0.flatMap((A,j)=>mv(M,seg(A,q))),applyLocal=(M,a)=>Array.from({length:9},(_,j)=>mv(M,seg(a,j))).flat(),projectV=(As,a)=>{let y=As.reduce((acc,A,j)=>vecAdd(acc,mv(dag(A),seg(a,j))),vecZero(9));return As.flatMap(A=>mv(A,y))},cutBeta=a=>Array.from({length:9},(_,i)=>beta.reduce((s,b,j)=>add(s,mul(conj(b),a[9*j+i])),C())),xZ=cp(x,z),uV=cp(u,v),dSource=[a,b],dAxis=[x,u],pWriteB=As=>As.map(A=>mMul(U,A)),makeDensity=(cols,p,r,im)=>mAdd(mAdd(mSc(pr(cols[0]),p),mSc(pr(cols[1]),1-p)),mAdd(scalar(outer(cols[0],cols[1]),C(r,im)),scalar(outer(cols[1],cols[0]),C(r,-im)))),projT2=(cols,p,r,im)=>makeDensity(cols,p,r,im),dotCut=(a,b)=>vd(a,b),readDensity=(M,q,theta)=>9*vd(token(pr(q),theta),mv(M,token(pr(q),theta)))[0],rays2=[...I,n1,n2,unit([C(1),C(),C(1)]),unit([C(0,1),C(1),C(1)]),unit([C(.4,.7),C(.2,-.9),C(.3,.5)])];
 let info={};
 for(let eta of [0,.5,5/6,1]){
 let {kap,As}=kw(eta),lam=1-3*kap,first=dSource.map(s=>As.flatMap(A=>mv(mMul(U,A),s))),cut=amp=>cutBeta(projectV(As,amp)),cons=first.map(s=>w2.As.map(B=>applyLocal(B,s))),target=Math.sqrt(kap*w2.kap)*lam, amp=2*kap*w2.kap*lam*lam;
 for(let d=0;d<2;d++){
 for(let j=0;j<9;j++){
 let in0=cons[d][j];vn(cutBeta(in0),vecZero(9),'beta absent even in full coherent second record');
 vn(cut(in0),xZ.map(z=>mul(z,sc(e[d][j],target))),'exact coherent T2 retains source in beta-face amplitude');
 }
 }
 let normcheck=0;
 for(let strength of [0,.3,1]){
 let colsA=[],colsB=[],colsC=[];
 for(let i=0;i<2;i++){
 let m=cons[i].map(a=>cut(a)),f=m.map(a=>vecSc(a,strength)),g=m.map(a=>vecSc(a,-Math.sqrt(2*strength-strength*strength)));
 let c0=f.map(a=>dotCut(xZ,a)),c1=g.map(a=>dotCut(xZ,a));colsA.push(c0);colsB.push(c1);
 // third original writer after old U; beta is not acted on, so restrict beta and final P=u, S=v
 let third=m.flatMap(bb=>w2.As.map(B=>mv(B,mv(U,bb))));let d3=third.map(bb=>dotCut(uV,bb));vn(d3,cp(e[i],t3).map(z=>sc(z,target*Math.sqrt(w2.kap))),'exact B subblock after third original coherent write');colsC.push(d3);
 }
 for(let [p,r,im] of [[9/14,-Math.sqrt(3)/7,0],[1,0,0],[0,0,0],[.5,.2,.1]]){
 let d=mAdd(makeDensity(colsA,p,r,im),makeDensity(colsB,p,r,im)),src=makeDensity(e,p,r,im),w=amp*strength;mn(d,mSc(src,w),'exact entire encoded source after summing both original face outcomes');near(tr(d)[0],w,'beta probability independent source');for(let q of rays2)for(let theta of [0,Math.PI]){
 let z0=vd(z,q),qx=vd(x,q),qu=vd(u,q),zpop=z0[0]**2+z0[1]**2,qp=add(add(sc(mul(conj(qx),qx),p),sc(mul(conj(qu),qu),1-p)),add(mul(mul(conj(qx),qu),C(r,im)),mul(mul(conj(qu),qx),C(r,-im))))[0];near(readDensity(d,q,theta),12*w*zpop*qp,'complete old T2 q density on coherent beta subblock');}
 if(eta===5/6&&strength===1&&p===9/14)info={betaBlockWeight:w,thirdExchangeBlockWeight:w*w2.kap,conditionalReadTVOrthogonal:.5,finiteBinUnnormalizedGap:w/2};
 }
 }
 // Any P-only CP operation. Test actual old menu as conditional controls plus exact extremal map.
 let Klist=[...I.map(q=>mSc(mAdd(I,pr(q)),1/Math.sqrt(2))),mSc(mAdd(I,pr(n1)),1/Math.sqrt(2)),mSc(mAdd(I,pr(n2)),1/Math.sqrt(2)),Uz,Ux,outer(z,u),outer(z,x),[[C(.3,.1),C(.2,-.3),C(.5,0)],[C(.4),C(-.1,.2),C(.2)],[C(.02),C(.04),C(.1)]]];
 for(let K0 of Klist){
 let K=kron(K0,I),cs=first.map(c=>cut(applyLocal(K,c))),keff=mMul(dag(K0),mMul(pr(z),K0)),Etr=tr(keff)[0],RR=7/8,ss=1/24,after=cons.map(bs=>bs.map(c=>cut(applyLocal(K,c))));
 for(let d=0;d<2;d++){let j=d+1;vn(cs[d],xZ.map(z=>mul(z,sc(K0[0][j],Math.sqrt(kap)*lam))),'general P-only branch before second writer exact source amplitude');let mass=after[d].reduce((sum,a)=>sum+vd(a,a)[0],0);let rhs=kap*lam*lam*(RR*keff[j][j][0]+ss*Etr);near(mass,rhs,'general P-only after stock second unselected writer exact mass');}
 let m0=after[0].reduce((sum,a)=>sum+vd(a,a)[0],0),m1=after[1].reduce((sum,a)=>sum+vd(a,a)[0],0),cross=after[1].reduce((sum,a,j)=>add(sum,vd(a,after[0][j])),C());
 near(cross[0],kap*lam*lam*RR*keff[2][1][0],'exact source coherence real');near(cross[1],kap*lam*lam*RR*keff[2][1][1],'exact source coherence imag');test(m0+1e-12>=m1/22,'sharp quiet floor all CP branch controls');if(K0===Klist[7]&&eta===5/6){near(m0,m1/22,'extremal rank-one control saturates');info.sharpQuietActiveRatio=m0/m1;}
 }
 }

 // Stronger receiver-only control: even arbitrary joint P/S CP map after D2 is covered by
 // its positive effect on the P input at the common actual aligned S=z.
 {
 let {kap,As}=kw(5/6),lam=1-3*kap,first=dSource.map(s=>As.flatMap(A=>mv(mMul(U,A),s))),cons=first.map(c=>w2.As.map(B=>applyLocal(B,c))),Qz=kron(pr(z),I),cut=amp=>cutBeta(projectV(As,amp)),old9=[U,dag(U),kron(outer(z,u),I),mMul(kron(outer(z,u),I),U),mAdd(mSc(id(9),.25),mSc(U,.2))];
 for(let K9 of old9){let L9=mMul(dag(K9),mMul(Qz,K9)),L=I.map((r,i)=>r.map((_,j)=>L9[3*i][3*j])),D=mAdd(mSc(L,7/8),mSc(I,tr(L)[0]/24)),after=cons.map(bs=>bs.map(c=>cut(applyLocal(K9,c))));
 let masses=after.map(x=>x.reduce((s,v)=>s+vd(v,v)[0],0)),cross=after[1].reduce((sum,a,j)=>add(sum,vd(a,after[0][j])),C());near(masses[0],kap*lam*lam*D[1][1][0],'arbitrary P/S CP mass quiet');near(masses[1],kap*lam*lam*D[2][2][0],'arbitrary P/S CP mass active');near(cross[0],kap*lam*lam*D[2][1][0],'arbitrary P/S CP coherence real');near(cross[1],kap*lam*lam*D[2][1][1],'arbitrary P/S CP coherence imag');test(masses[0]+1e-12>=masses[1]/22,'arbitrary joint receiver-only sharp floor');}
 }
 // Complete old read: Haar qubit sphere average |r dot n| = ||r||/2. Check explicit bin integral.
 near(6*(1/2-2/3+1/4),.5,'old q bin exact normalized pure-source contrast');counts.retainedSourceAfterRangeFace=info;
}

{
const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),zero=n=>mSc(id(n),0),I=id(3),tr=M=>M.reduce((a,r,k)=>add(a,r[k]),C()),norm=v=>Math.sqrt(v.reduce((a,z)=>a+z[0]**2+z[1]**2,0)),conj=z=>C(z[0],-z[1]),outer=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),unit=v=>v.map(z=>sc(z,1/norm(v))),mv=(M,v)=>M.map(r=>r.reduce((a,z,j)=>add(a,mul(z,v[j])),C())),scalar=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),pr=v=>outer(v,v),mn=(a,b,tag)=>{for(let i=0;i<a.length;i++)for(let j=0;j<a[i].length;j++)for(let k=0;k<2;k++)near(a[i][j][k],b[i][j][k],tag)},kron=(a,b)=>a.flatMap(r=>b.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),F=[mSc(I,1/Math.sqrt(3)),[[C(1),C(),C()],[C(),C(-1),C()],[C(),C(),C()]].map(r=>r.map(z=>sc(z,1/Math.sqrt(2)))),[[C(1),C(),C()],[C(),C(1),C()],[C(),C(),C(-2)]].map(r=>r.map(z=>sc(z,1/Math.sqrt(6))))];
 for(let [i,j] of [[0,1],[0,2],[1,2]]){let E=outer(I[i],I[j]);F.push(mSc(mAdd(E,dag(E)),1/Math.sqrt(2)),scalar(mSub(E,dag(E)),C(0,1/Math.sqrt(2))))}
 const op=M=>F.map(f=>tr(mMul(dag(f),M))),kap=(Math.sqrt(1+2*5/6)-Math.sqrt(1-5/6))**2/12,blocks=F.map((f,j)=>mSc(f,Math.sqrt(j?kap:3*(1-3*kap)+kap))),read=(v)=>blocks.reduce((a,b,j)=>mAdd(a,scalar(b,sc(conj(v[j]),3))),zero(3)),token=(Q,th)=>op(mAdd(mSc(I,1/(3*Math.sqrt(3))),scalar(mSub(Q,mSc(I,1/3)),sc(C(Math.cos(th),Math.sin(th)),2/Math.sqrt(3))))),K=(Q,th)=>scalar(mAdd(scalar(I,add(C(2),sc(C(Math.cos(th),-Math.sin(th)),-1))),scalar(Q,sc(C(Math.cos(th),-Math.sin(th)),3))),C(1/Math.sqrt(6))),act=(k,r)=>mMul(mMul(k,r),dag(k));
 near(kap,1/8,'same strength');for(let i=0;i<9;i++)for(let j=0;j<9;j++)near(tr(mMul(F[i],F[j]))[0],+(i===j),'archived basis');mn(blocks.reduce((a,b)=>mAdd(a,mMul(dag(b),b)),zero(3)),I,'archived isometry');
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){let E=outer(I[i],I[j]);mn(blocks.reduce((a,b)=>mAdd(a,act(b,E)),zero(3)),mAdd(mSc(E,5/8),mSc(I,+(i===j)/8)),'unread exact units')}
 let phases=[0,Math.PI,Math.acos(-1/4),-Math.acos(-1/4),.3,1.2,2.8];let rays=I.slice();for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let phase of [C(1),C(0,1)])rays.push(unit(I[i].map((z,k)=>add(z,mul(phase,I[j][k])))));
 for(let j=1;j<=36;j++)rays.push(unit([C(Math.sin(j*.7),Math.cos(j*.6)),C(Math.cos(j*.4),Math.sin(j*.8)),C(Math.sin(j*.3),Math.cos(j*.9))]));
 let s=1/Math.sqrt(2),t=1/Math.sqrt(3),z=I[0],x=I[1],u=I[2],n1=unit([C(1),C(1),C()]),n2=unit([C(1),C(1),C(1)]),Uz=[[s,s,0],[-s,s,0],[0,0,1]].map(r=>r.map(v=>C(v))),Ux=[[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]].map(r=>r.map(v=>C(v))),U=[Uz,Ux,I].reduce((a,b,i)=>mAdd(a,kron(pr(I[i]),b)),zero(9)),P=[z,n1,n2].map(v=>mSub(I,pr(v))),[P0,P1,P2]=P,Q0=pr(z),Q1=pr(n1),Q2=pr(n2),legs=[Q0,mMul(Q1,P0),mMul(mMul(Q2,P1),P0),mMul(mMul(mMul(Q0,P2),P1),P0),mMul(mMul(mMul(P0,P2),P1),P0)],E=legs.map(k=>mMul(dag(k),k)),effects=E.map(e=>kron(I,e)),a=x.flatMap(v=>n2.map(w=>mul(v,w))),b=u.flatMap(v=>z.map(w=>mul(v,w))),rho=mAdd(mAdd(mSc(pr(a),9/14),mSc(pr(b),5/14)),mSc(mAdd(outer(a,b),outer(b,a)),-Math.sqrt(3)/7));





const vd=(a,b)=>a.reduce((s,z,j)=>add(s,mul(conj(z),b[j])),C()),vnorm=v=>Math.sqrt(vd(v,v)[0]),cp=(v,w)=>v.flatMap(x=>w.map(y=>mul(x,y))),g=unit(cp(op(outer(u,x)),z).map((v,i)=>add(v,sc(cp(op(outer(z,x)),u)[i],-1)))),G=pr(g),gfull=kron(G,I),R=mSub(id(81),mSc(gfull,2)),source=(p,r,im)=>mAdd(mAdd(mSc(pr(a),p),mSc(pr(b),1-p)),mAdd(scalar(outer(a,b),C(r,im)),scalar(outer(b,a),C(r,-im)))),coherent=(ls,prior)=>{let b=ls.map(l=>ls.map(r=>mMul(mMul(l,prior),dag(r))));return Array.from({length:81},(_,i)=>Array.from({length:81},(_,j)=>b[Math.floor(i/9)][Math.floor(j/9)][i%9][j%9]))},partialP=M=>Array.from({length:27},(_,i)=>Array.from({length:27},(_,j)=>[0,1,2].reduce((a,k)=>add(a,M[Math.floor(i/3)*9+3*k+i%3][Math.floor(j/3)*9+3*k+j%3]),C()))),I_P=M=>Array.from({length:81},(_,i)=>Array.from({length:81},(_,j)=>Math.floor(i%9/3)===Math.floor(j%9/3)?M[Math.floor(i/9)*3+i%3][Math.floor(j/9)*3+j%3]:C())),redT=M=>Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>[0,1,2,3,4,5,6,7,8].reduce((a,k)=>add(a,M[k*9+i][k*9+j]),C()))),redP=M=>I.map((r,i)=>r.map((_,j)=>[0,1,2].reduce((a,k)=>add(a,M[3*k+i][3*k+j]),C()))),redToken=M=>Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>Array.from({length:9},(_,k)=>M[9*i+k][9*j+k]).reduce(add,C()))),prob=M=>effects.map(e=>tr(mMul(e,act(U,redT(M))))[0]),traceG=M=>tr(mMul(gfull,M))[0],mix=M=>mAdd(mSc(M,7/8),mSc(I_P(partialP(M)),1/24)),dephase=M=>M.map((r,i)=>r.map((v,j)=>Math.floor(i/9)===Math.floor(j/9)?v:C())),blockPin=M=>M.map((r,i)=>r.map((v,j)=>(Math.floor(i/9)===0)===(Math.floor(j/9)===0)?v:C())),kw=eta=>{let kap=(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12;return {kap,As:F.map((f,j)=>kron(mSc(f,Math.sqrt(j?kap:3*(1-3*kap)+kap)),I))}},
 v=mv(Ux,z),vp=mv(Uz,v),effectlaw=[1/3,-1/6,0,1/36-Math.sqrt(2)/9,-7/36+Math.sqrt(2)/9],Z=mSub(pr(u),pr(z));
 



const beta=op(outer(z,x)), e=[op(outer(x,z)),op(outer(u,z))],w2=kw(.5),As=kw(5/6).As,vecAdd=(a,b)=>a.map((z,i)=>add(z,b[i])),vecSc=(a,c)=>a.map(z=>sc(z,c)),vecZero=n=>Array.from({length:n},()=>C()),vn=(a,b,tag)=>{for(let i=0;i<a.length;i++)for(let j=0;j<2;j++)near(a[i][j],b[i][j],tag)},seg=(a,j)=>a.slice(9*j,9*j+9),applyLocal=(M,a)=>Array.from({length:a.length/9},(_,j)=>mv(M,seg(a,j))).flat(),projectV=(As,a)=>{let y=As.reduce((acc,A,j)=>vecAdd(acc,mv(dag(A),seg(a,j))),vecZero(9));return As.flatMap(A=>mv(A,y))},
face=(a,S,t)=>[vecAdd(vecSc(a,1-t),vecSc(S,t)),vecSc(vecAdd(a,vecSc(S,-1)),Math.sqrt(2*t-t*t))],face1=(a,t)=>{let s=Array.from({length:9},(_,j)=>projectV(As,a.slice(81*j,81*j+81))).flat();return face(a,s,t)},
swap=a=>Array.from({length:9},(_,j)=>Array.from({length:9},(_,i)=>a.slice(81*i+9*j,81*i+9*j+9)).flat()).flat(),face2=(a,t)=>{let other=swap(a),s=Array.from({length:9},(_,j)=>projectV(w2.As,other.slice(81*j,81*j+81))).flat(),out=swap(s);return face(a,out,t)},
first=[a,b].map(s=>As.flatMap(A=>mv(mMul(U,A),s))),cons=first.map(s=>w2.As.flatMap(B=>applyLocal(B,s))),f1=cons.map(c=>face1(c,1)),third=f1.map(bs=>bs.flatMap(c=>w2.As.map(B=>applyLocal(B,applyLocal(U,c))))),f2=third.map(bs=>bs.flatMap(c=>face2(c,1))),cutBeta=a=>Array.from({length:81},(_,k)=>{let j=Math.floor(k/9),i=k%9;return beta.reduce((s,v,l)=>add(s,mul(conj(v),a[81*j+9*l+i])),C())}),redCross=(aa,bb)=>aa.reduce((sum,c,idx)=>{let v=bb[idx];for(let j=0;j<c.length/9;j++)sum=mAdd(sum,outer(seg(c,j),seg(v,j)));return sum},zero(9)),redS0=M=>I.map((r,i)=>r.map((_,j)=>[0,1,2].reduce((a,k)=>add(a,M[3*k+i][3*k+j]),C()))),redP0=M=>I.map((r,i)=>r.map((_,j)=>[0,1,2].reduce((a,k)=>add(a,M[3*i+k][3*j+k]),C()))),
crossState=(cols,d,e)=>redCross(cols[d],cols[e]),density=(cols,p,r,im)=>mAdd(mAdd(mSc(crossState(cols,0,0),p),mSc(crossState(cols,1,1),1-p)),mAdd(scalar(crossState(cols,0,1),C(r,im)),scalar(crossState(cols,1,0),C(r,-im)))),codeMat=(p,r,im)=>mAdd(mAdd(mSc(pr(x),p),mSc(pr(u),1-p)),mAdd(scalar(outer(x,u),C(r,im)),scalar(outer(u,x),C(r,-im)))),bmass=25/6144,kk=1/24,ll=7/8,vS=pr(v),tau=mAdd(mSc(pr(x),ll),mSc(I,kk)),dep=R=>mAdd(mSc(R,ll),mSc(I,kk*tr(R)[0])),
beforeBeta=third.map(bs=>bs.map(cutBeta)),pointerTrace=M=>redP0(M),flag=M=>effects.map(e=>tr(mMul(e,act(U,M)))[0]),diag=M=>M.map((r,i)=>r[i][0]),info={};
for(let streng of [0,.3,1]){
 let later=third.map(bs=>bs.flatMap(c=>face2(c,streng))),afterBeta=later.map(bs=>bs.map(cutBeta)),r0=2*streng*kk*kk;
 for(let [p,r,im] of [[9/14,-Math.sqrt(3)/7,0],[1,0,0],[0,0,0],[.5,.2,.1],[.5,0,.4]]){
 let R=codeMat(p,r,im),B0=density(beforeBeta,p,r,im),B1=density(afterBeta,p,r,im),expected0=mSc(kron(tau,vS),bmass),delta=mSc(mSub(dep(R),pr(z)),bmass*r0);
 mn(B0,expected0,'complete beta pointer/receiver before second old range face is source independent');
 mn(mSub(B1,B0),kron(delta,vS),'exact returned source through old second range face');near(tr(B1)[0],bmass,'beta weight preserved without beta read');
 let df=flag(B1).map((v,i)=>v-flag(B0)[i]),de=flag(kron(delta,vS));for(let i=0;i<5;i++)near(df[i],de[i],'exact additive original old receiver beta contribution');
 let full0=density(third,p,r,im),full1=density(later,p,r,im),d0=flag(full0),d1=flag(full1);near(tr(full0)[0],1,'full state before normalized');near(tr(full1)[0],1,'all old face outcomes retained');near(d0.reduce((a,b)=>a+b,0),1,'old total flags before');near(d1.reduce((a,b)=>a+b,0),1,'old total flags after');if(streng===1&&[1,0,9/14].includes(p)){let name=p===1?'quiet':p===0?'active':'raw';info[name]={fullPointerBefore:diag(redP0(full0)),fullPointerAfter:diag(redP0(full1)),fullOldFlagsBefore:d0,fullOldFlagsAfter:d1,betaFlagChange:df};}
 }
 // Cross-source matrix units: induced coherence in beta component exactly positive, full pointer can lose it.
 let dB=mSub(redP0(crossState(afterBeta,0,1)),redP0(crossState(beforeBeta,0,1)));mn(dB,mSc(outer(x,u),bmass*r0*ll),'exact complex source matrix unit returns in beta component');
 if(streng===1){let X0=redP0(crossState(third,0,1)),X1=redP0(crossState(later,0,1));mn(X0,mSc(outer(x,u),X0[1][2][0]),'full old pointer phase mode before');mn(X1,mSc(outer(x,u),X1[1][2][0]),'full old pointer phase mode after');test(X1[1][2][0]>0&&X1[1][2][0]<X0[1][2][0],'actual complete pointer phase contrast falls');info.fullPhaseGain=[X0[1][2][0],X1[1][2][0]];info.betaReturnCoefficient=r0*ll;info.betaUnnormalizedCoefficient=bmass*r0*ll;}
}
// Exact sector decomposition on the conditional T2/P input, normalize away the constant beta mass and old S state.
const W=[...e],V2=[x,u].map(d=>w2.As.flatMap(A=>{let block=A;return [0,1,2].map(i=>mv(block,cp(d,z))[3*i])})),Rz=e.map(w=>cp(w,z)),Rx=e.map(w=>cp(w,x)),Ru=e.map(w=>cp(w,u)),J=Rz.map((w,i)=>vecSc(vecAdd(w,vecSc(V2[i],-Math.sqrt(kk))),1/Math.sqrt(1-kk))),sectors=[Rx,Ru,V2,J],basis=sectors.flat();
for(let i=0;i<8;i++)for(let j=0;j<8;j++){let g=vd(basis[i],basis[j]);near(g[0],+(i===j),'orthonormal four sector code');near(g[1],0,'orthonormal sector imaginary')}
const S2=V2.reduce((M,v)=>mAdd(M,pr(v)),zero(27)); // use full original V2 range, including z column, in physical checks.
const V2z=w2.As.flatMap(A=>[0,1,2].map(i=>mv(A,cp(z,z))[3*i])),fullS=mAdd(S2,pr(V2z));for(let j=0;j<8;j++)vn(mv(fullS,basis[j]),vecSc(basis[j],+(j===4||j===5)),'original range eigenmode');
const mk=(cols,p,r,im)=>mAdd(mAdd(mSc(pr(cols[0]),p),mSc(pr(cols[1]),1-p)),mAdd(scalar(outer(cols[0],cols[1]),C(r,im)),scalar(outer(cols[1],cols[0]),C(r,-im)))),traceP=M=>Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>[0,1,2].reduce((s,k)=>add(s,M[3*i+k][3*j+k]),C()))),traceT=M=>I.map((r,i)=>r.map((_,j)=>Array.from({length:9},(_,k)=>M[3*k+i][3*k+j]).reduce(add,C()))),faceM=(M,t)=>{let N=mSub(id(27),fullS),k=mAdd(fullS,mSc(N,1-t)),j=mSc(N,Math.sqrt(2*t-t*t));return mAdd(act(k,M),act(j,M))},rho2=(p,r,im)=>[[C(p),C(r,im)],[C(r,-im),C(1-p)]],sectorEmbed=(Q,R)=>{let out=zero(27);for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let d=0;d<2;d++)for(let e=0;e<2;e++)out=mAdd(out,scalar(outer(sectors[i][d],sectors[j][e]),mul(Q[i][j],R[d][e])));return out};
for(let t of [0,.3,1]){let Q=[[C(ll+kk),C(),C(),C()],[C(),C(kk),C(),C()],[C(),C(),C(kk*kk),C(kk*(1-t)*Math.sqrt(kk*(1-kk)))],[C(),C(),C(kk*(1-t)*Math.sqrt(kk*(1-kk))),C(kk*(1-kk))]],r0=2*t*kk*kk;near(tr(Q)[0],1,'sector density trace');near(Q[2][2][0]*Q[3][3][0]-Q[2][3][0]**2,kk**3*(1-kk)*(2*t-t*t),'sector rank determinant');
 for(let [p,r,im] of [[1,0,0],[0,0,0],[9/14,-Math.sqrt(3)/7,0],[.5,.2,.1]]){let Wstate=mk(e,p,r,im),R=codeMat(p,r,im),input=kron(Wstate,tau),out=faceM(input,t),pred=sectorEmbed(Q,rho2(p,r,im));mn(out,pred,'exact joint four-sector factorization for arbitrary quantum source');mn(traceT(out),mAdd(tau,mSc(mSub(dep(R),pr(z)),r0)),'exact normalized pointer return');mn(traceP(out),mAdd(mSc(Wstate,1-r0),mSc(traceP(mk(V2,p,r,im)),r0)),'exact normalized T2 marginal exchange');
 }
}

 // The old third writer opens the previously dark T2 range on conditional beta block.
 for(let d=0;d<2;d++){near(vd(Rx[d],mv(fullS,Rx[d]))[0],0,'prior beta block exact T2 range dark');near(vd(Rz[d],mv(fullS,Rz[d]))[0],kk,'stock z scatter overlaps old T2 range exactly');near(tr(mMul(fullS,kron(pr(e[d]),tau)))[0],kk*kk,'actual third unread write opens T2 range without selected ray');}
 // Check original weak read law on the returning pointer for all old source matrix differences.
 const r0=2*kk*kk,pure0=traceT(faceM(kron(pr(e[0]),tau),1)),pure1=traceT(faceM(kron(pr(e[1]),tau),1)),dp=mSub(pure0,pure1),readRays=[...I,n1,n2,unit([C(1),C(),C(1)]),unit([C(1),C(.3,.2),C(-.2,.4)])];
 mn(dp,mSc(mSub(pr(x),pr(u)),r0*ll),'exact pure source pointer contrast');for(let q of readRays){let Eweak=mAdd(mSc(I,.5),mSc(pr(q),1.5)),qx=vd(x,q),qu=vd(u,q);near(tr(mMul(Eweak,dp))[0],1.5*r0*ll*(vd([qx],[qx])[0]-vd([qu],[qu])[0]),'original weak read complete density difference');}
 // Full output source distinction controls: beta contribution alone is not full pointer result.
 for(let i=0;i<2;i++){let B0=redP0(crossState(third,i,i)),B1=redP0(crossState(f2,i,i));mn(B0,I.map((r,j)=>r.map((_,k)=>j===k?B0[j][j]:C())),'pure source full pointer diagonal before');mn(B1,I.map((r,j)=>r.map((_,k)=>j===k?B1[j][j]:C())),'pure source full pointer diagonal after');}
 let fullD0=mSub(redP0(crossState(third,0,0)),redP0(crossState(third,1,1))),fullD1=mSub(redP0(crossState(f2,0,0)),redP0(crossState(f2,1,1))),tv0=diag(fullD0).reduce((a,b)=>a+Math.abs(b),0)/2,tv1=diag(fullD1).reduce((a,b)=>a+Math.abs(b),0)/2;test(tv1<tv0,'complete pure source pointer trace distance falls');info.fullPureSourceTV=[tv0,tv1];

 // Global information-preserving coherent phase controls of the same original range face.
 for(let phasev of [C(1),C(0,1),C(-1),C(0,-1)]){
 let rot=mAdd(id(27),scalar(fullS,add(phasev,C(-1)))),rt=2*(1-phasev[0])*kk*kk;mn(mMul(dag(rot),rot),id(27),'old range phase control unitary');
 for(let [p,r,im] of [[1,0,0],[0,1,0],[9/14,-Math.sqrt(3)/7,0],[.5,.2,.1]]){let Ws=mk(e,p,r,im),R=codeMat(p,r,im),out=act(rot,kron(Ws,tau));
 mn(traceT(out),mAdd(tau,mSc(mSub(dep(R),pr(z)),rt)),'exact pointer return under unitary old range phase');mn(traceP(out),mAdd(mSc(Ws,1-rt),mSc(traceP(mk(V2,p,r,im)),rt)),'exact old T2 marginal under unitary phase');
 let q0=kk*Math.sqrt(kk*(1-kk)),Q=[[C(ll+kk),C(),C(),C()],[C(),C(kk),C(),C()],[C(),C(),C(kk*kk),sc(phasev,q0)],[C(),C(),sc(conj(phasev),q0),C(kk*(1-kk))]];mn(out,sectorEmbed(Q,rho2(p,r,im)),'exact unitary source sector factor');}
 }
const tx=V2[0],tu=V2[1],Txx=Array.from({length:9},(_,i)=>tx[3*i+1]),Tuu=Array.from({length:9},(_,i)=>tu[3*i+2]);near(vd(Txx,Txx)[0],1-2*kk,'old diagonal token norm');near(vd(Tuu,Tuu)[0],1-2*kk,'other old diagonal token norm');near(vd(Txx,Tuu)[0],ll,'old diagonal overlap');near(Math.sqrt((1-2*kk)**2-ll*ll),Math.sqrt(43)/24,'exact complementary source distance term');info.jointTraceDistanceFactor=1;info.retainedT2Factor=1-(22-Math.sqrt(43))/6912;info.pointerReturnFactor=7/2304;info.pointerOldWeakReadTVFactor=7/9216;counts.sourceReturnSecondRangeFace=info;
}

{
const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>C(+(i===j)))),zero=n=>mSc(id(n),0),I=id(3),tr=M=>M.reduce((a,r,k)=>add(a,r[k]),C()),norm=v=>Math.sqrt(v.reduce((a,z)=>a+z[0]**2+z[1]**2,0)),conj=z=>C(z[0],-z[1]),outer=(a,b)=>a.map(x=>b.map(y=>mul(x,conj(y)))),unit=v=>v.map(z=>sc(z,1/norm(v))),mv=(M,v)=>M.map(r=>r.reduce((a,z,j)=>add(a,mul(z,v[j])),C())),scalar=(M,z)=>M.map(r=>r.map(v=>mul(v,z))),pr=v=>outer(v,v),mn=(a,b,tag)=>{for(let i=0;i<a.length;i++)for(let j=0;j<a[i].length;j++)for(let k=0;k<2;k++)near(a[i][j][k],b[i][j][k],tag)},kron=(a,b)=>a.flatMap(r=>b.map(s=>r.flatMap(x=>s.map(y=>mul(x,y))))),F=[mSc(I,1/Math.sqrt(3)),[[C(1),C(),C()],[C(),C(-1),C()],[C(),C(),C()]].map(r=>r.map(z=>sc(z,1/Math.sqrt(2)))),[[C(1),C(),C()],[C(),C(1),C()],[C(),C(),C(-2)]].map(r=>r.map(z=>sc(z,1/Math.sqrt(6))))];
 for(let [i,j] of [[0,1],[0,2],[1,2]]){let E=outer(I[i],I[j]);F.push(mSc(mAdd(E,dag(E)),1/Math.sqrt(2)),scalar(mSub(E,dag(E)),C(0,1/Math.sqrt(2))))}
 const op=M=>F.map(f=>tr(mMul(dag(f),M))),kap=(Math.sqrt(1+2*5/6)-Math.sqrt(1-5/6))**2/12,blocks=F.map((f,j)=>mSc(f,Math.sqrt(j?kap:3*(1-3*kap)+kap))),read=(v)=>blocks.reduce((a,b,j)=>mAdd(a,scalar(b,sc(conj(v[j]),3))),zero(3)),token=(Q,th)=>op(mAdd(mSc(I,1/(3*Math.sqrt(3))),scalar(mSub(Q,mSc(I,1/3)),sc(C(Math.cos(th),Math.sin(th)),2/Math.sqrt(3))))),K=(Q,th)=>scalar(mAdd(scalar(I,add(C(2),sc(C(Math.cos(th),-Math.sin(th)),-1))),scalar(Q,sc(C(Math.cos(th),-Math.sin(th)),3))),C(1/Math.sqrt(6))),act=(k,r)=>mMul(mMul(k,r),dag(k));
 near(kap,1/8,'same strength');for(let i=0;i<9;i++)for(let j=0;j<9;j++)near(tr(mMul(F[i],F[j]))[0],+(i===j),'archived basis');mn(blocks.reduce((a,b)=>mAdd(a,mMul(dag(b),b)),zero(3)),I,'archived isometry');
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){let E=outer(I[i],I[j]);mn(blocks.reduce((a,b)=>mAdd(a,act(b,E)),zero(3)),mAdd(mSc(E,5/8),mSc(I,+(i===j)/8)),'unread exact units')}
 let phases=[0,Math.PI,Math.acos(-1/4),-Math.acos(-1/4),.3,1.2,2.8];let rays=I.slice();for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let phase of [C(1),C(0,1)])rays.push(unit(I[i].map((z,k)=>add(z,mul(phase,I[j][k])))));
 for(let j=1;j<=36;j++)rays.push(unit([C(Math.sin(j*.7),Math.cos(j*.6)),C(Math.cos(j*.4),Math.sin(j*.8)),C(Math.sin(j*.3),Math.cos(j*.9))]));
 let s=1/Math.sqrt(2),t=1/Math.sqrt(3),z=I[0],x=I[1],u=I[2],n1=unit([C(1),C(1),C()]),n2=unit([C(1),C(1),C(1)]),Uz=[[s,s,0],[-s,s,0],[0,0,1]].map(r=>r.map(v=>C(v))),Ux=[[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]].map(r=>r.map(v=>C(v))),U=[Uz,Ux,I].reduce((a,b,i)=>mAdd(a,kron(pr(I[i]),b)),zero(9)),P=[z,n1,n2].map(v=>mSub(I,pr(v))),[P0,P1,P2]=P,Q0=pr(z),Q1=pr(n1),Q2=pr(n2),legs=[Q0,mMul(Q1,P0),mMul(mMul(Q2,P1),P0),mMul(mMul(mMul(Q0,P2),P1),P0),mMul(mMul(mMul(P0,P2),P1),P0)],E=legs.map(k=>mMul(dag(k),k)),effects=E.map(e=>kron(I,e)),a=x.flatMap(v=>n2.map(w=>mul(v,w))),b=u.flatMap(v=>z.map(w=>mul(v,w))),rho=mAdd(mAdd(mSc(pr(a),9/14),mSc(pr(b),5/14)),mSc(mAdd(outer(a,b),outer(b,a)),-Math.sqrt(3)/7));





const vd=(a,b)=>a.reduce((s,z,j)=>add(s,mul(conj(z),b[j])),C()),vnorm=v=>Math.sqrt(vd(v,v)[0]),cp=(v,w)=>v.flatMap(x=>w.map(y=>mul(x,y))),g=unit(cp(op(outer(u,x)),z).map((v,i)=>add(v,sc(cp(op(outer(z,x)),u)[i],-1)))),G=pr(g),gfull=kron(G,I),R=mSub(id(81),mSc(gfull,2)),source=(p,r,im)=>mAdd(mAdd(mSc(pr(a),p),mSc(pr(b),1-p)),mAdd(scalar(outer(a,b),C(r,im)),scalar(outer(b,a),C(r,-im)))),coherent=(ls,prior)=>{let b=ls.map(l=>ls.map(r=>mMul(mMul(l,prior),dag(r))));return Array.from({length:81},(_,i)=>Array.from({length:81},(_,j)=>b[Math.floor(i/9)][Math.floor(j/9)][i%9][j%9]))},partialP=M=>Array.from({length:27},(_,i)=>Array.from({length:27},(_,j)=>[0,1,2].reduce((a,k)=>add(a,M[Math.floor(i/3)*9+3*k+i%3][Math.floor(j/3)*9+3*k+j%3]),C()))),I_P=M=>Array.from({length:81},(_,i)=>Array.from({length:81},(_,j)=>Math.floor(i%9/3)===Math.floor(j%9/3)?M[Math.floor(i/9)*3+i%3][Math.floor(j/9)*3+j%3]:C())),redT=M=>Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>[0,1,2,3,4,5,6,7,8].reduce((a,k)=>add(a,M[k*9+i][k*9+j]),C()))),redP=M=>I.map((r,i)=>r.map((_,j)=>[0,1,2].reduce((a,k)=>add(a,M[3*k+i][3*k+j]),C()))),redToken=M=>Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>Array.from({length:9},(_,k)=>M[9*i+k][9*j+k]).reduce(add,C()))),prob=M=>effects.map(e=>tr(mMul(e,act(U,redT(M))))[0]),traceG=M=>tr(mMul(gfull,M))[0],mix=M=>mAdd(mSc(M,7/8),mSc(I_P(partialP(M)),1/24)),dephase=M=>M.map((r,i)=>r.map((v,j)=>Math.floor(i/9)===Math.floor(j/9)?v:C())),blockPin=M=>M.map((r,i)=>r.map((v,j)=>(Math.floor(i/9)===0)===(Math.floor(j/9)===0)?v:C())),kw=eta=>{let kap=(Math.sqrt(1+2*eta)-Math.sqrt(1-eta))**2/12;return {kap,As:F.map((f,j)=>kron(mSc(f,Math.sqrt(j?kap:3*(1-3*kap)+kap)),I))}},
 v=mv(Ux,z),vp=mv(Uz,v),effectlaw=[1/3,-1/6,0,1/36-Math.sqrt(2)/9,-7/36+Math.sqrt(2)/9],Z=mSub(pr(u),pr(z));
 




const beta=op(outer(z,x)),w2=kw(.5),vecAdd=(a,b)=>a.map((z,i)=>add(z,b[i])),vecSc=(a,c)=>a.map(z=>sc(z,c)),vecC=(a,c)=>a.map(z=>mul(z,c)),vecZero=n=>Array.from({length:n},()=>C()),seg=(a,j)=>a.slice(9*j,9*j+9),applyLocal=(M,a)=>Array.from({length:a.length/9},(_,j)=>mv(M,seg(a,j))).flat(),projectV=(As,a)=>{let y=As.reduce((acc,A,j)=>vecAdd(acc,mv(dag(A),seg(a,j))),vecZero(9));return As.flatMap(A=>mv(A,y))},
proj1=(As,a)=>Array.from({length:9},(_,j)=>projectV(As,a.slice(81*j,81*j+81))).flat(),swap=a=>Array.from({length:9},(_,j)=>Array.from({length:9},(_,i)=>a.slice(81*i+9*j,81*i+9*j+9)).flat()).flat(),proj2=a=>{let other=swap(a);return swap(Array.from({length:9},(_,j)=>projectV(w2.As,other.slice(81*j,81*j+81))).flat())},
norm2=a=>vd(a,a)[0],phaseOp=(a,P,l)=>vecAdd(a,vecC(P(a),add(l,C(-1)))),face=(a,S,t)=>[vecAdd(vecSc(a,1-t),vecSc(S,t)),vecSc(vecAdd(a,vecSc(S,-1)),Math.sqrt(2*t-t*t))],
cutBeta=a=>Array.from({length:81},(_,k)=>{let j=Math.floor(k/9),i=k%9;return beta.reduce((s,v,l)=>add(s,mul(conj(v),a[81*j+9*l+i])),C())}),
redCross=(aa,bb)=>aa.reduce((sum,c,idx)=>{let v=bb[idx];for(let j=0;j<c.length/9;j++)sum=mAdd(sum,outer(seg(c,j),seg(v,j)));return sum},zero(9)),redP0=M=>I.map((r,i)=>r.map((_,j)=>[0,1,2].reduce((s,k)=>add(s,M[3*i+k][3*j+k]),C()))),
build=(As)=>[a,b].map(s=>{let first=As.flatMap(A=>mv(mMul(U,A),s));return w2.As.flatMap(B=>applyLocal(B,first))}),crossMat=(cols,d,e)=>redCross(cols[d],cols[e]),rhoOut=(cols,p,r,im)=>mAdd(mAdd(mSc(crossMat(cols,0,0),p),mSc(crossMat(cols,1,1),1-p)),mAdd(scalar(crossMat(cols,0,1),C(r,im)),scalar(crossMat(cols,1,0),C(r,-im)))),diag=M=>M.map((r,i)=>r[i][0]),flags=M=>effects.map(e=>tr(mMul(e,M))[0]),nearC=(x,y,tag)=>{near(x[0],y[0],tag);near(x[1],y[1],tag)},info={};
for(let eta of [0,.125,.5,5/6,1]){
 let {kap,As}=kw(eta),w=1-2*kap,l=1-3*kap,common=w*w+2*kap*kap,kk=w2.kap,ll=1-3*kk,
 pp=[ll*(common+2*w*kap*(Math.sqrt(2/3)+1/Math.sqrt(3))+2*kap*kap*(Math.sqrt(2)+1)/3)+kk*(common+2*l*l),
 ll*(common+2*w*kap*(1/Math.sqrt(2)+1/Math.sqrt(3))+2*kap*kap*Math.sqrt(2/3))+kk*(common+2*l*l)],
 psi=build(As),P=psi.map(a=>proj1(As,a)),N=psi.map((a,i)=>vecAdd(a,vecSc(P[i],-1)));
 for(let i=0;i<2;i++)for(let j=0;j<2;j++){
 nearC(vd(psi[i],psi[j]),C(+(i===j)),'full original two-write isometry');
 nearC(vd(psi[i],P[j]),C(i===j?pp[i]:0),'exact original first range compression');
 nearC(vd(P[i],N[j]),C(),'range/complement orthogonal');
 nearC(vd(N[i],N[j]),C(i===j?1-pp[i]:0),'exact full source complement compression');}
 if(kap===0){for(let j=0;j<2;j++)near(pp[j],1,'zero-strength first face always in range');continue;}
 test(pp[0]>pp[1]&&pp[1]>0&&pp[0]<1,'positive original first strength unequal interior compression');
 let basis=[P[0],N[0],P[1],N[1]].map(a=>vecSc(a,1/Math.sqrt(norm2(a))));
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)nearC(vd(basis[i],basis[j]),C(+(i===j)),'full code sector columns orthonormal');
 let A=Math.sqrt(pp[0]*pp[1])+Math.sqrt((1-pp[0])*(1-pp[1])),B=Math.sqrt(pp[0]*(1-pp[1]))-Math.sqrt((1-pp[0])*pp[1]);near(A*A+B*B,1,'two-source compression complement identity');
 for(let s of [0,.25,.5,1]){
 let out=psi.map((v,i)=>face(v,P[i],s)),M=[[0,1],[2,3]].map(()=>null);M=[0,1].map(i=>[0,1].map(j=>out[0].reduce((sum,v,k)=>add(sum,mul(vd(basis[i],v),vd(out[1][k],basis[j+2]))),C())));let expected=[[C(Math.sqrt(pp[0]*pp[1])),C((1-s)*Math.sqrt(pp[0]*(1-pp[1])))],[C((1-s)*Math.sqrt((1-pp[0])*pp[1])),C(Math.sqrt((1-pp[0])*(1-pp[1])))]];
 mn(M,expected,'exact full retained source phase difference matrix');
 let det=add(mul(M[0][0],M[1][1]),sc(mul(M[0][1],M[1][0]),-1));
 let nuc=Math.sqrt(M.flat().reduce((a,z)=>a+z[0]**2+z[1]**2,0)+2*Math.hypot(det[0],det[1]));near(nuc,Math.sqrt(A*A+(1-s)**2*B*B),'exact trace distance of orthogonal source plus/minus');if(s===0)near(nuc,1,'idle preserves full source contrast');else test(nuc<1,'nonzero unread first face loses part of full source phase contrast');
 // K_s^2 differs from K_s by -s(1-s)N; trace effect remains full on input code before sharp case.
 for(let d=0;d<2;d++){let k=out[d][0],j=out[d][1],k2=face(k,proj1(As,k),s)[0];near(norm2(vecAdd(k2,vecSc(k,-1))),s*s*(1-s)**2*(1-pp[d]),'original branch idempotence defect on actual code');near(norm2(k)+norm2(j),1,'complete branch normalization');if(s===1){near(norm2(k),pp[d],'sharp range branch has nonzero logical support');near(norm2(j),1-pp[d],'sharp complement branch full logical support');}}
 if(eta===5/6&&s===1){info.firstRangeEffect=pp;info.fullUnreadPhaseDistance=nuc;info.loss=1-nuc;info.sharpOnCodeRanks=[2,2];}
 }
 // Keeping a two-outcome face record coherently, rather than ignoring it, is an isometry.
 for(let s of [.3,1]){let aa=psi.map((a,i)=>face(a,P[i],s).flat());for(let i=0;i<2;i++)for(let j=0;j<2;j++)nearC(vd(aa[i],aa[j]),C(+(i===j)),'coherent face outcome isometry');}
}
// Old range-phase controls with every original writer record retained, including T3.
{
const {kap,As}=kw(5/6),lam=1-3*kap,kk=w2.kap,ll=1-3*kk,psi=build(As),P1=a=>proj1(As,a),tau=mAdd(mSc(pr(x),ll),mSc(I,kk)),vS=pr(v),
rhoCode=(p,r,im)=>mAdd(mAdd(mSc(pr(x),p),mSc(pr(u),1-p)),mAdd(scalar(outer(x,u),C(r,im)),scalar(outer(u,x),C(r,-im)))),dep=R=>mAdd(mSc(R,ll),mSc(I,kk*tr(R)[0])),phases=[C(1),C(0,1),C(-1),C(0,-1)];
for(let q1 of phases){
 let to3=psi.map(a=>{let rot=phaseOp(a,P1,q1);return w2.As.map(B=>applyLocal(B,applyLocal(U,rot)))}),beta0=to3.map(bs=>bs.map(cutBeta)),weight=((q1[0]-1)**2+q1[1]**2)*kap*kk*lam*lam;
 for(let q2 of phases){
 let out=to3.map(bs=>bs.map(a=>phaseOp(a,proj2,q2))),beta1=out.map(bs=>bs.map(cutBeta)),r0=2*(1-q2[0])*kk*kk;
 for(let d=0;d<2;d++)for(let e=0;e<2;e++)nearC(vd(out[d].flat(),out[e].flat()),C(+(d===e)),'complete coherent original records preserve full source under range phase controls');
 for(let [p,r,im] of [[9/14,-Math.sqrt(3)/7,0],[1,0,0],[0,0,0],[.5,.2,.1]]){
 let R=rhoCode(p,r,im),B0=rhoOut(beta0,p,r,im),B1=rhoOut(beta1,p,r,im);mn(B0,mSc(kron(tau,vS),weight),'actual coherent first range phase beta block before T2 action');mn(mSub(B1,B0),mSc(kron(mSub(dep(R),pr(z)),vS),weight*r0),'two old coherent range phases actual beta source return');
 let f0=rhoOut(to3,p,r,im),f1=rhoOut(out,p,r,im);near(tr(f0)[0],1,'all coherent writer records before phase');near(tr(f1)[0],1,'all coherent writer records after phase');if(p===9/14&&q1[0]===-1&&q2[0]===-1){info.coherentPath={betaWeight:weight,betaSourceReturnCoefficient:weight*r0*ll,pointerBefore:diag(redP0(f0)),pointerAfter:diag(redP0(f1)),flagsBefore:flags(act(U,f0)),flagsAfter:flags(act(U,f1))};}
 }
 }
}
}
counts.fullSourcePreservation=info;
}

console.log(JSON.stringify({checks,largestResidual:largest,counts,pairBounds,tripleOffsets,deltas,cumulativeMeanSpreads:cum,quietGap,status:'PASS',scope:'Numerical controls only; no original runtime replay'},null,2));
