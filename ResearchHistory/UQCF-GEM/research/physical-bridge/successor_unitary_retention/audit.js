// Clean-room JS numerical audit; no stock Python execution. Run: node audit.js
function runAudit(){
  const seed=349350; let rng=seed>>>0;
  function rand(){rng=(Math.imul(1664525,rng)+1013904223)>>>0;return rng/4294967296;}
  const C=(x=0,y=0)=>[x,y], add=(a,b)=>[a[0]+b[0],a[1]+b[1]], sub=(a,b)=>[a[0]-b[0],a[1]-b[1]], mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], cj=a=>[a[0],-a[1]], sc=(a,s)=>[a[0]*s,a[1]*s], abs=a=>Math.hypot(...a), sq=a=>a[0]**2+a[1]**2, ph=t=>[Math.cos(t),Math.sin(t)];
  const mat=(n,m,f)=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,j)=>f(i,j))), I=n=>mat(n,n,(i,j)=>C(+(i===j))), adj=A=>mat(A[0].length,A.length,(i,j)=>cj(A[j][i]));
  const mm=(A,B)=>mat(A.length,B[0].length,(i,j)=>A[i].reduce((s,v,k)=>add(s,mul(v,B[k][j])),C()));
  const msub=(A,B)=>mat(A.length,A[0].length,(i,j)=>sub(A[i][j],B[i][j])), norm=A=>Math.sqrt(A.flat().reduce((a,z)=>a+sq(z),0)), inner=(a,b)=>a.reduce((s,z,i)=>add(s,mul(cj(z),b[i])),C()), unit=a=>{const n=Math.sqrt(inner(a,a)[0]);return a.map(x=>sc(x,1/n));};
  const col=(A,j)=>A.map(r=>r[j]), cols=(...cs)=>mat(cs[0].length,cs.length,(i,j)=>cs[j][i]);
  const normv=x=>Math.sqrt(x.reduce((a,z)=>a+sq(z),0));
  let checks=0,maxResidual=0,inequalities=0,rejected=0;
  function ck(a,b,context=""){const e=Math.abs(a-b);checks++;maxResidual=Math.max(maxResidual,e);if(!(e<=1e-10))throw Error(context+" residual "+e+" "+a+" "+b);}
  function le(a,b,context=""){inequalities++;if(!(a<=b+1e-10))throw Error(context+" inequality "+a+" > "+b);}
  function ckmat(A,B,context=""){ck(norm(msub(A,B)),0,context);}
  function expectReject(f){let passed=false;try{f();passed=true;}catch(e){rejected++;}if(passed)throw Error("corrupted certificate accepted");}
  function normal(A){const x=col(A,0),y=col(A,1);const w=[sub(mul(x[1],y[2]),mul(x[2],y[1])),sub(mul(x[2],y[0]),mul(x[0],y[2])),sub(mul(x[0],y[1]),mul(x[1],y[0]))].map(cj);return normv(w)>1e-14?unit(w):null;}
  function gram(A){const u=col(A,0),v=col(A,1);return {a:inner(u,u)[0],b:inner(v,v)[0],c:inner(u,v)};}
  function stats(A){let g2=0;for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)g2+=sq(sub(mul(A[i][0],A[j][1]),mul(A[j][0],A[i][1])));const {a,b,c}=gram(A);const trace=a+b,largest=(trace+Math.hypot(a-b,2*abs(c)))/2;return {p:trace/2,g:Math.sqrt(g2),r:largest>0?g2/largest:0,rank:trace<1e-26?0:g2>1e-24*trace*trace?2:1};}
  const chi=[Math.sqrt(3/11),Math.sqrt(2/11),Math.sqrt(6/11)].map(x=>C(x));
  const z=[chi[1],sc(chi[0],-1),C()], v=unit(z);
  const w=unit([sc(mul(chi[2],v[1]),-1),mul(chi[2],v[0]),sub(mul(chi[0],v[1]),mul(chi[1],v[0]))]);
  const R=cols(v,w);
  ckmat(mm(adj(R),R),I(2),"encoding");ck(normv(mm(adj(R),cols(chi)).map(x=>x[0])),0,"support");
  const Q=mm(cols(chi),adj(cols(chi)));
  ckmat(mm(R,adj(R)),msub(I(3),Q),"support projector");
  const root=ph(2*Math.PI/3), flat=mat(3,3,(i,j)=>sc(ph(2*Math.PI*i*j/3),1/Math.sqrt(3)));
  function mixer(Q){return mat(3,3,(i,j)=>add(C(+(i===j)),sc(mul(sub(root,C(1)),Q[i][j]),1/(3*Math.sqrt(Q[i][i][0]*Q[j][j][0])))));}
  const mix=mixer(Q);
  for(const U of [flat,mix]){ckmat(mm(adj(U),U),I(3),"unitary");for(const a of U.flat())ck(abs(a),1/Math.sqrt(3),"flatness");}
  // Algebraic domain test of the original direct_rotation metric and canonical_transport overlap (not stock runtime).
  const P=i=>mat(3,3,(a,b)=>C(+(a===b&&a!==i)));
  let orthogonalPairs=0;
  for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j){const delta=msub(P(i),P(j)),metric=msub(I(3),mm(delta,delta));ck(metric[i][i][0],0);ck(metric[j][j][0],0);ck(sq(inner(col(I(3),i),col(I(3),j))),0);orthogonalPairs++;}
  const qmax=Math.sqrt(3)/2, G1=chi.reduce((s,x)=>s+abs(x),0)/2;
  const step=(A,U,i)=>mm(U,A).map((row,j)=>row.map(x=>j===i?C():sc(x,Math.SQRT1_2)));
  const modes=[["commuting",I(3)],["fourier",flat],["support_mixer",mix]];
  const summary={}, certificates={};let universe=0,verified=0;
  for(const [mode,U] of modes){
    let nodes=[{word:"",A:R}], levels=[],records=[];
    for(let depth=0;depth<=8;depth++){
      if(depth)nodes=nodes.flatMap(({word,A})=>[0,1,2].map(i=>({word:word+i,A:step(A,depth===1?I(3):U,i)})));
      const rec=nodes.map(({word,A})=>({word,...stats(A)}));
      universe+=rec.length;
      let sumP=0,G=0,recovery=0,ranks=[0,0,0],sumGram=mat(2,2,()=>C());
      for(let k=0;k<nodes.length;k++){
        const {word,A}=nodes[k],s=rec[k],actual=mm(adj(A),A);sumGram=mat(2,2,(i,j)=>add(sumGram[i][j],actual[i][j]));
        sumP+=s.p;G+=s.g;recovery+=s.r;ranks[s.rank]++;
        const d=actual[0][0][0]*actual[1][1][0]-sq(actual[0][1]);
        ck(s.g*s.g,d,"independent Gram determinant");
        le(s.r,s.g,"recovery<=concurrence");
        const expectedWord=depth===0?"":k.toString(3).padStart(depth,"0");if(word!==expectedWord)throw Error("enumeration identity");
        let expectedG=1,expectedRank=2;
        if(depth){expectedG=abs(chi[+word[0]])/2;for(let l=1;l<depth;l++){const a=+word[l-1],b=+word[l];expectedG*=abs(U[b][a])/2;}if(mode==="commuting")expectedRank=3-new Set(word).size;}
        ck(s.g,expectedG,"closed word determinant");if(s.rank!==expectedRank)throw Error("word rank");verified++;
      }
      ck(sumP,1,"total branch weights");ckmat(sumGram,I(2),"instrument completeness");
      const expectedG=depth===0?1:G1*(mode==="commuting"?0.5:qmax)**(depth-1);
      ck(G,expectedG,"analytic expected concurrence");
      if(mode==="commuting")ck(recovery,2**(-depth),"PR349 recovery");
      le(recovery,G,"global recovery");
      levels.push({depth,words:rec.length,rank0:ranks[0],rank1:ranks[1],rank2:ranks[2],G,recovery,totalBellWeight:sumP});
      // Store exact executed float values, by complete level and base-3 word index, not rounded.
      records.push(rec.map(s=>[s.p,s.g,s.r,s.rank]));
    }
    summary[mode]=levels;certificates[mode]=records;
  }
  // Independent reconstruction of each certificate row by iterative direct component updates.
  function validate(mode,records){
    const U=modes.find(x=>x[0]===mode)[1];
    if(records.length!==9)throw Error("missing depth");
    for(let n=0;n<=8;n++){
      if(records[n].length!==3**n)throw Error("incorrect universe size");
      for(let k=0;k<3**n;k++){
        const word=n===0?"":k.toString(3).padStart(n,"0");
        let A=R.map(r=>r.map(x=>x.slice()));
        for(let t=0;t<n;t++){
          const F=t?U:I(3), label=+word[t];
          const next=mat(3,2,()=>C());
          for(let i=0;i<3;i++)for(let j=0;j<2;j++)if(i!==label){for(let l=0;l<3;l++){next[i][j]=add(next[i][j],sc(mul(F[i][l],A[l][j]),Math.SQRT1_2));}}
          A=next;
        }
        const {a,b,c}=gram(A), trace=a+b;
        const det=Math.max(0,a*b-sq(c)), g=Math.sqrt(det), sm=(trace-Math.hypot(a-b,2*abs(c)))/2;
        const wantRank=n&&mode==="commuting"?3-new Set(word).size:2;
        const row=records[n][k];
        if(row.length!==4||!row.every(Number.isFinite)||Math.abs(row[0]-trace/2)>1e-10||Math.abs(row[1]-g)>1e-8||Math.abs(row[2]-sm)>1e-10||row[3]!==wantRank)throw Error("certificate discrepancy "+mode+" "+word);
      }
    }
  }
  for(const [mode] of modes)validate(mode,certificates[mode]);
  let bad=JSON.parse(JSON.stringify(certificates.commuting));bad[3].pop();expectReject(()=>validate("commuting",bad));
  bad=JSON.parse(JSON.stringify(certificates.commuting));bad[3].push(bad[3][0]);expectReject(()=>validate("commuting",bad));
  bad=JSON.parse(JSON.stringify(certificates.commuting));bad[3][0][0]+=.1;expectReject(()=>validate("commuting",bad));
  bad=JSON.parse(JSON.stringify(certificates.commuting));bad[3][0][1]+=.1;expectReject(()=>validate("commuting",bad));
  bad=JSON.parse(JSON.stringify(certificates.commuting));bad[3][0][2]+=.1;expectReject(()=>validate("commuting",bad));
  bad=JSON.parse(JSON.stringify(certificates.commuting));bad[3][0][3]=1;expectReject(()=>validate("commuting",bad));
  bad=JSON.parse(JSON.stringify(certificates.commuting));bad[3][0]=bad[3][1].slice();expectReject(()=>validate("commuting",bad));
  function randomU(){const cs=[];for(let j=0;j<3;j++){let x=Array.from({length:3},()=>C(rand()-.5,rand()-.5));for(const v of cs){const a=inner(v,x);x=x.map((y,k)=>sub(y,mul(v[k],a)));}cs.push(unit(x));}return cols(...cs);}
  let maxRandomRatio=0;
  for(let k=0;k<256;k++){
    const U=randomU(),V=randomU();
    ckmat(mm(adj(U),U),I(3),"random unitary");ckmat(mm(adj(V),V),I(3),"random unitary");
    const J=cols(col(V,0),col(V,1));const h=col(V,2);
    const L=mat(2,2,(i,j)=>C((i===j?.4:0)+rand()-.5,rand()-.5)), A=mm(J,L);
    const b=stats(A).g;let total=0;
    for(let i=0;i<3;i++){const g=stats(step(A,U,i)).g;ck(g,b*abs(mm(U,cols(h))[i][0])/2,"general recursion");total+=g;}
    le(total,qmax*b,"random bound");maxRandomRatio=Math.max(maxRandomRatio,total/b);
    const a=col(J,0), rankOne=cols(a,a.map(z=>mul(z,C(.23,.47))));
    for(let i=0;i<3;i++)ck(stats(step(rankOne,U,i)).g,0,"rank-one stays rank one");
  }
  let tree=[R], adaptive=[];for(let n=1;n<=5;n++){tree=tree.flatMap(A=>{const U=randomU(),g=stats(A).g,children=[0,1,2].map(i=>step(A,U,i));le(children.reduce((s,x)=>s+stats(x).g,0),qmax*g,"adaptive local");return children;});const G=tree.reduce((s,A)=>s+stats(A).g,0),mass=tree.reduce((s,A)=>s+stats(A).p,0);ck(mass,1,"adaptive mass");le(G,qmax**n,"adaptive global");adaptive.push({depth:n,G,mass,upper:qmax**n});}
  const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
  for(let j=0;j<24;j++){const p=perms[j%6],D=mat(3,3,(a,b)=>a===b?ph(2*Math.PI*rand()):C()),Pmat=mat(3,3,(a,b)=>C(+(b===p[a]))),G=mm(D,Pmat),Qt=mm(mm(G,Q),adj(G)),Ut=mixer(Qt);ckmat(Ut,mm(mm(G,mix),adj(G)),"mixer covariance");for(const z of Ut.flat())ck(abs(z),1/Math.sqrt(3),"gauge flatness");
    // fixed coordinate-ray data are invariant under diagonal gauge; Fourier is not.
    for(let k=0;k<3;k++)ckmat(mm(mm(D,P(k)),adj(D)),P(k),"diagonal stabilizer");
  }
  // Phase-free symmetry witness: conjugation by each sign flip forces every offdiagonal of an invariant U to vanish.
  const signs=Array.from({length:3},(_,k)=>mat(3,3,(i,j)=>C(i===j?(i===k?-1:1):0)));
  for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j)ck(mm(mm(signs[i],flat),signs[i])[i][j][0],-flat[i][j][0],"off-diagonal sign witness");
  const result={seed,checks,inequalities,maxResidual,orthogonalPairs,enumeratedWordRecords:universe,verifiedWordRecords:verified,rejected,randomUnitaryFrames:256,gaugeCases:24,adaptive,firstFactor:G1,perEventUpper:qmax,maxRandomRatio,summary,certificateValidation:{method:"independent full base-3 universe and componentwise replay; Gram determinant verifier uses 1e-8 tolerance after square root, all primary checks 1e-10",words:universe}};
  return {result,certificates};
}
const out=runAudit(); if(typeof module!=='undefined')module.exports=out; console.log(JSON.stringify(out.result,null,2));
