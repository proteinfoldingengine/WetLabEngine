'use strict';
// No dependencies. Use node verify.js. All scientific values are BigInts.
function must(v, msg) { if (!v) throw Error(msg); }
const source = 'b2c18ae26fa65fc1803489b9404e65f5a5dc4f27';
const list = (n,f) => Array.from({length:n},(_,i)=>f(i));
const sum = xs => xs.reduce((s,x)=>s+x,0n);
const dot = (x,y) => sum(x.map((a,i)=>a*y[i]));
const sq = x => dot(x,x);
const sub = (x,y) => x.map((a,i)=>a-y[i]);
const scale = (c,x) => x.map(a=>a*c);
const eq = (x,y) => x.length===y.length && x.every((a,i)=>a===y[i]);
const cross = ([a,b,c],[d,e,f]) => [b*f-c*e,c*d-a*f,a*e-b*d];
const outer = (a,b) => a.flatMap(t=>scale(t,b));
const labels = ['x','y','z','h'];
const V = [[7n,0n,0n],[0n,7n,0n],[0n,0n,7n],[-2n,-3n,-6n]]; // denominator 7
const weights = [2n,3n,6n,7n];
const cases = [[1n,1n,2n],[3n,1n,4n],[15n,14n,20n],[4n,3n,5n]];
const axes = list(15,i=>i+1);
const words = [[], ...[1n,2n].flatMap(a=>axes.map(j=>[[a,j]])),
  ...axes.flatMap(j=>axes.map(k=>[[2n,j],[1n,k]]))];
const den = word => word.reduce((s,[a])=>s*(a*a+1n),1n);
must(words.length===256 && V.every(v=>sq(v)===49n),'domain');
must([0,1,2].every(i=>dot(weights,V.map(v=>v[i]))===0n),'barycentre');

// Route A. Explicit 4 by 4 matrices of Gaussian integers, row-major.
const plus = ([a,b],[c,d]) => [a+c,b+d];
const mul = ([a,b],[c,d]) => [a*c-b*d,a*d+b*c];
const conj = ([a,b]) => [a,-b];
const adj = A => list(16,i=>conj(A[(i%4)*4+(i>>2)]));
const matmul = (A,B) => list(16,i=>{
  let x=[0n,0n];
  for(let k=0;k<4;k++) x=plus(x,mul(A[(i&12)+k],B[k*4+(i%4)]));
  return x;
});
const o=[0n,0n], u=[1n,0n], m=[-1n,0n], j=[0n,1n], l=[0n,-1n];
const pauli = [[u,o,o,u],[o,u,u,o],[o,l,j,o],[u,o,o,m]];
const P = list(16,t=>list(16,i=>mul(pauli[t>>2][((i>>2)&2)+((i>>1)&1)],
                                      pauli[t%4][((i>>1)&2)+(i&1)])));
function transform(word) {
  let W=P[0];
  for (const [a,t] of word) {
    must(axes.includes(t),'invalid generator');
    W=matmul(P[0].map((x,i)=>plus(scale(a,x),mul(j,P[t][i]))),W);
  }
  const gram=matmul(adj(W),W);
  must(gram.every((x,i)=>eq(x,scale(den(word),P[0][i]))),'unitarity');
  return W;
}
function traceCoeffs(A) {
  return P.map(M=>{
    let x=[0n,0n];
    for (let i=0;i<16;i++) x=plus(x,mul(conj(M[i]),A[i]));
    must(x[1]===0n && x[0]%2n===0n,'trace divisibility');
    return x[0]/2n;
  });
}
function direct(W,p,q,[x,y,z]) {
  const s=[[z,0n],[x,-y],[x,y],[-z,0n]];
  const B=list(16,i=>((i>>3)===((i>>1)&1))?
      scale(i<8?p:-q,s[((i>>1)&2)+(i&1)]):o);
  return traceCoeffs(matmul(matmul(W,B),adj(W)));
}

// Route B. Symbolic multiplication of Pauli labels (no matrices).
function phase(i,k) { // i^phase in sigma_i sigma_k
  if (!i || !k || i===k) return 0;
  return i%3+1===k ? 1 : 3;
}
function symbolic(word,p,q,v) {
  let t=Array(16).fill(0n);
  for(let h=1;h<=3;h++) {
    t[h]=(p-q)*v[h-1];
    t[12+h]=(p+q)*v[h-1];
  }
  for(const [a,g] of word) {
    const s=Array(16).fill(0n);
    t.forEach((c,k)=>{
      const ph=(phase(g>>2,k>>2)+phase(g%4,k%4))%4;
      if (!(ph%2)) s[k]+=(a*a+1n)*c;
      else {
        s[k]+=(a*a-1n)*c;
        s[g^k]+=(ph===1?-2n:2n)*a*c;
      }
    });
    t=s;
  }
  return t;
}
function parse(t,D) {
  must(t[0]===0n,'trace');
  const a=[t[4],t[8],t[12]], b=t.slice(1,4);
  const C=[4,8,12].flatMap(k=>t.slice(k+1,k+4));
  const M=outer(a,b), K=sub(scale(D,C),M); // denominator D^2
  const cb=[0,3,6].map(k=>dot(C.slice(k,k+3),b));
  return {a,b,C,M,K,cb};
}

function validate(rows,expected) {
  must(rows.length===expected.length,'coverage length');
  const seen=new Set();
  for(const row of rows) {
    must(row.source===source,'source');
    must(!seen.has(row.id),'duplicate');
    seen.add(row.id);
    const e=expected.find(r=>r.id===row.id);
    must(e && row.D===e.D && eq(row.t,e.t),'coefficient or label mismatch');
  }
}
function reject(fn,reason) {
  try {fn();} catch(e) {must(e.message===reason,'unexpected failure '+e.message); return;}
  throw Error('accepted negative control '+reason);
}
function check(p,q,d,word) {
  const W=transform(word), D=14n*d*den(word);
  const rows=V.map((v,i)=>({id:labels[i],D,source,t:direct(W,p,q,v)}));
  const expected=V.map((v,i)=>({id:labels[i],D,source,t:symbolic(word,p,q,v)}));
  validate(rows,expected);
  const R=rows.map(r=>parse(r.t,D));
  const L4=3n*(p*p+q*q)-2n*p*q; // L=L4/(4 d^2)
  must(4n*d*d*sum(R.slice(0,3).map(r=>sq(r.C)))>=L4*D*D,'joint bound');
  must(R.every(r=>eq(r.cb,R[0].cb)),'square identity');
  let VK=0n, VM=0n, diam=0n;
  for(let i=0;i<4;i++) for(let k=0;k<i;k++) {
    const gap=sq(sub(R[i].K,R[k].K));
    const w=weights[i]*weights[k];
    if(gap>diam) diam=gap;
    VK+=w*gap;
    VM+=w*sq(sub(R[i].M,R[k].M));
  }
  must(VK===VM+18n*D*D*dot(weights,R.map(r=>sq(r.C))),'variance identity');
  must(4n*d*d*VK>=36n*L4*D**4n,'variance bound');
  must(113n*4n*d*d*diam>=36n*L4*D**4n,'diameter bound');
  if(p===q) {
    must(R.every(r=>sq(r.K)===D*D*sq(r.C)+sq(r.M)),'balanced identity');
    must(R.some(r=>3n*d*d*sq(r.K)>=p*p*D**4n),'balanced bound');
  }
  if(!word.length) {
    must(R.every(r=>!sq(r.a) && (p!==q || !sq(r.b))),'silent marginal');
    must(V.every(v=>!sq(parse(direct(W,p,-p,v),D).K)),'same sign');
    // Repeating the identical density matrix gives zero of every difference.
    must(rows.every((row,i)=>eq(row.t,direct(W,p,q,V[i]))),'identity control');
  }
  return {rows,expected};
}
for (const [p,q,d] of cases) {
  for(const word of words) check(p,q,d,word);
  console.log('p='+p+'/'+d+' q='+q+'/'+d+'   256 words   1024 states   exact PASS');
}
const {rows,expected}=check(...cases[0],[]);
const replaceFirst = changes => [{...rows[0],...changes},...rows.slice(1)];
reject(()=>validate(rows.slice(1),expected),'coverage length');
reject(()=>validate(replaceFirst(rows[1]),expected),'duplicate');
reject(()=>validate(replaceFirst({t:rows[2].t}),expected),'coefficient or label mismatch');
reject(()=>validate(replaceFirst({D:2n*rows[0].D}),expected),'coefficient or label mismatch');
reject(()=>validate(replaceFirst({source:'unverified'}),expected),'source');
reject(()=>transform([[2n,16]]),'invalid generator');
console.log('Rejected missing, duplicate, substituted, wrong scale, false source, invalid axis.');

// Balanced controlled coordinates. Use unnormalized axis n. The denominator
// of each output coefficient is 7 |n|^2 in units of r. The first block
// is unchanged. The second is -sigma(n) sigma(v) sigma(n) / |n|^2.
// Direct 2 by 2 block products cross-check the vector reflection formula.
function controlled(n,v) {
  const N=sq(n);
  must(N>0n,'zero axis');
  const pauliV=([x,y,z])=>[[z,0n],[x,-y],[x,y],[-z,0n]];
  const prod=(A,B)=>list(4,i=>plus(mul(A[i&2],B[i&1]),mul(A[(i&2)+1],B[2+(i&1)])));
  const top=pauliV(v).map(c=>scale(N,c));
  const bot=prod(prod(pauliV(n),pauliV(v)),pauliV(n)).map(c=>scale(-1n,c));
  const B=list(16,i=>((i>>3)===((i>>1)&1))?
     (i<8?top:bot)[((i>>1)&2)+(i&1)]:o);
  const joint=scale(dot(n,v),n);
  const local=sub(scale(N,v),joint);
  const t=traceCoeffs(B);
  const pred=[0n,...local,...Array(9).fill(0n),...joint];
  must(eq(t,scale(2n,pred)),'controlled matrix');
  return {joint,local};
}
const n=[1n,1n,-1n];
V.forEach((v,i)=>{
  const c=controlled(n,v);
  must(sq(c.joint)*(i<3?3n:147n)===49n*sq(n)**2n,'attainment');
});
const k=[1n,-1n,0n], w=[4n,3n,0n], h=V[3];
const cw=controlled(k,w), ch=controlled(k,h);
must(eq(cw.joint,ch.joint) && eq(sub(cw.local,ch.local),scale(sq(k),sub(w,h))),'face contrast');
for(let omit=0;omit<4;omit++) {
  const [a,b,c]=V.filter((v,i)=>i!==omit);
  const f=cross(sub(b,a),sub(c,a));
  const J=v=>controlled(f,v).joint;
  must(eq(J(a),J(b)) && eq(J(a),J(c)) && !eq(J(a),J(V[omit])),'triple');
}
console.log('Balanced max squared norm / r^2 attained: 1/3, 1/3, 1/3, 1/147.');
console.log('h versus w: same K, full contrast on one side. All 4 face triples concealable.');
console.log('Identity, silent marginals and matched same-sign controls PASS.');

// Exploratory extension after the planned tests. A normal to the two
// vectors themselves kills both joint terms, even for the face comparison.
function productPair(a,b) {
  const m=cross(a,b);
  for (const v of [a,b]) {
    const c=controlled(m,v);
    must(!sq(c.joint) && eq(c.local,scale(sq(m),v)),'product pair');
  }
}
for(let i=0;i<4;i++) for(let j=0;j<i;j++) productPair(V[i],V[j]);
productPair(w,h);
must(!dot(w,[3n,-4n,1n]) && !dot(h,[3n,-4n,1n]),'explicit face normal');
console.log('Exploratory: all 6 pairs and h versus w admit product states with one common silent side.');

// Unequal-strength follow-up. Test the frozen quadratic bound,
// stronger linear estimate, and sharp silent case. U/T is the
// squared combined contrast divided by ((p-q)/2)^2 |u-v|^2.
let comparisons=0, silent=0, equalK=0, pairModels=0;
const pairs=V.flatMap((u,i)=>V.slice(0,i).map(v=>[u,v]));
for(const [p,q,d] of cases.slice(1)) {
  for(const word of words) {
    const W=transform(word), D=14n*d*den(word);
    const record=v=>{
      const t=direct(W,p,q,v);
      must(eq(t,symbolic(word,p,q,v)),'follow-up coefficients');
      return parse(t,D);
    };
    const records=new Map([...V,w].map(v=>[v,record(v)]));
    for(const [u,v] of [...pairs,[w,h]]) {
      const x=records.get(u), y=records.get(v);
      const gapK=sq(sub(x.K,y.K));
      const T=(p-q)**2n*sq(sub(u,v))*D**4n;
      for(const side of ['a','b']) {
        const gapM=sq(sub(x[side],y[side]));
        const U=196n*d*d*(D*D*gapM+gapK);
        must(144n*d*d*U >= (p-q)**2n*T,'quadratic bound');
        const H=4n*d*d, S=(p+q)**2n, g=(H+2n*S)*T-H*U;
        must(g<=0n || g*g<=4n*S*(H+S)*T*T,'linear bound');
        if(!gapM) {silent++; must(U>=T,'sharp silent bound');}
        if(!gapK) {equalK++; must(gapM>0n,'missing marginal');}
        comparisons++;
      }
    }
  }
  for(const [u,v] of pairs) {
    // Unit directions along u-v and u+v. Lengths enter separately.
    const du=sub(u,v), su=u.map((z,i)=>z+v[i]);
    must(sq(du)>0n && sq(su)>0n && dot(du,su)===0n &&
         sq(du)+sq(su)===196n,'pair geometry');
    const eig=[p,q,-q,-p], mid=[p,-q,-q,p];
    const diag=arr=>list(16,i=>i%5===0?[2n*arr[i>>2],0n]:o);
    const A=diag(eig);
    const M=list(16,i=>(i>>2)+(i&3)===3?[2n*mid[i>>2],0n]:o);
    const AM=matmul(A,M), MA=matmul(M,A), AA=matmul(A,A), MM=matmul(M,M);
    must(AM.every((z,i)=>eq(plus(z,MA[i]),o) && eq(AA[i],MM[i])),'pair blocks');
    const diff=parse(traceCoeffs(A),1n), centre=parse(traceCoeffs(M),1n);
    must(eq(diff.a,[0n,0n,2n*(p+q)]) && eq(diff.b,[0n,0n,2n*(p-q)]) &&
         !sq(diff.C) && !sq(centre.a) && !sq(centre.b),'pair roles');
    const sharp=parse(traceCoeffs(diag([p,q,-p,-q])),1n);
    must(!sq(sharp.b) && sq(sharp.C)===4n*(p-q)**2n,'silent attainment');
    pairModels++;
  }
}
must(comparisons===10752 && pairModels===18,'follow-up coverage');
console.log('Unequal: '+comparisons+' side comparisons. Quadratic, linear and silent bounds PASS.');
console.log('Among those comparisons: unchanged marginal '+silent+', unchanged K '+equalK+', both 0.');
console.log('Pair-specific equal-K and silent coordinates: '+pairModels+' exact constructions PASS.');
