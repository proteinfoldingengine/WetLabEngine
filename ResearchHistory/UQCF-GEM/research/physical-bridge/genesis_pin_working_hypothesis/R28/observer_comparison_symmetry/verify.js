function run(){
 let rays=0, markedPairs=0, blindPairs=0, markedVs=0, phasePairs=0, basisChecks=0, scalarChecks=0;
 const check=(x)=>{if(!x)throw Error("assertion failed")};
 for(let d=2;d<=7;d++){
   const arr=[];
   const zeros=()=>Array(2*d*d).fill(0);
   const idx=(i,j)=>2*(i*d+j);
   const diag=i=>{let a=zeros();a[idx(i,i)]=2;return a};
   const pair=(i,j,p)=>{let a=zeros();a[idx(i,i)]=1;a[idx(j,j)]=1;a[idx(i,j)]=p[0];a[idx(i,j)+1]=p[1];a[idx(j,i)]=p[0];a[idx(j,i)+1]=-p[1];return a};
   const phases=[[1,0],[-1,0],[0,1],[0,-1]];
   for(let i=0;i<d;i++)arr.push(diag(i));
   for(let i=0;i<d;i++)for(let j=i+1;j<d;j++)for(const p of phases)arr.push(pair(i,j,p));
   rays+=arr.length;
   const dot=(a,b)=>a.reduce((s,x,k)=>s+x*b[k],0);
   const trace=a=>Array.from({length:d},(_,i)=>a[idx(i,i)]).reduce((a,b)=>a+b,0);
   const sub=(a,b)=>a.map((x,k)=>x-b[k]);
   for(const p of arr){check(trace(p)===2 && dot(p,p)===4);scalarChecks++}
   for(let i=0;i<d;i++)for(let j=i+1;j<d;j++){
     const D=sub(diag(i),diag(j)), X=sub(pair(i,j,[1,0]),pair(i,j,[-1,0])),Y=sub(pair(i,j,[0,1]),pair(i,j,[0,-1]));
     check(dot(D,D)===8&&dot(X,X)===8&&dot(Y,Y)===8&&dot(D,X)===0&&dot(D,Y)===0&&dot(X,Y)===0);basisChecks+=3;
     check(dot(pair(i,j,[1,0]),pair(i,j,[-1,0]))===0);phasePairs++;
   }
   for(const p of arr){
     const weights=arr.map(v=>dot(p,v)); // 4*t
     for(let i=0;i<arr.length;i++){
       const a=arr[i], t=weights[i];check(t>=0&&t<=4);
       // binary numerator in units of 1/[4(d-1)]; global squared in units of 1/[4(d-1)^2]
       check(Math.abs(4-t)===4-dot(p,a));markedVs++;
       for(let j=i+1;j<arr.length;j++){
         const b=arr[j], delta=sub(a,b);
         check(Math.abs(dot(p,delta))===Math.abs(weights[i]-weights[j]));
         // data processing: |t_v-t_w| <= sqrt(1-overlap)
         check((weights[i]-weights[j])**2<=4*(4-dot(a,b)));
         markedPairs++;
         if(weights[i]===weights[j]){check(dot(a,b)<4);blindPairs++}
       }
     }
   }
 }
 return {dimensions:"2..7",rays,markedPairs,blindPairs,markedVs,phasePairs,basisChecks,scalarChecks,failures:0}
}
console.log(JSON.stringify(run(),null,2));
