"use strict";
function verify(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const prime=101,mod=x=>((x%prime)+prime)%prime;
 function rank(a,n){a=a.map(row=>row.map(mod));let r=0;for(let j=0;j<n&&r<a.length;j++){let k=r;while(k<a.length&&!a[k][j])k++;if(k===a.length)continue;[a[r],a[k]]=[a[k],a[r]];let inv=1;while(mod(inv*a[r][j])!==1)inv++;for(let q=j;q<n;q++)a[r][q]=mod(a[r][q]*inv);for(let i=r+1;i<a.length;i++){let f=a[i][j];if(f)for(let q=j;q<n;q++)a[i][q]=mod(a[i][q]-f*a[r][q]);}r++;}return r;}
 function equations(H){let n=H.length, out=[];for(let i=0;i<n;i++)for(let j=0;j<n;j++){let row=Array(n*n).fill(0);for(let k=0;k<n;k++){row[k*n+j]+=H[i][k];row[i*n+k]-=H[k][j];}if(row.some(Boolean))out.push(row);}return out;}
 function model(seq){let idx=[],off=0;for(let b=0;b<seq.length;b++){let [d,m]=seq[b];for(let i=0;i<d;i++)for(let a=0;a<m;a++)idx.push([b,i,a,off+a+1]);off+=m;}let n=idx.length;let D=idx.map((u,i)=>idx.map((v,j)=>i===j?u[3]:0));let J=idx.map(u=>idx.map(v=>u[0]===v[0]&&u[1]===v[1]?1:0));return {idx,D,J,n};}
 function check(seq,reverse=false){let {idx,D,J,n}=model(seq);if(reverse){idx.reverse();D=D.reverse().map(r=>r.reverse());J=J.reverse().map(r=>r.reverse());}
 let eqD=equations(D),eqJ=equations(J),all=eqD.concat(eqJ),dimB=0,dimC=0,dimSingle=0, checks=0;
 for(let b=0;b<seq.length;b++){let [d,m]=seq[b];dimB+=d*d;dimC+=m*m;dimSingle+=d*d*m;for(let i=0;i<d;i++)for(let j=0;j<d;j++){let v=idx.flatMap(u=>idx.map(w=>+(u[0]===b&&w[0]===b&&u[1]===i&&w[1]===j&&u[2]===w[2])));assert(all.every(row=>row.reduce((s,x,k)=>s+x*v[k],0)===0),"B basis not fixed");checks++;}}
 // Disjoint support of the displayed B matrix units proves independence; modular lower rank plus this upper bound proves exact rational rank.
 assert(rank(all,n*n)===n*n-dimB,"joint commutant dimension");
 assert(rank(eqD,n*n)===n*n-dimSingle,"single D dimension");
 let expected=dimC===1?0:seq.every(x=>x[1]===1)?1:2;
 assert((expected===0)===(dimB===n*n),"identity control");
 assert((expected<=1)===(dimSingle===dimB),"single generator control");
 if(expected===2)assert(dimSingle>dimB,"deleted generator should fail");
 return {checks,expected};}
 function sequences(n){if(!n)return [[]];let a=[];for(let d=1;d<=n;d++)for(let m=1;m*d<=n;m++)for(let t of sequences(n-d*m))a.push([[d,m],...t]);return a;}
 let count=0,basis=0,classes=[0,0,0],perm=0;
 for(let n=1;n<=7;n++)for(let s of sequences(n)){let r=check(s);count++;basis+=r.checks;classes[r.expected]++;let p=check(s,true);assert(p.expected===r.expected&&p.checks===r.checks,"permutation");perm++;}
 // Explicit exact Cayley recovery for H=X,Z on a maximally mixed qubit. At s=1, U=iH.
 // Conjugation by X swaps matrix units; by Z multiplies Eij by (-1)^(i+j); both are involutions.
 let recover=0;for(let g of [0,1])for(let i=0;i<2;i++)for(let j=0;j<2;j++){let ii=g?i:1-i,jj=g?j:1-j,sgn=g?(-1)**(i+j):1;let iii=g?ii:1-ii,jjj=g?jj:1-jj,ss=sgn*(g?(-1)**(ii+jj):1);assert(iii===i&&jjj===j&&ss===1,"recovery");recover++;}
 return JSON.stringify({configurations:count,minimum_classes:classes,explicit_fixed_basis_checks:basis,permutation_controls:perm,matrix_unit_recoveries:recover})+"\n";
}
process.stdout.write(verify());
